# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model moonshotai/Kimi-K2.5 --best-parallel --wordy --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --report results/llm-prefill-Kimi-K2.5.md
```
# 紧凑汇总

> **模型**:moonshotai/Kimi-K2.5  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 1/8/8 | 42 | 4.13s | **40668** | 40.7% | 13.81x | 2 | 3.56s | **17956** | 73.8% | 14.57x | 1 | 5.84s | **10960** | 84.0% | 14.89x |
| `h20` | `SOL` | 1/8/8 | 1 | 1.36s | **2946** | 91.4% | 1.00x | 1 | 25.99s | **1232** | 96.4% | 1.00x | 1 | 86.55s | **736** | 97.8% | 1.00x |
| `h20_96gb` | `SOL` | 1/8/8 | 1 | 1.36s | **2946** | 91.4% | 1.00x | 1 | 25.99s | **1232** | 96.4% | 1.00x | 1 | 86.55s | **736** | 97.8% | 1.00x |
| `h800_sxm` | `SOL` | 1/8/8 | 1 | 440ms | **9081** | 42.1% | 3.08x | 1 | 5.78s | **5532** | 64.8% | 4.49x | 1 | 16.74s | **3824** | 75.7% | 5.20x |
| `l20` | `SOL` | 1/8/8 | 1 | 2.77s | **1446** | 27.8% | 0.49x | 1 | 31.48s | **1016** | 49.3% | 0.82x | 1 | 84.36s | **760** | 62.2% | 1.03x |
| `mi308x` | `SOL` | 1/8/8 | 4 | 4.08s | **3921** | 88.7% | 1.33x | 1 | 19.19s | **1668** | 95.2% | 1.35x | 1 | 63.58s | **1008** | 97.1% | 1.37x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 2 | 2.54s | **3147** | 18.1% | 1.07x | 1 | 14.95s | **2140** | 44.3% | 1.74x | 1 | 40.83s | **1568** | 59.3% | 2.13x |
| `gb200` | `SOL` | 1/64/64 | 9 | 4.85s | **7426** | 8.4% | 2.52x | 1 | 5.20s | **6148** | 24.1% | 4.99x | 1 | 12.46s | **5138** | 36.6% | 6.98x |
| `ascend_950pr` | `SOL` | 1/4/4 | 1 | 436ms | **9175** | 63.1% | 3.11x | 1 | 8.75s | **3656** | 85.4% | 2.97x | 1 | 29.53s | **2160** | 91.4% | 2.93x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 1 | 1.46s | **2748** | 28.2% | 0.93x | 1 | 19.80s | **1616** | 57.8% | 1.31x | 1 | 58.27s | **1096** | 71.4% | 1.49x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 1 | 2.34s | **1711** | 23.8% | 0.58x | 1 | 25.47s | **1256** | 44.1% | 1.02x | 1 | 66.45s | **960** | 57.1% | 1.30x |
| `ppu_m530` | `SOL` | 1/64/64 | 3 | 4.72s | **2543** | 29.1% | 0.86x | 1 | 21.68s | **1476** | 58.9% | 1.20x | 1 | 64.17s | **997** | 72.2% | 1.35x |
| `rtx5090` | `SOL` | 1/8/8 | 1 | 1.31s | **3060** | 20.5% | 1.04x | 1 | 15.79s | **2028** | 47.4% | 1.65x | 1 | 43.79s | **1464** | 62.1% | 1.99x |
| `ppu_m890p` | `SOL` | 1/64/64 | 6 | 4.99s | **4812** | 32.6% | 1.63x | 1 | 12.04s | **2657** | 62.8% | 2.16x | 1 | 36.42s | **1757** | 75.4% | 2.39x |
| `h100_sxm` | `SOL` | 1/8/8 | 1 | 305ms | **13136** | 61.0% | 4.46x | 1 | 4.69s | **6816** | 79.9% | 5.53x | 1 | 14.56s | **4392** | 87.0% | 5.97x |
| `ppu_m890l` | `SOL` | 1/64/64 | 5 | 4.27s | **4684** | 34.4% | 1.59x | 1 | 12.68s | **2524** | 64.6% | 2.05x | 1 | 38.71s | **1653** | 76.9% | 2.25x |
| `mi355x` | `SOL` | 1/8/8 | 35 | 4.89s | **28632** | 32.0% | 9.72x | 2 | 4.01s | **15940** | 62.1% | 12.94x | 1 | 6.05s | **10584** | 74.9% | 14.38x |
| `gb300` | `SOL` | 1/64/64 | 9 | 4.76s | **7559** | 6.7% | 2.57x | 1 | 5.13s | **6239** | 23.0% | 5.06x | 1 | 12.30s | **5201** | 35.8% | 7.07x |
| `b200_sxm` | `SOL` | 1/8/8 | 20 | 2.17s | **36932** | 46.2% | 12.54x | 2 | 3.72s | **17192** | 74.9% | 13.95x | 1 | 6.00s | **10672** | 84.4% | 14.50x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | 2.34s | **1711** | 23.8% | 0.58x | 1 | 25.47s | **1256** | 44.1% | 1.02x | 1 | 66.45s | **960** | 57.1% | 1.30x |
| `h200_sxm` | `SOL` | 1/8/8 | 1 | 302ms | **13266** | 61.6% | 4.50x | 1 | 4.67s | **6848** | 80.2% | 5.56x | 1 | 14.52s | **4408** | 87.3% | 5.99x |
| `h20` | `EMPIRICAL` | 1/8/8 | 1 | 1.82s | **2198** | 68.2% | 1.00x | 1 | 39.76s | **804** | 63.0% | 1.00x | 1 | 137.14s | **464** | 61.7% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 20 | 2.95s | **27146** | 33.9% | 12.35x | 1 | 2.84s | **11276** | 49.2% | 14.02x | 1 | 9.46s | **6760** | 53.5% | 14.57x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 1 | 1.82s | **2198** | 68.2% | 1.00x | 1 | 39.76s | **804** | 63.0% | 1.00x | 1 | 137.14s | **464** | 61.7% | 1.00x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 37 | 4.99s | **29651** | 29.7% | 13.49x | 1 | 2.74s | **11688** | 48.0% | 14.54x | 1 | 9.27s | **6904** | 52.9% | 14.88x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 6 | 4.33s | **5549** | 6.2% | 2.52x | 1 | 7.26s | **4408** | 17.3% | 5.48x | 1 | 17.93s | **3570** | 25.4% | 7.69x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 7 | 4.96s | **5642** | 5.0% | 2.57x | 1 | 7.16s | **4466** | 16.5% | 5.56x | 1 | 17.74s | **3608** | 24.8% | 7.78x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 407ms | **9818** | 45.6% | 4.47x | 1 | 7.02s | **4560** | 53.4% | 5.67x | 1 | 22.66s | **2824** | 55.9% | 6.09x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 404ms | **9910** | 46.0% | 4.51x | 1 | 6.99s | **4576** | 53.6% | 5.69x | 1 | 22.60s | **2832** | 56.1% | 6.10x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 589ms | **6794** | 31.5% | 3.09x | 1 | 8.47s | **3780** | 44.3% | 4.70x | 1 | 25.56s | **2504** | 49.6% | 5.40x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | 4.89s | **818** | 15.7% | 0.37x | 1 | 54.69s | **584** | 28.4% | 0.73x | 1 | 145.06s | **440** | 36.2% | 0.95x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 2 | 4.67s | **1714** | 9.9% | 0.78x | 1 | 26.63s | **1200** | 24.9% | 1.49x | 1 | 71.48s | **896** | 33.8% | 1.93x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 3 | 4.06s | **2956** | 66.9% | 1.34x | 1 | 29.21s | **1096** | 62.5% | 1.36x | 1 | 100.42s | **640** | 61.5% | 1.38x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 4 | 4.50s | **3554** | 24.1% | 1.62x | 1 | 17.99s | **1778** | 42.0% | 2.21x | 1 | 56.53s | **1132** | 48.6% | 2.44x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 1 | 2.38s | **1679** | 11.3% | 0.76x | 1 | 27.95s | **1144** | 26.8% | 1.42x | 1 | 76.25s | **840** | 35.7% | 1.81x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 1 | 580ms | **6902** | 47.5% | 3.14x | 1 | 13.40s | **2392** | 55.7% | 2.98x | 1 | 46.86s | **1360** | 57.6% | 2.93x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 1 | 2.59s | **1545** | 15.8% | 0.70x | 1 | 34.31s | **932** | 33.4% | 1.16x | 1 | 99.74s | **640** | 41.7% | 1.38x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 28 | 4.98s | **22482** | 25.1% | 10.23x | 1 | 2.91s | **11008** | 42.9% | 13.69x | 1 | 9.20s | **6952** | 49.2% | 14.98x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | 4.19s | **955** | 13.3% | 0.43x | 1 | 44.79s | **716** | 25.1% | 0.89x | 1 | 115.42s | **552** | 32.9% | 1.19x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 2 | 4.25s | **1881** | 21.5% | 0.86x | 1 | 32.17s | **994** | 39.7% | 1.24x | 1 | 99.01s | **646** | 46.8% | 1.39x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | 4.19s | **955** | 13.3% | 0.43x | 1 | 44.79s | **716** | 25.1% | 0.89x | 1 | 115.42s | **552** | 32.9% | 1.19x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 4 | 4.63s | **3457** | 25.4% | 1.57x | 1 | 19.00s | **1684** | 43.1% | 2.10x | 1 | 60.26s | **1062** | 49.4% | 2.29x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:moonshotai/Kimi-K2.5  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 42 | 4131.1 ms | **40668** | 2 | 3563.9 ms | **17956** | 1 | 5838.1 ms | **10960** |
| `h20` | `SOL` | 1 | 1358.1 ms | **2946** | 1 | 25987.1 ms | **1232** | 1 | 86548.4 ms | **736** |
| `h20_96gb` | `SOL` | 1 | 1358.1 ms | **2946** | 1 | 25987.1 ms | **1232** | 1 | 86548.4 ms | **736** |
| `h800_sxm` | `SOL` | 1 | 440.5 ms | **9081** | 1 | 5782.6 ms | **5532** | 1 | 16738.4 ms | **3824** |
| `l20` | `SOL` | 1 | 2766.1 ms | **1446** | 1 | 31476.6 ms | **1016** | 1 | 84360.7 ms | **760** |
| `mi308x` | `SOL` | 4 | 4080.5 ms | **3921** | 1 | 19188.8 ms | **1668** | 1 | 63584.3 ms | **1008** |
| `rtx_pro_6000` | `SOL` | 2 | 2542.1 ms | **3147** | 1 | 14947.7 ms | **2140** | 1 | 40827.9 ms | **1568** |
| `gb200` | `SOL` | 9 | 4847.7 ms | **7426** | 1 | 5204.6 ms | **6148** | 1 | 12455.7 ms | **5138** |
| `ascend_950pr` | `SOL` | 1 | 436.0 ms | **9175** | 1 | 8745.0 ms | **3656** | 1 | 29528.7 ms | **2160** |
| `rtx_pro_5000` | `SOL` | 1 | 1455.2 ms | **2748** | 1 | 19799.9 ms | **1616** | 1 | 58273.5 ms | **1096** |
| `rtx4090_48gb` | `SOL` | 1 | 2338.1 ms | **1711** | 1 | 25472.4 ms | **1256** | 1 | 66448.6 ms | **960** |
| `ppu_m530` | `SOL` | 3 | 4719.1 ms | **2543** | 1 | 21683.2 ms | **1476** | 1 | 64166.4 ms | **997** |
| `rtx5090` | `SOL` | 1 | 1307.1 ms | **3060** | 1 | 15790.6 ms | **2028** | 1 | 43792.5 ms | **1464** |
| `ppu_m890p` | `SOL` | 6 | 4987.6 ms | **4812** | 1 | 12044.4 ms | **2657** | 1 | 36418.4 ms | **1757** |
| `h100_sxm` | `SOL` | 1 | 304.5 ms | **13136** | 1 | 4694.9 ms | **6816** | 1 | 14563.0 ms | **4392** |
| `ppu_m890l` | `SOL` | 5 | 4269.7 ms | **4684** | 1 | 12676.3 ms | **2524** | 1 | 38712.4 ms | **1653** |
| `mi355x` | `SOL` | 35 | 4889.6 ms | **28632** | 2 | 4014.6 ms | **15940** | 1 | 6047.9 ms | **10584** |
| `gb300` | `SOL` | 9 | 4762.6 ms | **7559** | 1 | 5128.9 ms | **6239** | 1 | 12304.3 ms | **5201** |
| `b200_sxm` | `SOL` | 20 | 2166.2 ms | **36932** | 2 | 3723.0 ms | **17192** | 1 | 5997.2 ms | **10672** |
| `rtx4090` | `SOL` | 1 | 2338.1 ms | **1711** | 1 | 25472.4 ms | **1256** | 1 | 66448.6 ms | **960** |
| `h200_sxm` | `SOL` | 1 | 301.5 ms | **13266** | 1 | 4672.3 ms | **6848** | 1 | 14518.0 ms | **4408** |
| `h20` | `EMPIRICAL` | 1 | 1819.8 ms | **2198** | 1 | 39760.1 ms | **804** | 1 | 137143.4 ms | **464** |
| `b200_sxm` | `EMPIRICAL` | 20 | 2947.0 ms | **27146** | 1 | 2837.7 ms | **11276** | 1 | 9464.8 ms | **6760** |
| `h20_96gb` | `EMPIRICAL` | 1 | 1819.8 ms | **2198** | 1 | 39760.1 ms | **804** | 1 | 137143.4 ms | **464** |
| `b300_sxm` | `EMPIRICAL` | 37 | 4991.4 ms | **29651** | 1 | 2738.2 ms | **11688** | 1 | 9266.0 ms | **6904** |
| `gb200` | `EMPIRICAL` | 6 | 4325.2 ms | **5549** | 1 | 7259.2 ms | **4408** | 1 | 17928.8 ms | **3570** |
| `gb300` | `EMPIRICAL` | 7 | 4963.2 ms | **5642** | 1 | 7164.6 ms | **4466** | 1 | 17739.5 ms | **3608** |
| `h100_sxm` | `EMPIRICAL` | 1 | 407.4 ms | **9818** | 1 | 7019.6 ms | **4560** | 1 | 22661.1 ms | **2824** |
| `h200_sxm` | `EMPIRICAL` | 1 | 403.7 ms | **9910** | 1 | 6991.4 ms | **4576** | 1 | 22604.8 ms | **2832** |
| `h800_sxm` | `EMPIRICAL` | 1 | 588.7 ms | **6794** | 1 | 8469.9 ms | **3780** | 1 | 25561.6 ms | **2504** |
| `l20` | `EMPIRICAL` | 1 | 4888.2 ms | **818** | 1 | 54689.3 ms | **584** | 1 | 145058.5 ms | **440** |
| `rtx_pro_6000` | `EMPIRICAL` | 2 | 4666.4 ms | **1714** | 1 | 26631.2 ms | **1200** | 1 | 71483.0 ms | **896** |
| `mi308x` | `EMPIRICAL` | 3 | 4060.3 ms | **2956** | 1 | 29205.9 ms | **1096** | 1 | 100422.5 ms | **640** |
| `ppu_m890p` | `EMPIRICAL` | 4 | 4501.4 ms | **3554** | 1 | 17992.1 ms | **1778** | 1 | 56533.3 ms | **1132** |
| `rtx5090` | `EMPIRICAL` | 1 | 2382.7 ms | **1679** | 1 | 27951.1 ms | **1144** | 1 | 76254.3 ms | **840** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 579.6 ms | **6902** | 1 | 13399.0 ms | **2392** | 1 | 46862.6 ms | **1360** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 2588.9 ms | **1545** | 1 | 34309.2 ms | **932** | 1 | 99741.2 ms | **640** |
| `mi355x` | `EMPIRICAL` | 28 | 4981.8 ms | **22482** | 1 | 2906.7 ms | **11008** | 1 | 9201.3 ms | **6952** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 4188.2 ms | **955** | 1 | 44788.1 ms | **716** | 1 | 115416.4 ms | **552** |
| `ppu_m530` | `EMPIRICAL` | 2 | 4252.6 ms | **1881** | 1 | 32172.6 ms | **994** | 1 | 99011.8 ms | **646** |
| `rtx4090` | `EMPIRICAL` | 1 | 4188.2 ms | **955** | 1 | 44788.1 ms | **716** | 1 | 115416.4 ms | **552** |
| `ppu_m890l` | `EMPIRICAL` | 4 | 4628.0 ms | **3457** | 1 | 18996.7 ms | **1684** | 1 | 60259.3 ms | **1062** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 40.7% | 68.6% | 0% | 73.8% | 30.5% | 0% | 84.0% | 18.6% | 0% |
| `h20` | `SOL` | 91.4% | 13.0% | 0% | 96.4% | 4.5% | 0% | 97.8% | 2.6% | 0% |
| `h20_96gb` | `SOL` | 91.4% | 13.0% | 0% | 96.4% | 4.5% | 0% | 97.8% | 2.6% | 0% |
| `h800_sxm` | `SOL` | 42.1% | 74.4% | 0% | 64.8% | 40.1% | 0% | 75.7% | 27.4% | 0% |
| `l20` | `SOL` | 27.8% | 82.4% | 0% | 49.3% | 54.2% | 0% | 62.2% | 40.3% | 0% |
| `mi308x` | `SOL` | 88.7% | 13.8% | 0% | 95.2% | 5.7% | 0% | 97.1% | 3.4% | 0% |
| `rtx_pro_6000` | `SOL` | 18.1% | 87.4% | 0% | 44.3% | 58.4% | 0% | 59.3% | 42.6% | 0% |
| `gb200` | `SOL` | 8.4% | 93.4% | 0% | 24.1% | 77.3% | 0% | 36.6% | 64.6% | 0% |
| `ascend_950pr` | `SOL` | 63.1% | 69.1% | 0% | 85.4% | 19.8% | 0% | 91.4% | 11.4% | 0% |
| `rtx_pro_5000` | `SOL` | 28.2% | 79.6% | 0% | 57.8% | 44.6% | 0% | 71.4% | 30.2% | 0% |
| `rtx4090_48gb` | `SOL` | 23.8% | 86.6% | 0% | 44.1% | 59.6% | 0% | 57.1% | 45.5% | 0% |
| `ppu_m530` | `SOL` | 29.1% | 72.9% | 0% | 58.9% | 42.3% | 0% | 72.2% | 28.6% | 0% |
| `rtx5090` | `SOL` | 20.5% | 86.0% | 0% | 47.4% | 54.9% | 0% | 62.1% | 39.5% | 0% |
| `ppu_m890p` | `SOL` | 32.6% | 70.0% | 0% | 62.8% | 38.6% | 0% | 75.4% | 25.5% | 0% |
| `h100_sxm` | `SOL` | 61.0% | 63.0% | 0% | 79.9% | 26.2% | 0% | 87.0% | 16.6% | 0% |
| `ppu_m890l` | `SOL` | 34.4% | 68.2% | 0% | 64.6% | 36.7% | 0% | 76.9% | 24.0% | 0% |
| `mi355x` | `SOL` | 32.0% | 74.6% | 0% | 62.1% | 41.7% | 0% | 74.9% | 27.7% | 0% |
| `gb300` | `SOL` | 6.7% | 95.0% | 0% | 23.0% | 78.4% | 0% | 35.8% | 65.4% | 0% |
| `b200_sxm` | `SOL` | 46.2% | 62.6% | 0% | 74.9% | 29.2% | 0% | 84.4% | 18.1% | 0% |
| `rtx4090` | `SOL` | 23.8% | 86.6% | 0% | 44.1% | 59.6% | 0% | 57.1% | 45.5% | 0% |
| `h200_sxm` | `SOL` | 61.6% | 55.3% | 0% | 80.2% | 24.0% | 0% | 87.3% | 15.2% | 0% |
| `h20` | `EMPIRICAL` | 68.2% | 9.7% | 0% | 63.0% | 2.9% | 0% | 61.7% | 1.7% | 0% |
| `b200_sxm` | `EMPIRICAL` | 33.9% | 46.0% | 0% | 49.2% | 19.3% | 0% | 53.5% | 11.5% | 0% |
| `h20_96gb` | `EMPIRICAL` | 68.2% | 9.7% | 0% | 63.0% | 2.9% | 0% | 61.7% | 1.7% | 0% |
| `b300_sxm` | `EMPIRICAL` | 29.7% | 50.1% | 0% | 48.0% | 20.0% | 0% | 52.9% | 11.7% | 0% |
| `gb200` | `EMPIRICAL` | 6.2% | 69.8% | 0% | 17.3% | 55.4% | 0% | 25.4% | 44.9% | 0% |
| `gb300` | `EMPIRICAL` | 5.0% | 70.9% | 0% | 16.5% | 56.1% | 0% | 24.8% | 45.3% | 0% |
| `h100_sxm` | `EMPIRICAL` | 45.6% | 47.1% | 0% | 53.4% | 17.5% | 0% | 55.9% | 10.7% | 0% |
| `h200_sxm` | `EMPIRICAL` | 46.0% | 41.3% | 0% | 53.6% | 16.0% | 0% | 56.1% | 9.8% | 0% |
| `h800_sxm` | `EMPIRICAL` | 31.5% | 55.7% | 0% | 44.3% | 27.4% | 0% | 49.6% | 18.0% | 0% |
| `l20` | `EMPIRICAL` | 15.7% | 46.7% | 0% | 28.4% | 31.2% | 0% | 36.2% | 23.4% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 9.9% | 47.6% | 0% | 24.9% | 32.8% | 0% | 33.8% | 24.3% | 0% |
| `mi308x` | `EMPIRICAL` | 66.9% | 10.6% | 0% | 62.5% | 3.8% | 0% | 61.5% | 2.2% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 24.1% | 51.8% | 0% | 42.0% | 25.9% | 0% | 48.6% | 16.5% | 0% |
| `rtx5090` | `EMPIRICAL` | 11.3% | 47.2% | 0% | 26.8% | 31.0% | 0% | 35.7% | 22.7% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 47.5% | 52.0% | 0% | 55.7% | 12.9% | 0% | 57.6% | 7.2% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 15.8% | 44.7% | 0% | 33.4% | 25.8% | 0% | 41.7% | 17.7% | 0% |
| `mi355x` | `EMPIRICAL` | 25.1% | 58.6% | 0% | 42.9% | 29.0% | 0% | 49.2% | 18.2% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 13.3% | 48.3% | 0% | 25.1% | 33.9% | 0% | 32.9% | 26.2% | 0% |
| `ppu_m530` | `EMPIRICAL` | 21.5% | 54.0% | 0% | 39.7% | 28.5% | 0% | 46.8% | 18.5% | 0% |
| `rtx4090` | `EMPIRICAL` | 13.3% | 48.3% | 0% | 25.1% | 33.9% | 0% | 32.9% | 26.2% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 25.4% | 50.4% | 0% | 43.1% | 24.5% | 0% | 49.4% | 15.4% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TTFT ms | `ppu_m530` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TTFT ms | `ppu_m890p` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TTFT ms | `ppu_m890l` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TTFT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TTFT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TTFT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 42 | 4131.1 | **40668** | 1 | 1358.1 | **2946** | 1 | 1358.1 | **2946** | 1 | 440.5 | **9081** | 1 | 2766.1 | **1446** | 4 | 4080.5 | **3921** | 2 | 2542.1 | **3147** | 9 | 4847.7 | **7426** | 1 | 436.0 | **9175** | 1 | 1455.2 | **2748** | 1 | 2338.1 | **1711** | 3 | 4719.1 | **2543** | 1 | 1307.1 | **3060** | 6 | 4987.6 | **4812** | 1 | 304.5 | **13136** | 5 | 4269.7 | **4684** | 35 | 4889.6 | **28632** | 9 | 4762.6 | **7559** | 20 | 2166.2 | **36932** | 1 | 2338.1 | **1711** | 1 | 301.5 | **13266** | 1 | 1819.8 | **2198** | 20 | 2947.0 | **27146** | 1 | 1819.8 | **2198** | 37 | 4991.4 | **29651** | 6 | 4325.2 | **5549** | 7 | 4963.2 | **5642** | 1 | 407.4 | **9818** | 1 | 403.7 | **9910** | 1 | 588.7 | **6794** | 1 | 4888.2 | **818** | 2 | 4666.4 | **1714** | 3 | 4060.3 | **2956** | 4 | 4501.4 | **3554** | 1 | 2382.7 | **1679** | 1 | 579.6 | **6902** | 1 | 2588.9 | **1545** | 28 | 4981.8 | **22482** | 1 | 4188.2 | **955** | 2 | 4252.6 | **1881** | 1 | 4188.2 | **955** | 4 | 4628.0 | **3457** |
| 32000 | 2 | 3563.9 | **17956** | 1 | 25987.1 | **1232** | 1 | 25987.1 | **1232** | 1 | 5782.6 | **5532** | 1 | 31476.6 | **1016** | 1 | 19188.8 | **1668** | 1 | 14947.7 | **2140** | 1 | 5204.6 | **6148** | 1 | 8745.0 | **3656** | 1 | 19799.9 | **1616** | 1 | 25472.4 | **1256** | 1 | 21683.2 | **1476** | 1 | 15790.6 | **2028** | 1 | 12044.4 | **2657** | 1 | 4694.9 | **6816** | 1 | 12676.3 | **2524** | 2 | 4014.6 | **15940** | 1 | 5128.9 | **6239** | 2 | 3723.0 | **17192** | 1 | 25472.4 | **1256** | 1 | 4672.3 | **6848** | 1 | 39760.1 | **804** | 1 | 2837.7 | **11276** | 1 | 39760.1 | **804** | 1 | 2738.2 | **11688** | 1 | 7259.2 | **4408** | 1 | 7164.6 | **4466** | 1 | 7019.6 | **4560** | 1 | 6991.4 | **4576** | 1 | 8469.9 | **3780** | 1 | 54689.3 | **584** | 1 | 26631.2 | **1200** | 1 | 29205.9 | **1096** | 1 | 17992.1 | **1778** | 1 | 27951.1 | **1144** | 1 | 13399.0 | **2392** | 1 | 34309.2 | **932** | 1 | 2906.7 | **11008** | 1 | 44788.1 | **716** | 1 | 32172.6 | **994** | 1 | 44788.1 | **716** | 1 | 18996.7 | **1684** |
| 64000 | 1 | 5838.1 | **10960** | 1 | 86548.4 | **736** | 1 | 86548.4 | **736** | 1 | 16738.4 | **3824** | 1 | 84360.7 | **760** | 1 | 63584.3 | **1008** | 1 | 40827.9 | **1568** | 1 | 12455.7 | **5138** | 1 | 29528.7 | **2160** | 1 | 58273.5 | **1096** | 1 | 66448.6 | **960** | 1 | 64166.4 | **997** | 1 | 43792.5 | **1464** | 1 | 36418.4 | **1757** | 1 | 14563.0 | **4392** | 1 | 38712.4 | **1653** | 1 | 6047.9 | **10584** | 1 | 12304.3 | **5201** | 1 | 5997.2 | **10672** | 1 | 66448.6 | **960** | 1 | 14518.0 | **4408** | 1 | 137143.4 | **464** | 1 | 9464.8 | **6760** | 1 | 137143.4 | **464** | 1 | 9266.0 | **6904** | 1 | 17928.8 | **3570** | 1 | 17739.5 | **3608** | 1 | 22661.1 | **2824** | 1 | 22604.8 | **2832** | 1 | 25561.6 | **2504** | 1 | 145058.5 | **440** | 1 | 71483.0 | **896** | 1 | 100422.5 | **640** | 1 | 56533.3 | **1132** | 1 | 76254.3 | **840** | 1 | 46862.6 | **1360** | 1 | 99741.2 | **640** | 1 | 9201.3 | **6952** | 1 | 115416.4 | **552** | 1 | 99011.8 | **646** | 1 | 115416.4 | **552** | 1 | 60259.3 | **1062** |
# 各 ISL 详细拆解

## ISL=4000, `b300_sxm` (SOL), BS=42, TTFT=4131.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1014.779 | 24.6% | `context_attention` (query_context_mla, compute): attn b=42 s=4000 n=?/n_kv=? h=?  → 单次 **12.2334 ms** × 61 层 = **746.237 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 168000×7168×16384 (nvfp4)  → 单次 **3.0065 ms** × 61 层 = **183.395 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 168000×24576×1536 (nvfp4)  → 单次 **0.9664 ms** × 61 层 = **58.948 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 168000×32768×512 (nvfp4)  → 单次 **0.4295 ms** × 61 层 = **26.199 ms** |
| Logits + Other | 0.596 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,408,448,000B  → 单次 **0.3011 ms** × 1 层 = **0.301 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 42×163840×7168 (float16)  → 单次 **0.2954 ms** × 1 层 = **0.295 ms** |
| * Elementwise / Norm | 162.656 | 3.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 9,633,792,000B  → 单次 **1.2042 ms** × 61 层 = **73.458 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 9,633,792,000B  → 单次 **1.2042 ms** × 61 层 = **73.458 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 2,064,384,000B  → 单次 **0.2580 ms** × 61 层 = **15.741 ms** |
| * GEMM | 117.487 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 168000×4096×7168 (nvfp4)  → 单次 **0.7516 ms** × 61 层 = **45.849 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 168000×384×7168 (float16)  → 单次 **0.4110 ms** × 61 层 = **25.074 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 168000×2112×7168 (nvfp4)  → 单次 **0.3876 ms** × 61 层 = **23.641 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 168000×7168×2048 (nvfp4)  → 单次 **0.3758 ms** × 61 层 = **22.924 ms** |
| * MoE Communication | 2285.350 | 55.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 19,267,584,000B on bw=900,000,000,000B/s  → 单次 **18.7324 ms** × 61 层 = **1142.675 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 19,267,584,000B on bw=900,000,000,000B/s  → 单次 **18.7324 ms** × 61 层 = **1142.675 ms** |
| * MoE Compute | 550.185 | 13.3% | `context_moe` (query_moe, compute): MoE tok=1344000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **9.0194 ms** × 61 层 = **550.185 ms** |
| **总计** | **4131.054** | **100%** | |

> 通信合计:2285.35 ms(55.3%)  — 计算合计:1845.70 ms(44.7%)  — 通信/计算 = 1.24×

## ISL=4000, `h20` (SOL), BS=1, TTFT=1358.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 553.627 | 40.8% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.4281 ms** × 61 层 = **270.115 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **1.0202 ms** × 61 层 = **62.234 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.4534 ms** × 61 层 = **27.660 ms** |
| Logits + Other | 0.587 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0140 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 7.557 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 61 层 = **3.413 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 61 层 = **3.413 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 61 层 = **0.731 ms** |
| * GEMM | 106.641 | 7.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.7935 ms** × 61 层 = **48.405 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.4092 ms** × 61 层 = **24.959 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.3968 ms** × 61 层 = **24.202 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.1488 ms** × 61 层 = **9.076 ms** |
| * MoE Communication | 108.826 | 8.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 580.854 | 42.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **9.5222 ms** × 61 层 = **580.854 ms** |
| **总计** | **1358.092** | **100%** | |

> 通信合计:108.83 ms(8.0%)  — 计算合计:1249.27 ms(92.0%)  — 通信/计算 = 0.09×

## ISL=4000, `h20_96gb` (SOL), BS=1, TTFT=1358.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 553.627 | 40.8% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.4281 ms** × 61 层 = **270.115 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **1.0202 ms** × 61 层 = **62.234 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.4534 ms** × 61 层 = **27.660 ms** |
| Logits + Other | 0.587 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0140 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 7.557 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 61 层 = **3.413 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 61 层 = **3.413 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 61 层 = **0.731 ms** |
| * GEMM | 106.641 | 7.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.7935 ms** × 61 层 = **48.405 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.4092 ms** × 61 层 = **24.959 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.3968 ms** × 61 层 = **24.202 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.1488 ms** × 61 层 = **9.076 ms** |
| * MoE Communication | 108.826 | 8.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 580.854 | 42.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **9.5222 ms** × 61 层 = **580.854 ms** |
| **总计** | **1358.092** | **100%** | |

> 通信合计:108.83 ms(8.0%)  — 计算合计:1249.27 ms(92.0%)  — 通信/计算 = 0.09×

## ISL=4000, `h800_sxm` (SOL), BS=1, TTFT=440.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 82.827 | 18.8% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.6626 ms** × 61 层 = **40.422 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **0.4747 ms** × 61 层 = **28.960 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **0.1526 ms** × 61 层 = **9.308 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.0678 ms** × 61 层 = **4.137 ms** |
| Logits + Other | 0.718 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0171 ms** × 1 层 = **0.017 ms** |
| * Elementwise / Norm | 9.248 | 2.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0685 ms** × 61 层 = **4.177 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0685 ms** × 61 层 = **4.177 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0147 ms** × 61 层 = **0.895 ms** |
| * GEMM | 15.951 | 3.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1187 ms** × 61 层 = **7.240 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0612 ms** × 61 层 = **3.733 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0593 ms** × 61 层 = **3.620 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0223 ms** × 61 层 = **1.358 ms** |
| * MoE Communication | 244.859 | 55.6% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=200,000,000,000B/s  → 单次 **2.0070 ms** × 61 层 = **122.429 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=200,000,000,000B/s  → 单次 **2.0070 ms** × 61 层 = **122.429 ms** |
| * MoE Compute | 86.879 | 19.7% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **1.4242 ms** × 61 层 = **86.879 ms** |
| **总计** | **440.482** | **100%** | |

> 通信合计:244.86 ms(55.6%)  — 计算合计:195.62 ms(44.4%)  — 通信/计算 = 1.25×

## ISL=4000, `l20` (SOL), BS=1, TTFT=2766.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 342.832 | 12.4% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.7421 ms** × 61 层 = **167.268 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **1.9655 ms** × 61 层 = **119.897 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **0.6318 ms** × 61 层 = **38.538 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.2808 ms** × 61 层 = **17.128 ms** |
| Logits + Other | 2.785 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.7189 ms** × 1 层 = **2.719 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0664 ms** × 1 层 = **0.066 ms** |
| * Elementwise / Norm | 35.859 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2655 ms** × 61 层 = **16.194 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2655 ms** × 61 层 = **16.194 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0569 ms** × 61 层 = **3.470 ms** |
| * GEMM | 66.037 | 2.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.4914 ms** × 61 层 = **29.974 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2534 ms** × 61 层 = **15.456 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.2457 ms** × 61 层 = **14.987 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0921 ms** × 61 层 = **5.620 ms** |
| * MoE Communication | 1958.871 | 70.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=25,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=25,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms** |
| * MoE Compute | 359.692 | 13.0% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **5.8966 ms** × 61 层 = **359.692 ms** |
| **总计** | **2766.077** | **100%** | |

> 通信合计:1958.87 ms(70.8%)  — 计算合计:807.21 ms(29.2%)  — 通信/计算 = 2.43×

## ISL=4000, `mi308x` (SOL), BS=4, TTFT=4080.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1614.518 | 39.6% | `context_attention` (query_context_mla, compute): attn b=4 s=4000 n=?/n_kv=? h=?  → 单次 **12.9135 ms** × 61 层 = **787.723 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 16000×7168×16384 (fp8)  → 单次 **9.2564 ms** × 61 层 = **564.640 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 16000×24576×1536 (fp8)  → 单次 **2.9753 ms** × 61 层 = **181.491 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 16000×32768×512 (fp8)  → 单次 **1.3223 ms** × 61 层 = **80.663 ms** |
| Logits + Other | 0.487 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 4×163840×7168 (float16)  → 单次 **0.4434 ms** × 1 层 = **0.443 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0433 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 23.383 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1731 ms** × 61 层 = **10.560 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1731 ms** × 61 层 = **10.560 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 61 层 = **2.263 ms** |
| * GEMM | 310.993 | 7.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **2.3141 ms** × 61 层 = **141.160 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.1932 ms** × 61 层 = **72.786 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **1.1570 ms** × 61 层 = **70.580 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×384×7168 (float16)  → 单次 **0.4339 ms** × 61 层 = **26.468 ms** |
| * MoE Communication | 437.248 | 10.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 1,835,008,000B on bw=4.480e+11B/s  → 单次 **3.5840 ms** × 61 层 = **218.624 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 1,835,008,000B on bw=4.480e+11B/s  → 单次 **3.5840 ms** × 61 层 = **218.624 ms** |
| * MoE Compute | 1693.920 | 41.5% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **27.7692 ms** × 61 层 = **1693.920 ms** |
| **总计** | **4080.549** | **100%** | |

> 通信合计:437.25 ms(10.7%)  — 计算合计:3643.30 ms(89.3%)  — 通信/计算 = 0.12×

## ISL=4000, `rtx_pro_6000` (SOL), BS=2, TTFT=2542.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 254.761 | 10.0% | `context_attention` (query_context_mla, compute): attn b=2 s=4000 n=?/n_kv=? h=?  → 单次 **2.8007 ms** × 61 层 = **170.842 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 8000×7168×16384 (nvfp4)  → 单次 **0.9395 ms** × 61 层 = **57.311 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 8000×24576×1536 (nvfp4)  → 单次 **0.3020 ms** × 61 层 = **18.421 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 8000×32768×512 (nvfp4)  → 单次 **0.1342 ms** × 61 层 = **8.187 ms** |
| Logits + Other | 1.543 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 2×163840×7168 (float16)  → 单次 **1.4712 ms** × 1 层 = **1.471 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0718 ms** × 1 层 = **0.072 ms** |
| * Elementwise / Norm | 38.800 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2873 ms** × 61 层 = **17.523 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2873 ms** × 61 层 = **17.523 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 98,304,000B  → 单次 **0.0616 ms** × 61 层 = **3.755 ms** |
| * GEMM | 34.620 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 8000×4096×7168 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 8000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 8000×7168×2048 (nvfp4)  → 单次 **0.1174 ms** × 61 层 = **7.164 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 8000×384×7168 (float16)  → 单次 **0.0941 ms** × 61 层 = **5.740 ms** |
| * MoE Communication | 2040.491 | 80.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 917,504,000B on bw=48,000,000,000B/s  → 单次 **16.7253 ms** × 61 层 = **1020.245 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 917,504,000B on bw=48,000,000,000B/s  → 单次 **16.7253 ms** × 61 层 = **1020.245 ms** |
| * MoE Compute | 171.933 | 6.8% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **2.8186 ms** × 61 层 = **171.933 ms** |
| **总计** | **2542.148** | **100%** | |

> 通信合计:2040.49 ms(80.3%)  — 计算合计:501.66 ms(19.7%)  — 通信/计算 = 4.07×

## ISL=4000, `gb200` (SOL), BS=9, TTFT=4847.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 219.445 | 4.5% | `context_attention` (query_context_mla, compute): attn b=9 s=4000 n=?/n_kv=? h=?  → 单次 **2.3593 ms** × 61 层 = **143.917 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 36000×7168×16384 (nvfp4)  → 单次 **0.8456 ms** × 61 层 = **51.580 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 36000×24576×1536 (nvfp4)  → 单次 **0.2718 ms** × 61 层 = **16.579 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 36000×32768×512 (nvfp4)  → 单次 **0.1208 ms** × 61 层 = **7.369 ms** |
| Logits + Other | 0.358 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 9×163840×7168 (float16)  → 单次 **0.2940 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 516,096,000B  → 单次 **0.0645 ms** × 1 层 = **0.065 ms** |
| * Elementwise / Norm | 34.855 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,064,384,000B  → 单次 **0.2580 ms** × 61 层 = **15.741 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,064,384,000B  → 单次 **0.2580 ms** × 61 层 = **15.741 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 442,368,000B  → 单次 **0.0553 ms** × 61 层 = **3.373 ms** |
| * GEMM | 30.827 | 0.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 36000×4096×7168 (nvfp4)  → 单次 **0.2114 ms** × 61 层 = **12.895 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 36000×2112×7168 (nvfp4)  → 单次 **0.1090 ms** × 61 层 = **6.649 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 36000×7168×2048 (nvfp4)  → 单次 **0.1057 ms** × 61 层 = **6.447 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 36000×384×7168 (float16)  → 单次 **0.0793 ms** × 61 层 = **4.836 ms** |
| * MoE Communication | 4407.460 | 90.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 33,030,144,000B on bw=900,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 33,030,144,000B on bw=900,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms** |
| * MoE Compute | 154.740 | 3.2% | `context_moe` (query_moe, compute): MoE tok=2304000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **2.5367 ms** × 61 层 = **154.740 ms** |
| **总计** | **4847.685** | **100%** | |

> 通信合计:4407.46 ms(90.9%)  — 计算合计:440.22 ms(9.1%)  — 通信/计算 = 10.01×

## ISL=4000, `ascend_950pr` (SOL), BS=1, TTFT=436.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 146.513 | 33.6% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.5420 ms** × 61 层 = **94.063 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (nvfp4)  → 单次 **0.1887 ms** × 61 层 = **11.513 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (nvfp4)  → 单次 **0.0839 ms** × 61 层 = **5.117 ms** |
| Logits + Other | 1.504 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.4682 ms** × 1 层 = **1.468 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0358 ms** × 1 层 = **0.036 ms** |
| * Elementwise / Norm | 19.364 | 4.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1434 ms** × 61 层 = **8.745 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1434 ms** × 61 层 = **8.745 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0307 ms** × 61 层 = **1.874 ms** |
| * GEMM | 21.210 | 4.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.1468 ms** × 61 层 = **8.955 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0757 ms** × 61 层 = **4.617 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.0734 ms** × 61 层 = **4.477 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0518 ms** × 61 层 = **3.161 ms** |
| * MoE Communication | 139.919 | 32.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 229,376,000B on bw=1.500e+11B/s  → 单次 **1.1469 ms** × 61 层 = **69.960 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 229,376,000B on bw=1.500e+11B/s  → 单次 **1.1469 ms** × 61 层 = **69.960 ms** |
| * MoE Compute | 107.458 | 24.6% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **1.7616 ms** × 61 层 = **107.458 ms** |
| **总计** | **435.969** | **100%** | |

> 通信合计:139.92 ms(32.1%)  — 计算合计:296.05 ms(67.9%)  — 通信/计算 = 0.47×

## ISL=4000, `rtx_pro_5000` (SOL), BS=1, TTFT=1455.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 222.331 | 15.3% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.3918 ms** × 61 层 = **145.901 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (nvfp4)  → 单次 **0.8557 ms** × 61 层 = **52.196 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (nvfp4)  → 单次 **0.2750 ms** × 61 层 = **16.777 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (nvfp4)  → 单次 **0.1222 ms** × 61 层 = **7.457 ms** |
| Logits + Other | 1.791 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.7479 ms** × 1 层 = **1.748 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0427 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 23.052 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1707 ms** × 61 层 = **10.411 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1707 ms** × 61 层 = **10.411 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0366 ms** × 61 层 = **2.231 ms** |
| * GEMM | 31.204 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.2139 ms** × 61 层 = **13.049 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.1103 ms** × 61 层 = **6.728 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.1070 ms** × 61 层 = **6.524 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0804 ms** × 61 层 = **4.902 ms** |
| * MoE Communication | 1020.245 | 70.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms** |
| * MoE Compute | 156.587 | 10.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **2.5670 ms** × 61 层 = **156.587 ms** |
| **总计** | **1455.210** | **100%** | |

> 通信合计:1020.25 ms(70.1%)  — 计算合计:434.97 ms(29.9%)  — 通信/计算 = 2.35×

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TTFT=2338.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 248.101 | 10.6% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.9859 ms** × 61 层 = **121.142 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **0.4569 ms** × 61 层 = **27.869 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.2031 ms** × 61 层 = **12.386 ms** |
| Logits + Other | 2.387 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0569 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 30.736 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2276 ms** × 61 层 = **13.881 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2276 ms** × 61 层 = **13.881 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 61 层 = **2.974 ms** |
| * GEMM | 47.761 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.3553 ms** × 61 层 = **21.676 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.1832 ms** × 61 层 = **11.177 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.1777 ms** × 61 层 = **10.838 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0667 ms** × 61 层 = **4.070 ms** |
| * MoE Communication | 1748.992 | 74.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms** |
| * MoE Compute | 260.110 | 11.1% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **4.2641 ms** × 61 层 = **260.110 ms** |
| **总计** | **2338.088** | **100%** | |

> 通信合计:1748.99 ms(74.8%)  — 计算合计:589.10 ms(25.2%)  — 通信/计算 = 2.97×

## ISL=4000, `ppu_m530` (SOL), BS=3, TTFT=4719.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 743.898 | 15.8% | `context_attention` (query_context_mla, compute): attn b=3 s=4000 n=?/n_kv=? h=?  → 单次 **7.9922 ms** × 61 层 = **487.524 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 12000×7168×16384 (nvfp4)  → 单次 **2.8702 ms** × 61 层 = **175.084 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 12000×24576×1536 (nvfp4)  → 单次 **0.9226 ms** × 61 层 = **56.277 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 12000×32768×512 (nvfp4)  → 单次 **0.4100 ms** × 61 层 = **25.012 ms** |
| Logits + Other | 1.051 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 3×163840×7168 (float16)  → 单次 **0.9791 ms** × 1 层 = **0.979 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 172,032,000B  → 单次 **0.0717 ms** × 1 层 = **0.072 ms** |
| * Elementwise / Norm | 38.728 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.2867 ms** × 61 层 = **17.490 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.2867 ms** × 61 层 = **17.490 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 147,456,000B  → 单次 **0.0614 ms** × 61 层 = **3.748 ms** |
| * GEMM | 104.607 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 12000×4096×7168 (nvfp4)  → 单次 **0.7176 ms** × 61 层 = **43.771 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.3700 ms** × 61 层 = **22.569 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 12000×7168×2048 (nvfp4)  → 单次 **0.3588 ms** × 61 层 = **21.886 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 12000×384×7168 (float16)  → 单次 **0.2685 ms** × 61 层 = **16.381 ms** |
| * MoE Communication | 3305.595 | 70.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 11,010,048,000B on bw=400,000,000,000B/s  → 单次 **27.0950 ms** × 61 层 = **1652.797 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 11,010,048,000B on bw=400,000,000,000B/s  → 单次 **27.0950 ms** × 61 层 = **1652.797 ms** |
| * MoE Compute | 525.253 | 11.1% | `context_moe` (query_moe, compute): MoE tok=768000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **8.6107 ms** × 61 层 = **525.253 ms** |
| **总计** | **4719.131** | **100%** | |

> 通信合计:3305.59 ms(70.0%)  — 计算合计:1413.54 ms(30.0%)  — 通信/计算 = 2.34×

## ISL=4000, `rtx5090` (SOL), BS=1, TTFT=1307.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 145.422 | 11.1% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.5641 ms** × 61 层 = **95.410 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (nvfp4)  → 单次 **0.5599 ms** × 61 层 = **34.154 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (nvfp4)  → 单次 **0.1800 ms** × 61 层 = **10.978 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (nvfp4)  → 单次 **0.0800 ms** × 61 层 = **4.879 ms** |
| Logits + Other | 1.337 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.3051 ms** × 1 层 = **1.305 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0319 ms** × 1 层 = **0.032 ms** |
| * Elementwise / Norm | 17.212 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1274 ms** × 61 层 = **7.773 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1274 ms** × 61 层 = **7.773 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0273 ms** × 61 层 = **1.666 ms** |
| * GEMM | 20.416 | 1.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.1400 ms** × 61 层 = **8.539 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0722 ms** × 61 层 = **4.403 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.0700 ms** × 61 层 = **4.269 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0526 ms** × 61 层 = **3.206 ms** |
| * MoE Communication | 1020.245 | 78.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms** |
| * MoE Compute | 102.463 | 7.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **1.6797 ms** × 61 层 = **102.463 ms** |
| **总计** | **1307.096** | **100%** | |

> 通信合计:1020.25 ms(78.1%)  — 计算合计:286.85 ms(21.9%)  — 通信/计算 = 3.56×

## ISL=4000, `ppu_m890p` (SOL), BS=6, TTFT=4987.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 881.304 | 17.7% | `context_attention` (query_context_mla, compute): attn b=6 s=4000 n=?/n_kv=? h=?  → 单次 **9.4751 ms** × 61 层 = **577.980 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 24000×7168×16384 (nvfp4)  → 单次 **3.3959 ms** × 61 层 = **207.148 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 24000×24576×1536 (nvfp4)  → 单次 **1.0915 ms** × 61 层 = **66.583 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 24000×32768×512 (nvfp4)  → 单次 **0.4851 ms** × 61 层 = **29.593 ms** |
| Logits + Other | 0.793 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 6×163840×7168 (float16)  → 单次 **0.6914 ms** × 1 层 = **0.691 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 344,064,000B  → 单次 **0.1012 ms** × 1 层 = **0.101 ms** |
| * Elementwise / Norm | 54.674 | 1.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,376,256,000B  → 单次 **0.4048 ms** × 61 层 = **24.692 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,376,256,000B  → 单次 **0.4048 ms** × 61 层 = **24.692 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 294,912,000B  → 单次 **0.0867 ms** × 61 层 = **5.291 ms** |
| * GEMM | 123.803 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 24000×4096×7168 (nvfp4)  → 单次 **0.8490 ms** × 61 层 = **51.787 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 24000×2112×7168 (nvfp4)  → 单次 **0.4377 ms** × 61 层 = **26.703 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 24000×7168×2048 (nvfp4)  → 单次 **0.4245 ms** × 61 层 = **25.894 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 24000×384×7168 (float16)  → 单次 **0.3184 ms** × 61 层 = **19.420 ms** |
| * MoE Communication | 3305.595 | 66.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 22,020,096,000B on bw=800,000,000,000B/s  → 单次 **27.0950 ms** × 61 层 = **1652.797 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 22,020,096,000B on bw=800,000,000,000B/s  → 单次 **27.0950 ms** × 61 层 = **1652.797 ms** |
| * MoE Compute | 621.444 | 12.5% | `context_moe` (query_moe, compute): MoE tok=1536000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **10.1876 ms** × 61 层 = **621.444 ms** |
| **总计** | **4987.614** | **100%** | |

> 通信合计:3305.59 ms(66.3%)  — 计算合计:1682.02 ms(33.7%)  — 通信/计算 = 1.97×

## ISL=4000, `h100_sxm` (SOL), BS=1, TTFT=304.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 82.848 | 27.2% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.6626 ms** × 61 层 = **40.422 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **0.1527 ms** × 61 层 = **9.313 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.0679 ms** × 61 层 = **4.139 ms** |
| Logits + Other | 0.718 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0171 ms** × 1 层 = **0.017 ms** |
| * Elementwise / Norm | 9.248 | 3.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0685 ms** × 61 层 = **4.177 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0685 ms** × 61 层 = **4.177 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0147 ms** × 61 层 = **0.895 ms** |
| * GEMM | 15.958 | 5.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1187 ms** × 61 层 = **7.244 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0612 ms** × 61 层 = **3.735 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0594 ms** × 61 层 = **3.622 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0223 ms** × 61 层 = **1.358 ms** |
| * MoE Communication | 108.826 | 35.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 86.923 | 28.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **1.4250 ms** × 61 层 = **86.923 ms** |
| **总计** | **304.522** | **100%** | |

> 通信合计:108.83 ms(35.7%)  — 计算合计:195.70 ms(64.3%)  — 通信/计算 = 0.56×

## ISL=4000, `ppu_m890l` (SOL), BS=5, TTFT=4269.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 795.782 | 18.6% | `context_attention` (query_context_mla, compute): attn b=5 s=4000 n=?/n_kv=? h=?  → 单次 **8.5556 ms** × 61 层 = **521.892 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 20000×7168×16384 (nvfp4)  → 单次 **3.0663 ms** × 61 层 = **187.046 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 20000×24576×1536 (nvfp4)  → 单次 **0.9856 ms** × 61 层 = **60.122 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 20000×32768×512 (nvfp4)  → 单次 **0.4380 ms** × 61 层 = **26.721 ms** |
| Logits + Other | 0.776 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 5×163840×7168 (float16)  → 单次 **0.6913 ms** × 1 层 = **0.691 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 286,720,000B  → 单次 **0.0843 ms** × 1 层 = **0.084 ms** |
| * Elementwise / Norm | 45.562 | 1.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,146,880,000B  → 单次 **0.3373 ms** × 61 层 = **20.576 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,146,880,000B  → 单次 **0.3373 ms** × 61 层 = **20.576 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 245,760,000B  → 单次 **0.0723 ms** × 61 层 = **4.409 ms** |
| * GEMM | 111.789 | 2.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 20000×4096×7168 (nvfp4)  → 单次 **0.7666 ms** × 61 层 = **46.762 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 20000×2112×7168 (nvfp4)  → 单次 **0.3953 ms** × 61 层 = **24.111 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 20000×7168×2048 (nvfp4)  → 单次 **0.3833 ms** × 61 层 = **23.381 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 20000×384×7168 (float16)  → 单次 **0.2875 ms** × 61 层 = **17.536 ms** |
| * MoE Communication | 2754.662 | 64.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 18,350,080,000B on bw=800,000,000,000B/s  → 单次 **22.5792 ms** × 61 层 = **1377.331 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 18,350,080,000B on bw=800,000,000,000B/s  → 单次 **22.5792 ms** × 61 层 = **1377.331 ms** |
| * MoE Compute | 561.139 | 13.1% | `context_moe` (query_moe, compute): MoE tok=1280000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **9.1990 ms** × 61 层 = **561.139 ms** |
| **总计** | **4269.710** | **100%** | |

> 通信合计:2754.66 ms(64.5%)  — 计算合计:1515.05 ms(35.5%)  — 通信/计算 = 1.82×

## ISL=4000, `mi355x` (SOL), BS=35, TTFT=4889.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 847.779 | 17.3% | `context_attention` (query_context_mla, compute): attn b=35 s=4000 n=?/n_kv=? h=?  → 单次 **9.1145 ms** × 61 层 = **555.986 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 140000×7168×16384 (nvfp4)  → 单次 **3.2668 ms** × 61 层 = **199.273 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 140000×24576×1536 (nvfp4)  → 单次 **1.0500 ms** × 61 层 = **64.052 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 140000×32768×512 (nvfp4)  → 单次 **0.4667 ms** × 61 层 = **28.468 ms** |
| Logits + Other | 0.546 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 35×163840×7168 (float16)  → 单次 **0.2951 ms** × 1 层 = **0.295 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 2,007,040,000B  → 单次 **0.2509 ms** × 1 层 = **0.251 ms** |
| * Elementwise / Norm | 135.547 | 2.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 8,028,160,000B  → 单次 **1.0035 ms** × 61 层 = **61.215 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 8,028,160,000B  → 单次 **1.0035 ms** × 61 层 = **61.215 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,720,320,000B  → 单次 **0.2150 ms** × 61 层 = **13.117 ms** |
| * GEMM | 119.096 | 2.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 140000×4096×7168 (nvfp4)  → 单次 **0.8167 ms** × 61 层 = **49.818 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 140000×2112×7168 (nvfp4)  → 单次 **0.4211 ms** × 61 层 = **25.688 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 140000×7168×2048 (nvfp4)  → 单次 **0.4083 ms** × 61 层 = **24.909 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 140000×384×7168 (float16)  → 单次 **0.3062 ms** × 61 层 = **18.681 ms** |
| * MoE Communication | 3188.860 | 65.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 16,056,320,000B on bw=5.375e+11B/s  → 单次 **26.1382 ms** × 61 层 = **1594.430 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 16,056,320,000B on bw=5.375e+11B/s  → 单次 **26.1382 ms** × 61 层 = **1594.430 ms** |
| * MoE Compute | 597.820 | 12.2% | `context_moe` (query_moe, compute): MoE tok=1120000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **9.8003 ms** × 61 层 = **597.820 ms** |
| **总计** | **4889.647** | **100%** | |

> 通信合计:3188.86 ms(65.2%)  — 计算合计:1700.79 ms(34.8%)  — 通信/计算 = 1.87×

## ISL=4000, `gb300` (SOL), BS=9, TTFT=4762.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 194.567 | 4.1% | `context_attention` (query_context_mla, compute): attn b=9 s=4000 n=?/n_kv=? h=?  → 单次 **2.3593 ms** × 61 层 = **143.917 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 36000×7168×16384 (nvfp4)  → 单次 **0.5637 ms** × 61 层 = **34.387 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 36000×24576×1536 (nvfp4)  → 单次 **0.1812 ms** × 61 层 = **11.053 ms**<br>`context_kv_b_proj_gemm` (query_gemm, memory): GEMM 36000×32768×512 (nvfp4)  → 单次 **0.0854 ms** × 61 层 = **5.211 ms** |
| Logits + Other | 0.358 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 9×163840×7168 (float16)  → 单次 **0.2940 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 516,096,000B  → 单次 **0.0645 ms** × 1 层 = **0.065 ms** |
| * Elementwise / Norm | 34.855 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,064,384,000B  → 单次 **0.2580 ms** × 61 层 = **15.741 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,064,384,000B  → 单次 **0.2580 ms** × 61 层 = **15.741 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 442,368,000B  → 单次 **0.0553 ms** × 61 层 = **3.373 ms** |
| * GEMM | 22.163 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 36000×4096×7168 (nvfp4)  → 单次 **0.1409 ms** × 61 层 = **8.597 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 36000×384×7168 (float16)  → 单次 **0.0793 ms** × 61 层 = **4.836 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 36000×2112×7168 (nvfp4)  → 单次 **0.0727 ms** × 61 层 = **4.433 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 36000×7168×2048 (nvfp4)  → 单次 **0.0705 ms** × 61 层 = **4.298 ms** |
| * MoE Communication | 4407.460 | 92.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 33,030,144,000B on bw=900,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 33,030,144,000B on bw=900,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms** |
| * MoE Compute | 103.160 | 2.2% | `context_moe` (query_moe, compute): MoE tok=2304000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **1.6911 ms** × 61 层 = **103.160 ms** |
| **总计** | **4762.563** | **100%** | |

> 通信合计:4407.46 ms(92.5%)  — 计算合计:355.10 ms(7.5%)  — 通信/计算 = 12.41×

## ISL=4000, `b200_sxm` (SOL), BS=20, TTFT=2166.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 541.839 | 25.0% | `context_attention` (query_context_mla, compute): attn b=20 s=4000 n=?/n_kv=? h=?  → 单次 **5.8254 ms** × 61 层 = **355.351 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 80000×7168×16384 (nvfp4)  → 单次 **2.0878 ms** × 61 层 = **127.358 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 80000×24576×1536 (nvfp4)  → 单次 **0.6711 ms** × 61 层 = **40.936 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 80000×32768×512 (nvfp4)  → 单次 **0.2983 ms** × 61 层 = **18.194 ms** |
| Logits + Other | 0.438 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 20×163840×7168 (float16)  → 单次 **0.2945 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,146,880,000B  → 单次 **0.1434 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 77.455 | 3.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,587,520,000B  → 单次 **0.5734 ms** × 61 层 = **34.980 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,587,520,000B  → 单次 **0.5734 ms** × 61 层 = **34.980 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 76.116 | 3.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 80000×4096×7168 (nvfp4)  → 单次 **0.5220 ms** × 61 层 = **31.839 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 80000×2112×7168 (nvfp4)  → 单次 **0.2691 ms** × 61 层 = **16.417 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 80000×7168×2048 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 80000×384×7168 (float16)  → 单次 **0.1957 ms** × 61 层 = **11.940 ms** |
| * MoE Communication | 1088.262 | 50.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 9,175,040,000B on bw=900,000,000,000B/s  → 单次 **8.9202 ms** × 61 层 = **544.131 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 9,175,040,000B on bw=900,000,000,000B/s  → 单次 **8.9202 ms** × 61 层 = **544.131 ms** |
| * MoE Compute | 382.073 | 17.6% | `context_moe` (query_moe, compute): MoE tok=640000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **6.2635 ms** × 61 层 = **382.073 ms** |
| **总计** | **2166.183** | **100%** | |

> 通信合计:1088.26 ms(50.2%)  — 计算合计:1077.92 ms(49.8%)  — 通信/计算 = 1.01×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=2338.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 248.101 | 10.6% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.9859 ms** × 61 层 = **121.142 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **0.4569 ms** × 61 层 = **27.869 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.2031 ms** × 61 层 = **12.386 ms** |
| Logits + Other | 2.387 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0569 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 30.736 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2276 ms** × 61 层 = **13.881 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2276 ms** × 61 层 = **13.881 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0488 ms** × 61 层 = **2.974 ms** |
| * GEMM | 47.761 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.3553 ms** × 61 层 = **21.676 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.1832 ms** × 61 层 = **11.177 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.1777 ms** × 61 层 = **10.838 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0667 ms** × 61 层 = **4.070 ms** |
| * MoE Communication | 1748.992 | 74.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms** |
| * MoE Compute | 260.110 | 11.1% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **4.2641 ms** × 61 层 = **260.110 ms** |
| **总计** | **2338.088** | **100%** | |

> 通信合计:1748.99 ms(74.8%)  — 计算合计:589.10 ms(25.2%)  — 通信/计算 = 2.97×

## ISL=4000, `h200_sxm` (SOL), BS=1, TTFT=301.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 82.848 | 27.5% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **0.6626 ms** × 61 层 = **40.422 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **0.1527 ms** × 61 层 = **9.313 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.0679 ms** × 61 层 = **4.139 ms** |
| Logits + Other | 0.501 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.4894 ms** × 1 层 = **0.489 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0119 ms** × 1 层 = **0.012 ms** |
| * Elementwise / Norm | 6.455 | 2.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0478 ms** × 61 层 = **2.915 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0478 ms** × 61 层 = **2.915 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0102 ms** × 61 层 = **0.625 ms** |
| * GEMM | 15.958 | 5.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1187 ms** × 61 层 = **7.244 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0612 ms** × 61 层 = **3.735 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0594 ms** × 61 层 = **3.622 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0223 ms** × 61 层 = **1.358 ms** |
| * MoE Communication | 108.826 | 36.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 86.923 | 28.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **1.4250 ms** × 61 层 = **86.923 ms** |
| **总计** | **301.511** | **100%** | |

> 通信合计:108.83 ms(36.1%)  — 计算合计:192.69 ms(63.9%)  — 通信/计算 = 0.56×

## ISL=32000, `b200_sxm` (SOL), BS=2, TTFT=3723.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2423.435 | 65.1% | `context_attention` (query_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **37.2827 ms** × 61 层 = **2274.245 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.6703 ms** × 61 层 = **101.886 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.5369 ms** × 61 层 = **32.749 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2386 ms** × 61 层 = **14.555 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 2×163840×7168 (float16)  → 单次 **0.2937 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 60.893 | 1.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4176 ms** × 61 层 = **25.472 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2088 ms** × 61 层 = **12.736 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 870.609 | 23.4% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 305.659 | 8.2% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **5.0108 ms** × 61 层 = **305.659 ms** |
| **总计** | **3722.969** | **100%** | |

> 通信合计:870.61 ms(23.4%)  — 计算合计:2852.36 ms(76.6%)  — 通信/计算 = 0.31×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=25987.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19555.432 | 75.3% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **283.3989 ms** × 61 层 = **17287.334 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **25.3925 ms** × 61 层 = **1548.945 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **8.1619 ms** × 61 层 = **497.875 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **3.6275 ms** × 61 层 = **221.278 ms** |
| Logits + Other | 0.685 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 60.453 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 61 层 = **5.850 ms** |
| * GEMM | 853.130 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **1.1903 ms** × 61 层 = **72.607 ms** |
| * MoE Communication | 870.609 | 3.4% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 4646.835 | 17.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **76.1776 ms** × 61 层 = **4646.835 ms** |
| **总计** | **25987.145** | **100%** | |

> 通信合计:870.61 ms(3.4%)  — 计算合计:25116.54 ms(96.6%)  — 通信/计算 = 0.03×

## ISL=32000, `b300_sxm` (SOL), BS=2, TTFT=3563.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2376.547 | 66.7% | `context_attention` (query_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **37.2827 ms** × 61 层 = **2274.245 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.1453 ms** × 61 层 = **69.865 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.3681 ms** × 61 层 = **22.457 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.1636 ms** × 61 层 = **9.981 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 2×163840×7168 (float16)  → 单次 **0.2937 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 44.757 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.2863 ms** × 61 层 = **17.466 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1476 ms** × 61 层 = **9.006 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1432 ms** × 61 层 = **8.733 ms** |
| * MoE Communication | 870.609 | 24.4% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 209.594 | 5.9% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **3.4360 ms** × 61 层 = **209.594 ms** |
| **总计** | **3563.880** | **100%** | |

> 通信合计:870.61 ms(24.4%)  — 计算合计:2693.27 ms(75.6%)  — 通信/计算 = 0.32×

## ISL=32000, `h20` (SOL), BS=1, TTFT=25987.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19555.432 | 75.3% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **283.3989 ms** × 61 层 = **17287.334 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **25.3925 ms** × 61 层 = **1548.945 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **8.1619 ms** × 61 层 = **497.875 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **3.6275 ms** × 61 层 = **221.278 ms** |
| Logits + Other | 0.685 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 60.453 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 61 层 = **5.850 ms** |
| * GEMM | 853.130 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **1.1903 ms** × 61 层 = **72.607 ms** |
| * MoE Communication | 870.609 | 3.4% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 4646.835 | 17.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **76.1776 ms** × 61 层 = **4646.835 ms** |
| **总计** | **25987.145** | **100%** | |

> 通信合计:870.61 ms(3.4%)  — 计算合计:25116.54 ms(96.6%)  — 通信/计算 = 0.03×

## ISL=32000, `h100_sxm` (SOL), BS=1, TTFT=4694.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2926.394 | 62.3% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **42.4095 ms** × 61 层 = **2586.982 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **3.7999 ms** × 61 层 = **231.794 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **1.2214 ms** × 61 层 = **74.505 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **0.5428 ms** × 61 层 = **33.113 ms** |
| Logits + Other | 0.838 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1369 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 73.987 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 61 层 = **7.160 ms** |
| * GEMM | 127.668 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.1781 ms** × 61 层 = **10.865 ms** |
| * MoE Communication | 870.609 | 18.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 695.381 | 14.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **11.3997 ms** × 61 层 = **695.381 ms** |
| **总计** | **4694.877** | **100%** | |

> 通信合计:870.61 ms(18.5%)  — 计算合计:3824.27 ms(81.5%)  — 通信/计算 = 0.23×

## ISL=32000, `mi355x` (SOL), BS=2, TTFT=4014.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2166.710 | 54.0% | `context_attention` (query_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **33.3331 ms** × 61 层 = **2033.319 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.4934 ms** × 61 层 = **91.096 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.4800 ms** × 61 层 = **29.281 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2133 ms** × 61 层 = **13.014 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 2×163840×7168 (float16)  → 单次 **0.2937 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 54.444 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3733 ms** × 61 层 = **22.774 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1925 ms** × 61 层 = **11.743 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1867 ms** × 61 层 = **11.387 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1400 ms** × 61 层 = **8.540 ms** |
| * MoE Communication | 1457.764 | 36.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **11.9489 ms** × 61 层 = **728.882 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **11.9489 ms** × 61 层 = **728.882 ms** |
| * MoE Compute | 273.289 | 6.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **4.4801 ms** × 61 层 = **273.289 ms** |
| **总计** | **4014.580** | **100%** | |

> 通信合计:1457.76 ms(36.3%)  — 计算合计:2556.82 ms(63.7%)  — 通信/计算 = 0.57×

## ISL=32000, `h800_sxm` (SOL), BS=1, TTFT=5782.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2926.223 | 50.6% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **42.4095 ms** × 61 层 = **2586.982 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **3.7980 ms** × 61 层 = **231.676 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **1.2208 ms** × 61 层 = **74.467 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **0.5426 ms** × 61 层 = **33.097 ms** |
| Logits + Other | 0.838 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1369 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 73.987 | 1.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 61 层 = **7.160 ms** |
| * GEMM | 127.609 | 2.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9495 ms** × 61 层 = **57.919 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4896 ms** × 61 层 = **29.865 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4747 ms** × 61 层 = **28.960 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.1781 ms** × 61 层 = **10.865 ms** |
| * MoE Communication | 1958.871 | 33.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=200,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=200,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms** |
| * MoE Compute | 695.029 | 12.0% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **11.3939 ms** × 61 层 = **695.029 ms** |
| **总计** | **5782.557** | **100%** | |

> 通信合计:1958.87 ms(33.9%)  — 计算合计:3823.69 ms(66.1%)  — 通信/计算 = 0.51×

## ISL=32000, `gb300` (SOL), BS=1, TTFT=5128.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1068.440 | 20.8% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **16.7772 ms** × 61 层 = **1023.410 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **0.5011 ms** × 61 层 = **30.566 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.1611 ms** × 61 层 = **9.825 ms**<br>`context_kv_b_proj_gemm` (query_gemm, memory): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.0761 ms** × 61 层 = **4.640 ms** |
| Logits + Other | 0.351 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 30.982 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 61 层 = **2.998 ms** |
| * GEMM | 19.701 | 0.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1253 ms** × 61 层 = **7.641 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.0705 ms** × 61 层 = **4.298 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0646 ms** × 61 层 = **3.940 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0626 ms** × 61 层 = **3.821 ms** |
| * MoE Communication | 3917.742 | 76.4% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 91.698 | 1.8% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **1.5032 ms** × 61 层 = **91.698 ms** |
| **总计** | **5128.914** | **100%** | |

> 通信合计:3917.74 ms(76.4%)  — 计算合计:1211.17 ms(23.6%)  — 通信/计算 = 3.23×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=25472.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8768.776 | 34.4% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **127.1001 ms** × 61 层 = **7753.107 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **11.3709 ms** × 61 层 = **693.627 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **3.6549 ms** × 61 层 = **222.952 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **1.6244 ms** × 61 层 = **99.090 ms** |
| Logits + Other | 2.786 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 245.890 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 61 层 = **23.796 ms** |
| * GEMM | 382.086 | 1.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.5338 ms** × 61 层 = **32.563 ms** |
| * MoE Communication | 13991.936 | 54.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **114.6880 ms** × 61 层 = **6995.968 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **114.6880 ms** × 61 层 = **6995.968 ms** |
| * MoE Compute | 2080.882 | 8.2% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **34.1128 ms** × 61 层 = **2080.882 ms** |
| **总计** | **25472.357** | **100%** | |

> 通信合计:13991.94 ms(54.9%)  — 计算合计:11480.42 ms(45.1%)  — 通信/计算 = 1.22×

## ISL=32000, `ppu_m890l` (SOL), BS=1, TTFT=12676.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7118.446 | 56.2% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **109.5119 ms** × 61 层 = **6680.223 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **4.9061 ms** × 61 层 = **299.274 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.5770 ms** × 61 层 = **96.195 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.7009 ms** × 61 层 = **42.753 ms** |
| Logits + Other | 0.826 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.6909 ms** × 1 层 = **0.691 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1349 ms** × 1 层 = **0.135 ms** |
| * Elementwise / Norm | 72.899 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 61 层 = **7.055 ms** |
| * GEMM | 178.863 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.2265 ms** × 61 层 = **74.818 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6324 ms** × 61 层 = **38.578 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.6133 ms** × 61 层 = **37.409 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.4599 ms** × 61 层 = **28.057 ms** |
| * MoE Communication | 4407.460 | 34.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms** |
| * MoE Compute | 897.822 | 7.1% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **14.7184 ms** × 61 层 = **897.822 ms** |
| **总计** | **12676.316** | **100%** | |

> 通信合计:4407.46 ms(34.8%)  — 计算合计:8268.86 ms(65.2%)  — 通信/计算 = 0.53×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=25472.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8768.776 | 34.4% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **127.1001 ms** × 61 层 = **7753.107 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **11.3709 ms** × 61 层 = **693.627 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **3.6549 ms** × 61 层 = **222.952 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **1.6244 ms** × 61 层 = **99.090 ms** |
| Logits + Other | 2.786 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 245.890 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 61 层 = **23.796 ms** |
| * GEMM | 382.086 | 1.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.5338 ms** × 61 层 = **32.563 ms** |
| * MoE Communication | 13991.936 | 54.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **114.6880 ms** × 61 层 = **6995.968 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **114.6880 ms** × 61 层 = **6995.968 ms** |
| * MoE Compute | 2080.882 | 8.2% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **34.1128 ms** × 61 层 = **2080.882 ms** |
| **总计** | **25472.357** | **100%** | |

> 通信合计:13991.94 ms(54.9%)  — 计算合计:11480.42 ms(45.1%)  — 通信/计算 = 1.22×

## ISL=32000, `gb200` (SOL), BS=1, TTFT=5204.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1090.546 | 21.0% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **16.7772 ms** × 61 层 = **1023.410 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **0.7516 ms** × 61 层 = **45.849 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.2416 ms** × 61 层 = **14.737 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.1074 ms** × 61 层 = **6.550 ms** |
| Logits + Other | 0.351 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 30.982 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 61 层 = **2.998 ms** |
| * GEMM | 27.402 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0969 ms** × 61 层 = **5.910 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0940 ms** × 61 层 = **5.731 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.0705 ms** × 61 层 = **4.298 ms** |
| * MoE Communication | 3917.742 | 75.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 137.546 | 2.6% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **2.2549 ms** × 61 层 = **137.546 ms** |
| **总计** | **5204.569** | **100%** | |

> 通信合计:3917.74 ms(75.3%)  — 计算合计:1286.83 ms(24.7%)  — 通信/计算 = 3.04×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=14947.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5802.613 | 38.8% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **89.6219 ms** × 61 层 = **5466.935 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **3.7581 ms** × 61 层 = **229.244 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.2080 ms** × 61 层 = **73.686 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.5369 ms** × 61 层 = **32.749 ms** |
| Logits + Other | 1.758 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.4710 ms** × 1 层 = **1.471 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2873 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 155.202 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1490 ms** × 61 层 = **70.091 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1490 ms** × 61 层 = **70.091 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 61 层 = **15.020 ms** |
| * GEMM | 138.479 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.9395 ms** × 61 层 = **57.311 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.4844 ms** × 61 层 = **29.551 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.4698 ms** × 61 层 = **28.655 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.3764 ms** × 61 层 = **22.961 ms** |
| * MoE Communication | 8161.963 | 54.6% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms** |
| * MoE Compute | 687.732 | 4.6% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **11.2743 ms** × 61 层 = **687.732 ms** |
| **总计** | **14947.746** | **100%** | |

> 通信合计:8161.96 ms(54.6%)  — 计算合计:6785.78 ms(45.4%)  — 通信/计算 = 1.20×

## ISL=32000, `h200_sxm` (SOL), BS=1, TTFT=4672.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2926.394 | 62.6% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **42.4095 ms** × 61 层 = **2586.982 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **3.7999 ms** × 61 层 = **231.794 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **1.2214 ms** × 61 层 = **74.505 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **0.5428 ms** × 61 层 = **33.113 ms** |
| Logits + Other | 0.585 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.4894 ms** × 1 层 = **0.489 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0956 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 51.637 | 1.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3823 ms** × 61 层 = **23.320 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3823 ms** × 61 层 = **23.320 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 61 层 = **4.997 ms** |
| * GEMM | 127.668 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.1781 ms** × 61 层 = **10.865 ms** |
| * MoE Communication | 870.609 | 18.6% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 695.381 | 14.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **11.3997 ms** × 61 层 = **695.381 ms** |
| **总计** | **4672.274** | **100%** | |

> 通信合计:870.61 ms(18.6%)  — 计算合计:3801.66 ms(81.4%)  — 通信/计算 = 0.23×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=19188.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14257.162 | 74.3% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **206.6160 ms** × 61 层 = **12603.574 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **18.5128 ms** × 61 层 = **1129.280 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **5.9505 ms** × 61 层 = **362.983 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **2.6447 ms** × 61 层 = **161.326 ms** |
| Logits + Other | 0.530 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.4432 ms** × 1 层 = **0.443 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0866 ms** × 1 层 = **0.087 ms** |
| * Elementwise / Norm | 46.766 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3462 ms** × 61 层 = **21.120 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3462 ms** × 61 层 = **21.120 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0742 ms** × 61 层 = **4.526 ms** |
| * GEMM | 621.986 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **4.6282 ms** × 61 层 = **282.320 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.3864 ms** × 61 层 = **145.571 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **2.3141 ms** × 61 层 = **141.160 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.8678 ms** × 61 层 = **52.935 ms** |
| * MoE Communication | 874.496 | 4.6% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=4.480e+11B/s  → 单次 **7.1680 ms** × 61 层 = **437.248 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=4.480e+11B/s  → 单次 **7.1680 ms** × 61 层 = **437.248 ms** |
| * MoE Compute | 3387.841 | 17.7% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **55.5384 ms** × 61 层 = **3387.841 ms** |
| **总计** | **19188.781** | **100%** | |

> 通信合计:874.50 ms(4.6%)  — 计算合计:18314.28 ms(95.4%)  — 通信/计算 = 0.05×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=8745.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6439.658 | 73.6% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **98.6895 ms** × 61 层 = **6020.060 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **4.6976 ms** × 61 层 = **286.555 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.5099 ms** × 61 层 = **92.107 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.6711 ms** × 61 层 = **40.936 ms** |
| Logits + Other | 1.755 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.4682 ms** × 1 层 = **1.468 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2867 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 154.911 | 1.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1469 ms** × 61 层 = **69.960 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1469 ms** × 61 层 = **69.960 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2458 ms** × 61 层 = **14.991 ms** |
| * GEMM | 169.681 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.4145 ms** × 61 层 = **25.284 ms** |
| * MoE Communication | 1119.355 | 12.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 1,835,008,000B on bw=1.500e+11B/s  → 单次 **9.1750 ms** × 61 层 = **559.677 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 1,835,008,000B on bw=1.500e+11B/s  → 单次 **9.1750 ms** × 61 层 = **559.677 ms** |
| * MoE Compute | 859.665 | 9.8% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **14.0929 ms** × 61 层 = **859.665 ms** |
| **总计** | **8745.024** | **100%** | |

> 通信合计:1119.35 ms(12.8%)  — 计算合计:7625.67 ms(87.2%)  — 通信/计算 = 0.15×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=19799.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9949.120 | 50.2% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **153.0768 ms** × 61 层 = **9337.684 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **6.8453 ms** × 61 层 = **417.566 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **2.2003 ms** × 61 层 = **134.218 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.9779 ms** × 61 层 = **59.652 ms** |
| Logits + Other | 2.089 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.7479 ms** × 1 层 = **1.748 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.3413 ms** × 1 层 = **0.341 ms** |
| * Elementwise / Norm | 184.418 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.3653 ms** × 61 层 = **83.285 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.3653 ms** × 61 层 = **83.285 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 61 层 = **17.847 ms** |
| * GEMM | 249.633 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.7113 ms** × 61 层 = **104.392 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.8824 ms** × 61 层 = **53.827 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.8557 ms** × 61 层 = **52.196 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.6429 ms** × 61 层 = **39.218 ms** |
| * MoE Communication | 8161.963 | 41.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms** |
| * MoE Compute | 1252.699 | 6.3% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **20.5360 ms** × 61 层 = **1252.699 ms** |
| **总计** | **19799.921** | **100%** | |

> 通信合计:8161.96 ms(41.2%)  — 计算合计:11637.96 ms(58.8%)  — 通信/计算 = 0.70×

## ISL=32000, `ppu_m530` (SOL), BS=1, TTFT=21683.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11084.173 | 51.1% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **170.5002 ms** × 61 层 = **10400.510 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **7.6540 ms** × 61 层 = **466.892 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **2.4602 ms** × 61 层 = **150.072 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **1.0934 ms** × 61 层 = **66.699 ms** |
| Logits + Other | 1.170 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.9788 ms** × 1 层 = **0.979 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1911 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 103.274 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.7646 ms** × 61 层 = **46.640 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.7646 ms** × 61 层 = **46.640 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1638 ms** × 61 层 = **9.994 ms** |
| * GEMM | 278.952 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.9135 ms** × 61 层 = **116.723 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.9866 ms** × 61 层 = **60.185 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.9567 ms** × 61 层 = **58.361 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.7161 ms** × 61 层 = **43.682 ms** |
| * MoE Communication | 8814.920 | 40.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=400,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=400,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms** |
| * MoE Compute | 1400.675 | 6.5% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **22.9619 ms** × 61 层 = **1400.675 ms** |
| **总计** | **21683.164** | **100%** | |

> 通信合计:8814.92 ms(40.7%)  — 计算合计:12868.24 ms(59.3%)  — 通信/计算 = 0.69×

## ISL=32000, `l20` (SOL), BS=1, TTFT=31476.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12109.640 | 38.5% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **175.4939 ms** × 61 层 = **10705.127 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **15.7243 ms** × 61 层 = **959.179 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **5.0542 ms** × 61 层 = **308.308 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **2.2463 ms** × 61 层 = **137.026 ms** |
| Logits + Other | 3.250 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.7189 ms** × 1 层 = **2.719 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.5310 ms** × 1 层 = **0.531 ms** |
| * Elementwise / Norm | 286.872 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **2.1239 ms** × 61 层 = **129.555 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **2.1239 ms** × 61 层 = **129.555 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 61 层 = **27.762 ms** |
| * GEMM | 528.298 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **3.9311 ms** × 61 层 = **239.795 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.0270 ms** × 61 层 = **123.644 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.9655 ms** × 61 层 = **119.897 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.7371 ms** × 61 层 = **44.962 ms** |
| * MoE Communication | 15670.968 | 49.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=25,000,000,000B/s  → 单次 **128.4506 ms** × 61 层 = **7835.484 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=25,000,000,000B/s  → 单次 **128.4506 ms** × 61 层 = **7835.484 ms** |
| * MoE Compute | 2877.538 | 9.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **47.1728 ms** × 61 层 = **2877.538 ms** |
| **总计** | **31476.566** | **100%** | |

> 通信合计:15670.97 ms(49.8%)  — 计算合计:15805.60 ms(50.2%)  — 通信/计算 = 0.99×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=15790.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6506.360 | 41.2% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **100.1027 ms** × 61 层 = **6106.266 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **4.4793 ms** × 61 层 = **273.235 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.4398 ms** × 61 层 = **87.825 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.6399 ms** × 61 层 = **39.034 ms** |
| Logits + Other | 1.560 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.3051 ms** × 1 层 = **1.305 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2549 ms** × 1 层 = **0.255 ms** |
| * Elementwise / Norm | 137.698 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.0194 ms** × 61 层 = **62.186 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.0194 ms** × 61 层 = **62.186 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 61 层 = **13.326 ms** |
| * GEMM | 163.331 | 1.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1198 ms** × 61 层 = **68.309 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.5774 ms** × 61 层 = **35.222 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5599 ms** × 61 层 = **34.154 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.4204 ms** × 61 层 = **25.646 ms** |
| * MoE Communication | 8161.963 | 51.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms** |
| * MoE Compute | 819.704 | 5.2% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **13.4378 ms** × 61 层 = **819.704 ms** |
| **总计** | **15790.616** | **100%** | |

> 通信合计:8161.96 ms(51.7%)  — 计算合计:7628.65 ms(48.3%)  — 通信/计算 = 1.07×

## ISL=32000, `ppu_m890p` (SOL), BS=1, TTFT=12044.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6569.554 | 54.5% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **101.0676 ms** × 61 层 = **6165.122 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **4.5278 ms** × 61 层 = **276.197 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.4554 ms** × 61 层 = **88.778 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.6468 ms** × 61 层 = **39.457 ms** |
| Logits + Other | 0.826 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.6909 ms** × 1 层 = **0.691 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1349 ms** × 1 层 = **0.135 ms** |
| * Elementwise / Norm | 72.899 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1157 ms** × 61 层 = **7.055 ms** |
| * GEMM | 165.071 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1320 ms** × 61 层 = **69.049 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.5837 ms** × 61 层 = **35.604 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5660 ms** × 61 层 = **34.525 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.4245 ms** × 61 层 = **25.894 ms** |
| * MoE Communication | 4407.460 | 36.6% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms** |
| * MoE Compute | 828.592 | 6.9% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **13.5835 ms** × 61 层 = **828.592 ms** |
| **总计** | **12044.402** | **100%** | |

> 通信合计:4407.46 ms(36.6%)  — 计算合计:7636.94 ms(63.4%)  — 通信/计算 = 0.58×

## ISL=64000, `h20` (SOL), BS=1, TTFT=86548.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 73685.533 | 85.1% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1133.5957 ms** × 61 层 = **69149.336 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **50.7851 ms** × 61 层 = **3097.890 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **16.3238 ms** × 61 层 = **995.750 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **7.2550 ms** × 61 层 = **442.556 ms** |
| Logits + Other | 0.797 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 1 层 = **0.224 ms** |
| * Elementwise / Norm | 120.906 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.8951 ms** × 61 层 = **54.603 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.8951 ms** × 61 层 = **54.603 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 61 层 = **11.701 ms** |
| * GEMM | 1706.260 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **12.6963 ms** × 61 层 = **774.473 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **6.5465 ms** × 61 层 = **399.337 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **2.3806 ms** × 61 层 = **145.214 ms** |
| * MoE Communication | 1741.219 | 2.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 9293.671 | 10.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **152.3553 ms** × 61 层 = **9293.671 ms** |
| **总计** | **86548.385** | **100%** | |

> 通信合计:1741.22 ms(2.0%)  — 计算合计:84807.17 ms(98.0%)  — 通信/计算 = 0.02×

## ISL=64000, `b300_sxm` (SOL), BS=1, TTFT=5838.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4650.792 | 79.7% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **74.5654 ms** × 61 层 = **4548.490 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.1453 ms** × 61 层 = **69.865 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.3681 ms** × 61 层 = **22.457 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.1636 ms** × 61 层 = **9.981 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 1.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 44.757 | 0.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.2863 ms** × 61 层 = **17.466 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1476 ms** × 61 层 = **9.006 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1432 ms** × 61 层 = **8.733 ms** |
| * MoE Communication | 870.609 | 14.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 209.594 | 3.6% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **3.4360 ms** × 61 层 = **209.594 ms** |
| **总计** | **5838.125** | **100%** | |

> 通信合计:870.61 ms(14.9%)  — 计算合计:4967.52 ms(85.1%)  — 通信/计算 = 0.18×

## ISL=64000, `gb300` (SOL), BS=1, TTFT=12304.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4183.629 | 34.0% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **67.1089 ms** × 61 层 = **4093.641 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.0022 ms** × 61 层 = **61.132 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.3221 ms** × 61 层 = **19.649 ms**<br>`context_kv_b_proj_gemm` (query_gemm, memory): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.1509 ms** × 61 层 = **9.207 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 39.401 | 0.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.2505 ms** × 61 层 = **15.283 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1409 ms** × 61 层 = **8.597 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1292 ms** × 61 层 = **7.880 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1253 ms** × 61 层 = **7.641 ms** |
| * MoE Communication | 7835.484 | 63.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms** |
| * MoE Compute | 183.395 | 1.5% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **3.0065 ms** × 61 层 = **183.395 ms** |
| **总计** | **12304.282** | **100%** | |

> 通信合计:7835.48 ms(63.7%)  — 计算合计:4468.80 ms(36.3%)  — 通信/计算 = 1.75×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=29528.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24919.436 | 84.4% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **394.7580 ms** × 61 层 = **24080.239 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **9.3952 ms** × 61 层 = **573.110 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **3.0199 ms** × 61 层 = **184.214 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.3422 ms** × 61 层 = **81.873 ms** |
| Logits + Other | 2.042 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.4682 ms** × 1 层 = **1.468 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5734 ms** × 1 层 = **0.573 ms** |
| * Elementwise / Norm | 309.821 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.2938 ms** × 61 层 = **139.919 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.2938 ms** × 61 层 = **139.919 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4915 ms** × 61 层 = **29.983 ms** |
| * GEMM | 339.362 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.3488 ms** × 61 层 = **143.277 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2111 ms** × 61 层 = **73.877 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.8290 ms** × 61 层 = **50.569 ms** |
| * MoE Communication | 2238.710 | 7.6% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 3,670,016,000B on bw=1.500e+11B/s  → 单次 **18.3501 ms** × 61 层 = **1119.355 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 3,670,016,000B on bw=1.500e+11B/s  → 单次 **18.3501 ms** × 61 层 = **1119.355 ms** |
| * MoE Compute | 1719.329 | 5.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **28.1857 ms** × 61 层 = **1719.329 ms** |
| **总计** | **29528.700** | **100%** | |

> 通信合计:2238.71 ms(7.6%)  — 计算合计:27289.99 ms(92.4%)  — 通信/计算 = 0.08×

## ISL=64000, `gb200` (SOL), BS=1, TTFT=12455.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4227.912 | 33.9% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **67.1089 ms** × 61 层 = **4093.641 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.5032 ms** × 61 层 = **91.698 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.4832 ms** × 61 层 = **29.474 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2147 ms** × 61 层 = **13.100 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 54.804 | 0.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3758 ms** × 61 层 = **22.924 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1938 ms** × 61 层 = **11.820 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1409 ms** × 61 层 = **8.597 ms** |
| * MoE Communication | 7835.484 | 62.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms** |
| * MoE Compute | 275.093 | 2.2% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **4.5097 ms** × 61 层 = **275.093 ms** |
| **总计** | **12455.665** | **100%** | |

> 通信合计:7835.48 ms(62.9%)  — 计算合计:4620.18 ms(37.1%)  — 通信/计算 = 1.70×

## ISL=64000, `b200_sxm` (SOL), BS=1, TTFT=5997.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4697.680 | 78.3% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **74.5654 ms** × 61 层 = **4548.490 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.6703 ms** × 61 层 = **101.886 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.5369 ms** × 61 层 = **32.749 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2386 ms** × 61 层 = **14.555 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 60.893 | 1.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4176 ms** × 61 层 = **25.472 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2088 ms** × 61 层 = **12.736 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 870.609 | 14.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 305.659 | 5.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **5.0108 ms** × 61 层 = **305.659 ms** |
| **总计** | **5997.214** | **100%** | |

> 通信合计:870.61 ms(14.5%)  — 计算合计:5126.60 ms(85.5%)  — 通信/计算 = 0.17×

## ISL=64000, `mi355x` (SOL), BS=1, TTFT=6047.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4200.029 | 69.4% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **66.6662 ms** × 61 层 = **4066.638 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.4934 ms** × 61 层 = **91.096 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.4800 ms** × 61 层 = **29.281 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2133 ms** × 61 层 = **13.014 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 54.444 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3733 ms** × 61 层 = **22.774 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1925 ms** × 61 层 = **11.743 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1867 ms** × 61 层 = **11.387 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1400 ms** × 61 层 = **8.540 ms** |
| * MoE Communication | 1457.764 | 24.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **11.9489 ms** × 61 层 = **728.882 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **11.9489 ms** × 61 层 = **728.882 ms** |
| * MoE Compute | 273.289 | 4.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **4.4801 ms** × 61 层 = **273.289 ms** |
| **总计** | **6047.899** | **100%** | |

> 通信合计:1457.76 ms(24.1%)  — 计算合计:4590.13 ms(75.9%)  — 通信/计算 = 0.32×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=40827.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22539.096 | 55.2% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **358.4875 ms** × 61 层 = **21867.739 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **7.5162 ms** × 61 层 = **458.488 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **2.4159 ms** × 61 层 = **147.371 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.0737 ms** × 61 层 = **65.498 ms** |
| Logits + Other | 2.045 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.4710 ms** × 1 层 = **1.471 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5745 ms** × 1 层 = **0.575 ms** |
| * Elementwise / Norm | 310.403 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.2981 ms** × 61 层 = **140.182 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.2981 ms** × 61 层 = **140.182 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4924 ms** × 61 层 = **30.039 ms** |
| * GEMM | 276.957 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **1.8790 ms** × 61 层 = **114.622 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.9689 ms** × 61 层 = **59.102 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.9395 ms** × 61 层 = **57.311 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.7528 ms** × 61 层 = **45.922 ms** |
| * MoE Communication | 16323.925 | 40.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms** |
| * MoE Compute | 1375.463 | 3.4% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **22.5486 ms** × 61 层 = **1375.463 ms** |
| **总计** | **40827.891** | **100%** | |

> 通信合计:16323.93 ms(40.0%)  — 计算合计:24503.97 ms(60.0%)  — 通信/计算 = 0.67×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=86548.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 73685.533 | 85.1% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1133.5957 ms** × 61 层 = **69149.336 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **50.7851 ms** × 61 层 = **3097.890 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **16.3238 ms** × 61 层 = **995.750 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **7.2550 ms** × 61 层 = **442.556 ms** |
| Logits + Other | 0.797 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 1 层 = **0.224 ms** |
| * Elementwise / Norm | 120.906 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.8951 ms** × 61 层 = **54.603 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.8951 ms** × 61 层 = **54.603 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 61 层 = **11.701 ms** |
| * GEMM | 1706.260 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **12.6963 ms** × 61 层 = **774.473 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **6.5465 ms** × 61 层 = **399.337 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **2.3806 ms** × 61 层 = **145.214 ms** |
| * MoE Communication | 1741.219 | 2.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 9293.671 | 10.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **152.3553 ms** × 61 层 = **9293.671 ms** |
| **总计** | **86548.385** | **100%** | |

> 通信合计:1741.22 ms(2.0%)  — 计算合计:84807.17 ms(98.0%)  — 通信/计算 = 0.02×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=16738.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11026.410 | 65.9% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **169.6382 ms** × 61 层 = **10347.929 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **7.5960 ms** × 61 层 = **463.353 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **2.4416 ms** × 61 层 = **148.935 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **1.0851 ms** × 61 层 = **66.193 ms** |
| Logits + Other | 0.975 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 1 层 = **0.274 ms** |
| * Elementwise / Norm | 147.974 | 0.9% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0955 ms** × 61 层 = **66.827 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0955 ms** × 61 层 = **66.827 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 61 层 = **14.320 ms** |
| * GEMM | 255.217 | 1.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **1.8990 ms** × 61 层 = **115.838 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9792 ms** × 61 层 = **59.729 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **0.9495 ms** × 61 层 = **57.919 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.3562 ms** × 61 层 = **21.731 ms** |
| * MoE Communication | 3917.742 | 23.4% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=200,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=200,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 1390.059 | 8.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **22.7879 ms** × 61 层 = **1390.059 ms** |
| **总计** | **16738.378** | **100%** | |

> 通信合计:3917.74 ms(23.4%)  — 计算合计:12820.64 ms(76.6%)  — 通信/计算 = 0.31×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=14563.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11026.753 | 75.7% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **169.6382 ms** × 61 层 = **10347.929 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **7.5998 ms** × 61 层 = **463.587 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **2.4428 ms** × 61 层 = **149.010 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **1.0857 ms** × 61 层 = **66.227 ms** |
| Logits + Other | 0.975 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.7012 ms** × 1 层 = **0.701 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 1 层 = **0.274 ms** |
| * Elementwise / Norm | 147.974 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0955 ms** × 61 层 = **66.827 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0955 ms** × 61 层 = **66.827 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2348 ms** × 61 层 = **14.320 ms** |
| * GEMM | 255.335 | 1.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **1.8999 ms** × 61 层 = **115.897 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9797 ms** × 61 层 = **59.759 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.3562 ms** × 61 层 = **21.731 ms** |
| * MoE Communication | 1741.219 | 12.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 1390.762 | 9.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **22.7994 ms** × 61 层 = **1390.762 ms** |
| **总计** | **14563.018** | **100%** | |

> 通信合计:1741.22 ms(12.0%)  — 计算合计:12821.80 ms(88.0%)  — 通信/计算 = 0.14×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=14518.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11026.753 | 76.0% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **169.6382 ms** × 61 层 = **10347.929 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **7.5998 ms** × 61 层 = **463.587 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **2.4428 ms** × 61 层 = **149.010 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **1.0857 ms** × 61 层 = **66.227 ms** |
| Logits + Other | 0.681 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.4894 ms** × 1 层 = **0.489 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1911 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 103.274 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.7646 ms** × 61 层 = **46.640 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.7646 ms** × 61 层 = **46.640 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1638 ms** × 61 层 = **9.994 ms** |
| * GEMM | 255.335 | 1.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **1.8999 ms** × 61 层 = **115.897 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **0.9797 ms** × 61 层 = **59.759 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.3562 ms** × 61 层 = **21.731 ms** |
| * MoE Communication | 1741.219 | 12.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 1390.762 | 9.6% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **22.7994 ms** × 61 层 = **1390.762 ms** |
| **总计** | **14518.023** | **100%** | |

> 通信合计:1741.22 ms(12.0%)  — 计算合计:12776.80 ms(88.0%)  — 通信/计算 = 0.14×

## ISL=64000, `ppu_m530` (SOL), BS=1, TTFT=64166.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42969.366 | 67.0% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **682.0007 ms** × 61 层 = **41602.040 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **15.3079 ms** × 61 层 = **933.784 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **4.9204 ms** × 61 层 = **300.145 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **2.1868 ms** × 61 层 = **133.398 ms** |
| Logits + Other | 1.361 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.9788 ms** × 1 层 = **0.979 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.3823 ms** × 1 层 = **0.382 ms** |
| * Elementwise / Norm | 206.548 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.5292 ms** × 61 层 = **93.280 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.5292 ms** × 61 层 = **93.280 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.3277 ms** × 61 层 = **19.988 ms** |
| * GEMM | 557.904 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **3.8270 ms** × 61 层 = **233.446 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.9733 ms** × 61 层 = **120.371 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.9135 ms** × 61 层 = **116.723 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.4322 ms** × 61 层 = **87.364 ms** |
| * MoE Communication | 17629.839 | 27.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=400,000,000,000B/s  → 单次 **144.5069 ms** × 61 层 = **8814.920 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=400,000,000,000B/s  → 单次 **144.5069 ms** × 61 层 = **8814.920 ms** |
| * MoE Compute | 2801.351 | 4.4% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **45.9238 ms** × 61 层 = **2801.351 ms** |
| **总计** | **64166.368** | **100%** | |

> 通信合计:17629.84 ms(27.5%)  — 计算合计:46536.53 ms(72.5%)  — 通信/计算 = 0.38×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=63584.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 53721.472 | 84.5% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **826.4638 ms** × 61 层 = **50414.294 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **37.0256 ms** × 61 层 = **2258.560 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **11.9011 ms** × 61 层 = **725.966 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **5.2894 ms** × 61 层 = **322.651 ms** |
| Logits + Other | 0.616 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.4432 ms** × 1 层 = **0.443 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1731 ms** × 1 层 = **0.173 ms** |
| * Elementwise / Norm | 93.531 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.6925 ms** × 61 层 = **42.240 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.6925 ms** × 61 层 = **42.240 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1484 ms** × 61 层 = **9.051 ms** |
| * GEMM | 1243.973 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **9.2564 ms** × 61 层 = **564.640 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **4.7728 ms** × 61 层 = **291.143 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **4.6282 ms** × 61 层 = **282.320 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.7356 ms** × 61 层 = **105.870 ms** |
| * MoE Communication | 1748.992 | 2.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=4.480e+11B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=4.480e+11B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms** |
| * MoE Compute | 6775.681 | 10.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **111.0767 ms** × 61 层 = **6775.681 ms** |
| **总计** | **63584.265** | **100%** | |

> 通信合计:1748.99 ms(2.8%)  — 计算合计:61835.27 ms(97.2%)  — 通信/计算 = 0.03×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=66448.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33043.767 | 49.7% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **508.4005 ms** × 61 层 = **31012.430 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **22.7419 ms** × 61 层 = **1387.255 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **7.3099 ms** × 61 层 = **445.903 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **3.2488 ms** × 61 层 = **198.179 ms** |
| Logits + Other | 3.241 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 1 层 = **0.910 ms** |
| * Elementwise / Norm | 491.780 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **3.6409 ms** × 61 层 = **222.094 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **3.6409 ms** × 61 层 = **222.094 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 61 层 = **47.592 ms** |
| * GEMM | 764.173 | 1.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **5.6855 ms** × 61 层 = **346.814 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **2.9316 ms** × 61 层 = **178.826 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.0676 ms** × 61 层 = **65.126 ms** |
| * MoE Communication | 27983.872 | 42.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **229.3760 ms** × 61 层 = **13991.936 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **229.3760 ms** × 61 层 = **13991.936 ms** |
| * MoE Compute | 4161.765 | 6.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **68.2257 ms** × 61 层 = **4161.765 ms** |
| **总计** | **66448.597** | **100%** | |

> 通信合计:27983.87 ms(42.1%)  — 计算合计:38464.73 ms(57.9%)  — 通信/计算 = 0.73×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=66448.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33043.767 | 49.7% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **508.4005 ms** × 61 层 = **31012.430 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **22.7419 ms** × 61 层 = **1387.255 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **7.3099 ms** × 61 层 = **445.903 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **3.2488 ms** × 61 层 = **198.179 ms** |
| Logits + Other | 3.241 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.3305 ms** × 1 层 = **2.331 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 1 层 = **0.910 ms** |
| * Elementwise / Norm | 491.780 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **3.6409 ms** × 61 层 = **222.094 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **3.6409 ms** × 61 层 = **222.094 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.7802 ms** × 61 层 = **47.592 ms** |
| * GEMM | 764.173 | 1.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **5.6855 ms** × 61 层 = **346.814 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **2.9316 ms** × 61 层 = **178.826 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.0676 ms** × 61 层 = **65.126 ms** |
| * MoE Communication | 27983.872 | 42.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **229.3760 ms** × 61 层 = **13991.936 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **229.3760 ms** × 61 层 = **13991.936 ms** |
| * MoE Compute | 4161.765 | 6.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **68.2257 ms** × 61 层 = **4161.765 ms** |
| **总计** | **66448.597** | **100%** | |

> 通信合计:27983.87 ms(42.1%)  — 计算合计:38464.73 ms(57.9%)  — 通信/计算 = 0.73×

## ISL=64000, `ppu_m890l` (SOL), BS=1, TTFT=38712.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27597.338 | 71.3% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **438.0474 ms** × 61 层 = **26720.892 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **9.8123 ms** × 61 层 = **598.548 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **3.1539 ms** × 61 层 = **192.390 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.4018 ms** × 61 层 = **85.507 ms** |
| Logits + Other | 0.961 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.6909 ms** × 1 层 = **0.691 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 1 层 = **0.270 ms** |
| * Elementwise / Norm | 145.798 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0794 ms** × 61 层 = **65.844 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0794 ms** × 61 层 = **65.844 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 61 层 = **14.110 ms** |
| * GEMM | 357.726 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.4531 ms** × 61 层 = **149.637 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2649 ms** × 61 层 = **77.157 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.2265 ms** × 61 层 = **74.818 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.9199 ms** × 61 层 = **56.114 ms** |
| * MoE Communication | 8814.920 | 22.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms** |
| * MoE Compute | 1795.644 | 4.6% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **29.4368 ms** × 61 层 = **1795.644 ms** |
| **总计** | **38712.386** | **100%** | |

> 通信合计:8814.92 ms(22.8%)  — 计算合计:29897.47 ms(77.2%)  — 通信/计算 = 0.29×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=43792.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25225.251 | 57.6% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **400.4109 ms** × 61 层 = **24425.064 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **8.9585 ms** × 61 层 = **546.469 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **2.8795 ms** × 61 层 = **175.651 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.2798 ms** × 61 层 = **78.067 ms** |
| Logits + Other | 1.815 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.3051 ms** × 1 层 = **1.305 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5097 ms** × 1 层 = **0.510 ms** |
| * Elementwise / Norm | 275.397 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.0389 ms** × 61 层 = **124.373 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.0389 ms** × 61 层 = **124.373 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.4369 ms** × 61 层 = **26.651 ms** |
| * GEMM | 326.662 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.2396 ms** × 61 层 = **136.617 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.1548 ms** × 61 层 = **70.443 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.1198 ms** × 61 层 = **68.309 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.8409 ms** × 61 层 = **51.293 ms** |
| * MoE Communication | 16323.925 | 37.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms** |
| * MoE Compute | 1639.408 | 3.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **26.8755 ms** × 61 层 = **1639.408 ms** |
| **总计** | **43792.458** | **100%** | |

> 通信合计:16323.93 ms(37.3%)  — 计算合计:27468.53 ms(62.7%)  — 通信/计算 = 0.59×

## ISL=64000, `l20` (SOL), BS=1, TTFT=84360.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45629.535 | 54.1% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **701.9756 ms** × 61 层 = **42820.509 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **31.4485 ms** × 61 层 = **1918.359 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **10.1084 ms** × 61 层 = **616.615 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **4.4926 ms** × 61 层 = **274.051 ms** |
| Logits + Other | 3.781 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **2.7189 ms** × 1 层 = **2.719 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **1.0619 ms** × 1 层 = **1.062 ms** |
| * Elementwise / Norm | 573.743 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **4.2477 ms** × 61 层 = **259.110 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **4.2477 ms** × 61 层 = **259.110 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.9102 ms** × 61 层 = **55.524 ms** |
| * GEMM | 1056.596 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **7.8621 ms** × 61 层 = **479.590 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **4.0539 ms** × 61 层 = **247.288 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **3.9311 ms** × 61 层 = **239.795 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.4741 ms** × 61 层 = **89.923 ms** |
| * MoE Communication | 31341.937 | 37.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=25,000,000,000B/s  → 单次 **256.9011 ms** × 61 层 = **15670.968 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=25,000,000,000B/s  → 单次 **256.9011 ms** × 61 层 = **15670.968 ms** |
| * MoE Compute | 5755.076 | 6.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **94.3455 ms** × 61 层 = **5755.076 ms** |
| **总计** | **84360.668** | **100%** | |

> 通信合计:31341.94 ms(37.2%)  — 计算合计:53018.73 ms(62.8%)  — 通信/计算 = 0.59×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=58273.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38573.609 | 66.2% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **612.3072 ms** × 61 层 = **37350.736 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **13.6907 ms** × 61 层 = **835.133 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **4.4006 ms** × 61 层 = **268.435 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.9558 ms** × 61 层 = **119.305 ms** |
| Logits + Other | 2.431 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **1.7479 ms** × 1 层 = **1.748 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.6827 ms** × 1 层 = **0.683 ms** |
| * Elementwise / Norm | 368.835 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.7307 ms** × 61 层 = **166.571 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **2.7307 ms** × 61 层 = **166.571 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.5851 ms** × 61 层 = **35.694 ms** |
| * GEMM | 499.265 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **3.4227 ms** × 61 层 = **208.783 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.7648 ms** × 61 层 = **107.654 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.7113 ms** × 61 层 = **104.392 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.2858 ms** × 61 层 = **78.437 ms** |
| * MoE Communication | 16323.925 | 28.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms** |
| * MoE Compute | 2505.398 | 4.3% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **41.0721 ms** × 61 层 = **2505.398 ms** |
| **总计** | **58273.463** | **100%** | |

> 通信合计:16323.93 ms(28.0%)  — 计算合计:41949.54 ms(72.0%)  — 通信/计算 = 0.39×

## ISL=64000, `ppu_m890p` (SOL), BS=1, TTFT=36418.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25469.350 | 69.9% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **404.2703 ms** × 61 层 = **24660.486 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **9.0557 ms** × 61 层 = **552.395 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **2.9107 ms** × 61 层 = **177.556 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.2937 ms** × 61 层 = **78.914 ms** |
| Logits + Other | 0.961 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.6909 ms** × 1 层 = **0.691 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 1 层 = **0.270 ms** |
| * Elementwise / Norm | 145.798 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0794 ms** × 61 层 = **65.844 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **1.0794 ms** × 61 层 = **65.844 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.2313 ms** × 61 层 = **14.110 ms** |
| * GEMM | 330.142 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.2639 ms** × 61 层 = **138.099 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.1673 ms** × 61 层 = **71.207 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.1320 ms** × 61 层 = **69.049 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.8490 ms** × 61 层 = **51.787 ms** |
| * MoE Communication | 8814.920 | 24.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms** |
| * MoE Compute | 1657.185 | 4.6% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **27.1670 ms** × 61 层 = **1657.185 ms** |
| **总计** | **36418.356** | **100%** | |

> 通信合计:8814.92 ms(24.2%)  — 计算合计:27603.44 ms(75.8%)  — 通信/计算 = 0.32×

## ISL=4000, `h20` (EMPIRICAL), BS=1, TTFT=1819.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 804.581 | 44.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **7.3802 ms** × 61 层 = **450.191 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **1.2753 ms** × 61 层 = **77.793 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.5668 ms** × 61 层 = **34.575 ms** |
| Logits + Other | 0.737 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 57,344,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 9.995 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 61 层 = **1.097 ms** |
| * GEMM | 133.302 | 7.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.9919 ms** × 61 层 = **60.506 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.4959 ms** × 61 层 = **30.253 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1860 ms** × 61 层 = **11.345 ms** |
| * MoE Communication | 145.102 | 8.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 726.068 | 39.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **11.9028 ms** × 61 层 = **726.068 ms** |
| **总计** | **1819.784** | **100%** | |

> 通信合计:145.10 ms(8.0%)  — 计算合计:1674.68 ms(92.0%)  — 通信/计算 = 0.09×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=20, TTFT=2947.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 825.361 | 28.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=20 s=4000 n=?/n_kv=? h=?  → 单次 **9.7090 ms** × 61 层 = **592.251 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×7168×16384 (nvfp4)  → 单次 **2.6098 ms** × 61 层 = **159.197 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×24576×1536 (nvfp4)  → 单次 **0.8389 ms** × 61 层 = **51.171 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×32768×512 (nvfp4)  → 单次 **0.3728 ms** × 61 层 = **22.742 ms** |
| Logits + Other | 0.550 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×163840×7168 (float16)  → 单次 **0.3681 ms** × 1 层 = **0.368 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,146,880,000B  → 单次 **0.1822 ms** × 1 层 = **0.182 ms** |
| * Elementwise / Norm | 97.368 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,587,520,000B  → 单次 **0.7198 ms** × 61 层 = **43.908 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,587,520,000B  → 单次 **0.7198 ms** × 61 层 = **43.908 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 61 层 = **9.553 ms** |
| * GEMM | 95.145 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×4096×7168 (nvfp4)  → 单次 **0.6524 ms** × 61 层 = **39.799 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×2112×7168 (nvfp4)  → 单次 **0.3364 ms** × 61 层 = **20.522 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×7168×2048 (nvfp4)  → 单次 **0.3262 ms** × 61 层 = **19.900 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×384×7168 (float16)  → 单次 **0.2447 ms** × 61 层 = **14.925 ms** |
| * MoE Communication | 1451.016 | 49.2% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 9,175,040,000B on bw=900,000,000,000B/s  → 单次 **11.8936 ms** × 61 层 = **725.508 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 9,175,040,000B on bw=900,000,000,000B/s  → 单次 **11.8936 ms** × 61 层 = **725.508 ms** |
| * MoE Compute | 477.591 | 16.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=640000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **7.8294 ms** × 61 层 = **477.591 ms** |
| **总计** | **2947.032** | **100%** | |

> 通信合计:1451.02 ms(49.2%)  — 计算合计:1496.02 ms(50.8%)  — 通信/计算 = 0.97×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=1819.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 804.581 | 44.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **7.3802 ms** × 61 层 = **450.191 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **1.2753 ms** × 61 层 = **77.793 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.5668 ms** × 61 层 = **34.575 ms** |
| Logits + Other | 0.737 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 57,344,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 9.995 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 61 层 = **1.097 ms** |
| * GEMM | 133.302 | 7.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.9919 ms** × 61 层 = **60.506 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.4959 ms** × 61 层 = **30.253 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1860 ms** × 61 层 = **11.345 ms** |
| * MoE Communication | 145.102 | 8.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 726.068 | 39.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **11.9028 ms** × 61 层 = **726.068 ms** |
| **总计** | **1819.784** | **100%** | |

> 通信合计:145.10 ms(8.0%)  — 计算合计:1674.68 ms(92.0%)  — 通信/计算 = 0.09×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=37, TTFT=4991.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1391.382 | 27.9% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=37 s=4000 n=?/n_kv=? h=?  → 单次 **17.9617 ms** × 61 层 = **1095.665 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×7168×16384 (nvfp4)  → 单次 **3.3107 ms** × 61 层 = **201.953 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×24576×1536 (nvfp4)  → 单次 **1.0642 ms** × 61 层 = **64.913 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×32768×512 (nvfp4)  → 单次 **0.4730 ms** × 61 层 = **28.850 ms** |
| Logits + Other | 0.703 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×163840×7168 (float16)  → 单次 **0.3690 ms** × 1 层 = **0.369 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 2,121,728,000B  → 单次 **0.3345 ms** × 1 层 = **0.335 ms** |
| * Elementwise / Norm | 179.665 | 3.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 8,486,912,000B  → 单次 **1.3291 ms** × 61 层 = **81.074 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 8,486,912,000B  → 单次 **1.3291 ms** × 61 层 = **81.074 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,818,624,000B  → 单次 **0.2872 ms** × 61 层 = **17.517 ms** |
| * GEMM | 129.376 | 2.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×4096×7168 (nvfp4)  → 单次 **0.8277 ms** × 61 层 = **50.488 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×384×7168 (float16)  → 单次 **0.4526 ms** × 61 层 = **27.611 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×2112×7168 (nvfp4)  → 单次 **0.4268 ms** × 61 层 = **26.033 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 148000×7168×2048 (nvfp4)  → 单次 **0.4138 ms** × 61 层 = **25.244 ms** |
| * MoE Communication | 2684.379 | 53.8% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 16,973,824,000B on bw=900,000,000,000B/s  → 单次 **22.0031 ms** × 61 层 = **1342.189 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 16,973,824,000B on bw=900,000,000,000B/s  → 单次 **22.0031 ms** × 61 层 = **1342.189 ms** |
| * MoE Compute | 605.859 | 12.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1184000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **9.9321 ms** × 61 层 = **605.859 ms** |
| **总计** | **4991.363** | **100%** | |

> 通信合计:2684.38 ms(53.8%)  — 计算合计:2306.98 ms(46.2%)  — 通信/计算 = 1.16×

## ISL=4000, `gb200` (EMPIRICAL), BS=6, TTFT=4325.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 222.848 | 5.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=6 s=4000 n=?/n_kv=? h=?  → 单次 **2.6214 ms** × 61 层 = **159.908 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×7168×16384 (nvfp4)  → 单次 **0.7046 ms** × 61 层 = **42.983 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×24576×1536 (nvfp4)  → 单次 **0.2265 ms** × 61 层 = **13.816 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×32768×512 (nvfp4)  → 单次 **0.1007 ms** × 61 层 = **6.140 ms** |
| Logits + Other | 0.424 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×163840×7168 (float16)  → 单次 **0.3673 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 344,064,000B  → 单次 **0.0568 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 29.595 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,376,256,000B  → 单次 **0.2180 ms** × 61 层 = **13.300 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,376,256,000B  → 单次 **0.2180 ms** × 61 层 = **13.300 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 294,912,000B  → 单次 **0.0491 ms** × 61 层 = **2.994 ms** |
| * GEMM | 25.689 | 0.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×4096×7168 (nvfp4)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×2112×7168 (nvfp4)  → 单次 **0.0908 ms** × 61 层 = **5.541 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×7168×2048 (nvfp4)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×384×7168 (float16)  → 单次 **0.0661 ms** × 61 层 = **4.030 ms** |
| * MoE Communication | 3917.742 | 90.6% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 22,020,096,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 22,020,096,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 128.950 | 3.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1536000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **2.1139 ms** × 61 层 = **128.950 ms** |
| **总计** | **4325.247** | **100%** | |

> 通信合计:3917.74 ms(90.6%)  — 计算合计:407.51 ms(9.4%)  — 通信/计算 = 9.61×

## ISL=4000, `gb300` (EMPIRICAL), BS=7, TTFT=4963.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 235.822 | 4.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=7 s=4000 n=?/n_kv=? h=?  → 单次 **3.0583 ms** × 61 层 = **186.559 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 28000×7168×16384 (nvfp4)  → 单次 **0.5481 ms** × 61 层 = **33.431 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 28000×24576×1536 (nvfp4)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms**<br>`context_kv_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28000×32768×512 (nvfp4)  → 单次 **0.0834 ms** × 61 层 = **5.086 ms** |
| Logits + Other | 0.433 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×163840×7168 (float16)  → 单次 **0.3674 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 401,408,000B  → 单次 **0.0657 ms** × 1 层 = **0.066 ms** |
| * Elementwise / Norm | 34.436 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,605,632,000B  → 单次 **0.2539 ms** × 61 层 = **15.487 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,605,632,000B  → 单次 **0.2539 ms** × 61 层 = **15.487 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 344,064,000B  → 单次 **0.0568 ms** × 61 层 = **3.462 ms** |
| * GEMM | 21.548 | 0.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 28000×4096×7168 (nvfp4)  → 单次 **0.1370 ms** × 61 层 = **8.358 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 28000×384×7168 (float16)  → 单次 **0.0771 ms** × 61 层 = **4.701 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 28000×2112×7168 (nvfp4)  → 单次 **0.0706 ms** × 61 层 = **4.310 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 28000×7168×2048 (nvfp4)  → 单次 **0.0685 ms** × 61 层 = **4.179 ms** |
| * MoE Communication | 4570.699 | 92.1% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 25,690,112,000B on bw=900,000,000,000B/s  → 单次 **37.4647 ms** × 61 层 = **2285.350 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 25,690,112,000B on bw=900,000,000,000B/s  → 单次 **37.4647 ms** × 61 层 = **2285.350 ms** |
| * MoE Compute | 100.294 | 2.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1792000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **1.6442 ms** × 61 层 = **100.294 ms** |
| **总计** | **4963.232** | **100%** | |

> 通信合计:4570.70 ms(92.1%)  — 计算合计:392.53 ms(7.9%)  — 通信/计算 = 11.64×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=407.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 120.402 | 29.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.1044 ms** × 61 层 = **67.369 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **0.1908 ms** × 61 层 = **11.641 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.0848 ms** × 61 层 = **5.174 ms** |
| Logits + Other | 0.901 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 57,344,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 12.110 | 3.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0886 ms** × 61 层 = **5.404 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0886 ms** × 61 层 = **5.404 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0213 ms** × 61 层 = **1.302 ms** |
| * GEMM | 20.253 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1484 ms** × 61 层 = **9.054 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0765 ms** × 61 层 = **4.669 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0742 ms** × 61 层 = **4.527 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0328 ms** × 61 层 = **2.003 ms** |
| * MoE Communication | 145.102 | 35.6% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 108.653 | 26.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **1.7812 ms** × 61 层 = **108.653 ms** |
| **总计** | **407.421** | **100%** | |

> 通信合计:145.10 ms(35.6%)  — 计算合计:262.32 ms(64.4%)  — 通信/计算 = 0.55×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=403.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 120.402 | 29.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.1044 ms** × 61 层 = **67.369 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **0.1908 ms** × 61 层 = **11.641 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.0848 ms** × 61 层 = **5.174 ms** |
| Logits + Other | 0.630 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.6118 ms** × 1 层 = **0.612 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.67): mem-op 57,344,000B  → 单次 **0.0179 ms** × 1 层 = **0.018 ms** |
| * Elementwise / Norm | 8.617 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 229,376,000B  → 单次 **0.0627 ms** × 61 层 = **3.827 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 229,376,000B  → 单次 **0.0627 ms** × 61 层 = **3.827 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.65): mem-op 49,152,000B  → 单次 **0.0158 ms** × 61 层 = **0.964 ms** |
| * GEMM | 20.253 | 5.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1484 ms** × 61 层 = **9.054 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0765 ms** × 61 层 = **4.669 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0742 ms** × 61 层 = **4.527 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0328 ms** × 61 层 = **2.003 ms** |
| * MoE Communication | 145.102 | 35.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 108.653 | 26.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **1.7812 ms** × 61 层 = **108.653 ms** |
| **总计** | **403.657** | **100%** | |

> 通信合计:145.10 ms(35.9%)  — 计算合计:258.56 ms(64.1%)  — 通信/计算 = 0.56×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=588.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 120.376 | 20.4% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **1.1044 ms** × 61 层 = **67.369 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **0.5934 ms** × 61 层 = **36.199 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **0.1907 ms** × 61 层 = **11.636 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.0848 ms** × 61 层 = **5.171 ms** |
| Logits + Other | 0.901 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 57,344,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 12.110 | 2.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0886 ms** × 61 层 = **5.404 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0886 ms** × 61 层 = **5.404 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 49,152,000B  → 单次 **0.0213 ms** × 61 层 = **1.302 ms** |
| * GEMM | 20.244 | 3.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.1484 ms** × 61 层 = **9.050 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.0765 ms** × 61 层 = **4.666 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.0742 ms** × 61 层 = **4.525 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0328 ms** × 61 层 = **2.003 ms** |
| * MoE Communication | 326.479 | 55.5% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=200,000,000,000B/s  → 单次 **2.6761 ms** × 61 层 = **163.239 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=200,000,000,000B/s  → 单次 **2.6761 ms** × 61 层 = **163.239 ms** |
| * MoE Compute | 108.598 | 18.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **1.7803 ms** × 61 层 = **108.598 ms** |
| **总计** | **588.707** | **100%** | |

> 通信合计:326.48 ms(55.5%)  — 计算合计:262.23 ms(44.5%)  — 通信/计算 = 1.25×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TTFT=4888.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 498.234 | 10.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.5702 ms** × 61 层 = **278.779 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **2.4569 ms** × 61 层 = **149.872 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **0.7897 ms** × 61 层 = **48.173 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.3510 ms** × 61 层 = **21.410 ms** |
| Logits + Other | 3.485 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **3.3987 ms** × 1 层 = **3.399 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0860 ms** × 1 层 = **0.086 ms** |
| * Elementwise / Norm | 45.373 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.3349 ms** × 61 层 = **20.426 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.3349 ms** × 61 层 = **20.426 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 49,152,000B  → 单次 **0.0741 ms** × 61 层 = **4.521 ms** |
| * GEMM | 82.547 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.6142 ms** × 61 层 = **37.468 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.3167 ms** × 61 层 = **19.319 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.3071 ms** × 61 层 = **18.734 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1152 ms** × 61 层 = **7.025 ms** |
| * MoE Communication | 3808.916 | 77.9% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=25,000,000,000B/s  → 单次 **35.6807 ms** × 61 层 = **2176.523 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=25,000,000,000B/s  → 单次 **26.7605 ms** × 61 层 = **1632.393 ms** |
| * MoE Compute | 449.615 | 9.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **7.3707 ms** × 61 层 = **449.615 ms** |
| **总计** | **4888.170** | **100%** | |

> 通信合计:3808.92 ms(77.9%)  — 计算合计:1079.25 ms(22.1%)  — 通信/计算 = 3.53×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=2, TTFT=4666.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 389.636 | 8.3% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=2 s=4000 n=?/n_kv=? h=?  → 单次 **4.6678 ms** × 61 层 = **284.736 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×7168×16384 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×24576×1536 (nvfp4)  → 单次 **0.3775 ms** × 61 层 = **23.027 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×32768×512 (nvfp4)  → 单次 **0.1678 ms** × 61 层 = **10.234 ms** |
| Logits + Other | 1.932 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×163840×7168 (float16)  → 单次 **1.8390 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 114,688,000B  → 单次 **0.0928 ms** × 1 层 = **0.093 ms** |
| * Elementwise / Norm | 49.050 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3621 ms** × 61 层 = **22.086 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3621 ms** × 61 层 = **22.086 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 98,304,000B  → 单次 **0.0799 ms** × 61 层 = **4.877 ms** |
| * GEMM | 43.275 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×7168 (nvfp4)  → 单次 **0.2936 ms** × 61 层 = **17.910 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×2112×7168 (nvfp4)  → 单次 **0.1514 ms** × 61 层 = **9.235 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×7168×2048 (nvfp4)  → 单次 **0.1468 ms** × 61 层 = **8.955 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×384×7168 (float16)  → 单次 **0.1176 ms** × 61 层 = **7.175 ms** |
| * MoE Communication | 3967.621 | 85.0% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 917,504,000B on bw=48,000,000,000B/s  → 单次 **37.1674 ms** × 61 层 = **2267.212 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 917,504,000B on bw=48,000,000,000B/s  → 单次 **27.8756 ms** × 61 层 = **1700.409 ms** |
| * MoE Compute | 214.916 | 4.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **3.5232 ms** × 61 层 = **214.916 ms** |
| **总计** | **4666.428** | **100%** | |

> 通信合计:3967.62 ms(85.0%)  — 计算合计:698.81 ms(15.0%)  — 通信/计算 = 5.68×

## ISL=4000, `mi308x` (EMPIRICAL), BS=3, TTFT=4060.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1759.774 | 43.3% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=3 s=4000 n=?/n_kv=? h=?  → 单次 **16.1419 ms** × 61 层 = **984.654 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×7168×16384 (fp8)  → 单次 **8.6779 ms** × 61 层 = **529.350 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×24576×1536 (fp8)  → 单次 **2.7893 ms** × 61 层 = **170.148 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×32768×512 (fp8)  → 单次 **1.2397 ms** × 61 层 = **75.621 ms** |
| Logits + Other | 0.598 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×163840×7168 (float16)  → 单次 **0.5542 ms** × 1 层 = **0.554 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 172,032,000B  → 单次 **0.0436 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 22.470 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 688,128,000B  → 单次 **0.1653 ms** × 61 层 = **10.083 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 688,128,000B  → 单次 **0.1653 ms** × 61 层 = **10.083 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 147,456,000B  → 单次 **0.0378 ms** × 61 层 = **2.304 ms** |
| * GEMM | 291.556 | 7.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×4096×7168 (fp8)  → 单次 **2.1695 ms** × 61 层 = **132.338 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×2112×7168 (fp8)  → 单次 **1.1186 ms** × 61 层 = **68.237 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×7168×2048 (fp8)  → 单次 **1.0847 ms** × 61 层 = **66.169 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×384×7168 (float16)  → 单次 **0.4068 ms** × 61 层 = **24.813 ms** |
| * MoE Communication | 397.864 | 9.8% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 1,376,256,000B on bw=4.480e+11B/s  → 单次 **3.3600 ms** × 61 层 = **204.960 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 1,376,256,000B on bw=4.480e+11B/s  → 单次 **3.1624 ms** × 61 层 = **192.904 ms** |
| * MoE Compute | 1588.050 | 39.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=96000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **26.0336 ms** × 61 层 = **1588.050 ms** |
| **总计** | **4060.312** | **100%** | |

> 通信合计:397.86 ms(9.8%)  — 计算合计:3662.45 ms(90.2%)  — 通信/计算 = 0.11×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=4, TTFT=4501.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 894.970 | 19.9% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=4 s=4000 n=?/n_kv=? h=?  → 单次 **10.5279 ms** × 61 层 = **642.200 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×16384 (nvfp4)  → 单次 **2.8299 ms** × 61 层 = **172.623 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×24576×1536 (nvfp4)  → 单次 **0.9096 ms** × 61 层 = **55.486 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×32768×512 (nvfp4)  → 单次 **0.4043 ms** × 61 层 = **24.660 ms** |
| Logits + Other | 0.951 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×163840×7168 (float16)  → 单次 **0.8640 ms** × 1 层 = **0.864 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0873 ms** × 1 层 = **0.087 ms** |
| * Elementwise / Norm | 46.111 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 61 层 = **20.759 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 61 层 = **20.759 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0753 ms** × 61 层 = **4.592 ms** |
| * GEMM | 103.169 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.7075 ms** × 61 层 = **43.156 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3648 ms** × 61 层 = **22.252 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.3537 ms** × 61 层 = **21.578 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×384×7168 (float16)  → 单次 **0.2653 ms** × 61 层 = **16.183 ms** |
| * MoE Communication | 2938.307 | 65.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 14,680,064,000B on bw=800,000,000,000B/s  → 单次 **24.0845 ms** × 61 层 = **1469.153 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 14,680,064,000B on bw=800,000,000,000B/s  → 单次 **24.0845 ms** × 61 层 = **1469.153 ms** |
| * MoE Compute | 517.870 | 11.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **8.4897 ms** × 61 层 = **517.870 ms** |
| **总计** | **4501.379** | **100%** | |

> 通信合计:2938.31 ms(65.3%)  — 计算合计:1563.07 ms(34.7%)  — 通信/计算 = 1.88×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TTFT=2382.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 221.532 | 9.3% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.6068 ms** × 61 层 = **159.017 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (nvfp4)  → 单次 **0.6999 ms** × 61 层 = **42.693 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (nvfp4)  → 单次 **0.2250 ms** × 61 层 = **13.723 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (nvfp4)  → 单次 **0.1000 ms** × 61 层 = **6.099 ms** |
| Logits + Other | 1.674 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.6314 ms** × 1 层 = **1.631 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 57,344,000B  → 单次 **0.0428 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 22.064 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1623 ms** × 61 层 = **9.900 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1623 ms** × 61 层 = **9.900 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0371 ms** × 61 层 = **2.265 ms** |
| * GEMM | 25.520 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.1750 ms** × 61 层 = **10.673 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0902 ms** × 61 层 = **5.503 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.0875 ms** × 61 层 = **5.337 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0657 ms** × 61 层 = **4.007 ms** |
| * MoE Communication | 1983.810 | 83.3% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **18.5837 ms** × 61 层 = **1133.606 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **13.9378 ms** × 61 层 = **850.204 ms** |
| * MoE Compute | 128.079 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **2.0997 ms** × 61 层 = **128.079 ms** |
| **总计** | **2382.680** | **100%** | |

> 通信合计:1983.81 ms(83.3%)  — 计算合计:398.87 ms(16.7%)  — 通信/计算 = 4.97×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=579.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 222.335 | 38.4% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **2.5700 ms** × 61 层 = **156.772 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (nvfp4)  → 单次 **0.7340 ms** × 61 层 = **44.774 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (nvfp4)  → 单次 **0.2359 ms** × 61 层 = **14.392 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (nvfp4)  → 单次 **0.1049 ms** × 61 层 = **6.396 ms** |
| Logits + Other | 1.883 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.8353 ms** × 1 层 = **1.835 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 57,344,000B  → 单次 **0.0478 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 24.754 | 4.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1822 ms** × 61 层 = **11.114 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1822 ms** × 61 层 = **11.114 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 49,152,000B  → 单次 **0.0414 ms** × 61 层 = **2.525 ms** |
| * GEMM | 26.513 | 4.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.1835 ms** × 61 层 = **11.194 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.0946 ms** × 61 层 = **5.772 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.0918 ms** × 61 层 = **5.597 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0648 ms** × 61 层 = **3.951 ms** |
| * MoE Communication | 169.755 | 29.3% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 229,376,000B on bw=1.500e+11B/s  → 单次 **1.4336 ms** × 61 层 = **87.450 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 229,376,000B on bw=1.500e+11B/s  → 单次 **1.3493 ms** × 61 层 = **82.306 ms** |
| * MoE Compute | 134.323 | 23.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **2.2020 ms** × 61 层 = **134.323 ms** |
| **总计** | **579.562** | **100%** | |

> 通信合计:169.76 ms(29.3%)  — 计算合计:409.81 ms(70.7%)  — 通信/计算 = 0.41×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=2588.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 338.706 | 13.1% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.9864 ms** × 61 层 = **243.169 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (nvfp4)  → 单次 **1.0696 ms** × 61 层 = **65.245 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (nvfp4)  → 单次 **0.3438 ms** × 61 层 = **20.972 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (nvfp4)  → 单次 **0.1528 ms** × 61 层 = **9.321 ms** |
| Logits + Other | 2.241 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.1849 ms** × 1 层 = **2.185 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 57,344,000B  → 单次 **0.0563 ms** × 1 层 = **0.056 ms** |
| * Elementwise / Norm | 29.364 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2163 ms** × 61 层 = **13.196 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2163 ms** × 61 层 = **13.196 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 49,152,000B  → 单次 **0.0487 ms** × 61 层 = **2.972 ms** |
| * GEMM | 39.005 | 1.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (nvfp4)  → 单次 **0.2674 ms** × 61 层 = **16.311 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (nvfp4)  → 单次 **0.1379 ms** × 61 层 = **8.410 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (nvfp4)  → 单次 **0.1337 ms** × 61 层 = **8.156 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1005 ms** × 61 层 = **6.128 ms** |
| * MoE Communication | 1983.810 | 76.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **18.5837 ms** × 61 层 = **1133.606 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **13.9378 ms** × 61 层 = **850.204 ms** |
| * MoE Compute | 195.734 | 7.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **3.2088 ms** × 61 层 = **195.734 ms** |
| **总计** | **2588.861** | **100%** | |

> 通信合计:1983.81 ms(76.6%)  — 计算合计:605.05 ms(23.4%)  — 通信/计算 = 3.28×

## ISL=4000, `mi355x` (EMPIRICAL), BS=28, TTFT=4981.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1033.107 | 20.7% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=28 s=4000 n=?/n_kv=? h=?  → 单次 **12.1527 ms** × 61 层 = **741.314 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×7168×16384 (nvfp4)  → 单次 **3.2668 ms** × 61 层 = **199.273 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×24576×1536 (nvfp4)  → 单次 **1.0500 ms** × 61 层 = **64.052 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×32768×512 (nvfp4)  → 单次 **0.4667 ms** × 61 层 = **28.468 ms** |
| Logits + Other | 0.622 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×163840×7168 (float16)  → 单次 **0.3685 ms** × 1 层 = **0.368 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,605,632,000B  → 单次 **0.2539 ms** × 1 层 = **0.254 ms** |
| * Elementwise / Norm | 136.096 | 2.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 6,422,528,000B  → 单次 **1.0065 ms** × 61 层 = **61.398 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 6,422,528,000B  → 单次 **1.0065 ms** × 61 层 = **61.398 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,376,256,000B  → 单次 **0.2180 ms** × 61 层 = **13.300 ms** |
| * GEMM | 119.096 | 2.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×4096×7168 (nvfp4)  → 单次 **0.8167 ms** × 61 层 = **49.818 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×2112×7168 (nvfp4)  → 单次 **0.4211 ms** × 61 层 = **25.688 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×7168×2048 (nvfp4)  → 单次 **0.4083 ms** × 61 层 = **24.909 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×384×7168 (float16)  → 单次 **0.3062 ms** × 61 层 = **18.681 ms** |
| * MoE Communication | 3095.070 | 62.1% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 12,845,056,000B on bw=5.375e+11B/s  → 单次 **26.1382 ms** × 61 层 = **1594.430 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 12,845,056,000B on bw=5.375e+11B/s  → 单次 **24.6007 ms** × 61 层 = **1500.640 ms** |
| * MoE Compute | 597.820 | 12.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=896000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **9.8003 ms** × 61 层 = **597.820 ms** |
| **总计** | **4981.811** | **100%** | |

> 通信合计:3095.07 ms(62.1%)  — 计算合计:1886.74 ms(37.9%)  — 通信/计算 = 1.64×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=4188.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 360.602 | 8.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.3099 ms** × 61 层 = **201.904 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **0.5711 ms** × 61 层 = **34.836 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.2538 ms** × 61 层 = **15.483 ms** |
| Logits + Other | 2.987 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 38.969 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2874 ms** × 61 层 = **17.534 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2874 ms** × 61 层 = **17.534 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 61 层 = **3.901 ms** |
| * GEMM | 59.701 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.4442 ms** × 61 层 = **27.095 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2290 ms** × 61 层 = **13.971 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.2221 ms** × 61 层 = **13.547 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0834 ms** × 61 层 = **5.088 ms** |
| * MoE Communication | 3400.818 | 81.2% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **31.8578 ms** × 61 层 = **1943.324 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **23.8933 ms** × 61 层 = **1457.493 ms** |
| * MoE Compute | 325.138 | 7.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **5.3301 ms** × 61 层 = **325.138 ms** |
| **总计** | **4188.215** | **100%** | |

> 通信合计:3400.82 ms(81.2%)  — 计算合计:787.40 ms(18.8%)  — 通信/计算 = 4.32×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=2, TTFT=4252.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 755.338 | 17.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=2 s=4000 n=?/n_kv=? h=?  → 单次 **8.8802 ms** × 61 层 = **541.693 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×7168×16384 (nvfp4)  → 单次 **2.3919 ms** × 61 层 = **145.904 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×24576×1536 (nvfp4)  → 单次 **0.7688 ms** × 61 层 = **46.898 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×32768×512 (nvfp4)  → 单次 **0.3417 ms** × 61 层 = **20.843 ms** |
| Logits + Other | 1.286 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×163840×7168 (float16)  → 单次 **1.2237 ms** × 1 层 = **1.224 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 114,688,000B  → 单次 **0.0627 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 32.822 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.2419 ms** × 61 层 = **14.758 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.2419 ms** × 61 层 = **14.758 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 98,304,000B  → 单次 **0.0542 ms** × 61 层 = **3.306 ms** |
| * GEMM | 87.172 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×7168 (nvfp4)  → 单次 **0.5980 ms** × 61 层 = **36.476 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×2112×7168 (nvfp4)  → 单次 **0.3083 ms** × 61 层 = **18.808 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×7168×2048 (nvfp4)  → 单次 **0.2990 ms** × 61 层 = **18.238 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×384×7168 (float16)  → 单次 **0.2238 ms** × 61 层 = **13.651 ms** |
| * MoE Communication | 2938.307 | 69.1% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 7,340,032,000B on bw=400,000,000,000B/s  → 单次 **24.0845 ms** × 61 层 = **1469.153 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 7,340,032,000B on bw=400,000,000,000B/s  → 单次 **24.0845 ms** × 61 层 = **1469.153 ms** |
| * MoE Compute | 437.711 | 10.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **7.1756 ms** × 61 层 = **437.711 ms** |
| **总计** | **4252.636** | **100%** | |

> 通信合计:2938.31 ms(69.1%)  — 计算合计:1314.33 ms(30.9%)  — 通信/计算 = 2.24×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=4188.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 360.602 | 8.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **3.3099 ms** × 61 层 = **201.904 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **0.5711 ms** × 61 层 = **34.836 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.2538 ms** × 61 层 = **15.483 ms** |
| Logits + Other | 2.987 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 38.969 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2874 ms** × 61 层 = **17.534 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2874 ms** × 61 层 = **17.534 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 49,152,000B  → 单次 **0.0640 ms** × 61 层 = **3.901 ms** |
| * GEMM | 59.701 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.4442 ms** × 61 层 = **27.095 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.2290 ms** × 61 层 = **13.971 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.2221 ms** × 61 层 = **13.547 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0834 ms** × 61 层 = **5.088 ms** |
| * MoE Communication | 3400.818 | 81.2% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **31.8578 ms** × 61 层 = **1943.324 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **23.8933 ms** × 61 层 = **1457.493 ms** |
| * MoE Compute | 325.138 | 7.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **5.3301 ms** × 61 层 = **325.138 ms** |
| **总计** | **4188.215** | **100%** | |

> 通信合计:3400.82 ms(81.2%)  — 计算合计:787.40 ms(18.8%)  — 通信/计算 = 4.32×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=4, TTFT=4628.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 969.746 | 21.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=4 s=4000 n=?/n_kv=? h=?  → 单次 **11.4075 ms** × 61 层 = **695.857 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×16384 (nvfp4)  → 单次 **3.0663 ms** × 61 层 = **187.046 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×24576×1536 (nvfp4)  → 单次 **0.9856 ms** × 61 层 = **60.122 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×32768×512 (nvfp4)  → 单次 **0.4380 ms** × 61 层 = **26.721 ms** |
| Logits + Other | 0.951 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×163840×7168 (float16)  → 单次 **0.8640 ms** × 1 层 = **0.864 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0873 ms** × 1 层 = **0.087 ms** |
| * Elementwise / Norm | 46.111 | 1.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 61 层 = **20.759 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 61 层 = **20.759 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0753 ms** × 61 层 = **4.592 ms** |
| * GEMM | 111.789 | 2.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.7666 ms** × 61 层 = **46.762 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3953 ms** × 61 层 = **24.111 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.3833 ms** × 61 层 = **23.381 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×384×7168 (float16)  → 单次 **0.2875 ms** × 61 层 = **17.536 ms** |
| * MoE Communication | 2938.307 | 63.5% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 14,680,064,000B on bw=800,000,000,000B/s  → 单次 **24.0845 ms** × 61 层 = **1469.153 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 14,680,064,000B on bw=800,000,000,000B/s  → 单次 **24.0845 ms** × 61 层 = **1469.153 ms** |
| * MoE Compute | 561.139 | 12.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1024000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **9.1990 ms** × 61 层 = **561.139 ms** |
| **总计** | **4628.043** | **100%** | |

> 通信合计:2938.31 ms(63.5%)  — 计算合计:1689.74 ms(36.5%)  — 通信/计算 = 1.74×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=2738.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1959.143 | 71.5% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **31.0689 ms** × 61 层 = **1895.204 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **0.7158 ms** × 61 层 = **43.666 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.2301 ms** × 61 层 = **14.035 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.1023 ms** × 61 层 = **6.238 ms** |
| Logits + Other | 0.442 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 39.277 | 1.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 27.973 | 1.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1790 ms** × 61 层 = **10.916 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0979 ms** × 61 层 = **5.970 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0923 ms** × 61 层 = **5.629 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0895 ms** × 61 层 = **5.458 ms** |
| * MoE Communication | 580.406 | 21.2% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms** |
| * MoE Compute | 130.997 | 4.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **2.1475 ms** × 61 层 = **130.997 ms** |
| **总计** | **2738.237** | **100%** | |

> 通信合计:580.41 ms(21.2%)  — 计算合计:2157.83 ms(78.8%)  — 通信/计算 = 0.27×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=39760.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31647.346 | 79.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **472.3315 ms** × 61 层 = **28812.223 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **31.7407 ms** × 61 层 = **1936.181 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **10.2024 ms** × 61 层 = **622.344 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **4.5344 ms** × 61 层 = **276.597 ms** |
| Logits + Other | 0.859 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 76.115 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 1066.412 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **1.4878 ms** × 61 层 = **90.759 ms** |
| * MoE Communication | 1160.812 | 2.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 5808.544 | 14.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **95.2220 ms** × 61 层 = **5808.544 ms** |
| **总计** | **39760.090** | **100%** | |

> 通信合计:1160.81 ms(2.9%)  — 计算合计:38599.28 ms(97.1%)  — 通信/计算 = 0.03×

## ISL=32000, `mi355x` (EMPIRICAL), BS=1, TTFT=2906.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1777.802 | 61.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **27.7776 ms** × 61 层 = **1694.433 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **0.9334 ms** × 61 层 = **56.935 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.3000 ms** × 61 层 = **18.301 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.1333 ms** × 61 层 = **8.134 ms** |
| Logits + Other | 0.442 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 39.277 | 1.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 34.027 | 1.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2333 ms** × 61 层 = **14.234 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1203 ms** × 61 层 = **7.339 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1167 ms** × 61 层 = **7.117 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0875 ms** × 61 层 = **5.337 ms** |
| * MoE Communication | 884.306 | 30.4% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 3,670,016,000B on bw=5.375e+11B/s  → 单次 **7.4681 ms** × 61 层 = **455.551 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 3,670,016,000B on bw=5.375e+11B/s  → 单次 **7.0288 ms** × 61 层 = **428.754 ms** |
| * MoE Compute | 170.806 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **2.8001 ms** × 61 层 = **170.806 ms** |
| **总计** | **2906.659** | **100%** | |

> 通信合计:884.31 ms(30.4%)  — 计算合计:2022.35 ms(69.6%)  — 通信/计算 = 0.44×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=29205.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23072.942 | 79.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **344.3599 ms** × 61 层 = **21005.956 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **23.1410 ms** × 61 层 = **1411.600 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **7.4382 ms** × 61 层 = **453.729 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **3.3059 ms** × 61 层 = **201.657 ms** |
| Logits + Other | 0.665 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.5540 ms** × 1 层 = **0.554 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1112 ms** × 1 层 = **0.111 ms** |
| * Elementwise / Norm | 59.006 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.4358 ms** × 61 层 = **26.583 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.4358 ms** × 61 层 = **26.583 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 61 层 = **5.840 ms** |
| * GEMM | 777.483 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **5.7852 ms** × 61 层 = **352.900 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.9830 ms** × 61 层 = **181.964 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **2.8926 ms** × 61 层 = **176.450 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **1.0847 ms** × 61 层 = **66.169 ms** |
| * MoE Communication | 1060.969 | 3.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 3,670,016,000B on bw=4.480e+11B/s  → 单次 **8.9600 ms** × 61 层 = **546.560 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 3,670,016,000B on bw=4.480e+11B/s  → 单次 **8.4329 ms** × 61 层 = **514.409 ms** |
| * MoE Compute | 4234.801 | 14.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **69.4230 ms** × 61 层 = **4234.801 ms** |
| **总计** | **29205.866** | **100%** | |

> 通信合计:1060.97 ms(3.6%)  — 计算合计:28144.90 ms(96.4%)  — 通信/计算 = 0.04×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=7019.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4735.902 | 67.5% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **70.6826 ms** × 61 层 = **4311.637 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **4.7499 ms** × 61 层 = **289.742 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **1.5267 ms** × 61 层 = **93.131 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **0.6786 ms** × 61 层 = **41.392 ms** |
| Logits + Other | 1.051 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1742 ms** × 1 层 = **0.174 ms** |
| * Elementwise / Norm | 93.033 | 1.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 61 层 = **9.133 ms** |
| * GEMM | 159.584 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.2227 ms** × 61 层 = **13.582 ms** |
| * MoE Communication | 1160.812 | 16.5% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 869.226 | 12.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **14.2496 ms** × 61 层 = **869.226 ms** |
| **总计** | **7019.609** | **100%** | |

> 通信合计:1160.81 ms(16.5%)  — 计算合计:5858.80 ms(83.5%)  — 通信/计算 = 0.20×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=13399.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10557.931 | 78.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **164.4825 ms** × 61 层 = **10033.433 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **5.8720 ms** × 61 层 = **358.194 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.8874 ms** × 61 层 = **115.134 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.8389 ms** × 61 层 = **51.171 ms** |
| Logits + Other | 2.197 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.8353 ms** × 1 层 = **1.835 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3614 ms** × 1 层 = **0.361 ms** |
| * Elementwise / Norm | 194.187 | 1.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4366 ms** × 61 层 = **87.633 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4366 ms** × 61 层 = **87.633 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 61 层 = **18.922 ms** |
| * GEMM | 212.101 | 1.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.4680 ms** × 61 层 = **89.548 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7569 ms** × 61 层 = **46.173 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.7340 ms** × 61 层 = **44.774 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.5181 ms** × 61 层 = **31.605 ms** |
| * MoE Communication | 1358.041 | 10.1% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 1,835,008,000B on bw=1.500e+11B/s  → 单次 **11.4688 ms** × 61 层 = **699.597 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 1,835,008,000B on bw=1.500e+11B/s  → 单次 **10.7942 ms** × 61 层 = **658.444 ms** |
| * MoE Compute | 1074.581 | 8.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **17.6161 ms** × 61 层 = **1074.581 ms** |
| **总计** | **13399.038** | **100%** | |

> 通信合计:1358.04 ms(10.1%)  — 计算合计:12041.00 ms(89.9%)  — 通信/计算 = 0.11×

## ISL=32000, `gb200` (EMPIRICAL), BS=1, TTFT=7259.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1789.603 | 24.7% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **27.9620 ms** × 61 层 = **1705.684 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **0.9395 ms** × 61 层 = **57.311 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.3020 ms** × 61 层 = **18.421 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.1342 ms** × 61 层 = **8.187 ms** |
| Logits + Other | 0.442 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 39.277 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 34.252 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1174 ms** × 61 层 = **7.164 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms** |
| * MoE Communication | 5223.656 | 72.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms** |
| * MoE Compute | 171.933 | 2.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **2.8186 ms** × 61 层 = **171.933 ms** |
| **总计** | **7259.163** | **100%** | |

> 通信合计:5223.66 ms(72.0%)  — 计算合计:2035.51 ms(28.0%)  — 通信/计算 = 2.57×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=2837.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1988.448 | 70.1% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **31.0689 ms** × 61 层 = **1895.204 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **1.0439 ms** × 61 层 = **63.679 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.3355 ms** × 61 层 = **20.468 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.1491 ms** × 61 层 = **9.097 ms** |
| Logits + Other | 0.442 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 39.277 | 1.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 38.058 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1346 ms** × 61 层 = **8.209 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1305 ms** × 61 层 = **7.960 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0979 ms** × 61 层 = **5.970 ms** |
| * MoE Communication | 580.406 | 20.5% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms** |
| * MoE Compute | 191.037 | 6.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **3.1317 ms** × 61 层 = **191.037 ms** |
| **总计** | **2837.667** | **100%** | |

> 通信合计:580.41 ms(20.5%)  — 计算合计:2257.26 ms(79.5%)  — 通信/计算 = 0.26×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=54689.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19597.520 | 35.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **292.4898 ms** × 61 层 = **17841.879 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **19.6553 ms** × 61 层 = **1198.974 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **6.3178 ms** × 61 层 = **385.385 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **2.8079 ms** × 61 层 = **171.282 ms** |
| Logits + Other | 4.065 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **3.3987 ms** × 1 层 = **3.399 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.6667 ms** × 1 层 = **0.667 ms** |
| * Elementwise / Norm | 359.139 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.6578 ms** × 61 层 = **162.127 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.6578 ms** × 61 层 = **162.127 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 61 层 = **34.885 ms** |
| * GEMM | 660.373 | 1.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **4.9138 ms** × 61 层 = **299.744 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.5337 ms** × 61 层 = **154.555 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **2.4569 ms** × 61 层 = **149.872 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.9213 ms** × 61 层 = **56.202 ms** |
| * MoE Communication | 30471.327 | 55.7% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=25,000,000,000B/s  → 单次 **285.4457 ms** × 61 层 = **17412.187 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=25,000,000,000B/s  → 单次 **214.0843 ms** × 61 层 = **13059.140 ms** |
| * MoE Compute | 3596.923 | 6.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **58.9659 ms** × 61 层 = **3596.923 ms** |
| **总计** | **54689.346** | **100%** | |

> 通信合计:30471.33 ms(55.7%)  — 计算合计:24218.02 ms(44.3%)  — 通信/计算 = 1.26×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=26631.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9531.156 | 35.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **149.3698 ms** × 61 层 = **9111.558 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **4.6976 ms** × 61 层 = **286.555 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.5099 ms** × 61 层 = **92.107 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.6711 ms** × 61 层 = **40.936 ms** |
| Logits + Other | 2.201 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.8387 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3621 ms** × 1 层 = **0.362 ms** |
| * Elementwise / Norm | 194.551 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4393 ms** × 61 层 = **87.797 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4393 ms** × 61 层 = **87.797 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 61 层 = **18.957 ms** |
| * GEMM | 173.098 | 0.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.4705 ms** × 61 层 = **28.701 ms** |
| * MoE Communication | 15870.483 | 59.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **148.6696 ms** × 61 层 = **9068.847 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **111.5022 ms** × 61 层 = **6801.636 ms** |
| * MoE Compute | 859.665 | 3.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **14.0929 ms** × 61 层 = **859.665 ms** |
| **总计** | **26631.154** | **100%** | |

> 通信合计:15870.48 ms(59.6%)  — 计算合计:10760.67 ms(40.4%)  — 通信/计算 = 1.47×

## ISL=32000, `gb300` (EMPIRICAL), BS=1, TTFT=7164.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1761.971 | 24.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **27.9620 ms** × 61 层 = **1705.684 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **0.6263 ms** × 61 层 = **38.207 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.2013 ms** × 61 层 = **12.281 ms**<br>`context_kv_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.0951 ms** × 61 层 = **5.800 ms** |
| Logits + Other | 0.442 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 39.277 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 24.626 | 0.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0807 ms** × 61 层 = **4.925 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0783 ms** × 61 层 = **4.776 ms** |
| * MoE Communication | 5223.656 | 72.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms** |
| * MoE Compute | 114.622 | 1.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **1.8790 ms** × 61 层 = **114.622 ms** |
| **总计** | **7164.594** | **100%** | |

> 通信合计:5223.66 ms(72.9%)  — 计算合计:1940.94 ms(27.1%)  — 通信/计算 = 2.69×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=44788.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14191.432 | 31.7% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **211.8335 ms** × 61 层 = **12921.846 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **14.2137 ms** × 61 层 = **867.034 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **4.5687 ms** × 61 层 = **278.690 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **2.0305 ms** × 61 层 = **123.862 ms** |
| Logits + Other | 3.485 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 307.912 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 61 层 = **29.928 ms** |
| * GEMM | 477.608 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.6673 ms** × 61 层 = **40.704 ms** |
| * MoE Communication | 27206.542 | 60.7% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **254.8622 ms** × 61 层 = **15546.596 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **191.1467 ms** × 61 层 = **11659.947 ms** |
| * MoE Compute | 2601.103 | 5.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **42.6410 ms** × 61 层 = **2601.103 ms** |
| **总计** | **44788.081** | **100%** | |

> 通信合计:27206.54 ms(60.7%)  — 计算合计:17581.54 ms(39.3%)  — 通信/计算 = 1.55×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=39760.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31647.346 | 79.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **472.3315 ms** × 61 层 = **28812.223 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **31.7407 ms** × 61 层 = **1936.181 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **10.2024 ms** × 61 层 = **622.344 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **4.5344 ms** × 61 层 = **276.597 ms** |
| Logits + Other | 0.859 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 76.115 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 1066.412 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **1.4878 ms** × 61 层 = **90.759 ms** |
| * MoE Communication | 1160.812 | 2.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 5808.544 | 14.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **95.2220 ms** × 61 层 = **5808.544 ms** |
| **总计** | **39760.090** | **100%** | |

> 通信合计:1160.81 ms(2.9%)  — 计算合计:38599.28 ms(97.1%)  — 通信/计算 = 0.03×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=8469.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4735.688 | 55.9% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **70.6826 ms** × 61 层 = **4311.637 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **4.7475 ms** × 61 层 = **289.596 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **1.5260 ms** × 61 层 = **93.084 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **0.6782 ms** × 61 层 = **41.371 ms** |
| Logits + Other | 1.051 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1742 ms** × 1 层 = **0.174 ms** |
| * Elementwise / Norm | 93.033 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 61 层 = **9.133 ms** |
| * GEMM | 159.511 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1869 ms** × 61 层 = **72.399 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6120 ms** × 61 层 = **37.331 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5934 ms** × 61 层 = **36.199 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.2227 ms** × 61 层 = **13.582 ms** |
| * MoE Communication | 2611.828 | 30.8% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=200,000,000,000B/s  → 单次 **21.4084 ms** × 61 层 = **1305.914 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=200,000,000,000B/s  → 单次 **21.4084 ms** × 61 层 = **1305.914 ms** |
| * MoE Compute | 868.787 | 10.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **14.2424 ms** × 61 层 = **868.787 ms** |
| **总计** | **8469.897** | **100%** | |

> 通信合计:2611.83 ms(30.8%)  — 计算合计:5858.07 ms(69.2%)  — 通信/计算 = 0.45×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=34309.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16327.102 | 47.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **255.1280 ms** × 61 层 = **15562.807 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **8.5567 ms** × 61 层 = **521.958 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **2.7504 ms** × 61 层 = **167.772 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **1.2224 ms** × 61 层 = **74.565 ms** |
| Logits + Other | 2.615 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.1849 ms** × 1 层 = **2.185 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.4297 ms** × 1 层 = **0.430 ms** |
| * Elementwise / Norm | 231.071 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.7097 ms** × 61 层 = **104.290 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.7097 ms** × 61 层 = **104.290 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 61 层 = **22.492 ms** |
| * GEMM | 312.041 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **2.1392 ms** × 61 层 = **130.489 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **1.1030 ms** × 61 层 = **67.284 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **1.0696 ms** × 61 层 = **65.245 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.8037 ms** × 61 层 = **49.023 ms** |
| * MoE Communication | 15870.483 | 46.3% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **148.6696 ms** × 61 层 = **9068.847 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **111.5022 ms** × 61 层 = **6801.636 ms** |
| * MoE Compute | 1565.873 | 4.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **25.6701 ms** × 61 层 = **1565.873 ms** |
| **总计** | **34309.185** | **100%** | |

> 通信合计:15870.48 ms(46.3%)  — 计算合计:18438.70 ms(53.7%)  — 通信/计算 = 0.86×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=6991.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4735.902 | 67.7% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **70.6826 ms** × 61 层 = **4311.637 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **4.7499 ms** × 61 层 = **289.742 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **1.5267 ms** × 61 层 = **93.131 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **0.6786 ms** × 61 层 = **41.392 ms** |
| Logits + Other | 0.734 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.6118 ms** × 1 层 = **0.612 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1225 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 65.095 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 61 层 = **6.429 ms** |
| * GEMM | 159.584 | 2.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.2227 ms** × 61 层 = **13.582 ms** |
| * MoE Communication | 1160.812 | 16.6% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 869.226 | 12.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **14.2496 ms** × 61 层 = **869.226 ms** |
| **总计** | **6991.354** | **100%** | |

> 通信合计:1160.81 ms(16.6%)  — 计算合计:5830.54 ms(83.4%)  — 通信/计算 = 0.20×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=27951.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10677.227 | 38.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **166.8379 ms** × 61 层 = **10177.110 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **5.5991 ms** × 61 层 = **341.543 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.7997 ms** × 61 层 = **109.782 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.7999 ms** × 61 层 = **48.792 ms** |
| Logits + Other | 1.953 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.6314 ms** × 1 层 = **1.631 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3216 ms** × 1 层 = **0.322 ms** |
| * Elementwise / Norm | 172.672 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.2773 ms** × 61 层 = **77.916 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.2773 ms** × 61 层 = **77.916 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 61 层 = **16.840 ms** |
| * GEMM | 204.164 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.3998 ms** × 61 层 = **85.386 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7218 ms** × 61 层 = **44.027 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.6999 ms** × 61 层 = **42.693 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.5255 ms** × 61 层 = **32.058 ms** |
| * MoE Communication | 15870.483 | 56.8% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **148.6696 ms** × 61 层 = **9068.847 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **111.5022 ms** × 61 层 = **6801.636 ms** |
| * MoE Compute | 1024.630 | 3.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **16.7972 ms** × 61 层 = **1024.630 ms** |
| **总计** | **27951.129** | **100%** | |

> 通信合计:15870.48 ms(56.8%)  — 计算合计:12080.65 ms(43.2%)  — 通信/计算 = 1.31×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=44788.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14191.432 | 31.7% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **211.8335 ms** × 61 层 = **12921.846 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **14.2137 ms** × 61 层 = **867.034 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **4.5687 ms** × 61 层 = **278.690 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **2.0305 ms** × 61 层 = **123.862 ms** |
| Logits + Other | 3.485 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 307.912 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 61 层 = **29.928 ms** |
| * GEMM | 477.608 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.6673 ms** × 61 层 = **40.704 ms** |
| * MoE Communication | 27206.542 | 60.7% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **254.8622 ms** × 61 层 = **15546.596 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **191.1467 ms** × 61 层 = **11659.947 ms** |
| * MoE Compute | 2601.103 | 5.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **42.6410 ms** × 61 层 = **2601.103 ms** |
| **总计** | **44788.081** | **100%** | |

> 通信合计:27206.54 ms(60.7%)  — 计算合计:17581.54 ms(39.3%)  — 通信/计算 = 1.55×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=32172.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18188.762 | 56.5% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **284.1669 ms** × 61 层 = **17334.183 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **9.5675 ms** × 61 层 = **583.615 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **3.0753 ms** × 61 层 = **187.590 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **1.3668 ms** × 61 层 = **83.374 ms** |
| Logits + Other | 1.465 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.2235 ms** × 1 层 = **1.224 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.2419 ms** × 1 层 = **0.242 ms** |
| * Elementwise / Norm | 129.641 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.9587 ms** × 61 层 = **58.483 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.9587 ms** × 61 层 = **58.483 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2078 ms** × 61 层 = **12.676 ms** |
| * GEMM | 348.690 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **2.3919 ms** × 61 层 = **145.904 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **1.2333 ms** × 61 层 = **75.232 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **1.1959 ms** × 61 层 = **72.952 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.8951 ms** × 61 层 = **54.603 ms** |
| * MoE Communication | 11753.226 | 36.5% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=400,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=400,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms** |
| * MoE Compute | 1750.844 | 5.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **28.7024 ms** × 61 层 = **1750.844 ms** |
| **总计** | **32172.629** | **100%** | |

> 通信合计:11753.23 ms(36.5%)  — 计算合计:20419.40 ms(63.5%)  — 通信/计算 = 0.58×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=18996.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11681.483 | 61.5% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **182.5198 ms** × 61 层 = **11133.705 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **6.1327 ms** × 61 层 = **374.092 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.9712 ms** × 61 层 = **120.244 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.8761 ms** × 61 层 = **53.442 ms** |
| Logits + Other | 1.035 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8637 ms** × 1 层 = **0.864 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1717 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 91.673 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 61 层 = **9.001 ms** |
| * GEMM | 223.579 | 1.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.5332 ms** × 61 层 = **93.523 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7905 ms** × 61 层 = **48.223 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.7666 ms** × 61 层 = **46.762 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.5749 ms** × 61 层 = **35.071 ms** |
| * MoE Communication | 5876.613 | 30.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **48.1690 ms** × 61 层 = **2938.307 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **48.1690 ms** × 61 层 = **2938.307 ms** |
| * MoE Compute | 1122.277 | 5.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **18.3980 ms** × 61 层 = **1122.277 ms** |
| **总计** | **18996.661** | **100%** | |

> 通信合计:5876.61 ms(30.9%)  — 计算合计:13120.05 ms(69.1%)  — 通信/计算 = 0.45×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=17992.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10780.743 | 59.9% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **168.4459 ms** × 61 层 = **10275.203 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **5.6598 ms** × 61 层 = **345.247 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **1.8192 ms** × 61 层 = **110.972 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.8085 ms** × 61 层 = **49.321 ms** |
| Logits + Other | 1.035 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8637 ms** × 1 层 = **0.864 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1717 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 91.673 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 61 层 = **9.001 ms** |
| * GEMM | 206.339 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.4149 ms** × 61 层 = **86.312 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7296 ms** × 61 层 = **44.504 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.7075 ms** × 61 层 = **43.156 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.5306 ms** × 61 层 = **32.367 ms** |
| * MoE Communication | 5876.613 | 32.7% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **48.1690 ms** × 61 层 = **2938.307 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **48.1690 ms** × 61 层 = **2938.307 ms** |
| * MoE Compute | 1035.740 | 5.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **16.9794 ms** × 61 层 = **1035.740 ms** |
| **总计** | **17992.143** | **100%** | |

> 通信合计:5876.61 ms(32.7%)  — 计算合计:12115.53 ms(67.3%)  — 通信/计算 = 0.49×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=9464.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7767.304 | 82.1% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **124.2757 ms** × 61 层 = **7580.816 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **2.0878 ms** × 61 层 = **127.358 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.6711 ms** × 61 层 = **40.936 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2983 ms** × 61 层 = **18.194 ms** |
| Logits + Other | 0.513 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 78.004 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 76.116 | 0.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.5220 ms** × 61 层 = **31.839 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2691 ms** × 61 层 = **16.417 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1957 ms** × 61 层 = **11.940 ms** |
| * MoE Communication | 1160.812 | 12.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 382.073 | 4.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **6.2635 ms** × 61 层 = **382.073 ms** |
| **总计** | **9464.824** | **100%** | |

> 通信合计:1160.81 ms(12.3%)  — 计算合计:8304.01 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=9266.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7708.694 | 83.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **124.2757 ms** × 61 层 = **7580.816 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.4317 ms** × 61 层 = **87.331 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.4602 ms** × 61 层 = **28.071 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2045 ms** × 61 层 = **12.476 ms** |
| Logits + Other | 0.513 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 78.004 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 55.946 | 0.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3579 ms** × 61 层 = **21.833 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1957 ms** × 61 层 = **11.940 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1845 ms** × 61 层 = **11.258 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1790 ms** × 61 层 = **10.916 ms** |
| * MoE Communication | 1160.812 | 12.5% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 261.993 | 2.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **4.2950 ms** × 61 层 = **261.993 ms** |
| **总计** | **9265.963** | **100%** | |

> 通信合计:1160.81 ms(12.5%)  — 计算合计:8105.15 ms(87.5%)  — 通信/计算 = 0.14×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=137143.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 120919.139 | 88.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1889.3261 ms** × 61 层 = **115248.894 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **63.4814 ms** × 61 层 = **3872.363 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **20.4047 ms** × 61 层 = **1244.688 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **9.0688 ms** × 61 层 = **553.195 ms** |
| Logits + Other | 0.999 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 1 层 = **0.283 ms** |
| * Elementwise / Norm | 151.681 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.1219 ms** × 61 层 = **68.436 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.1219 ms** × 61 层 = **68.436 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 61 层 = **14.809 ms** |
| * GEMM | 2132.825 | 1.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **15.8703 ms** × 61 层 = **968.091 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **8.1831 ms** × 61 层 = **499.172 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **2.9757 ms** × 61 层 = **181.517 ms** |
| * MoE Communication | 2321.625 | 1.7% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 11617.088 | 8.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **190.4441 ms** × 61 层 = **11617.088 ms** |
| **总计** | **137143.358** | **100%** | |

> 通信合计:2321.62 ms(1.7%)  — 计算合计:134821.73 ms(98.3%)  — 通信/计算 = 0.02×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=137143.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 120919.139 | 88.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1889.3261 ms** × 61 层 = **115248.894 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **63.4814 ms** × 61 层 = **3872.363 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **20.4047 ms** × 61 层 = **1244.688 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **9.0688 ms** × 61 层 = **553.195 ms** |
| Logits + Other | 0.999 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 1 层 = **0.283 ms** |
| * Elementwise / Norm | 151.681 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.1219 ms** × 61 层 = **68.436 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.1219 ms** × 61 层 = **68.436 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 61 层 = **14.809 ms** |
| * GEMM | 2132.825 | 1.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **15.8703 ms** × 61 层 = **968.091 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **8.1831 ms** × 61 层 = **499.172 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **2.9757 ms** × 61 层 = **181.517 ms** |
| * MoE Communication | 2321.625 | 1.7% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 11617.088 | 8.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **190.4441 ms** × 61 层 = **11617.088 ms** |
| **总计** | **137143.358** | **100%** | |

> 通信合计:2321.62 ms(1.7%)  — 计算合计:134821.73 ms(98.3%)  — 通信/计算 = 0.02×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=22661.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18095.078 | 79.9% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **282.7303 ms** × 61 层 = **17246.548 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **9.4997 ms** × 61 层 = **579.484 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **3.0535 ms** × 61 层 = **186.263 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **1.3571 ms** × 61 层 = **82.783 ms** |
| Logits + Other | 1.222 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 1 层 = **0.345 ms** |
| * Elementwise / Norm | 185.517 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3724 ms** × 61 层 = **83.717 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3724 ms** × 61 层 = **83.717 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 61 层 = **18.083 ms** |
| * GEMM | 319.169 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **2.3749 ms** × 61 层 = **144.871 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2246 ms** × 61 层 = **74.699 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.4453 ms** × 61 层 = **27.163 ms** |
| * MoE Communication | 2321.625 | 10.2% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 1738.452 | 7.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **28.4992 ms** × 61 层 = **1738.452 ms** |
| **总计** | **22661.063** | **100%** | |

> 通信合计:2321.62 ms(10.2%)  — 计算合计:20339.44 ms(89.8%)  — 通信/计算 = 0.11×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=25561.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18094.650 | 70.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **282.7303 ms** × 61 层 = **17246.548 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **9.4949 ms** × 61 层 = **579.191 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **3.0519 ms** × 61 层 = **186.169 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **1.3564 ms** × 61 层 = **82.742 ms** |
| Logits + Other | 1.222 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8765 ms** × 1 层 = **0.877 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 1 层 = **0.345 ms** |
| * Elementwise / Norm | 185.517 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3724 ms** × 61 层 = **83.717 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3724 ms** × 61 层 = **83.717 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2964 ms** × 61 层 = **18.083 ms** |
| * GEMM | 319.021 | 1.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **2.3737 ms** × 61 层 = **144.798 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2240 ms** × 61 层 = **74.661 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **1.1869 ms** × 61 层 = **72.399 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.4453 ms** × 61 层 = **27.163 ms** |
| * MoE Communication | 5223.656 | 20.4% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=200,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=200,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms** |
| * MoE Compute | 1737.574 | 6.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **28.4848 ms** × 61 层 = **1737.574 ms** |
| **总计** | **25561.640** | **100%** | |

> 通信合计:5223.66 ms(20.4%)  — 计算合计:20337.98 ms(79.6%)  — 通信/计算 = 0.26×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=46862.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41182.728 | 87.9% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **657.9300 ms** × 61 层 = **40133.732 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **11.7441 ms** × 61 层 = **716.387 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **3.7749 ms** × 61 层 = **230.267 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.6777 ms** × 61 层 = **102.341 ms** |
| Logits + Other | 2.555 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.8353 ms** × 1 层 = **1.835 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7198 ms** × 1 层 = **0.720 ms** |
| * Elementwise / Norm | 387.826 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.8702 ms** × 61 层 = **175.082 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.8702 ms** × 61 层 = **175.082 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6174 ms** × 61 层 = **37.661 ms** |
| * GEMM | 424.203 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.9360 ms** × 61 层 = **179.097 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.5139 ms** × 61 层 = **92.347 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.4680 ms** × 61 层 = **89.548 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.0362 ms** × 61 层 = **63.211 ms** |
| * MoE Communication | 2716.082 | 5.8% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 3,670,016,000B on bw=1.500e+11B/s  → 单次 **22.9376 ms** × 61 层 = **1399.194 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 3,670,016,000B on bw=1.500e+11B/s  → 单次 **21.5883 ms** × 61 层 = **1316.888 ms** |
| * MoE Compute | 2149.161 | 4.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=4  → 单次 **35.2322 ms** × 61 层 = **2149.161 ms** |
| **总计** | **46862.554** | **100%** | |

> 通信合计:2716.08 ms(5.8%)  — 计算合计:44146.47 ms(94.2%)  — 通信/计算 = 0.06×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=17928.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6990.574 | 39.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **111.8481 ms** × 61 层 = **6822.735 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.8790 ms** × 61 层 = **114.622 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.6040 ms** × 61 层 = **36.843 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2684 ms** × 61 层 = **16.375 ms** |
| Logits + Other | 0.513 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 78.004 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 68.505 | 0.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4698 ms** × 61 层 = **28.655 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2422 ms** × 61 层 = **14.775 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms** |
| * MoE Communication | 10447.312 | 58.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms** |
| * MoE Compute | 343.866 | 1.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **5.6371 ms** × 61 层 = **343.866 ms** |
| **总计** | **17928.774** | **100%** | |

> 通信合计:10447.31 ms(58.3%)  — 计算合计:7481.46 ms(41.7%)  — 通信/计算 = 1.40×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=22604.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18095.078 | 80.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **282.7303 ms** × 61 层 = **17246.548 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **9.4997 ms** × 61 层 = **579.484 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **3.0535 ms** × 61 层 = **186.263 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **1.3571 ms** × 61 层 = **82.783 ms** |
| Logits + Other | 0.854 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.6118 ms** × 1 层 = **0.612 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2419 ms** × 1 层 = **0.242 ms** |
| * Elementwise / Norm | 129.641 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.9587 ms** × 61 层 = **58.483 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.9587 ms** × 61 层 = **58.483 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2078 ms** × 61 层 = **12.676 ms** |
| * GEMM | 319.169 | 1.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **2.3749 ms** × 61 层 = **144.871 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **1.2246 ms** × 61 层 = **74.699 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.4453 ms** × 61 层 = **27.163 ms** |
| * MoE Communication | 2321.625 | 10.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 1738.452 | 7.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **28.4992 ms** × 61 层 = **1738.452 ms** |
| **总计** | **22604.819** | **100%** | |

> 通信合计:2321.62 ms(10.3%)  — 计算合计:20283.19 ms(89.7%)  — 通信/计算 = 0.11×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=145058.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 74878.798 | 51.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1169.9593 ms** × 61 层 = **71367.516 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **39.3106 ms** × 61 层 = **2397.949 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **12.6356 ms** × 61 层 = **770.769 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **5.6158 ms** × 61 层 = **342.564 ms** |
| Logits + Other | 4.729 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **3.3987 ms** × 1 层 = **3.399 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.3304 ms** × 1 层 = **1.330 ms** |
| * Elementwise / Norm | 717.728 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **5.3126 ms** × 61 层 = **324.070 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **5.3126 ms** × 61 层 = **324.070 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **1.1408 ms** × 61 层 = **69.587 ms** |
| * GEMM | 1320.745 | 0.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **9.8277 ms** × 61 层 = **599.487 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **5.0674 ms** × 61 层 = **309.111 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **4.9138 ms** × 61 层 = **299.744 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.8427 ms** × 61 层 = **112.404 ms** |
| * MoE Communication | 60942.655 | 42.0% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=25,000,000,000B/s  → 单次 **570.8914 ms** × 61 层 = **34824.374 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=25,000,000,000B/s  → 单次 **428.1685 ms** × 61 层 = **26118.281 ms** |
| * MoE Compute | 7193.846 | 5.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **117.9319 ms** × 61 层 = **7193.846 ms** |
| **总计** | **145058.500** | **100%** | |

> 通信合计:60942.65 ms(42.0%)  — 计算合计:84115.85 ms(58.0%)  — 通信/计算 = 0.72×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=99741.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 63779.818 | 63.9% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1020.5119 ms** × 61 层 = **62251.227 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **17.1134 ms** × 61 层 = **1043.916 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **5.5007 ms** × 61 层 = **335.544 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **2.4448 ms** × 61 层 = **149.131 ms** |
| Logits + Other | 3.041 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.1849 ms** × 1 层 = **2.185 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.8563 ms** × 1 层 = **0.856 ms** |
| * Elementwise / Norm | 461.593 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **3.4163 ms** × 61 层 = **208.396 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **3.4163 ms** × 61 层 = **208.396 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.7344 ms** × 61 层 = **44.800 ms** |
| * GEMM | 624.081 | 0.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **4.2783 ms** × 61 层 = **260.979 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **2.2060 ms** × 61 层 = **134.567 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **2.1392 ms** × 61 层 = **130.489 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.6073 ms** × 61 层 = **98.046 ms** |
| * MoE Communication | 31740.966 | 31.8% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **297.3393 ms** × 61 层 = **18137.695 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **223.0044 ms** × 61 层 = **13603.271 ms** |
| * MoE Compute | 3131.747 | 3.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **51.3401 ms** × 61 层 = **3131.747 ms** |
| **总计** | **99741.246** | **100%** | |

> 通信合计:31740.97 ms(31.8%)  — 计算合计:68000.28 ms(68.2%)  — 通信/计算 = 0.47×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=9201.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6944.469 | 75.5% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **111.1103 ms** × 61 层 = **6777.730 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.8667 ms** × 61 层 = **113.870 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.6000 ms** × 61 层 = **36.601 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2667 ms** × 61 层 = **16.267 ms** |
| Logits + Other | 0.513 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 78.004 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 68.055 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4667 ms** × 61 层 = **28.468 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2406 ms** × 61 层 = **14.679 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2333 ms** × 61 层 = **14.234 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1750 ms** × 61 层 = **10.675 ms** |
| * MoE Communication | 1768.611 | 19.2% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **14.9361 ms** × 61 层 = **911.103 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **14.0575 ms** × 61 层 = **857.509 ms** |
| * MoE Compute | 341.611 | 3.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **5.6002 ms** × 61 层 = **341.611 ms** |
| **总计** | **9201.264** | **100%** | |

> 通信合计:1768.61 ms(19.2%)  — 计算合计:7432.65 ms(80.8%)  — 通信/计算 = 0.24×

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TTFT=17739.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6935.220 | 39.1% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **111.8481 ms** × 61 层 = **6822.735 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.2527 ms** × 61 层 = **76.415 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.4027 ms** × 61 层 = **24.562 ms**<br>`context_kv_b_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.1887 ms** × 61 层 = **11.509 ms** |
| Logits + Other | 0.513 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 78.004 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 49.252 | 0.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3132 ms** × 61 层 = **19.104 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1615 ms** × 61 层 = **9.850 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 10447.312 | 58.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms** |
| * MoE Compute | 229.244 | 1.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **3.7581 ms** × 61 层 = **229.244 ms** |
| **总计** | **17739.546** | **100%** | |

> 通信合计:10447.31 ms(58.9%)  — 计算合计:7292.23 ms(41.1%)  — 通信/计算 = 1.43×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=115416.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 54226.555 | 47.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **847.3341 ms** × 61 层 = **51687.383 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **28.4274 ms** × 61 层 = **1734.069 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **9.1374 ms** × 61 层 = **557.379 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **4.0611 ms** × 61 层 = **247.724 ms** |
| Logits + Other | 4.054 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 1 层 = **1.141 ms** |
| * Elementwise / Norm | 615.274 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **4.5541 ms** × 61 层 = **277.801 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **4.5541 ms** × 61 层 = **277.801 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 61 层 = **59.673 ms** |
| * GEMM | 955.216 | 0.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **7.1068 ms** × 61 层 = **433.517 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **3.6645 ms** × 61 层 = **223.532 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.3346 ms** × 61 层 = **81.408 ms** |
| * MoE Communication | 54413.084 | 47.1% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **509.7244 ms** × 61 层 = **31093.191 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **382.2933 ms** × 61 层 = **23319.893 ms** |
| * MoE Compute | 5202.206 | 4.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **85.2821 ms** × 61 层 = **5202.206 ms** |
| **总计** | **115416.389** | **100%** | |

> 通信合计:54413.08 ms(47.1%)  — 计算合计:61003.30 ms(52.9%)  — 通信/计算 = 0.89×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=56533.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42111.890 | 74.5% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **673.7838 ms** × 61 层 = **41100.810 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **11.3196 ms** × 61 层 = **690.494 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **3.6384 ms** × 61 层 = **221.944 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.6171 ms** × 61 层 = **98.642 ms** |
| Logits + Other | 1.204 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8637 ms** × 1 层 = **0.864 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 1 层 = **0.340 ms** |
| * Elementwise / Norm | 182.797 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3523 ms** × 61 层 = **82.489 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3523 ms** × 61 层 = **82.489 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 61 层 = **17.820 ms** |
| * GEMM | 412.678 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.8299 ms** × 61 层 = **172.623 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.4592 ms** × 61 层 = **89.009 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.4149 ms** × 61 层 = **86.312 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.0612 ms** × 61 层 = **64.734 ms** |
| * MoE Communication | 11753.226 | 20.8% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms** |
| * MoE Compute | 2071.481 | 3.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **33.9587 ms** × 61 层 = **2071.481 ms** |
| **总计** | **56533.276** | **100%** | |

> 通信合计:11753.23 ms(20.8%)  — 计算合计:44780.05 ms(79.2%)  — 通信/计算 = 0.26×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=100422.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 88157.796 | 87.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1377.4397 ms** × 61 层 = **84023.824 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **46.2820 ms** × 61 层 = **2823.200 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **14.8763 ms** × 61 层 = **907.457 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **6.6117 ms** × 61 层 = **403.314 ms** |
| Logits + Other | 0.773 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.5540 ms** × 1 层 = **0.554 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2194 ms** × 1 层 = **0.219 ms** |
| * Elementwise / Norm | 117.463 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.8686 ms** × 61 层 = **52.983 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.8686 ms** × 61 层 = **52.983 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.1885 ms** × 61 层 = **11.497 ms** |
| * GEMM | 1554.966 | 1.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **11.5705 ms** × 61 层 = **705.800 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **5.9660 ms** × 61 层 = **363.928 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **5.7852 ms** × 61 层 = **352.900 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **2.1695 ms** × 61 层 = **132.338 ms** |
| * MoE Communication | 2121.939 | 2.1% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 7,340,032,000B on bw=4.480e+11B/s  → 单次 **17.9200 ms** × 61 层 = **1093.120 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 7,340,032,000B on bw=4.480e+11B/s  → 单次 **16.8659 ms** × 61 层 = **1028.819 ms** |
| * MoE Compute | 8469.601 | 8.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **138.8459 ms** × 61 层 = **8469.601 ms** |
| **总计** | **100422.538** | **100%** | |

> 通信合计:2121.94 ms(2.1%)  — 计算合计:98300.60 ms(97.9%)  — 通信/计算 = 0.02×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=76254.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41708.674 | 54.7% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **667.3515 ms** × 61 层 = **40708.440 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **11.1981 ms** × 61 层 = **683.087 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **3.5994 ms** × 61 层 = **219.564 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.5997 ms** × 61 层 = **97.584 ms** |
| Logits + Other | 2.272 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.6314 ms** × 1 层 = **1.631 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.6402 ms** × 1 层 = **0.640 ms** |
| * Elementwise / Norm | 344.795 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.5516 ms** × 61 层 = **155.649 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.5516 ms** × 61 层 = **155.649 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.5491 ms** × 61 层 = **33.497 ms** |
| * GEMM | 408.327 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.7995 ms** × 61 层 = **170.772 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.4435 ms** × 61 层 = **88.054 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.3998 ms** × 61 层 = **85.386 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.0511 ms** × 61 层 = **64.116 ms** |
| * MoE Communication | 31740.966 | 41.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **297.3393 ms** × 61 层 = **18137.695 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **223.0044 ms** × 61 层 = **13603.271 ms** |
| * MoE Compute | 2049.260 | 2.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **33.5944 ms** × 61 层 = **2049.260 ms** |
| **总计** | **76254.294** | **100%** | |

> 通信合计:31740.97 ms(41.6%)  — 计算合计:44513.33 ms(58.4%)  — 通信/计算 = 0.71×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=71483.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37285.428 | 52.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **597.4792 ms** × 61 层 = **36446.231 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **9.3952 ms** × 61 层 = **573.110 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **3.0199 ms** × 61 层 = **184.214 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.3422 ms** × 61 层 = **81.873 ms** |
| Logits + Other | 2.560 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.8387 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7211 ms** × 1 层 = **0.721 ms** |
| * Elementwise / Norm | 388.553 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.8756 ms** × 61 层 = **175.411 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **2.8756 ms** × 61 层 = **175.411 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.6186 ms** × 61 层 = **37.732 ms** |
| * GEMM | 346.196 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **2.3488 ms** × 61 层 = **143.277 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.2111 ms** × 61 层 = **73.877 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.9410 ms** × 61 层 = **57.403 ms** |
| * MoE Communication | 31740.966 | 44.4% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **297.3393 ms** × 61 层 = **18137.695 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **223.0044 ms** × 61 层 = **13603.271 ms** |
| * MoE Compute | 1719.329 | 2.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **28.1857 ms** × 61 层 = **1719.329 ms** |
| **总计** | **71483.032** | **100%** | |

> 通信合计:31740.97 ms(44.4%)  — 计算合计:39742.07 ms(55.6%)  — 通信/计算 = 0.80×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=115416.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 54226.555 | 47.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **847.3341 ms** × 61 层 = **51687.383 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **28.4274 ms** × 61 层 = **1734.069 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **9.1374 ms** × 61 层 = **557.379 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **4.0611 ms** × 61 层 = **247.724 ms** |
| Logits + Other | 4.054 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **2.9131 ms** × 1 层 = **2.913 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 1 层 = **1.141 ms** |
| * Elementwise / Norm | 615.274 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **4.5541 ms** × 61 层 = **277.801 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **4.5541 ms** × 61 层 = **277.801 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 786,432,000B  → 单次 **0.9782 ms** × 61 层 = **59.673 ms** |
| * GEMM | 955.216 | 0.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **7.1068 ms** × 61 层 = **433.517 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **3.6645 ms** × 61 层 = **223.532 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.3346 ms** × 61 层 = **81.408 ms** |
| * MoE Communication | 54413.084 | 47.1% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **509.7244 ms** × 61 层 = **31093.191 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **382.2933 ms** × 61 层 = **23319.893 ms** |
| * MoE Compute | 5202.206 | 4.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **85.2821 ms** × 61 层 = **5202.206 ms** |
| **总计** | **115416.389** | **100%** | |

> 通信合计:54413.08 ms(47.1%)  — 计算合计:61003.30 ms(52.9%)  — 通信/计算 = 0.89×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=60259.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45630.377 | 75.7% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **730.0790 ms** × 61 层 = **44534.821 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **12.2653 ms** × 61 层 = **748.185 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **3.9424 ms** × 61 层 = **240.488 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **1.7522 ms** × 61 层 = **106.884 ms** |
| Logits + Other | 1.204 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.8637 ms** × 1 层 = **0.864 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 1 层 = **0.340 ms** |
| * Elementwise / Norm | 182.797 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3523 ms** × 61 层 = **82.489 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.3523 ms** × 61 层 = **82.489 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 61 层 = **17.820 ms** |
| * GEMM | 447.157 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **3.0663 ms** × 61 层 = **187.046 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **1.5811 ms** × 61 层 = **96.446 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **1.5332 ms** × 61 层 = **93.523 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.1499 ms** × 61 层 = **70.142 ms** |
| * MoE Communication | 11753.226 | 19.5% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms** |
| * MoE Compute | 2244.555 | 3.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **36.7960 ms** × 61 层 = **2244.555 ms** |
| **总计** | **60259.317** | **100%** | |

> 通信合计:11753.23 ms(19.5%)  — 计算合计:48506.09 ms(80.5%)  — 通信/计算 = 0.24×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=99011.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 71045.890 | 71.8% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1136.6678 ms** × 61 层 = **69336.733 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **19.1349 ms** × 61 层 = **1167.230 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **6.1505 ms** × 61 层 = **375.181 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **2.7336 ms** × 61 层 = **166.747 ms** |
| Logits + Other | 1.704 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **1.2235 ms** × 1 层 = **1.224 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.4809 ms** × 1 层 = **0.481 ms** |
| * Elementwise / Norm | 258.734 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.9145 ms** × 61 层 = **116.782 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.9145 ms** × 61 层 = **116.782 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.4126 ms** × 61 层 = **25.169 ms** |
| * GEMM | 697.380 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **4.7837 ms** × 61 层 = **291.807 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **2.4666 ms** × 61 层 = **150.463 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **2.3919 ms** × 61 层 = **145.904 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.7903 ms** × 61 层 = **109.205 ms** |
| * MoE Communication | 23506.452 | 23.7% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=400,000,000,000B/s  → 单次 **192.6758 ms** × 61 层 = **11753.226 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=400,000,000,000B/s  → 单次 **192.6758 ms** × 61 层 = **11753.226 ms** |
| * MoE Compute | 3501.689 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **57.4047 ms** × 61 层 = **3501.689 ms** |
| **总计** | **99011.849** | **100%** | |

> 通信合计:23506.45 ms(23.7%)  — 计算合计:75505.40 ms(76.3%)  — 通信/计算 = 0.31×

## 通信 vs 计算汇总


**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2285.35 | 55.3% | 1845.70 | 44.7% | 1.24× |
| 32000 | 870.61 | 24.4% | 2693.27 | 75.6% | 0.32× |
| 64000 | 870.61 | 14.9% | 4967.52 | 85.1% | 0.18× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 8.0% | 1249.27 | 92.0% | 0.09× |
| 32000 | 870.61 | 3.4% | 25116.54 | 96.6% | 0.03× |
| 64000 | 1741.22 | 2.0% | 84807.17 | 98.0% | 0.02× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 8.0% | 1249.27 | 92.0% | 0.09× |
| 32000 | 870.61 | 3.4% | 25116.54 | 96.6% | 0.03× |
| 64000 | 1741.22 | 2.0% | 84807.17 | 98.0% | 0.02× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 244.86 | 55.6% | 195.62 | 44.4% | 1.25× |
| 32000 | 1958.87 | 33.9% | 3823.69 | 66.1% | 0.51× |
| 64000 | 3917.74 | 23.4% | 12820.64 | 76.6% | 0.31× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1958.87 | 70.8% | 807.21 | 29.2% | 2.43× |
| 32000 | 15670.97 | 49.8% | 15805.60 | 50.2% | 0.99× |
| 64000 | 31341.94 | 37.2% | 53018.73 | 62.8% | 0.59× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 437.25 | 10.7% | 3643.30 | 89.3% | 0.12× |
| 32000 | 874.50 | 4.6% | 18314.28 | 95.4% | 0.05× |
| 64000 | 1748.99 | 2.8% | 61835.27 | 97.2% | 0.03× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2040.49 | 80.3% | 501.66 | 19.7% | 4.07× |
| 32000 | 8161.96 | 54.6% | 6785.78 | 45.4% | 1.20× |
| 64000 | 16323.93 | 40.0% | 24503.97 | 60.0% | 0.67× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4407.46 | 90.9% | 440.22 | 9.1% | 10.01× |
| 32000 | 3917.74 | 75.3% | 1286.83 | 24.7% | 3.04× |
| 64000 | 7835.48 | 62.9% | 4620.18 | 37.1% | 1.70× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 139.92 | 32.1% | 296.05 | 67.9% | 0.47× |
| 32000 | 1119.35 | 12.8% | 7625.67 | 87.2% | 0.15× |
| 64000 | 2238.71 | 7.6% | 27289.99 | 92.4% | 0.08× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1020.25 | 70.1% | 434.97 | 29.9% | 2.35× |
| 32000 | 8161.96 | 41.2% | 11637.96 | 58.8% | 0.70× |
| 64000 | 16323.93 | 28.0% | 41949.54 | 72.0% | 0.39× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1748.99 | 74.8% | 589.10 | 25.2% | 2.97× |
| 32000 | 13991.94 | 54.9% | 11480.42 | 45.1% | 1.22× |
| 64000 | 27983.87 | 42.1% | 38464.73 | 57.9% | 0.73× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3305.59 | 70.0% | 1413.54 | 30.0% | 2.34× |
| 32000 | 8814.92 | 40.7% | 12868.24 | 59.3% | 0.69× |
| 64000 | 17629.84 | 27.5% | 46536.53 | 72.5% | 0.38× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1020.25 | 78.1% | 286.85 | 21.9% | 3.56× |
| 32000 | 8161.96 | 51.7% | 7628.65 | 48.3% | 1.07× |
| 64000 | 16323.93 | 37.3% | 27468.53 | 62.7% | 0.59× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3305.59 | 66.3% | 1682.02 | 33.7% | 1.97× |
| 32000 | 4407.46 | 36.6% | 7636.94 | 63.4% | 0.58× |
| 64000 | 8814.92 | 24.2% | 27603.44 | 75.8% | 0.32× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 35.7% | 195.70 | 64.3% | 0.56× |
| 32000 | 870.61 | 18.5% | 3824.27 | 81.5% | 0.23× |
| 64000 | 1741.22 | 12.0% | 12821.80 | 88.0% | 0.14× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2754.66 | 64.5% | 1515.05 | 35.5% | 1.82× |
| 32000 | 4407.46 | 34.8% | 8268.86 | 65.2% | 0.53× |
| 64000 | 8814.92 | 22.8% | 29897.47 | 77.2% | 0.29× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3188.86 | 65.2% | 1700.79 | 34.8% | 1.87× |
| 32000 | 1457.76 | 36.3% | 2556.82 | 63.7% | 0.57× |
| 64000 | 1457.76 | 24.1% | 4590.13 | 75.9% | 0.32× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4407.46 | 92.5% | 355.10 | 7.5% | 12.41× |
| 32000 | 3917.74 | 76.4% | 1211.17 | 23.6% | 3.23× |
| 64000 | 7835.48 | 63.7% | 4468.80 | 36.3% | 1.75× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1088.26 | 50.2% | 1077.92 | 49.8% | 1.01× |
| 32000 | 870.61 | 23.4% | 2852.36 | 76.6% | 0.31× |
| 64000 | 870.61 | 14.5% | 5126.60 | 85.5% | 0.17× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1748.99 | 74.8% | 589.10 | 25.2% | 2.97× |
| 32000 | 13991.94 | 54.9% | 11480.42 | 45.1% | 1.22× |
| 64000 | 27983.87 | 42.1% | 38464.73 | 57.9% | 0.73× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 36.1% | 192.69 | 63.9% | 0.56× |
| 32000 | 870.61 | 18.6% | 3801.66 | 81.4% | 0.23× |
| 64000 | 1741.22 | 12.0% | 12776.80 | 88.0% | 0.14× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 8.0% | 1674.68 | 92.0% | 0.09× |
| 32000 | 1160.81 | 2.9% | 38599.28 | 97.1% | 0.03× |
| 64000 | 2321.62 | 1.7% | 134821.73 | 98.3% | 0.02× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1451.02 | 49.2% | 1496.02 | 50.8% | 0.97× |
| 32000 | 580.41 | 20.5% | 2257.26 | 79.5% | 0.26× |
| 64000 | 1160.81 | 12.3% | 8304.01 | 87.7% | 0.14× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 8.0% | 1674.68 | 92.0% | 0.09× |
| 32000 | 1160.81 | 2.9% | 38599.28 | 97.1% | 0.03× |
| 64000 | 2321.62 | 1.7% | 134821.73 | 98.3% | 0.02× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2684.38 | 53.8% | 2306.98 | 46.2% | 1.16× |
| 32000 | 580.41 | 21.2% | 2157.83 | 78.8% | 0.27× |
| 64000 | 1160.81 | 12.5% | 8105.15 | 87.5% | 0.14× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3917.74 | 90.6% | 407.51 | 9.4% | 9.61× |
| 32000 | 5223.66 | 72.0% | 2035.51 | 28.0% | 2.57× |
| 64000 | 10447.31 | 58.3% | 7481.46 | 41.7% | 1.40× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4570.70 | 92.1% | 392.53 | 7.9% | 11.64× |
| 32000 | 5223.66 | 72.9% | 1940.94 | 27.1% | 2.69× |
| 64000 | 10447.31 | 58.9% | 7292.23 | 41.1% | 1.43× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 35.6% | 262.32 | 64.4% | 0.55× |
| 32000 | 1160.81 | 16.5% | 5858.80 | 83.5% | 0.20× |
| 64000 | 2321.62 | 10.2% | 20339.44 | 89.8% | 0.11× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 35.9% | 258.56 | 64.1% | 0.56× |
| 32000 | 1160.81 | 16.6% | 5830.54 | 83.4% | 0.20× |
| 64000 | 2321.62 | 10.3% | 20283.19 | 89.7% | 0.11× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 326.48 | 55.5% | 262.23 | 44.5% | 1.25× |
| 32000 | 2611.83 | 30.8% | 5858.07 | 69.2% | 0.45× |
| 64000 | 5223.66 | 20.4% | 20337.98 | 79.6% | 0.26× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3808.92 | 77.9% | 1079.25 | 22.1% | 3.53× |
| 32000 | 30471.33 | 55.7% | 24218.02 | 44.3% | 1.26× |
| 64000 | 60942.65 | 42.0% | 84115.85 | 58.0% | 0.72× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3967.62 | 85.0% | 698.81 | 15.0% | 5.68× |
| 32000 | 15870.48 | 59.6% | 10760.67 | 40.4% | 1.47× |
| 64000 | 31740.97 | 44.4% | 39742.07 | 55.6% | 0.80× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 397.86 | 9.8% | 3662.45 | 90.2% | 0.11× |
| 32000 | 1060.97 | 3.6% | 28144.90 | 96.4% | 0.04× |
| 64000 | 2121.94 | 2.1% | 98300.60 | 97.9% | 0.02× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2938.31 | 65.3% | 1563.07 | 34.7% | 1.88× |
| 32000 | 5876.61 | 32.7% | 12115.53 | 67.3% | 0.49× |
| 64000 | 11753.23 | 20.8% | 44780.05 | 79.2% | 0.26× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1983.81 | 83.3% | 398.87 | 16.7% | 4.97× |
| 32000 | 15870.48 | 56.8% | 12080.65 | 43.2% | 1.31× |
| 64000 | 31740.97 | 41.6% | 44513.33 | 58.4% | 0.71× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 169.76 | 29.3% | 409.81 | 70.7% | 0.41× |
| 32000 | 1358.04 | 10.1% | 12041.00 | 89.9% | 0.11× |
| 64000 | 2716.08 | 5.8% | 44146.47 | 94.2% | 0.06× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1983.81 | 76.6% | 605.05 | 23.4% | 3.28× |
| 32000 | 15870.48 | 46.3% | 18438.70 | 53.7% | 0.86× |
| 64000 | 31740.97 | 31.8% | 68000.28 | 68.2% | 0.47× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3095.07 | 62.1% | 1886.74 | 37.9% | 1.64× |
| 32000 | 884.31 | 30.4% | 2022.35 | 69.6% | 0.44× |
| 64000 | 1768.61 | 19.2% | 7432.65 | 80.8% | 0.24× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3400.82 | 81.2% | 787.40 | 18.8% | 4.32× |
| 32000 | 27206.54 | 60.7% | 17581.54 | 39.3% | 1.55× |
| 64000 | 54413.08 | 47.1% | 61003.30 | 52.9% | 0.89× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2938.31 | 69.1% | 1314.33 | 30.9% | 2.24× |
| 32000 | 11753.23 | 36.5% | 20419.40 | 63.5% | 0.58× |
| 64000 | 23506.45 | 23.7% | 75505.40 | 76.3% | 0.31× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3400.82 | 81.2% | 787.40 | 18.8% | 4.32× |
| 32000 | 27206.54 | 60.7% | 17581.54 | 39.3% | 1.55× |
| 64000 | 54413.08 | 47.1% | 61003.30 | 52.9% | 0.89× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2938.31 | 63.5% | 1689.74 | 36.5% | 1.74× |
| 32000 | 5876.61 | 30.9% | 13120.05 | 69.1% | 0.45× |
| 64000 | 11753.23 | 19.5% | 48506.09 | 80.5% | 0.24× |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | h20 | h20_96gb | h800_sxm | l20 | mi308x | rtx_pro_6000 | gb200 | ascend_950pr | rtx_pro_5000 | rtx4090_48gb | ppu_m530 | rtx5090 | ppu_m890p | h100_sxm | ppu_m890l | mi355x | gb300 | b200_sxm | rtx4090 | h200_sxm | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 141 GiB | 96 GiB | 80 GiB | 48 GiB | 192 GiB | 96 GiB | 185 GiB | 128 GiB | 72 GiB | 48 GiB | 64 GiB | 32 GiB | 144 GiB | 80 GiB | 96 GiB | 288 GiB | 278 GiB | 180 GiB | 24 GiB | 141 GiB | h20=0.49×, h20_96gb=0.33×, h800_sxm=0.28×, l20=0.17×, mi308x=0.67×, rtx_pro_6000=0.33×, gb200=0.64×, ascend_950pr=0.44×, rtx_pro_5000=0.25×, rtx4090_48gb=0.17×, ppu_m530=0.22×, rtx5090=0.11×, ppu_m890p=0.50×, h100_sxm=0.28×, ppu_m890l=0.33×, mi355x=1.00×, gb300=0.96×, b200_sxm=0.62×, rtx4090=0.08×, h200_sxm=0.49× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 3.4 TB/s | 0.9 TB/s | 5.3 TB/s | 1.6 TB/s | 8.0 TB/s | 1.6 TB/s | 1.3 TB/s | 1.0 TB/s | 2.4 TB/s | 1.8 TB/s | 3.4 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 4.8 TB/s | h20=0.51×, h20_96gb=0.51×, h800_sxm=0.42×, l20=0.11×, mi308x=0.66×, rtx_pro_6000=0.20×, gb200=1.00×, ascend_950pr=0.20×, rtx_pro_5000=0.17×, rtx4090_48gb=0.13×, ppu_m530=0.30×, rtx5090=0.23×, ppu_m890p=0.42×, h100_sxm=0.42×, ppu_m890l=0.42×, mi355x=1.00×, gb300=1.00×, b200_sxm=1.00×, rtx4090=0.13×, h200_sxm=0.60× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 239 TFLOPS | 203 TFLOPS | 468 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 274 TFLOPS | 330 TFLOPS | 246 TFLOPS | 419 TFLOPS | 415 TFLOPS | 989 TFLOPS | 383 TFLOPS | 2517 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 989 TFLOPS | h20=0.07×, h20_96gb=0.07×, h800_sxm=0.44×, l20=0.11×, mi308x=0.09×, rtx_pro_6000=0.21×, gb200=1.11×, ascend_950pr=0.19×, rtx_pro_5000=0.12×, rtx4090_48gb=0.15×, ppu_m530=0.11×, rtx5090=0.19×, ppu_m890p=0.18×, h100_sxm=0.44×, ppu_m890l=0.17×, mi355x=1.12×, gb300=1.11×, b200_sxm=1.00×, rtx4090=0.15×, h200_sxm=0.44× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 478 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 549 TFLOPS | 661 TFLOPS | 491 TFLOPS | 838 TFLOPS | 830 TFLOPS | 1978 TFLOPS | 766 TFLOPS | 5033 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 1978 TFLOPS | h20=0.07×, h20_96gb=0.07×, h800_sxm=0.44×, l20=0.11×, mi308x=0.09×, rtx_pro_6000=0.22×, gb200=1.11×, ascend_950pr=0.18×, rtx_pro_5000=0.12×, rtx4090_48gb=0.15×, ppu_m530=0.11×, rtx5090=0.19×, ppu_m890p=0.18×, h100_sxm=0.44×, ppu_m890l=0.17×, mi355x=1.12×, gb300=1.11×, b200_sxm=1.00×, rtx4090=0.15×, h200_sxm=0.44× |
| FP4 TFLOPS | 13125 TFLOPS | — | — | — | — | — | 2000 TFLOPS | 10000 TFLOPS | 1600 TFLOPS | 1098 TFLOPS | — | 982 TFLOPS | 1678 TFLOPS | 1660 TFLOPS | — | 1532 TFLOPS | 10066 TFLOPS | 15000 TFLOPS | 9000 TFLOPS | — | — | h20=—, h20_96gb=—, h800_sxm=—, l20=—, mi308x=—, rtx_pro_6000=0.15×, gb200=0.76×, ascend_950pr=0.12×, rtx_pro_5000=0.08×, rtx4090_48gb=—, ppu_m530=0.07×, rtx5090=0.13×, ppu_m890p=0.13×, h100_sxm=—, ppu_m890l=0.12×, mi355x=0.77×, gb300=1.14×, b200_sxm=0.69×, rtx4090=—, h200_sxm=— |
| TDP | 1400 W | 400 W | 500 W | 700 W | 275 W | 650 W | 600 W | 1200 W | 600 W | 250 W | 450 W | 450 W | 575 W | 1000 W | 700 W | 850 W | 750 W | 1400 W | 1000 W | 450 W | 700 W | h20=0.29×, h20_96gb=0.36×, h800_sxm=0.50×, l20=0.20×, mi308x=0.46×, rtx_pro_6000=0.43×, gb200=0.86×, ascend_950pr=0.43×, rtx_pro_5000=0.18×, rtx4090_48gb=0.32×, ppu_m530=0.32×, rtx5090=0.41×, ppu_m890p=0.71×, h100_sxm=0.50×, ppu_m890l=0.61×, mi355x=0.54×, gb300=1.00×, b200_sxm=0.71×, rtx4090=0.32×, h200_sxm=0.50× |
| SM 架构版本 | 103 | 90 | 90 | 90 | 89 | 0 | 100 | 100 | 0 | 100 | 89 | 0 | 100 | 0 | 90 | 0 | 0 | 103 | 100 | 89 | 90 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 64 | 8 | 64 | 8 | 64 | 8 | 4 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 25 GB/s | 448 GB/s | 48 GB/s | 900 GB/s | 150 GB/s | 48 GB/s | 28 GB/s | 400 GB/s | 48 GB/s | 800 GB/s | 450 GB/s | 800 GB/s | 538 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | h20=0.50×, h20_96gb=0.50×, h800_sxm=0.22×, l20=0.03×, mi308x=0.50×, rtx_pro_6000=0.05×, gb200=1.00×, ascend_950pr=0.17×, rtx_pro_5000=0.05×, rtx4090_48gb=0.03×, ppu_m530=0.44×, rtx5090=0.05×, ppu_m890p=0.89×, h100_sxm=0.50×, ppu_m890l=0.89×, mi355x=0.60×, gb300=1.00×, b200_sxm=1.00×, rtx4090=0.03×, h200_sxm=0.50× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | h20=0.50×, h20_96gb=0.50×, h800_sxm=0.50×, l20=0.50×, mi308x=0.50×, rtx_pro_6000=0.50×, gb200=9.00×, ascend_950pr=0.50×, rtx_pro_5000=0.50×, rtx4090_48gb=0.50×, ppu_m530=4.00×, rtx5090=0.50×, ppu_m890p=8.00×, h100_sxm=0.50×, ppu_m890l=8.00×, mi355x=0.50×, gb300=9.00×, b200_sxm=1.00×, rtx4090=0.50×, h200_sxm=0.50× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | pcie | nvswitch | fullmesh | pcie | pcie | icn_switch | pcie | icn_switch | nvswitch | icn_switch | fullmesh | nvswitch | nvswitch | pcie | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | h20=0.50×, h20_96gb=0.50×, h800_sxm=0.50×, l20=0.25×, mi308x=0.50×, rtx_pro_6000=0.50×, gb200=0.50×, ascend_950pr=0.50×, rtx_pro_5000=0.50×, rtx4090_48gb=0.25×, ppu_m530=1.00×, rtx5090=0.50×, ppu_m890p=1.00×, h100_sxm=0.50×, ppu_m890l=1.00×, mi355x=0.50×, gb300=0.50×, b200_sxm=1.00×, rtx4090=0.25×, h200_sxm=0.50× |

## 端到端对比

| 指标 | b300_sxm | h20 | h20_96gb | h800_sxm | l20 | mi308x | rtx_pro_6000 | gb200 | ascend_950pr | rtx_pro_5000 | rtx4090_48gb | ppu_m530 | rtx5090 | ppu_m890p | h100_sxm | ppu_m890l | mi355x | gb300 | b200_sxm | rtx4090 | h200_sxm | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **42** | **1** | **1** | **1** | **1** | **4** | **2** | **9** | **1** | **1** | **1** | **3** | **1** | **6** | **1** | **5** | **35** | **9** | **20** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 336 | 8 | 8 | 8 | 8 | 32 | 16 | 576 | 4 | 8 | 8 | 192 | 8 | 384 | 8 | 320 | 280 | 576 | 160 | 8 | 8 | — |
| TTFT | 4131.054 ms | 1358.092 ms | 1358.092 ms | 440.482 ms | 2766.077 ms | 4080.549 ms | 2542.148 ms | 4847.685 ms | 435.969 ms | 1455.210 ms | 2338.088 ms | 4719.131 ms | 1307.096 ms | 4987.614 ms | 304.522 ms | 4269.710 ms | 4889.647 ms | 4762.563 ms | 2166.183 ms | 2338.088 ms | 301.511 ms | h20=0.33×, h20_96gb=0.33×, h800_sxm=0.11×, l20=0.67×, mi308x=0.99×, rtx_pro_6000=0.62×, gb200=1.17×, ascend_950pr=0.11×, rtx_pro_5000=0.35×, rtx4090_48gb=0.57×, ppu_m530=1.14×, rtx5090=0.32×, ppu_m890p=1.21×, h100_sxm=0.07×, ppu_m890l=1.03×, mi355x=1.18×, gb300=1.15×, b200_sxm=0.52×, rtx4090=0.57×, h200_sxm=0.07×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, h20_96gb=—, h800_sxm=—, l20=—, mi308x=—, rtx_pro_6000=—, gb200=—, ascend_950pr=—, rtx_pro_5000=—, rtx4090_48gb=—, ppu_m530=—, rtx5090=—, ppu_m890p=—, h100_sxm=—, ppu_m890l=—, mi355x=—, gb300=—, b200_sxm=—, rtx4090=—, h200_sxm=—  (越低越好) |
| tokens/s/gpu | 10.167 | 0.736 | 0.736 | 2.270 | 0.362 | 0.980 | 0.787 | 1.857 | 2.294 | 0.687 | 0.428 | 0.636 | 0.765 | 1.203 | 3.284 | 1.171 | 7.158 | 1.890 | 9.233 | 0.428 | 3.317 | h20=0.07×, h20_96gb=0.07×, h800_sxm=0.22×, l20=0.04×, mi308x=0.10×, rtx_pro_6000=0.08×, gb200=0.18×, ascend_950pr=0.23×, rtx_pro_5000=0.07×, rtx4090_48gb=0.04×, ppu_m530=0.06×, rtx5090=0.08×, ppu_m890p=0.12×, h100_sxm=0.32×, ppu_m890l=0.12×, mi355x=0.70×, gb300=0.19×, b200_sxm=0.91×, rtx4090=0.04×, h200_sxm=0.33×  (越高越好) |
| Σ sol_math(SDK 口径) | 1682.496 ms | 1241.138 ms | 1241.138 ms | 185.659 ms | 768.571 ms | 3619.478 ms | 461.324 ms | 405.020 ms | 275.187 ms | 410.131 ms | 555.979 ms | 1373.786 ms | 268.307 ms | 1626.586 ms | 185.732 ms | 1468.740 ms | 1564.727 ms | 319.600 ms | 1000.049 ms | 555.979 ms | 185.732 ms | h20=0.74×, h20_96gb=0.74×, h800_sxm=0.11×, l20=0.46×, mi308x=2.15×, rtx_pro_6000=0.27×, gb200=0.24×, ascend_950pr=0.16×, rtx_pro_5000=0.24×, rtx4090_48gb=0.33×, ppu_m530=0.82×, rtx5090=0.16×, ppu_m890p=0.97×, h100_sxm=0.11×, ppu_m890l=0.87×, mi355x=0.93×, gb300=0.19×, b200_sxm=0.59×, rtx4090=0.33×, h200_sxm=0.11×  (越低越好) |
| Σ sol_mem(SDK 口径) | 2834.727 ms | 176.611 ms | 176.611 ms | 327.820 ms | 2280.536 ms | 564.507 ms | 2221.128 ms | 4525.417 ms | 301.387 ms | 1158.499 ms | 2024.705 ms | 3442.125 ms | 1123.475 ms | 3492.555 ms | 191.787 ms | 2911.427 ms | 3648.407 ms | 4525.417 ms | 1355.314 ms | 2024.705 ms | 166.726 ms | h20=0.06×, h20_96gb=0.06×, h800_sxm=0.12×, l20=0.80×, mi308x=0.20×, rtx_pro_6000=0.78×, gb200=1.60×, ascend_950pr=0.11×, rtx_pro_5000=0.41×, rtx4090_48gb=0.71×, ppu_m530=1.21×, rtx5090=0.40×, ppu_m890p=1.23×, h100_sxm=0.07×, ppu_m890l=1.03×, mi355x=1.29×, gb300=1.60×, b200_sxm=0.48×, rtx4090=0.71×, h200_sxm=0.06×  (越低越好) |
| MFU | 40.73 % | 91.39 % | 91.39 % | 42.15 % | 27.79 % | 88.70 % | 18.15 % | 8.35 % | 63.12 % | 28.18 % | 23.78 % | 29.11 % | 20.53 % | 32.61 % | 60.99 % | 34.40 % | 32.00 % | 6.71 % | 46.17 % | 23.78 % | 61.60 % | h20=2.24×, h20_96gb=2.24×, h800_sxm=1.03×, l20=0.68×, mi308x=2.18×, rtx_pro_6000=0.45×, gb200=0.21×, ascend_950pr=1.55×, rtx_pro_5000=0.69×, rtx4090_48gb=0.58×, ppu_m530=0.71×, rtx5090=0.50×, ppu_m890p=0.80×, h100_sxm=1.50×, ppu_m890l=0.84×, mi355x=0.79×, gb300=0.16×, b200_sxm=1.13×, rtx4090=0.58×, h200_sxm=1.51×  (越高越好) |
| MBU | 68.62 % | 13.00 % | 13.00 % | 74.42 % | 82.45 % | 13.83 % | 87.37 % | 93.35 % | 69.13 % | 79.61 % | 86.60 % | 72.94 % | 85.95 % | 70.02 % | 62.98 % | 68.19 % | 74.61 % | 95.02 % | 62.57 % | 86.60 % | 55.30 % | h20=0.19×, h20_96gb=0.19×, h800_sxm=1.08×, l20=1.20×, mi308x=0.20×, rtx_pro_6000=1.27×, gb200=1.36×, ascend_950pr=1.01×, rtx_pro_5000=1.16×, rtx4090_48gb=1.26×, ppu_m530=1.06×, rtx5090=1.25×, ppu_m890p=1.02×, h100_sxm=0.92×, ppu_m890l=0.99×, mi355x=1.09×, gb300=1.38×, b200_sxm=0.91×, rtx4090=1.26×, h200_sxm=0.81×  (越高越好) |
| 显存合计 / 容量 | 285.4 / 288 GiB (✅) | 146.9 / 141 GiB (❌ OOM) | 146.9 / 96 GiB (❌ OOM) | 146.9 / 80 GiB (❌ OOM) | 146.9 / 48 GiB (❌ OOM) | 161.3 / 192 GiB (✅) | 93.4 / 96 GiB (✅) | 67.9 / 185 GiB (✅) | 156.2 / 128 GiB (❌ OOM) | 88.6 / 72 GiB (❌ OOM) | 146.9 / 48 GiB (❌ OOM) | 39.1 / 64 GiB (✅) | 88.6 / 32 GiB (❌ OOM) | 53.5 / 144 GiB (✅) | 146.9 / 80 GiB (❌ OOM) | 48.7 / 96 GiB (✅) | 251.8 / 288 GiB (✅) | 67.9 / 278 GiB (✅) | 179.8 / 180 GiB (✅) | 146.9 / 24 GiB (❌ OOM) | 146.9 / 141 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | h20 | h20_96gb | h800_sxm | l20 | mi308x | rtx_pro_6000 | gb200 | ascend_950pr | rtx_pro_5000 | rtx4090_48gb | ppu_m530 | rtx5090 | ppu_m890p | h100_sxm | ppu_m890l | mi355x | gb300 | b200_sxm | rtx4090 | h200_sxm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=42  TPOT=4131.05ms  tok/s/gpu=325340.0 | — | — | — | — | — | — | — | max_bs=4  TPOT=4080.55ms  tok/s/gpu=31368.0 | max_bs=2  TPOT=2542.15ms  tok/s/gpu=25176.0 | max_bs=9  TPOT=4847.69ms  tok/s/gpu=475280.0 | — | — | — | max_bs=3  TPOT=4719.13ms  tok/s/gpu=162740.0 | — | max_bs=6  TPOT=4987.61ms  tok/s/gpu=307964.0 | — | max_bs=5  TPOT=4269.71ms  tok/s/gpu=299788.0 | max_bs=35  TPOT=4889.65ms  tok/s/gpu=229056.0 | max_bs=9  TPOT=4762.56ms  tok/s/gpu=483772.0 | max_bs=20  TPOT=2166.18ms  tok/s/gpu=295452.0 | — | — | — |

## 大类耗时对比

| 算子大类 | b300_sxm | h20 | h20_96gb | h800_sxm | l20 | mi308x | rtx_pro_6000 | gb200 | ascend_950pr | rtx_pro_5000 | rtx4090_48gb | ppu_m530 | rtx5090 | ppu_m890p | h100_sxm | ppu_m890l | mi355x | gb300 | b200_sxm | rtx4090 | h200_sxm | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2285.350 ms | 108.826 ms | 108.826 ms | 244.859 ms | 1958.871 ms | 437.248 ms | 2040.491 ms | 4407.460 ms | 139.919 ms | 1020.245 ms | 1748.992 ms | 3305.595 ms | 1020.245 ms | 3305.595 ms | 108.826 ms | 2754.662 ms | 3188.860 ms | 4407.460 ms | 1088.262 ms | 1748.992 ms | 108.826 ms | -2176.523 ms | 0.05× |
| MoE 计算 | 550.185 ms | 580.854 ms | 580.854 ms | 86.879 ms | 359.692 ms | 1693.920 ms | 171.933 ms | 154.740 ms | 107.458 ms | 156.587 ms | 260.110 ms | 525.253 ms | 102.463 ms | 621.444 ms | 86.923 ms | 561.139 ms | 597.820 ms | 103.160 ms | 382.073 ms | 260.110 ms | 86.923 ms | +30.669 ms | 1.06× |
| GEMM | 386.326 ms | 390.726 ms | 390.726 ms | 59.057 ms | 244.320 ms | 1138.231 ms | 120.010 ms | 106.649 ms | 75.128 ms | 109.381 ms | 177.050 ms | 361.960 ms | 71.733 ms | 427.819 ms | 59.086 ms | 386.370 ms | 411.184 ms | 73.107 ms | 262.899 ms | 177.050 ms | 58.874 ms | +4.401 ms | 1.01× |
| Attention | 746.237 ms | 270.115 ms | 270.115 ms | 40.422 ms | 167.268 ms | 787.723 ms | 170.842 ms | 143.917 ms | 94.063 ms | 145.901 ms | 121.142 ms | 487.524 ms | 95.410 ms | 577.980 ms | 40.422 ms | 521.892 ms | 555.986 ms | 143.917 ms | 355.351 ms | 121.142 ms | 40.422 ms | -476.122 ms | 0.36× |
| Elementwise / Norm | 162.957 ms | 7.571 ms | 7.571 ms | 9.266 ms | 35.925 ms | 23.426 ms | 38.872 ms | 34.919 ms | 19.400 ms | 23.095 ms | 30.793 ms | 38.799 ms | 17.244 ms | 54.776 ms | 9.266 ms | 45.646 ms | 135.798 ms | 34.919 ms | 77.599 ms | 30.793 ms | 6.467 ms | -155.387 ms | 0.05× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.7**,`b300_sxm` = **10.2**,后者高 **13.81×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 580.854  (42.8%) | 550.185  (13.3%) |
| GEMM | 390.726  (28.8%) | 386.326  (9.4%) |
| Attention | 270.115  (19.9%) | 746.237  (18.1%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826  (8.0%) | 2285.350  (55.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **580.85 ms**,占 43%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 8830.56 ms(省 -8249.70 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **390.73 ms**,占 29%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 5940.10 ms(省 -5549.37 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **270.11 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 4106.47 ms(省 -3836.36 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**42**

### 在 max_bs=42 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4131.054 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **325340.0** |
| prefill tokens/s(单 prefill worker) | 325340.0 |
| seq/s(请求速率) | 81.335 |
| seq/s/gpu | 10.1670 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.167 |

### 在 max_bs=42 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 5.50 |
| 激活 activations | 196.04 |
| NCCL / 其他       | 4.20 |
| **合计**          | **285.37** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=42 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=42
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4131.054 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1682.496 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2834.727 ms |
| MFU(Σ sol_math / 每步实测) | 40.73% |
| MBU(Σ sol_mem / 每步实测)  | 68.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 5.50 |
| 激活 activations  | 196.04 |
| NCCL / 其他        | 4.20 |
| **合计**           | **285.37** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2285.350 | 55.3% | 2 |
| Attention | 746.237 | 18.1% | 1 |
| MoE 计算 | 550.185 | 13.3% | 1 |
| GEMM | 386.326 | 9.4% | 8 |
| Elementwise / Norm | 162.957 | 3.9% | 4 |
| **合计** | **4131.054** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 1358.092 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1241.138 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 176.611 ms |
| MFU(Σ sol_math / 每步实测) | 91.39% |
| MBU(Σ sol_mem / 每步实测)  | 13.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 580.854 | 42.8% | 1 |
| GEMM | 390.726 | 28.8% | 8 |
| Attention | 270.115 | 19.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 8.0% | 2 |
| Elementwise / Norm | 7.571 | 0.6% | 4 |
| **合计** | **1358.092** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 1358.092 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1241.138 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 176.611 ms |
| MFU(Σ sol_math / 每步实测) | 91.39% |
| MBU(Σ sol_mem / 每步实测)  | 13.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 580.854 | 42.8% | 1 |
| GEMM | 390.726 | 28.8% | 8 |
| Attention | 270.115 | 19.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 8.0% | 2 |
| Elementwise / Norm | 7.571 | 0.6% | 4 |
| **合计** | **1358.092** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 440.482 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 185.659 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 327.820 ms |
| MFU(Σ sol_math / 每步实测) | 42.15% |
| MBU(Σ sol_mem / 每步实测)  | 74.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 244.859 | 55.6% | 2 |
| MoE 计算 | 86.879 | 19.7% | 1 |
| GEMM | 59.057 | 13.4% | 8 |
| Attention | 40.422 | 9.2% | 1 |
| Elementwise / Norm | 9.266 | 2.1% | 4 |
| **合计** | **440.482** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2766.077 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 768.571 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2280.536 ms |
| MFU(Σ sol_math / 每步实测) | 27.79% |
| MBU(Σ sol_mem / 每步实测)  | 82.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1958.871 | 70.8% | 2 |
| MoE 计算 | 359.692 | 13.0% | 1 |
| GEMM | 244.320 | 8.8% | 8 |
| Attention | 167.268 | 6.0% | 1 |
| Elementwise / Norm | 35.925 | 1.3% | 4 |
| **合计** | **2766.077** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4080.549 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **31368.0** |
| prefill tokens/s(单 prefill worker) | 31368.0 |
| seq/s(请求速率) | 7.842 |
| seq/s/gpu | 0.9800 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.980 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 137.91 |
| KV cache         | 0.52 |
| 激活 activations | 18.67 |
| NCCL / 其他       | 4.20 |
| **合计**          | **161.31** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4080.549 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3619.478 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 564.507 ms |
| MFU(Σ sol_math / 每步实测) | 88.70% |
| MBU(Σ sol_mem / 每步实测)  | 13.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.52 |
| 激活 activations  | 18.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **161.31** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1693.920 | 41.5% | 1 |
| GEMM | 1138.231 | 27.9% | 8 |
| Attention | 787.723 | 19.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 437.248 | 10.7% | 2 |
| Elementwise / Norm | 23.426 | 0.6% | 4 |
| **合计** | **4080.549** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2542.148 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **25176.0** |
| prefill tokens/s(单 prefill worker) | 25176.0 |
| seq/s(请求速率) | 6.294 |
| seq/s/gpu | 0.7870 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.787 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 0.26 |
| 激活 activations | 9.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.42** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2542.148 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 461.324 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2221.128 ms |
| MFU(Σ sol_math / 每步实测) | 18.15% |
| MBU(Σ sol_mem / 每步实测)  | 87.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.26 |
| 激活 activations  | 9.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.42** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2040.491 | 80.3% | 2 |
| MoE 计算 | 171.933 | 6.8% | 1 |
| Attention | 170.842 | 6.7% | 1 |
| GEMM | 120.010 | 4.7% | 8 |
| Elementwise / Norm | 38.872 | 1.5% | 4 |
| **合计** | **2542.148** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4847.685 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **475280.0** |
| prefill tokens/s(单 prefill worker) | 475280.0 |
| seq/s(请求速率) | 118.820 |
| seq/s/gpu | 1.8570 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.857 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 1.18 |
| 激活 activations | 42.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.91** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4847.685 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 405.020 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4525.417 ms |
| MFU(Σ sol_math / 每步实测) | 8.35% |
| MBU(Σ sol_mem / 每步实测)  | 93.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.18 |
| 激活 activations  | 42.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.91** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4407.460 | 90.9% | 2 |
| MoE 计算 | 154.740 | 3.2% | 1 |
| Attention | 143.917 | 3.0% | 1 |
| GEMM | 106.649 | 2.2% | 8 |
| Elementwise / Norm | 34.919 | 0.7% | 4 |
| **合计** | **4847.685** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 435.969 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 275.187 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 301.387 ms |
| MFU(Σ sol_math / 每步实测) | 63.12% |
| MBU(Σ sol_mem / 每步实测)  | 69.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **156.18** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 139.919 | 32.1% | 2 |
| MoE 计算 | 107.458 | 24.6% | 1 |
| Attention | 94.063 | 21.6% | 1 |
| GEMM | 75.128 | 17.2% | 8 |
| Elementwise / Norm | 19.400 | 4.4% | 4 |
| **合计** | **435.969** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 1455.210 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 410.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1158.499 ms |
| MFU(Σ sol_math / 每步实测) | 28.18% |
| MBU(Σ sol_mem / 每步实测)  | 79.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **88.63** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1020.245 | 70.1% | 2 |
| MoE 计算 | 156.587 | 10.8% | 1 |
| Attention | 145.901 | 10.0% | 1 |
| GEMM | 109.381 | 7.5% | 8 |
| Elementwise / Norm | 23.095 | 1.6% | 4 |
| **合计** | **1455.210** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2338.088 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 555.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2024.705 ms |
| MFU(Σ sol_math / 每步实测) | 23.78% |
| MBU(Σ sol_mem / 每步实测)  | 86.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1748.992 | 74.8% | 2 |
| MoE 计算 | 260.110 | 11.1% | 1 |
| GEMM | 177.050 | 7.6% | 8 |
| Attention | 121.142 | 5.2% | 1 |
| Elementwise / Norm | 30.793 | 1.3% | 4 |
| **合计** | **2338.088** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4719.131 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **162740.0** |
| prefill tokens/s(单 prefill worker) | 162740.0 |
| seq/s(请求速率) | 40.685 |
| seq/s/gpu | 0.6360 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.636 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.39 |
| 激活 activations | 14.00 |
| NCCL / 其他       | 4.20 |
| **合计**          | **39.11** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4719.131 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1373.786 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3442.125 ms |
| MFU(Σ sol_math / 每步实测) | 29.11% |
| MBU(Σ sol_mem / 每步实测)  | 72.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.39 |
| 激活 activations  | 14.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.11** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3305.595 | 70.0% | 2 |
| MoE 计算 | 525.253 | 11.1% | 1 |
| Attention | 487.524 | 10.3% | 1 |
| GEMM | 361.960 | 7.7% | 8 |
| Elementwise / Norm | 38.799 | 0.8% | 4 |
| **合计** | **4719.131** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 1307.096 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 268.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1123.475 ms |
| MFU(Σ sol_math / 每步实测) | 20.53% |
| MBU(Σ sol_mem / 每步实测)  | 85.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **88.63** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1020.245 | 78.1% | 2 |
| MoE 计算 | 102.463 | 7.8% | 1 |
| Attention | 95.410 | 7.3% | 1 |
| GEMM | 71.733 | 5.5% | 8 |
| Elementwise / Norm | 17.244 | 1.3% | 4 |
| **合计** | **1307.096** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4987.614 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **307964.0** |
| prefill tokens/s(单 prefill worker) | 307964.0 |
| seq/s(请求速率) | 76.991 |
| seq/s/gpu | 1.2030 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.203 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.79 |
| 激活 activations | 28.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.51** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4987.614 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1626.586 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3492.555 ms |
| MFU(Σ sol_math / 每步实测) | 32.61% |
| MBU(Σ sol_mem / 每步实测)  | 70.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.79 |
| 激活 activations  | 28.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.51** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3305.595 | 66.3% | 2 |
| MoE 计算 | 621.444 | 12.5% | 1 |
| Attention | 577.980 | 11.6% | 1 |
| GEMM | 427.819 | 8.6% | 8 |
| Elementwise / Norm | 54.776 | 1.1% | 4 |
| **合计** | **4987.614** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 304.522 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 185.732 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 191.787 ms |
| MFU(Σ sol_math / 每步实测) | 60.99% |
| MBU(Σ sol_mem / 每步实测)  | 62.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 35.7% | 2 |
| MoE 计算 | 86.923 | 28.5% | 1 |
| GEMM | 59.086 | 19.4% | 8 |
| Attention | 40.422 | 13.3% | 1 |
| Elementwise / Norm | 9.266 | 3.0% | 4 |
| **合计** | **304.522** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4269.710 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **299788.0** |
| prefill tokens/s(单 prefill worker) | 299788.0 |
| seq/s(请求速率) | 74.947 |
| seq/s/gpu | 1.1710 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.171 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.65 |
| 激活 activations | 23.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **48.71** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4269.710 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1468.740 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2911.427 ms |
| MFU(Σ sol_math / 每步实测) | 34.40% |
| MBU(Σ sol_mem / 每步实测)  | 68.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.65 |
| 激活 activations  | 23.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.71** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2754.662 | 64.5% | 2 |
| MoE 计算 | 561.139 | 13.1% | 1 |
| Attention | 521.892 | 12.2% | 1 |
| GEMM | 386.370 | 9.0% | 8 |
| Elementwise / Norm | 45.646 | 1.1% | 4 |
| **合计** | **4269.710** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4889.647 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **229056.0** |
| prefill tokens/s(单 prefill worker) | 229056.0 |
| seq/s(请求速率) | 57.264 |
| seq/s/gpu | 7.1580 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.158 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 4.58 |
| 激活 activations | 163.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **251.78** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=35
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4889.647 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1564.727 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3648.407 ms |
| MFU(Σ sol_math / 每步实测) | 32.00% |
| MBU(Σ sol_mem / 每步实测)  | 74.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 4.58 |
| 激活 activations  | 163.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **251.78** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3188.860 | 65.2% | 2 |
| MoE 计算 | 597.820 | 12.2% | 1 |
| Attention | 555.986 | 11.4% | 1 |
| GEMM | 411.184 | 8.4% | 8 |
| Elementwise / Norm | 135.798 | 2.8% | 4 |
| **合计** | **4889.647** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4762.563 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **483772.0** |
| prefill tokens/s(单 prefill worker) | 483772.0 |
| seq/s(请求速率) | 120.943 |
| seq/s/gpu | 1.8900 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.890 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 1.18 |
| 激活 activations | 42.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.91** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4762.563 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 319.600 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4525.417 ms |
| MFU(Σ sol_math / 每步实测) | 6.71% |
| MBU(Σ sol_mem / 每步实测)  | 95.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.18 |
| 激活 activations  | 42.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.91** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4407.460 | 92.5% | 2 |
| Attention | 143.917 | 3.0% | 1 |
| MoE 计算 | 103.160 | 2.2% | 1 |
| GEMM | 73.107 | 1.5% | 8 |
| Elementwise / Norm | 34.919 | 0.7% | 4 |
| **合计** | **4762.563** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2166.183 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **295452.0** |
| prefill tokens/s(单 prefill worker) | 295452.0 |
| seq/s(请求速率) | 73.863 |
| seq/s/gpu | 9.2330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 9.233 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 2.62 |
| 激活 activations | 93.35 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=20
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2166.183 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1000.049 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1355.314 ms |
| MFU(Σ sol_math / 每步实测) | 46.17% |
| MBU(Σ sol_mem / 每步实测)  | 62.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.62 |
| 激活 activations  | 93.35 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1088.262 | 50.2% | 2 |
| MoE 计算 | 382.073 | 17.6% | 1 |
| Attention | 355.351 | 16.4% | 1 |
| GEMM | 262.899 | 12.1% | 8 |
| Elementwise / Norm | 77.599 | 3.6% | 4 |
| **合计** | **2166.183** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2338.088 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 555.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2024.705 ms |
| MFU(Σ sol_math / 每步实测) | 23.78% |
| MBU(Σ sol_mem / 每步实测)  | 86.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1748.992 | 74.8% | 2 |
| MoE 计算 | 260.110 | 11.1% | 1 |
| GEMM | 177.050 | 7.6% | 8 |
| Attention | 121.142 | 5.2% | 1 |
| Elementwise / Norm | 30.793 | 1.3% | 4 |
| **合计** | **2338.088** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 301.511 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 185.732 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 166.726 ms |
| MFU(Σ sol_math / 每步实测) | 61.60% |
| MBU(Σ sol_mem / 每步实测)  | 55.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 36.1% | 2 |
| MoE 计算 | 86.923 | 28.8% | 1 |
| GEMM | 58.874 | 19.5% | 8 |
| Attention | 40.422 | 13.4% | 1 |
| Elementwise / Norm | 6.467 | 2.1% | 4 |
| **合计** | **301.511** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20_96gb | b300_sxm | h20 | h100_sxm | mi355x | h800_sxm | gb300 | rtx4090_48gb | ppu_m890l | rtx4090 | gb200 | rtx_pro_6000 | h200_sxm | mi308x | ascend_950pr | rtx_pro_5000 | ppu_m530 | l20 | rtx5090 | ppu_m890p | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 96 GiB | 288 GiB | 141 GiB | 80 GiB | 288 GiB | 80 GiB | 278 GiB | 48 GiB | 96 GiB | 24 GiB | 185 GiB | 96 GiB | 141 GiB | 192 GiB | 128 GiB | 72 GiB | 64 GiB | 48 GiB | 32 GiB | 144 GiB | h20_96gb=0.53×, b300_sxm=1.60×, h20=0.78×, h100_sxm=0.44×, mi355x=1.60×, h800_sxm=0.44×, gb300=1.54×, rtx4090_48gb=0.27×, ppu_m890l=0.53×, rtx4090=0.13×, gb200=1.03×, rtx_pro_6000=0.53×, h200_sxm=0.78×, mi308x=1.07×, ascend_950pr=0.71×, rtx_pro_5000=0.40×, ppu_m530=0.36×, l20=0.27×, rtx5090=0.18×, ppu_m890p=0.80× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 1.0 TB/s | 8.0 TB/s | 1.6 TB/s | 4.8 TB/s | 5.3 TB/s | 1.6 TB/s | 1.3 TB/s | 2.4 TB/s | 0.9 TB/s | 1.8 TB/s | 3.4 TB/s | h20_96gb=0.51×, b300_sxm=1.00×, h20=0.51×, h100_sxm=0.42×, mi355x=1.00×, h800_sxm=0.42×, gb300=1.00×, rtx4090_48gb=0.13×, ppu_m890l=0.42×, rtx4090=0.13×, gb200=1.00×, rtx_pro_6000=0.20×, h200_sxm=0.60×, mi308x=0.66×, ascend_950pr=0.20×, rtx_pro_5000=0.17×, ppu_m530=0.30×, l20=0.11×, rtx5090=0.23×, ppu_m890p=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 383 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 468 TFLOPS | 989 TFLOPS | 203 TFLOPS | 425 TFLOPS | 274 TFLOPS | 246 TFLOPS | 239 TFLOPS | 419 TFLOPS | 415 TFLOPS | h20_96gb=0.07×, b300_sxm=1.00×, h20=0.07×, h100_sxm=0.44×, mi355x=1.12×, h800_sxm=0.44×, gb300=1.11×, rtx4090_48gb=0.15×, ppu_m890l=0.17×, rtx4090=0.15×, gb200=1.11×, rtx_pro_6000=0.21×, h200_sxm=0.44×, mi308x=0.09×, ascend_950pr=0.19×, rtx_pro_5000=0.12×, ppu_m530=0.11×, l20=0.11×, rtx5090=0.19×, ppu_m890p=0.18× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 766 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 800 TFLOPS | 549 TFLOPS | 491 TFLOPS | 478 TFLOPS | 838 TFLOPS | 830 TFLOPS | h20_96gb=0.07×, b300_sxm=1.00×, h20=0.07×, h100_sxm=0.44×, mi355x=1.12×, h800_sxm=0.44×, gb300=1.11×, rtx4090_48gb=0.15×, ppu_m890l=0.17×, rtx4090=0.15×, gb200=1.11×, rtx_pro_6000=0.22×, h200_sxm=0.44×, mi308x=0.09×, ascend_950pr=0.18×, rtx_pro_5000=0.12×, ppu_m530=0.11×, l20=0.11×, rtx5090=0.19×, ppu_m890p=0.18× |
| FP4 TFLOPS | 9000 TFLOPS | — | 13125 TFLOPS | — | — | 10066 TFLOPS | — | 15000 TFLOPS | — | 1532 TFLOPS | — | 10000 TFLOPS | 2000 TFLOPS | — | — | 1600 TFLOPS | 1098 TFLOPS | 982 TFLOPS | — | 1678 TFLOPS | 1660 TFLOPS | h20_96gb=—, b300_sxm=1.46×, h20=—, h100_sxm=—, mi355x=1.12×, h800_sxm=—, gb300=1.67×, rtx4090_48gb=—, ppu_m890l=0.17×, rtx4090=—, gb200=1.11×, rtx_pro_6000=0.22×, h200_sxm=—, mi308x=—, ascend_950pr=0.18×, rtx_pro_5000=0.12×, ppu_m530=0.11×, l20=—, rtx5090=0.19×, ppu_m890p=0.18× |
| TDP | 1000 W | 500 W | 1400 W | 400 W | 700 W | 750 W | 700 W | 1400 W | 450 W | 850 W | 450 W | 1200 W | 600 W | 700 W | 650 W | 600 W | 250 W | 450 W | 275 W | 575 W | 1000 W | h20_96gb=0.50×, b300_sxm=1.40×, h20=0.40×, h100_sxm=0.70×, mi355x=0.75×, h800_sxm=0.70×, gb300=1.40×, rtx4090_48gb=0.45×, ppu_m890l=0.85×, rtx4090=0.45×, gb200=1.20×, rtx_pro_6000=0.60×, h200_sxm=0.70×, mi308x=0.65×, ascend_950pr=0.60×, rtx_pro_5000=0.25×, ppu_m530=0.45×, l20=0.28×, rtx5090=0.57×, ppu_m890p=1.00× |
| SM 架构版本 | 100 | 90 | 103 | 90 | 90 | 0 | 90 | 103 | 89 | 0 | 89 | 100 | 100 | 90 | 0 | 0 | 100 | 0 | 89 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 538 GB/s | 200 GB/s | 900 GB/s | 28 GB/s | 800 GB/s | 28 GB/s | 900 GB/s | 48 GB/s | 450 GB/s | 448 GB/s | 150 GB/s | 48 GB/s | 400 GB/s | 25 GB/s | 48 GB/s | 800 GB/s | h20_96gb=0.50×, b300_sxm=1.00×, h20=0.50×, h100_sxm=0.50×, mi355x=0.60×, h800_sxm=0.22×, gb300=1.00×, rtx4090_48gb=0.03×, ppu_m890l=0.89×, rtx4090=0.03×, gb200=1.00×, rtx_pro_6000=0.05×, h200_sxm=0.50×, mi308x=0.50×, ascend_950pr=0.17×, rtx_pro_5000=0.05×, ppu_m530=0.44×, l20=0.03×, rtx5090=0.05×, ppu_m890p=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | h20_96gb=0.50×, b300_sxm=1.00×, h20=0.50×, h100_sxm=0.50×, mi355x=0.50×, h800_sxm=0.50×, gb300=9.00×, rtx4090_48gb=0.50×, ppu_m890l=8.00×, rtx4090=0.50×, gb200=9.00×, rtx_pro_6000=0.50×, h200_sxm=0.50×, mi308x=0.50×, ascend_950pr=0.50×, rtx_pro_5000=0.50×, ppu_m530=4.00×, l20=0.50×, rtx5090=0.50×, ppu_m890p=8.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | icn_switch | pcie | nvswitch | pcie | nvswitch | fullmesh | fullmesh | pcie | icn_switch | pcie | pcie | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | h20_96gb=0.50×, b300_sxm=1.00×, h20=0.50×, h100_sxm=0.50×, mi355x=0.50×, h800_sxm=0.50×, gb300=0.50×, rtx4090_48gb=0.25×, ppu_m890l=1.00×, rtx4090=0.25×, gb200=0.50×, rtx_pro_6000=0.50×, h200_sxm=0.50×, mi308x=0.50×, ascend_950pr=0.50×, rtx_pro_5000=0.50×, ppu_m530=1.00×, l20=0.25×, rtx5090=0.50×, ppu_m890p=1.00× |

## 端到端对比

| 指标 | b200_sxm | h20_96gb | b300_sxm | h20 | h100_sxm | mi355x | h800_sxm | gb300 | rtx4090_48gb | ppu_m890l | rtx4090 | gb200 | rtx_pro_6000 | h200_sxm | mi308x | ascend_950pr | rtx_pro_5000 | ppu_m530 | l20 | rtx5090 | ppu_m890p | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **2** | **1** | **2** | **1** | **1** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 16 | 8 | 16 | 8 | 8 | 16 | 8 | 64 | 8 | 64 | 8 | 64 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 64 | — |
| TTFT | 3722.969 ms | 25987.145 ms | 3563.880 ms | 25987.145 ms | 4694.877 ms | 4014.580 ms | 5782.557 ms | 5128.914 ms | 25472.357 ms | 12676.316 ms | 25472.357 ms | 5204.569 ms | 14947.746 ms | 4672.274 ms | 19188.781 ms | 8745.024 ms | 19799.921 ms | 21683.164 ms | 31476.566 ms | 15790.616 ms | 12044.402 ms | h20_96gb=6.98×, b300_sxm=0.96×, h20=6.98×, h100_sxm=1.26×, mi355x=1.08×, h800_sxm=1.55×, gb300=1.38×, rtx4090_48gb=6.84×, ppu_m890l=3.40×, rtx4090=6.84×, gb200=1.40×, rtx_pro_6000=4.02×, h200_sxm=1.25×, mi308x=5.15×, ascend_950pr=2.35×, rtx_pro_5000=5.32×, ppu_m530=5.82×, l20=8.45×, rtx5090=4.24×, ppu_m890p=3.24×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b300_sxm=—, h20=—, h100_sxm=—, mi355x=—, h800_sxm=—, gb300=—, rtx4090_48gb=—, ppu_m890l=—, rtx4090=—, gb200=—, rtx_pro_6000=—, h200_sxm=—, mi308x=—, ascend_950pr=—, rtx_pro_5000=—, ppu_m530=—, l20=—, rtx5090=—, ppu_m890p=—  (越低越好) |
| tokens/s/gpu | 0.537 | 0.038 | 0.561 | 0.038 | 0.213 | 0.498 | 0.173 | 0.195 | 0.039 | 0.079 | 0.039 | 0.192 | 0.067 | 0.214 | 0.052 | 0.114 | 0.051 | 0.046 | 0.032 | 0.063 | 0.083 | h20_96gb=0.07×, b300_sxm=1.04×, h20=0.07×, h100_sxm=0.40×, mi355x=0.93×, h800_sxm=0.32×, gb300=0.36×, rtx4090_48gb=0.07×, ppu_m890l=0.15×, rtx4090=0.07×, gb200=0.36×, rtx_pro_6000=0.12×, h200_sxm=0.40×, mi308x=0.10×, ascend_950pr=0.21×, rtx_pro_5000=0.09×, ppu_m530=0.09×, l20=0.06×, rtx5090=0.12×, ppu_m890p=0.15×  (越高越好) |
| Σ sol_math(SDK 口径) | 2789.989 ms | 25055.413 ms | 2630.900 ms | 25055.413 ms | 3749.445 ms | 2494.445 ms | 3748.863 ms | 1179.566 ms | 11231.752 ms | 8195.137 ms | 11231.752 ms | 1255.495 ms | 6628.828 ms | 3749.445 ms | 18267.001 ms | 7469.009 ms | 11451.460 ms | 12763.810 ms | 15515.486 ms | 7489.400 ms | 7563.223 ms | h20_96gb=8.98×, b300_sxm=0.94×, h20=8.98×, h100_sxm=1.34×, mi355x=0.89×, h800_sxm=1.34×, gb300=0.42×, rtx4090_48gb=4.03×, ppu_m890l=2.94×, rtx4090=4.03×, gb200=0.45×, rtx_pro_6000=2.38×, h200_sxm=1.34×, mi308x=6.55×, ascend_950pr=2.68×, rtx_pro_5000=4.10×, ppu_m530=4.57×, l20=5.56×, rtx5090=2.68×, ppu_m890p=2.71×  (越低越好) |
| Σ sol_mem(SDK 口径) | 1086.330 ms | 1164.075 ms | 1086.330 ms | 1164.075 ms | 1229.776 ms | 1673.485 ms | 2318.038 ms | 4022.866 ms | 15185.596 ms | 4654.810 ms | 15185.596 ms | 4022.866 ms | 8728.310 ms | 1121.278 ms | 1101.517 ms | 1729.974 ms | 8834.921 ms | 9165.332 ms | 17063.571 ms | 8664.438 ms | 4654.810 ms | h20_96gb=1.07×, b300_sxm=1.00×, h20=1.07×, h100_sxm=1.13×, mi355x=1.54×, h800_sxm=2.13×, gb300=3.70×, rtx4090_48gb=13.98×, ppu_m890l=4.28×, rtx4090=13.98×, gb200=3.70×, rtx_pro_6000=8.03×, h200_sxm=1.03×, mi308x=1.01×, ascend_950pr=1.59×, rtx_pro_5000=8.13×, ppu_m530=8.44×, l20=15.71×, rtx5090=7.98×, ppu_m890p=4.28×  (越低越好) |
| MFU | 74.94 % | 96.41 % | 73.82 % | 96.41 % | 79.86 % | 62.13 % | 64.83 % | 23.00 % | 44.09 % | 64.65 % | 44.09 % | 24.12 % | 44.35 % | 80.25 % | 95.20 % | 85.41 % | 57.84 % | 58.87 % | 49.29 % | 47.43 % | 62.79 % | h20_96gb=1.29×, b300_sxm=0.99×, h20=1.29×, h100_sxm=1.07×, mi355x=0.83×, h800_sxm=0.87×, gb300=0.31×, rtx4090_48gb=0.59×, ppu_m890l=0.86×, rtx4090=0.59×, gb200=0.32×, rtx_pro_6000=0.59×, h200_sxm=1.07×, mi308x=1.27×, ascend_950pr=1.14×, rtx_pro_5000=0.77×, ppu_m530=0.79×, l20=0.66×, rtx5090=0.63×, ppu_m890p=0.84×  (越高越好) |
| MBU | 29.18 % | 4.48 % | 30.48 % | 4.48 % | 26.19 % | 41.69 % | 40.09 % | 78.44 % | 59.62 % | 36.72 % | 59.62 % | 77.29 % | 58.39 % | 24.00 % | 5.74 % | 19.78 % | 44.62 % | 42.27 % | 54.21 % | 54.87 % | 38.65 % | h20_96gb=0.15×, b300_sxm=1.04×, h20=0.15×, h100_sxm=0.90×, mi355x=1.43×, h800_sxm=1.37×, gb300=2.69×, rtx4090_48gb=2.04×, ppu_m890l=1.26×, rtx4090=2.04×, gb200=2.65×, rtx_pro_6000=2.00×, h200_sxm=0.82×, mi308x=0.20×, ascend_950pr=0.68×, rtx_pro_5000=1.53×, ppu_m530=1.45×, l20=1.86×, rtx5090=1.88×, ppu_m890p=1.32×  (越高越好) |
| 显存合计 / 容量 | 160.6 / 180 GiB (✅) | 180.5 / 96 GiB (❌ OOM) | 160.6 / 288 GiB (✅) | 180.5 / 141 GiB (❌ OOM) | 180.5 / 80 GiB (❌ OOM) | 160.6 / 288 GiB (✅) | 180.5 / 80 GiB (❌ OOM) | 63.1 / 278 GiB (✅) | 180.5 / 48 GiB (❌ OOM) | 63.1 / 96 GiB (✅) | 180.5 / 24 GiB (❌ OOM) | 63.1 / 185 GiB (✅) | 122.2 / 96 GiB (❌ OOM) | 180.5 / 141 GiB (❌ OOM) | 180.5 / 192 GiB (✅) | 189.8 / 128 GiB (❌ OOM) | 122.2 / 72 GiB (❌ OOM) | 63.1 / 64 GiB (✅) | 180.5 / 48 GiB (❌ OOM) | 122.2 / 32 GiB (❌ OOM) | 63.1 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | h20_96gb | b300_sxm | h20 | h100_sxm | mi355x | h800_sxm | gb300 | rtx4090_48gb | ppu_m890l | rtx4090 | gb200 | rtx_pro_6000 | h200_sxm | mi308x | ascend_950pr | rtx_pro_5000 | ppu_m530 | l20 | rtx5090 | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=2  TPOT=3722.97ms  tok/s/gpu=137536.0 | — | — | — | — | — | max_bs=2  TPOT=3563.88ms  tok/s/gpu=143648.0 | — | — | max_bs=2  TPOT=4014.58ms  tok/s/gpu=127520.0 | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20_96gb | b300_sxm | h20 | h100_sxm | mi355x | h800_sxm | gb300 | rtx4090_48gb | ppu_m890l | rtx4090 | gb200 | rtx_pro_6000 | h200_sxm | mi308x | ascend_950pr | rtx_pro_5000 | ppu_m530 | l20 | rtx5090 | ppu_m890p | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 2274.245 ms | 17287.334 ms | 2274.245 ms | 17287.334 ms | 2586.982 ms | 2033.319 ms | 2586.982 ms | 1023.410 ms | 7753.107 ms | 6680.223 ms | 7753.107 ms | 1023.410 ms | 5466.935 ms | 2586.982 ms | 12603.574 ms | 6020.060 ms | 9337.684 ms | 10400.510 ms | 10705.127 ms | 6106.266 ms | 6165.122 ms | +15013.089 ms | 7.60× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 ms | 870.609 ms | 870.609 ms | 870.609 ms | 870.609 ms | 1457.764 ms | 1958.871 ms | 3917.742 ms | 13991.936 ms | 4407.460 ms | 13991.936 ms | 3917.742 ms | 8161.963 ms | 870.609 ms | 874.496 ms | 1119.355 ms | 8161.963 ms | 8814.920 ms | 15670.968 ms | 8161.963 ms | 4407.460 ms | 0.000 ms | 1.00× |
| MoE 计算 | 305.659 ms | 4646.835 ms | 209.594 ms | 4646.835 ms | 695.381 ms | 273.289 ms | 695.029 ms | 91.698 ms | 2080.882 ms | 897.822 ms | 2080.882 ms | 137.546 ms | 687.732 ms | 695.381 ms | 3387.841 ms | 859.665 ms | 1252.699 ms | 1400.675 ms | 2877.538 ms | 819.704 ms | 828.592 ms | +4341.177 ms | 15.20× |
| GEMM | 210.377 ms | 3121.801 ms | 147.353 ms | 3121.801 ms | 467.781 ms | 188.129 ms | 467.550 ms | 65.025 ms | 1400.086 ms | 617.777 ms | 1400.086 ms | 94.831 ms | 475.628 ms | 467.569 ms | 2276.018 ms | 590.747 ms | 862.817 ms | 963.594 ms | 1935.530 ms | 564.730 ms | 570.194 ms | +2911.424 ms | 14.84× |
| Elementwise / Norm | 62.079 ms | 60.565 ms | 62.079 ms | 60.565 ms | 74.124 ms | 62.079 ms | 74.124 ms | 31.039 ms | 246.345 ms | 73.034 ms | 246.345 ms | 31.039 ms | 155.489 ms | 51.732 ms | 46.852 ms | 155.197 ms | 184.759 ms | 103.465 ms | 287.403 ms | 137.953 ms | 73.034 ms | -1.514 ms | 0.98× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.5**,后者高 **14.13×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 17287.334  (66.5%) | 2274.245  (61.1%) |
| MoE 计算 | 4646.835  (17.9%) | 305.659  (8.2%) |
| GEMM | 3121.801  (12.0%) | 210.377  (5.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609  (3.4%) | 870.609  (23.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **17287.33 ms**,占 67%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 262814.20 ms(省 -245526.87 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **4646.84 ms**,占 18%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 70644.46 ms(省 -65997.62 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **3121.80 ms**,占 12%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 47459.81 ms(省 -44338.01 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20_96gb` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3722.969 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **137536.0** |
| prefill tokens/s(单 prefill worker) | 137536.0 |
| seq/s(请求速率) | 4.298 |
| seq/s/gpu | 0.5370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.537 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 2.09 |
| 激活 activations | 74.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **160.60** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3722.969 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2789.989 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 74.94% |
| MBU(Σ sol_mem / 每步实测)  | 29.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2274.245 | 61.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 23.4% | 2 |
| MoE 计算 | 305.659 | 8.2% | 1 |
| GEMM | 210.377 | 5.7% | 8 |
| Elementwise / Norm | 62.079 | 1.7% | 4 |
| **合计** | **3722.969** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 25987.145 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25055.413 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1164.075 ms |
| MFU(Σ sol_math / 每步实测) | 96.41% |
| MBU(Σ sol_mem / 每步实测)  | 4.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17287.334 | 66.5% | 1 |
| MoE 计算 | 4646.835 | 17.9% | 1 |
| GEMM | 3121.801 | 12.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 3.4% | 2 |
| Elementwise / Norm | 60.565 | 0.2% | 4 |
| **合计** | **25987.145** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3563.880 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **143648.0** |
| prefill tokens/s(单 prefill worker) | 143648.0 |
| seq/s(请求速率) | 4.489 |
| seq/s/gpu | 0.5610 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.561 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 2.09 |
| 激活 activations | 74.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **160.60** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 3563.880 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2630.900 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 73.82% |
| MBU(Σ sol_mem / 每步实测)  | 30.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2274.245 | 63.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 24.4% | 2 |
| MoE 计算 | 209.594 | 5.9% | 1 |
| GEMM | 147.353 | 4.1% | 8 |
| Elementwise / Norm | 62.079 | 1.7% | 4 |
| **合计** | **3563.880** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 25987.145 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25055.413 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1164.075 ms |
| MFU(Σ sol_math / 每步实测) | 96.41% |
| MBU(Σ sol_mem / 每步实测)  | 4.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17287.334 | 66.5% | 1 |
| MoE 计算 | 4646.835 | 17.9% | 1 |
| GEMM | 3121.801 | 12.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 3.4% | 2 |
| Elementwise / Norm | 60.565 | 0.2% | 4 |
| **合计** | **25987.145** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4694.877 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3749.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1229.776 ms |
| MFU(Σ sol_math / 每步实测) | 79.86% |
| MBU(Σ sol_mem / 每步实测)  | 26.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2586.982 | 55.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 18.5% | 2 |
| MoE 计算 | 695.381 | 14.8% | 1 |
| GEMM | 467.781 | 10.0% | 8 |
| Elementwise / Norm | 74.124 | 1.6% | 4 |
| **合计** | **4694.877** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4014.580 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **127520.0** |
| prefill tokens/s(单 prefill worker) | 127520.0 |
| seq/s(请求速率) | 3.985 |
| seq/s/gpu | 0.4980 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.498 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 2.09 |
| 激活 activations | 74.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **160.60** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4014.580 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2494.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1673.485 ms |
| MFU(Σ sol_math / 每步实测) | 62.13% |
| MBU(Σ sol_mem / 每步实测)  | 41.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2033.319 | 50.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1457.764 | 36.3% | 2 |
| MoE 计算 | 273.289 | 6.8% | 1 |
| GEMM | 188.129 | 4.7% | 8 |
| Elementwise / Norm | 62.079 | 1.5% | 4 |
| **合计** | **4014.580** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5782.557 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3748.863 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2318.038 ms |
| MFU(Σ sol_math / 每步实测) | 64.83% |
| MBU(Σ sol_mem / 每步实测)  | 40.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2586.982 | 44.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1958.871 | 33.9% | 2 |
| MoE 计算 | 695.029 | 12.0% | 1 |
| GEMM | 467.550 | 8.1% | 8 |
| Elementwise / Norm | 74.124 | 1.3% | 4 |
| **合计** | **5782.557** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5128.914 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1179.566 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4022.866 ms |
| MFU(Σ sol_math / 每步实测) | 23.00% |
| MBU(Σ sol_mem / 每步实测)  | 78.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 76.4% | 2 |
| Attention | 1023.410 | 20.0% | 1 |
| MoE 计算 | 91.698 | 1.8% | 1 |
| GEMM | 65.025 | 1.3% | 8 |
| Elementwise / Norm | 31.039 | 0.6% | 4 |
| **合计** | **5128.914** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 25472.357 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11231.752 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15185.596 ms |
| MFU(Σ sol_math / 每步实测) | 44.09% |
| MBU(Σ sol_mem / 每步实测)  | 59.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13991.936 | 54.9% | 2 |
| Attention | 7753.107 | 30.4% | 1 |
| MoE 计算 | 2080.882 | 8.2% | 1 |
| GEMM | 1400.086 | 5.5% | 8 |
| Elementwise / Norm | 246.345 | 1.0% | 4 |
| **合计** | **25472.357** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 12676.316 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8195.137 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4654.810 ms |
| MFU(Σ sol_math / 每步实测) | 64.65% |
| MBU(Σ sol_mem / 每步实测)  | 36.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6680.223 | 52.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4407.460 | 34.8% | 2 |
| MoE 计算 | 897.822 | 7.1% | 1 |
| GEMM | 617.777 | 4.9% | 8 |
| Elementwise / Norm | 73.034 | 0.6% | 4 |
| **合计** | **12676.316** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 25472.357 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11231.752 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15185.596 ms |
| MFU(Σ sol_math / 每步实测) | 44.09% |
| MBU(Σ sol_mem / 每步实测)  | 59.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13991.936 | 54.9% | 2 |
| Attention | 7753.107 | 30.4% | 1 |
| MoE 计算 | 2080.882 | 8.2% | 1 |
| GEMM | 1400.086 | 5.5% | 8 |
| Elementwise / Norm | 246.345 | 1.0% | 4 |
| **合计** | **25472.357** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5204.569 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1255.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4022.866 ms |
| MFU(Σ sol_math / 每步实测) | 24.12% |
| MBU(Σ sol_mem / 每步实测)  | 77.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 75.3% | 2 |
| Attention | 1023.410 | 19.7% | 1 |
| MoE 计算 | 137.546 | 2.6% | 1 |
| GEMM | 94.831 | 1.8% | 8 |
| Elementwise / Norm | 31.039 | 0.6% | 4 |
| **合计** | **5204.569** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 14947.746 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6628.828 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8728.310 ms |
| MFU(Σ sol_math / 每步实测) | 44.35% |
| MBU(Σ sol_mem / 每步实测)  | 58.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8161.963 | 54.6% | 2 |
| Attention | 5466.935 | 36.6% | 1 |
| MoE 计算 | 687.732 | 4.6% | 1 |
| GEMM | 475.628 | 3.2% | 8 |
| Elementwise / Norm | 155.489 | 1.0% | 4 |
| **合计** | **14947.746** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4672.274 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3749.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1121.278 ms |
| MFU(Σ sol_math / 每步实测) | 80.25% |
| MBU(Σ sol_mem / 每步实测)  | 24.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2586.982 | 55.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 18.6% | 2 |
| MoE 计算 | 695.381 | 14.9% | 1 |
| GEMM | 467.569 | 10.0% | 8 |
| Elementwise / Norm | 51.732 | 1.1% | 4 |
| **合计** | **4672.274** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 19188.781 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18267.001 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1101.517 ms |
| MFU(Σ sol_math / 每步实测) | 95.20% |
| MBU(Σ sol_mem / 每步实测)  | 5.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12603.574 | 65.7% | 1 |
| MoE 计算 | 3387.841 | 17.7% | 1 |
| GEMM | 2276.018 | 11.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 874.496 | 4.6% | 2 |
| Elementwise / Norm | 46.852 | 0.2% | 4 |
| **合计** | **19188.781** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 8745.024 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7469.009 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1729.974 ms |
| MFU(Σ sol_math / 每步实测) | 85.41% |
| MBU(Σ sol_mem / 每步实测)  | 19.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **189.77** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6020.060 | 68.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1119.355 | 12.8% | 2 |
| MoE 计算 | 859.665 | 9.8% | 1 |
| GEMM | 590.747 | 6.8% | 8 |
| Elementwise / Norm | 155.197 | 1.8% | 4 |
| **合计** | **8745.024** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 19799.921 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11451.460 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8834.921 ms |
| MFU(Σ sol_math / 每步实测) | 57.84% |
| MBU(Σ sol_mem / 每步实测)  | 44.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9337.684 | 47.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8161.963 | 41.2% | 2 |
| MoE 计算 | 1252.699 | 6.3% | 1 |
| GEMM | 862.817 | 4.4% | 8 |
| Elementwise / Norm | 184.759 | 0.9% | 4 |
| **合计** | **19799.921** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 21683.164 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12763.810 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9165.332 ms |
| MFU(Σ sol_math / 每步实测) | 58.87% |
| MBU(Σ sol_mem / 每步实测)  | 42.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10400.510 | 48.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8814.920 | 40.7% | 2 |
| MoE 计算 | 1400.675 | 6.5% | 1 |
| GEMM | 963.594 | 4.4% | 8 |
| Elementwise / Norm | 103.465 | 0.5% | 4 |
| **合计** | **21683.164** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 31476.566 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15515.486 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17063.571 ms |
| MFU(Σ sol_math / 每步实测) | 49.29% |
| MBU(Σ sol_mem / 每步实测)  | 54.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15670.968 | 49.8% | 2 |
| Attention | 10705.127 | 34.0% | 1 |
| MoE 计算 | 2877.538 | 9.1% | 1 |
| GEMM | 1935.530 | 6.1% | 8 |
| Elementwise / Norm | 287.403 | 0.9% | 4 |
| **合计** | **31476.566** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 15790.616 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7489.400 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8664.438 ms |
| MFU(Σ sol_math / 每步实测) | 47.43% |
| MBU(Σ sol_mem / 每步实测)  | 54.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8161.963 | 51.7% | 2 |
| Attention | 6106.266 | 38.7% | 1 |
| MoE 计算 | 819.704 | 5.2% | 1 |
| GEMM | 564.730 | 3.6% | 8 |
| Elementwise / Norm | 137.953 | 0.9% | 4 |
| **合计** | **15790.616** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 12044.402 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7563.223 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4654.810 ms |
| MFU(Σ sol_math / 每步实测) | 62.79% |
| MBU(Σ sol_mem / 每步实测)  | 38.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6165.122 | 51.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4407.460 | 36.6% | 2 |
| MoE 计算 | 828.592 | 6.9% | 1 |
| GEMM | 570.194 | 4.7% | 8 |
| Elementwise / Norm | 73.034 | 0.6% | 4 |
| **合计** | **12044.402** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b300_sxm | gb300 | ascend_950pr | gb200 | b200_sxm | mi355x | rtx_pro_6000 | h20_96gb | h800_sxm | h100_sxm | h200_sxm | ppu_m530 | mi308x | rtx4090 | rtx4090_48gb | ppu_m890l | rtx5090 | l20 | rtx_pro_5000 | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 278 GiB | 128 GiB | 185 GiB | 180 GiB | 288 GiB | 96 GiB | 96 GiB | 80 GiB | 80 GiB | 141 GiB | 64 GiB | 192 GiB | 24 GiB | 48 GiB | 96 GiB | 32 GiB | 48 GiB | 72 GiB | 144 GiB | b300_sxm=2.04×, gb300=1.97×, ascend_950pr=0.91×, gb200=1.31×, b200_sxm=1.28×, mi355x=2.04×, rtx_pro_6000=0.68×, h20_96gb=0.68×, h800_sxm=0.57×, h100_sxm=0.57×, h200_sxm=1.00×, ppu_m530=0.45×, mi308x=1.36×, rtx4090=0.17×, rtx4090_48gb=0.34×, ppu_m890l=0.68×, rtx5090=0.23×, l20=0.34×, rtx_pro_5000=0.51×, ppu_m890p=1.02× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.6 TB/s | 4.1 TB/s | 3.4 TB/s | 3.4 TB/s | 4.8 TB/s | 2.4 TB/s | 5.3 TB/s | 1.0 TB/s | 1.0 TB/s | 3.4 TB/s | 1.8 TB/s | 0.9 TB/s | 1.3 TB/s | 3.4 TB/s | b300_sxm=1.95×, gb300=1.95×, ascend_950pr=0.39×, gb200=1.95×, b200_sxm=1.95×, mi355x=1.95×, rtx_pro_6000=0.39×, h20_96gb=1.00×, h800_sxm=0.82×, h100_sxm=0.82×, h200_sxm=1.17×, ppu_m530=0.59×, mi308x=1.29×, rtx4090=0.25×, rtx4090_48gb=0.25×, ppu_m890l=0.83×, rtx5090=0.44×, l20=0.21×, rtx_pro_5000=0.33×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2517 TFLOPS | 468 TFLOPS | 148 TFLOPS | 989 TFLOPS | 989 TFLOPS | 989 TFLOPS | 246 TFLOPS | 203 TFLOPS | 330 TFLOPS | 330 TFLOPS | 383 TFLOPS | 419 TFLOPS | 239 TFLOPS | 274 TFLOPS | 415 TFLOPS | b300_sxm=15.20×, gb300=16.89×, ascend_950pr=2.87×, gb200=16.89×, b200_sxm=15.20×, mi355x=17.00×, rtx_pro_6000=3.16×, h20_96gb=1.00×, h800_sxm=6.68×, h100_sxm=6.68×, h200_sxm=6.68×, ppu_m530=1.66×, mi308x=1.37×, rtx4090=2.23×, rtx4090_48gb=2.23×, ppu_m890l=2.59×, rtx5090=2.83×, l20=1.61×, rtx_pro_5000=1.85×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 5033 TFLOPS | 1000 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 491 TFLOPS | 406 TFLOPS | 661 TFLOPS | 661 TFLOPS | 766 TFLOPS | 838 TFLOPS | 478 TFLOPS | 549 TFLOPS | 830 TFLOPS | b300_sxm=15.20×, gb300=16.89×, ascend_950pr=2.70×, gb200=16.89×, b200_sxm=15.20×, mi355x=17.00×, rtx_pro_6000=3.38×, h20_96gb=1.00×, h800_sxm=6.69×, h100_sxm=6.68×, h200_sxm=6.68×, ppu_m530=1.66×, mi308x=1.37×, rtx4090=2.23×, rtx4090_48gb=2.23×, ppu_m890l=2.59×, rtx5090=2.83×, l20=1.61×, rtx_pro_5000=1.85×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | 13125 TFLOPS | 15000 TFLOPS | 1600 TFLOPS | 10000 TFLOPS | 9000 TFLOPS | 10066 TFLOPS | 2000 TFLOPS | — | — | — | — | 982 TFLOPS | — | — | — | 1532 TFLOPS | 1678 TFLOPS | — | 1098 TFLOPS | 1660 TFLOPS | b300_sxm=—, gb300=—, ascend_950pr=—, gb200=—, b200_sxm=—, mi355x=—, rtx_pro_6000=—, h20_96gb=—, h800_sxm=—, h100_sxm=—, h200_sxm=—, ppu_m530=—, mi308x=—, rtx4090=—, rtx4090_48gb=—, ppu_m890l=—, rtx5090=—, l20=—, rtx_pro_5000=—, ppu_m890p=— |
| TDP | 400 W | 1400 W | 1400 W | 600 W | 1200 W | 1000 W | 750 W | 600 W | 500 W | 700 W | 700 W | 700 W | 450 W | 650 W | 450 W | 450 W | 850 W | 575 W | 275 W | 250 W | 1000 W | b300_sxm=3.50×, gb300=3.50×, ascend_950pr=1.50×, gb200=3.00×, b200_sxm=2.50×, mi355x=1.88×, rtx_pro_6000=1.50×, h20_96gb=1.25×, h800_sxm=1.75×, h100_sxm=1.75×, h200_sxm=1.75×, ppu_m530=1.12×, mi308x=1.62×, rtx4090=1.12×, rtx4090_48gb=1.12×, ppu_m890l=2.12×, rtx5090=1.44×, l20=0.69×, rtx_pro_5000=0.62×, ppu_m890p=2.50× |
| SM 架构版本 | 90 | 103 | 103 | 0 | 100 | 100 | 0 | 100 | 90 | 90 | 90 | 90 | 0 | 0 | 89 | 89 | 0 | 100 | 89 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 150 GB/s | 900 GB/s | 900 GB/s | 538 GB/s | 48 GB/s | 450 GB/s | 200 GB/s | 450 GB/s | 450 GB/s | 400 GB/s | 448 GB/s | 28 GB/s | 28 GB/s | 800 GB/s | 48 GB/s | 25 GB/s | 48 GB/s | 800 GB/s | b300_sxm=2.00×, gb300=2.00×, ascend_950pr=0.33×, gb200=2.00×, b200_sxm=2.00×, mi355x=1.19×, rtx_pro_6000=0.11×, h20_96gb=1.00×, h800_sxm=0.44×, h100_sxm=1.00×, h200_sxm=1.00×, ppu_m530=0.89×, mi308x=1.00×, rtx4090=0.06×, rtx4090_48gb=0.06×, ppu_m890l=1.78×, rtx5090=0.11×, l20=0.06×, rtx_pro_5000=0.11×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | b300_sxm=2.00×, gb300=18.00×, ascend_950pr=1.00×, gb200=18.00×, b200_sxm=2.00×, mi355x=1.00×, rtx_pro_6000=1.00×, h20_96gb=1.00×, h800_sxm=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, ppu_m530=8.00×, mi308x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, ppu_m890l=16.00×, rtx5090=1.00×, l20=1.00×, rtx_pro_5000=1.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | fullmesh | pcie | nvswitch | nvswitch | nvswitch | nvswitch | icn_switch | fullmesh | pcie | pcie | icn_switch | pcie | pcie | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | b300_sxm=2.00×, gb300=1.00×, ascend_950pr=1.00×, gb200=1.00×, b200_sxm=2.00×, mi355x=1.00×, rtx_pro_6000=1.00×, h20_96gb=1.00×, h800_sxm=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, ppu_m530=2.00×, mi308x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, ppu_m890l=2.00×, rtx5090=1.00×, l20=0.50×, rtx_pro_5000=1.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | gb300 | ascend_950pr | gb200 | b200_sxm | mi355x | rtx_pro_6000 | h20_96gb | h800_sxm | h100_sxm | h200_sxm | ppu_m530 | mi308x | rtx4090 | rtx4090_48gb | ppu_m890l | rtx5090 | l20 | rtx_pro_5000 | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 64 | 4 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | — |
| TTFT | 86548.385 ms | 5838.125 ms | 12304.282 ms | 29528.700 ms | 12455.665 ms | 5997.214 ms | 6047.899 ms | 40827.891 ms | 86548.385 ms | 16738.378 ms | 14563.018 ms | 14518.023 ms | 64166.368 ms | 63584.265 ms | 66448.597 ms | 66448.597 ms | 38712.386 ms | 43792.458 ms | 84360.668 ms | 58273.463 ms | 36418.356 ms | b300_sxm=0.07×, gb300=0.14×, ascend_950pr=0.34×, gb200=0.14×, b200_sxm=0.07×, mi355x=0.07×, rtx_pro_6000=0.47×, h20_96gb=1.00×, h800_sxm=0.19×, h100_sxm=0.17×, h200_sxm=0.17×, ppu_m530=0.74×, mi308x=0.73×, rtx4090=0.77×, rtx4090_48gb=0.77×, ppu_m890l=0.45×, rtx5090=0.51×, l20=0.97×, rtx_pro_5000=0.67×, ppu_m890p=0.42×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, gb300=—, ascend_950pr=—, gb200=—, b200_sxm=—, mi355x=—, rtx_pro_6000=—, h20_96gb=—, h800_sxm=—, h100_sxm=—, h200_sxm=—, ppu_m530=—, mi308x=—, rtx4090=—, rtx4090_48gb=—, ppu_m890l=—, rtx5090=—, l20=—, rtx_pro_5000=—, ppu_m890p=—  (越低越好) |
| tokens/s/gpu | 0.012 | 0.171 | 0.081 | 0.034 | 0.080 | 0.167 | 0.165 | 0.024 | 0.012 | 0.060 | 0.069 | 0.069 | 0.016 | 0.016 | 0.015 | 0.015 | 0.026 | 0.023 | 0.012 | 0.017 | 0.027 | b300_sxm=14.25×, gb300=6.75×, ascend_950pr=2.83×, gb200=6.67×, b200_sxm=13.92×, mi355x=13.75×, rtx_pro_6000=2.00×, h20_96gb=1.00×, h800_sxm=5.00×, h100_sxm=5.75×, h200_sxm=5.75×, ppu_m530=1.33×, mi308x=1.33×, rtx4090=1.25×, rtx4090_48gb=1.25×, ppu_m890l=2.17×, rtx5090=1.92×, l20=1.00×, rtx_pro_5000=1.42×, ppu_m890p=2.25×  (越高越好) |
| Σ sol_math(SDK 口径) | 84685.479 ms | 4905.144 ms | 4405.952 ms | 26978.132 ms | 4557.809 ms | 5064.233 ms | 4527.763 ms | 24191.521 ms | 84685.479 ms | 12671.688 ms | 12672.852 ms | 12672.852 ms | 46328.630 ms | 61741.138 ms | 37969.712 ms | 37969.712 ms | 29750.714 ms | 27191.327 ms | 52441.217 ms | 41578.280 ms | 27456.683 ms | b300_sxm=0.06×, gb300=0.05×, ascend_950pr=0.32×, gb200=0.05×, b200_sxm=0.06×, mi355x=0.05×, rtx_pro_6000=0.29×, h20_96gb=1.00×, h800_sxm=0.15×, h100_sxm=0.15×, h200_sxm=0.15×, ppu_m530=0.55×, mi308x=0.73×, rtx4090=0.45×, rtx4090_48gb=0.45×, ppu_m890l=0.35×, rtx5090=0.32×, l20=0.62×, rtx_pro_5000=0.49×, ppu_m890p=0.32×  (越低越好) |
| Σ sol_mem(SDK 口径) | 2292.605 ms | 1086.330 ms | 8043.271 ms | 3362.645 ms | 8043.271 ms | 1086.330 ms | 1673.485 ms | 17404.553 ms | 2292.605 ms | 4592.573 ms | 2416.050 ms | 2212.194 ms | 18322.462 ms | 2175.536 ms | 30226.614 ms | 30226.614 ms | 9303.830 ms | 17282.682 ms | 33958.469 ms | 17607.975 ms | 9303.830 ms | b300_sxm=0.47×, gb300=3.51×, ascend_950pr=1.47×, gb200=3.51×, b200_sxm=0.47×, mi355x=0.73×, rtx_pro_6000=7.59×, h20_96gb=1.00×, h800_sxm=2.00×, h100_sxm=1.05×, h200_sxm=0.96×, ppu_m530=7.99×, mi308x=0.95×, rtx4090=13.18×, rtx4090_48gb=13.18×, ppu_m890l=4.06×, rtx5090=7.54×, l20=14.81×, rtx_pro_5000=7.68×, ppu_m890p=4.06×  (越低越好) |
| MFU | 97.85 % | 84.02 % | 35.81 % | 91.36 % | 36.59 % | 84.44 % | 74.87 % | 59.25 % | 97.85 % | 75.70 % | 87.02 % | 87.29 % | 72.20 % | 97.10 % | 57.14 % | 57.14 % | 76.85 % | 62.09 % | 62.16 % | 71.35 % | 75.39 % | b300_sxm=0.86×, gb300=0.37×, ascend_950pr=0.93×, gb200=0.37×, b200_sxm=0.86×, mi355x=0.77×, rtx_pro_6000=0.61×, h20_96gb=1.00×, h800_sxm=0.77×, h100_sxm=0.89×, h200_sxm=0.89×, ppu_m530=0.74×, mi308x=0.99×, rtx4090=0.58×, rtx4090_48gb=0.58×, ppu_m890l=0.79×, rtx5090=0.63×, l20=0.64×, rtx_pro_5000=0.73×, ppu_m890p=0.77×  (越高越好) |
| MBU | 2.65 % | 18.61 % | 65.37 % | 11.39 % | 64.58 % | 18.11 % | 27.67 % | 42.63 % | 2.65 % | 27.44 % | 16.59 % | 15.24 % | 28.55 % | 3.42 % | 45.49 % | 45.49 % | 24.03 % | 39.46 % | 40.25 % | 30.22 % | 25.55 % | b300_sxm=7.02×, gb300=24.68×, ascend_950pr=4.30×, gb200=24.38×, b200_sxm=6.84×, mi355x=10.45×, rtx_pro_6000=16.09×, h20_96gb=1.00×, h800_sxm=10.36×, h100_sxm=6.26×, h200_sxm=5.75×, ppu_m530=10.78×, mi308x=1.29×, rtx4090=17.17×, rtx4090_48gb=17.17×, ppu_m890l=9.07×, rtx5090=14.90×, l20=15.20×, rtx_pro_5000=11.41×, ppu_m890p=9.64×  (越高越好) |
| 显存合计 / 容量 | 218.9 / 141 GiB (❌ OOM) | 160.6 / 288 GiB (✅) | 101.5 / 278 GiB (✅) | 228.2 / 128 GiB (❌ OOM) | 101.5 / 185 GiB (✅) | 160.6 / 180 GiB (✅) | 160.6 / 288 GiB (✅) | 160.6 / 96 GiB (❌ OOM) | 218.9 / 96 GiB (❌ OOM) | 218.9 / 80 GiB (❌ OOM) | 218.9 / 80 GiB (❌ OOM) | 218.9 / 141 GiB (❌ OOM) | 101.5 / 64 GiB (❌ OOM) | 218.9 / 192 GiB (❌ OOM) | 218.9 / 24 GiB (❌ OOM) | 218.9 / 48 GiB (❌ OOM) | 101.5 / 96 GiB (❌ OOM) | 160.6 / 32 GiB (❌ OOM) | 218.9 / 48 GiB (❌ OOM) | 160.6 / 72 GiB (❌ OOM) | 101.5 / 144 GiB (✅) | — |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | gb300 | ascend_950pr | gb200 | b200_sxm | mi355x | rtx_pro_6000 | h20_96gb | h800_sxm | h100_sxm | h200_sxm | ppu_m530 | mi308x | rtx4090 | rtx4090_48gb | ppu_m890l | rtx5090 | l20 | rtx_pro_5000 | ppu_m890p | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 69149.336 ms | 4548.490 ms | 4093.641 ms | 24080.239 ms | 4093.641 ms | 4548.490 ms | 4066.638 ms | 21867.739 ms | 69149.336 ms | 10347.929 ms | 10347.929 ms | 10347.929 ms | 41602.040 ms | 50414.294 ms | 31012.430 ms | 31012.430 ms | 26720.892 ms | 24425.064 ms | 42820.509 ms | 37350.736 ms | 24660.486 ms | -64600.847 ms | 0.07× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 ms | 870.609 ms | 7835.484 ms | 2238.710 ms | 7835.484 ms | 870.609 ms | 1457.764 ms | 16323.925 ms | 1741.219 ms | 3917.742 ms | 1741.219 ms | 1741.219 ms | 17629.839 ms | 1748.992 ms | 27983.872 ms | 27983.872 ms | 8814.920 ms | 16323.925 ms | 31341.937 ms | 16323.925 ms | 8814.920 ms | -870.609 ms | 0.50× |
| MoE 计算 | 9293.671 ms | 209.594 ms | 183.395 ms | 1719.329 ms | 275.093 ms | 305.659 ms | 273.289 ms | 1375.463 ms | 9293.671 ms | 1390.059 ms | 1390.762 ms | 1390.762 ms | 2801.351 ms | 6775.681 ms | 4161.765 ms | 4161.765 ms | 1795.644 ms | 1639.408 ms | 5755.076 ms | 2505.398 ms | 1657.185 ms | -9084.076 ms | 0.02× |
| GEMM | 6243.029 ms | 147.353 ms | 129.683 ms | 1180.027 ms | 189.369 ms | 210.377 ms | 188.129 ms | 949.785 ms | 6243.029 ms | 934.399 ms | 934.861 ms | 934.649 ms | 1926.209 ms | 4551.594 ms | 2797.841 ms | 2797.841 ms | 1234.862 ms | 1128.154 ms | 3868.340 ms | 1723.886 ms | 1139.697 ms | -6095.676 ms | 0.02× |
| Elementwise / Norm | 121.130 ms | 62.079 ms | 62.079 ms | 310.395 ms | 62.079 ms | 62.079 ms | 62.079 ms | 310.978 ms | 121.130 ms | 148.248 ms | 148.248 ms | 103.465 ms | 206.930 ms | 93.704 ms | 492.690 ms | 492.690 ms | 146.068 ms | 275.907 ms | 574.805 ms | 369.518 ms | 146.068 ms | -59.051 ms | 0.51× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b300_sxm` = **0.2**,后者高 **14.25×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 69149.336  (79.9%) | 4548.490  (77.9%) |
| MoE 计算 | 9293.671  (10.7%) | 209.594  (3.6%) |
| GEMM | 6243.029  (7.2%) | 147.353  (2.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219  (2.0%) | 870.609  (14.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **69149.34 ms**,占 80%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 4548.49 ms(省 64600.85 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **9293.67 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 611.32 ms(省 8682.35 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **6243.03 ms**,占 7%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 410.65 ms(省 5832.38 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 86548.385 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 84685.479 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2292.605 ms |
| MFU(Σ sol_math / 每步实测) | 97.85% |
| MBU(Σ sol_mem / 每步实测)  | 2.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 69149.336 | 79.9% | 1 |
| MoE 计算 | 9293.671 | 10.7% | 1 |
| GEMM | 6243.029 | 7.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 2.0% | 2 |
| Elementwise / Norm | 121.130 | 0.1% | 4 |
| **合计** | **86548.385** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5838.125 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4905.144 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 84.02% |
| MBU(Σ sol_mem / 每步实测)  | 18.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4548.490 | 77.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 14.9% | 2 |
| MoE 计算 | 209.594 | 3.6% | 1 |
| GEMM | 147.353 | 2.5% | 8 |
| Elementwise / Norm | 62.079 | 1.1% | 4 |
| **合计** | **5838.125** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 12304.282 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4405.952 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8043.271 ms |
| MFU(Σ sol_math / 每步实测) | 35.81% |
| MBU(Σ sol_mem / 每步实测)  | 65.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7835.484 | 63.7% | 2 |
| Attention | 4093.641 | 33.3% | 1 |
| MoE 计算 | 183.395 | 1.5% | 1 |
| GEMM | 129.683 | 1.1% | 8 |
| Elementwise / Norm | 62.079 | 0.5% | 4 |
| **合计** | **12304.282** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 29528.700 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26978.132 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3362.645 ms |
| MFU(Σ sol_math / 每步实测) | 91.36% |
| MBU(Σ sol_mem / 每步实测)  | 11.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **228.16** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24080.239 | 81.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2238.710 | 7.6% | 2 |
| MoE 计算 | 1719.329 | 5.8% | 1 |
| GEMM | 1180.027 | 4.0% | 8 |
| Elementwise / Norm | 310.395 | 1.1% | 4 |
| **合计** | **29528.700** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 12455.665 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4557.809 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8043.271 ms |
| MFU(Σ sol_math / 每步实测) | 36.59% |
| MBU(Σ sol_mem / 每步实测)  | 64.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7835.484 | 62.9% | 2 |
| Attention | 4093.641 | 32.9% | 1 |
| MoE 计算 | 275.093 | 2.2% | 1 |
| GEMM | 189.369 | 1.5% | 8 |
| Elementwise / Norm | 62.079 | 0.5% | 4 |
| **合计** | **12455.665** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 5997.214 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5064.233 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 84.44% |
| MBU(Σ sol_mem / 每步实测)  | 18.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4548.490 | 75.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 14.5% | 2 |
| MoE 计算 | 305.659 | 5.1% | 1 |
| GEMM | 210.377 | 3.5% | 8 |
| Elementwise / Norm | 62.079 | 1.0% | 4 |
| **合计** | **5997.214** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 6047.899 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4527.763 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1673.485 ms |
| MFU(Σ sol_math / 每步实测) | 74.87% |
| MBU(Σ sol_mem / 每步实测)  | 27.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4066.638 | 67.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1457.764 | 24.1% | 2 |
| MoE 计算 | 273.289 | 4.5% | 1 |
| GEMM | 188.129 | 3.1% | 8 |
| Elementwise / Norm | 62.079 | 1.0% | 4 |
| **合计** | **6047.899** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 40827.891 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 24191.521 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17404.553 ms |
| MFU(Σ sol_math / 每步实测) | 59.25% |
| MBU(Σ sol_mem / 每步实测)  | 42.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21867.739 | 53.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16323.925 | 40.0% | 2 |
| MoE 计算 | 1375.463 | 3.4% | 1 |
| GEMM | 949.785 | 2.3% | 8 |
| Elementwise / Norm | 310.978 | 0.8% | 4 |
| **合计** | **40827.891** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 86548.385 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 84685.479 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2292.605 ms |
| MFU(Σ sol_math / 每步实测) | 97.85% |
| MBU(Σ sol_mem / 每步实测)  | 2.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 69149.336 | 79.9% | 1 |
| MoE 计算 | 9293.671 | 10.7% | 1 |
| GEMM | 6243.029 | 7.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 2.0% | 2 |
| Elementwise / Norm | 121.130 | 0.1% | 4 |
| **合计** | **86548.385** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 16738.378 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12671.688 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4592.573 ms |
| MFU(Σ sol_math / 每步实测) | 75.70% |
| MBU(Σ sol_mem / 每步实测)  | 27.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10347.929 | 61.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 23.4% | 2 |
| MoE 计算 | 1390.059 | 8.3% | 1 |
| GEMM | 934.399 | 5.6% | 8 |
| Elementwise / Norm | 148.248 | 0.9% | 4 |
| **合计** | **16738.378** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 14563.018 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12672.852 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2416.050 ms |
| MFU(Σ sol_math / 每步实测) | 87.02% |
| MBU(Σ sol_mem / 每步实测)  | 16.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10347.929 | 71.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 12.0% | 2 |
| MoE 计算 | 1390.762 | 9.5% | 1 |
| GEMM | 934.861 | 6.4% | 8 |
| Elementwise / Norm | 148.248 | 1.0% | 4 |
| **合计** | **14563.018** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 14518.023 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12672.852 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2212.194 ms |
| MFU(Σ sol_math / 每步实测) | 87.29% |
| MBU(Σ sol_mem / 每步实测)  | 15.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10347.929 | 71.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 12.0% | 2 |
| MoE 计算 | 1390.762 | 9.6% | 1 |
| GEMM | 934.649 | 6.4% | 8 |
| Elementwise / Norm | 103.465 | 0.7% | 4 |
| **合计** | **14518.023** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 64166.368 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 46328.630 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18322.462 ms |
| MFU(Σ sol_math / 每步实测) | 72.20% |
| MBU(Σ sol_mem / 每步实测)  | 28.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41602.040 | 64.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17629.839 | 27.5% | 2 |
| MoE 计算 | 2801.351 | 4.4% | 1 |
| GEMM | 1926.209 | 3.0% | 8 |
| Elementwise / Norm | 206.930 | 0.3% | 4 |
| **合计** | **64166.368** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 63584.265 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 61741.138 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2175.536 ms |
| MFU(Σ sol_math / 每步实测) | 97.10% |
| MBU(Σ sol_mem / 每步实测)  | 3.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 50414.294 | 79.3% | 1 |
| MoE 计算 | 6775.681 | 10.7% | 1 |
| GEMM | 4551.594 | 7.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1748.992 | 2.8% | 2 |
| Elementwise / Norm | 93.704 | 0.1% | 4 |
| **合计** | **63584.265** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 66448.597 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 37969.712 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30226.614 ms |
| MFU(Σ sol_math / 每步实测) | 57.14% |
| MBU(Σ sol_mem / 每步实测)  | 45.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31012.430 | 46.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27983.872 | 42.1% | 2 |
| MoE 计算 | 4161.765 | 6.3% | 1 |
| GEMM | 2797.841 | 4.2% | 8 |
| Elementwise / Norm | 492.690 | 0.7% | 4 |
| **合计** | **66448.597** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 66448.597 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 37969.712 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30226.614 ms |
| MFU(Σ sol_math / 每步实测) | 57.14% |
| MBU(Σ sol_mem / 每步实测)  | 45.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31012.430 | 46.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27983.872 | 42.1% | 2 |
| MoE 计算 | 4161.765 | 6.3% | 1 |
| GEMM | 2797.841 | 4.2% | 8 |
| Elementwise / Norm | 492.690 | 0.7% | 4 |
| **合计** | **66448.597** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 38712.386 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 29750.714 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9303.830 ms |
| MFU(Σ sol_math / 每步实测) | 76.85% |
| MBU(Σ sol_mem / 每步实测)  | 24.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26720.892 | 69.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8814.920 | 22.8% | 2 |
| MoE 计算 | 1795.644 | 4.6% | 1 |
| GEMM | 1234.862 | 3.2% | 8 |
| Elementwise / Norm | 146.068 | 0.4% | 4 |
| **合计** | **38712.386** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 43792.458 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27191.327 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17282.682 ms |
| MFU(Σ sol_math / 每步实测) | 62.09% |
| MBU(Σ sol_mem / 每步实测)  | 39.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24425.064 | 55.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16323.925 | 37.3% | 2 |
| MoE 计算 | 1639.408 | 3.7% | 1 |
| GEMM | 1128.154 | 2.6% | 8 |
| Elementwise / Norm | 275.907 | 0.6% | 4 |
| **合计** | **43792.458** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 84360.668 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 52441.217 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33958.469 ms |
| MFU(Σ sol_math / 每步实测) | 62.16% |
| MBU(Σ sol_mem / 每步实测)  | 40.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42820.509 | 50.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31341.937 | 37.2% | 2 |
| MoE 计算 | 5755.076 | 6.8% | 1 |
| GEMM | 3868.340 | 4.6% | 8 |
| Elementwise / Norm | 574.805 | 0.7% | 4 |
| **合计** | **84360.668** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 58273.463 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41578.280 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17607.975 ms |
| MFU(Σ sol_math / 每步实测) | 71.35% |
| MBU(Σ sol_mem / 每步实测)  | 30.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37350.736 | 64.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16323.925 | 28.0% | 2 |
| MoE 计算 | 2505.398 | 4.3% | 1 |
| GEMM | 1723.886 | 3.0% | 8 |
| Elementwise / Norm | 369.518 | 0.6% | 4 |
| **合计** | **58273.463** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 36418.356 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27456.683 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9303.830 ms |
| MFU(Σ sol_math / 每步实测) | 75.39% |
| MBU(Σ sol_mem / 每步实测)  | 25.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24660.486 | 67.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8814.920 | 24.2% | 2 |
| MoE 计算 | 1657.185 | 4.6% | 1 |
| GEMM | 1139.697 | 3.1% | 8 |
| Elementwise / Norm | 146.068 | 0.4% | 4 |
| **合计** | **36418.356** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | gb300 | h100_sxm | h200_sxm | h800_sxm | l20 | rtx_pro_6000 | mi308x | ppu_m890p | rtx5090 | ascend_950pr | rtx_pro_5000 | mi355x | rtx4090_48gb | ppu_m530 | rtx4090 | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 96 GiB | 288 GiB | 185 GiB | 278 GiB | 80 GiB | 141 GiB | 80 GiB | 48 GiB | 96 GiB | 192 GiB | 144 GiB | 32 GiB | 128 GiB | 72 GiB | 288 GiB | 48 GiB | 64 GiB | 24 GiB | 96 GiB | b200_sxm=1.28×, h20_96gb=0.68×, b300_sxm=2.04×, gb200=1.31×, gb300=1.97×, h100_sxm=0.57×, h200_sxm=1.00×, h800_sxm=0.57×, l20=0.34×, rtx_pro_6000=0.68×, mi308x=1.36×, ppu_m890p=1.02×, rtx5090=0.23×, ascend_950pr=0.91×, rtx_pro_5000=0.51×, mi355x=2.04×, rtx4090_48gb=0.34×, ppu_m530=0.45×, rtx4090=0.17×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 4.8 TB/s | 3.4 TB/s | 0.9 TB/s | 1.6 TB/s | 5.3 TB/s | 3.4 TB/s | 1.8 TB/s | 1.6 TB/s | 1.3 TB/s | 8.0 TB/s | 1.0 TB/s | 2.4 TB/s | 1.0 TB/s | 3.4 TB/s | b200_sxm=1.95×, h20_96gb=1.00×, b300_sxm=1.95×, gb200=1.95×, gb300=1.95×, h100_sxm=0.82×, h200_sxm=1.17×, h800_sxm=0.82×, l20=0.21×, rtx_pro_6000=0.39×, mi308x=1.29×, ppu_m890p=0.83×, rtx5090=0.44×, ascend_950pr=0.39×, rtx_pro_5000=0.33×, mi355x=1.95×, rtx4090_48gb=0.25×, ppu_m530=0.59×, rtx4090=0.25×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 989 TFLOPS | 239 TFLOPS | 468 TFLOPS | 203 TFLOPS | 415 TFLOPS | 419 TFLOPS | 425 TFLOPS | 274 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 246 TFLOPS | 330 TFLOPS | 383 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h200_sxm=6.68×, h800_sxm=6.68×, l20=1.61×, rtx_pro_6000=3.16×, mi308x=1.37×, ppu_m890p=2.80×, rtx5090=2.83×, ascend_950pr=2.87×, rtx_pro_5000=1.85×, mi355x=17.00×, rtx4090_48gb=2.23×, ppu_m530=1.66×, rtx4090=2.23×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 478 TFLOPS | 1000 TFLOPS | 406 TFLOPS | 830 TFLOPS | 838 TFLOPS | 800 TFLOPS | 549 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 491 TFLOPS | 661 TFLOPS | 766 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h200_sxm=6.68×, h800_sxm=6.69×, l20=1.61×, rtx_pro_6000=3.38×, mi308x=1.37×, ppu_m890p=2.80×, rtx5090=2.83×, ascend_950pr=2.70×, rtx_pro_5000=1.85×, mi355x=17.00×, rtx4090_48gb=2.23×, ppu_m530=1.66×, rtx4090=2.23×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | 13125 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | — | — | — | 2000 TFLOPS | — | 1660 TFLOPS | 1678 TFLOPS | 1600 TFLOPS | 1098 TFLOPS | 10066 TFLOPS | — | 982 TFLOPS | — | 1532 TFLOPS | b200_sxm=—, h20_96gb=—, b300_sxm=—, gb200=—, gb300=—, h100_sxm=—, h200_sxm=—, h800_sxm=—, l20=—, rtx_pro_6000=—, mi308x=—, ppu_m890p=—, rtx5090=—, ascend_950pr=—, rtx_pro_5000=—, mi355x=—, rtx4090_48gb=—, ppu_m530=—, rtx4090=—, ppu_m890l=— |
| TDP | 400 W | 1000 W | 500 W | 1400 W | 1200 W | 1400 W | 700 W | 700 W | 700 W | 275 W | 600 W | 650 W | 1000 W | 575 W | 600 W | 250 W | 750 W | 450 W | 450 W | 450 W | 850 W | b200_sxm=2.50×, h20_96gb=1.25×, b300_sxm=3.50×, gb200=3.00×, gb300=3.50×, h100_sxm=1.75×, h200_sxm=1.75×, h800_sxm=1.75×, l20=0.69×, rtx_pro_6000=1.50×, mi308x=1.62×, ppu_m890p=2.50×, rtx5090=1.44×, ascend_950pr=1.50×, rtx_pro_5000=0.62×, mi355x=1.88×, rtx4090_48gb=1.12×, ppu_m530=1.12×, rtx4090=1.12×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 100 | 90 | 103 | 100 | 103 | 90 | 90 | 90 | 89 | 100 | 0 | 0 | 100 | 0 | 100 | 0 | 89 | 0 | 89 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 4 | 8 | 8 | 8 | 64 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 25 GB/s | 48 GB/s | 448 GB/s | 800 GB/s | 48 GB/s | 150 GB/s | 48 GB/s | 538 GB/s | 28 GB/s | 400 GB/s | 28 GB/s | 800 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=2.00×, gb300=2.00×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=0.44×, l20=0.06×, rtx_pro_6000=0.11×, mi308x=1.00×, ppu_m890p=1.78×, rtx5090=0.11×, ascend_950pr=0.33×, rtx_pro_5000=0.11×, mi355x=1.19×, rtx4090_48gb=0.06×, ppu_m530=0.89×, rtx4090=0.06×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=18.00×, gb300=18.00×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=1.00×, l20=1.00×, rtx_pro_6000=1.00×, mi308x=1.00×, ppu_m890p=16.00×, rtx5090=1.00×, ascend_950pr=1.00×, rtx_pro_5000=1.00×, mi355x=1.00×, rtx4090_48gb=1.00×, ppu_m530=8.00×, rtx4090=1.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | fullmesh | icn_switch | pcie | fullmesh | pcie | fullmesh | pcie | icn_switch | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, b300_sxm=2.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, h800_sxm=1.00×, l20=0.50×, rtx_pro_6000=1.00×, mi308x=1.00×, ppu_m890p=2.00×, rtx5090=1.00×, ascend_950pr=1.00×, rtx_pro_5000=1.00×, mi355x=1.00×, rtx4090_48gb=0.50×, ppu_m530=2.00×, rtx4090=0.50×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | gb300 | h100_sxm | h200_sxm | h800_sxm | l20 | rtx_pro_6000 | mi308x | ppu_m890p | rtx5090 | ascend_950pr | rtx_pro_5000 | mi355x | rtx4090_48gb | ppu_m530 | rtx4090 | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **20** | **1** | **37** | **6** | **7** | **1** | **1** | **1** | **1** | **2** | **3** | **4** | **1** | **1** | **1** | **28** | **1** | **2** | **1** | **4** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 160 | 8 | 296 | 384 | 448 | 8 | 8 | 8 | 8 | 16 | 24 | 256 | 8 | 4 | 8 | 224 | 8 | 128 | 8 | 256 | — |
| TTFT | 1819.784 ms | 2947.032 ms | 1819.784 ms | 4991.363 ms | 4325.247 ms | 4963.232 ms | 407.421 ms | 403.657 ms | 588.707 ms | 4888.170 ms | 4666.428 ms | 4060.312 ms | 4501.379 ms | 2382.680 ms | 579.562 ms | 2588.861 ms | 4981.811 ms | 4188.215 ms | 4252.636 ms | 4188.215 ms | 4628.043 ms | b200_sxm=1.62×, h20_96gb=1.00×, b300_sxm=2.74×, gb200=2.38×, gb300=2.73×, h100_sxm=0.22×, h200_sxm=0.22×, h800_sxm=0.32×, l20=2.69×, rtx_pro_6000=2.56×, mi308x=2.23×, ppu_m890p=2.47×, rtx5090=1.31×, ascend_950pr=0.32×, rtx_pro_5000=1.42×, mi355x=2.74×, rtx4090_48gb=2.30×, ppu_m530=2.34×, rtx4090=2.30×, ppu_m890l=2.54×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, h20_96gb=—, b300_sxm=—, gb200=—, gb300=—, h100_sxm=—, h200_sxm=—, h800_sxm=—, l20=—, rtx_pro_6000=—, mi308x=—, ppu_m890p=—, rtx5090=—, ascend_950pr=—, rtx_pro_5000=—, mi355x=—, rtx4090_48gb=—, ppu_m530=—, rtx4090=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 0.550 | 6.786 | 0.550 | 7.413 | 1.387 | 1.410 | 2.454 | 2.477 | 1.699 | 0.205 | 0.429 | 0.739 | 0.889 | 0.420 | 1.725 | 0.386 | 5.620 | 0.239 | 0.470 | 0.239 | 0.864 | b200_sxm=12.34×, h20_96gb=1.00×, b300_sxm=13.48×, gb200=2.52×, gb300=2.56×, h100_sxm=4.46×, h200_sxm=4.50×, h800_sxm=3.09×, l20=0.37×, rtx_pro_6000=0.78×, mi308x=1.34×, ppu_m890p=1.62×, rtx5090=0.76×, ascend_950pr=3.14×, rtx_pro_5000=0.70×, mi355x=10.22×, rtx4090_48gb=0.43×, ppu_m530=0.85×, rtx4090=0.43×, ppu_m890l=1.57×  (越高越好) |
| Σ sol_math(SDK 口径) | 1241.138 ms | 1000.049 ms | 1241.138 ms | 1482.199 ms | 270.013 ms | 248.578 ms | 185.732 ms | 185.732 ms | 185.659 ms | 768.571 ms | 461.324 ms | 2714.608 ms | 1084.390 ms | 268.307 ms | 275.187 ms | 410.131 ms | 1251.782 ms | 555.979 ms | 915.858 ms | 555.979 ms | 1174.992 ms | b200_sxm=0.81×, h20_96gb=1.00×, b300_sxm=1.19×, gb200=0.22×, gb300=0.20×, h100_sxm=0.15×, h200_sxm=0.15×, h800_sxm=0.15×, l20=0.62×, rtx_pro_6000=0.37×, mi308x=2.19×, ppu_m890p=0.87×, rtx5090=0.22×, ascend_950pr=0.22×, rtx_pro_5000=0.33×, mi355x=1.01×, rtx4090_48gb=0.45×, ppu_m530=0.74×, rtx4090=0.45×, ppu_m890l=0.95×  (越低越好) |
| Σ sol_mem(SDK 口径) | 176.611 ms | 1355.314 ms | 176.611 ms | 2498.497 ms | 3017.765 ms | 3520.315 ms | 191.787 ms | 166.726 ms | 327.820 ms | 2280.536 ms | 2221.128 ms | 430.255 ms | 2330.300 ms | 1123.475 ms | 301.387 ms | 1158.499 ms | 2920.804 ms | 2024.705 ms | 2297.484 ms | 2024.705 ms | 2330.300 ms | b200_sxm=7.67×, h20_96gb=1.00×, b300_sxm=14.15×, gb200=17.09×, gb300=19.93×, h100_sxm=1.09×, h200_sxm=0.94×, h800_sxm=1.86×, l20=12.91×, rtx_pro_6000=12.58×, mi308x=2.44×, ppu_m890p=13.19×, rtx5090=6.36×, ascend_950pr=1.71×, rtx_pro_5000=6.56×, mi355x=16.54×, rtx4090_48gb=11.46×, ppu_m530=13.01×, rtx4090=11.46×, ppu_m890l=13.19×  (越低越好) |
| MFU | 68.20 % | 33.93 % | 68.20 % | 29.70 % | 6.24 % | 5.01 % | 45.59 % | 46.01 % | 31.54 % | 15.72 % | 9.89 % | 66.86 % | 24.09 % | 11.26 % | 47.48 % | 15.84 % | 25.13 % | 13.27 % | 21.54 % | 13.27 % | 25.39 % | b200_sxm=0.50×, h20_96gb=1.00×, b300_sxm=0.44×, gb200=0.09×, gb300=0.07×, h100_sxm=0.67×, h200_sxm=0.67×, h800_sxm=0.46×, l20=0.23×, rtx_pro_6000=0.14×, mi308x=0.98×, ppu_m890p=0.35×, rtx5090=0.17×, ascend_950pr=0.70×, rtx_pro_5000=0.23×, mi355x=0.37×, rtx4090_48gb=0.19×, ppu_m530=0.32×, rtx4090=0.19×, ppu_m890l=0.37×  (越高越好) |
| MBU | 9.71 % | 45.99 % | 9.71 % | 50.06 % | 69.77 % | 70.93 % | 47.07 % | 41.30 % | 55.68 % | 46.65 % | 47.60 % | 10.60 % | 51.77 % | 47.15 % | 52.00 % | 44.75 % | 58.63 % | 48.34 % | 54.02 % | 48.34 % | 50.35 % | b200_sxm=4.74×, h20_96gb=1.00×, b300_sxm=5.16×, gb200=7.19×, gb300=7.31×, h100_sxm=4.85×, h200_sxm=4.26×, h800_sxm=5.74×, l20=4.81×, rtx_pro_6000=4.90×, mi308x=1.09×, ppu_m890p=5.33×, rtx5090=4.86×, ascend_950pr=5.36×, rtx_pro_5000=4.61×, mi355x=6.04×, rtx4090_48gb=4.98×, ppu_m530=5.57×, rtx4090=4.98×, ppu_m890l=5.19×  (越高越好) |
| 显存合计 / 容量 | 146.9 / 141 GiB (❌ OOM) | 179.8 / 180 GiB (✅) | 146.9 / 96 GiB (❌ OOM) | 261.4 / 288 GiB (✅) | 53.5 / 185 GiB (✅) | 58.3 / 278 GiB (✅) | 146.9 / 80 GiB (❌ OOM) | 146.9 / 141 GiB (❌ OOM) | 146.9 / 80 GiB (❌ OOM) | 146.9 / 48 GiB (❌ OOM) | 93.4 / 96 GiB (✅) | 156.5 / 192 GiB (✅) | 43.9 / 144 GiB (✅) | 88.6 / 32 GiB (❌ OOM) | 156.2 / 128 GiB (❌ OOM) | 88.6 / 72 GiB (❌ OOM) | 218.2 / 288 GiB (✅) | 146.9 / 48 GiB (❌ OOM) | 34.3 / 64 GiB (✅) | 146.9 / 24 GiB (❌ OOM) | 43.9 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | gb300 | h100_sxm | h200_sxm | h800_sxm | l20 | rtx_pro_6000 | mi308x | ppu_m890p | rtx5090 | ascend_950pr | rtx_pro_5000 | mi355x | rtx4090_48gb | ppu_m530 | rtx4090 | ppu_m890l |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=20  TPOT=2947.03ms  tok/s/gpu=217168.0 | — | — | — | — | — | max_bs=37  TPOT=4991.36ms  tok/s/gpu=237208.0 | max_bs=6  TPOT=4325.25ms  tok/s/gpu=355124.0 | max_bs=7  TPOT=4963.23ms  tok/s/gpu=361056.0 | — | — | — | — | max_bs=2  TPOT=4666.43ms  tok/s/gpu=13716.0 | max_bs=3  TPOT=4060.31ms  tok/s/gpu=23644.0 | max_bs=4  TPOT=4501.38ms  tok/s/gpu=227484.0 | — | — | — | max_bs=28  TPOT=4981.81ms  tok/s/gpu=179856.0 | — | max_bs=2  TPOT=4252.64ms  tok/s/gpu=120396.0 | — | max_bs=4  TPOT=4628.04ms  tok/s/gpu=221260.0 |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | h20_96gb | b300_sxm | gb200 | gb300 | h100_sxm | h200_sxm | h800_sxm | l20 | rtx_pro_6000 | mi308x | ppu_m890p | rtx5090 | ascend_950pr | rtx_pro_5000 | mi355x | rtx4090_48gb | ppu_m530 | rtx4090 | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 ms | 1451.016 ms | 145.102 ms | 2684.379 ms | 3917.742 ms | 4570.699 ms | 145.102 ms | 145.102 ms | 326.479 ms | 3808.916 ms | 3967.621 ms | 397.864 ms | 2938.307 ms | 1983.810 ms | 169.755 ms | 1983.810 ms | 3095.070 ms | 3400.818 ms | 2938.307 ms | 3400.818 ms | 2938.307 ms | +1305.914 ms | 10.00× |
| MoE 计算 | 726.068 ms | 477.591 ms | 726.068 ms | 605.859 ms | 128.950 ms | 100.294 ms | 108.653 ms | 108.653 ms | 108.598 ms | 449.615 ms | 214.916 ms | 1588.050 ms | 517.870 ms | 128.079 ms | 134.323 ms | 195.734 ms | 597.820 ms | 325.138 ms | 437.711 ms | 325.138 ms | 561.139 ms | -248.477 ms | 0.66× |
| Attention | 450.191 ms | 592.251 ms | 450.191 ms | 1095.665 ms | 159.908 ms | 186.559 ms | 67.369 ms | 67.369 ms | 67.369 ms | 278.779 ms | 284.736 ms | 984.654 ms | 642.200 ms | 159.017 ms | 156.772 ms | 243.169 ms | 741.314 ms | 201.904 ms | 541.693 ms | 201.904 ms | 695.857 ms | +142.060 ms | 1.32× |
| GEMM | 488.408 ms | 328.623 ms | 488.408 ms | 425.462 ms | 88.996 ms | 71.178 ms | 74.163 ms | 73.898 ms | 74.127 ms | 305.400 ms | 150.013 ms | 1067.230 ms | 356.803 ms | 89.666 ms | 93.910 ms | 136.727 ms | 411.258 ms | 221.312 ms | 302.041 ms | 221.312 ms | 386.543 ms | -159.785 ms | 0.67× |
| Elementwise / Norm | 10.015 ms | 97.550 ms | 10.015 ms | 179.999 ms | 29.652 ms | 34.501 ms | 12.134 ms | 8.635 ms | 12.134 ms | 45.459 ms | 49.142 ms | 22.514 ms | 46.198 ms | 22.107 ms | 24.802 ms | 29.421 ms | 136.350 ms | 39.043 ms | 32.885 ms | 39.043 ms | 46.198 ms | +87.535 ms | 9.74× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.6**,`b200_sxm` = **6.8**,后者高 **12.34×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 726.068  (39.9%) | 477.591  (16.2%) |
| GEMM | 488.408  (26.8%) | 328.623  (11.2%) |
| Attention | 450.191  (24.7%) | 592.251  (20.1%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102  (8.0%) | 1451.016  (49.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **726.07 ms**,占 40%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 47.76 ms(省 678.31 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **488.41 ms**,占 27%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 32.13 ms(省 456.28 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **450.19 ms**,占 25%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 29.61 ms(省 420.58 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 1819.784 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1241.138 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 176.611 ms |
| MFU(Σ sol_math / 每步实测) | 68.20% |
| MBU(Σ sol_mem / 每步实测)  | 9.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 726.068 | 39.9% | 1 |
| GEMM | 488.408 | 26.8% | 8 |
| Attention | 450.191 | 24.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 8.0% | 2 |
| Elementwise / Norm | 10.015 | 0.6% | 4 |
| **合计** | **1819.784** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.682829` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2947.032 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **217168.0** |
| prefill tokens/s(单 prefill worker) | 217168.0 |
| seq/s(请求速率) | 54.292 |
| seq/s/gpu | 6.7860 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.786 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 2.62 |
| 激活 activations | 93.35 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=20
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2947.032 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1000.049 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1355.314 ms |
| MFU(Σ sol_math / 每步实测) | 33.93% |
| MBU(Σ sol_mem / 每步实测)  | 45.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.62 |
| 激活 activations  | 93.35 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1451.016 | 49.2% | 2 |
| Attention | 592.251 | 20.1% | 1 |
| MoE 计算 | 477.591 | 16.2% | 1 |
| GEMM | 328.623 | 11.2% | 8 |
| Elementwise / Norm | 97.550 | 3.3% | 4 |
| **合计** | **2947.032** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786828` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 1819.784 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1241.138 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 176.611 ms |
| MFU(Σ sol_math / 每步实测) | 68.20% |
| MBU(Σ sol_mem / 每步实测)  | 9.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 726.068 | 39.9% | 1 |
| GEMM | 488.408 | 26.8% | 8 |
| Attention | 450.191 | 24.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 8.0% | 2 |
| Elementwise / Norm | 10.015 | 0.6% | 4 |
| **合计** | **1819.784** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.682829` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4991.363 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **237208.0** |
| prefill tokens/s(单 prefill worker) | 237208.0 |
| seq/s(请求速率) | 59.302 |
| seq/s/gpu | 7.4130 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.413 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 4.84 |
| 激活 activations | 172.70 |
| NCCL / 其他       | 4.20 |
| **合计**          | **261.37** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=37
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4991.363 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1482.199 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2498.497 ms |
| MFU(Σ sol_math / 每步实测) | 29.70% |
| MBU(Σ sol_mem / 每步实测)  | 50.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 4.84 |
| 激活 activations  | 172.70 |
| NCCL / 其他        | 4.20 |
| **合计**           | **261.37** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2684.379 | 53.8% | 2 |
| Attention | 1095.665 | 22.0% | 1 |
| MoE 计算 | 605.859 | 12.1% | 1 |
| GEMM | 425.462 | 8.5% | 8 |
| Elementwise / Norm | 179.999 | 3.6% | 4 |
| **合计** | **4991.363** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792826` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798194` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798194` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791642` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4325.247 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **355124.0** |
| prefill tokens/s(单 prefill worker) | 355124.0 |
| seq/s(请求速率) | 88.781 |
| seq/s/gpu | 1.3870 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.387 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.79 |
| 激活 activations | 28.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.51** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4325.247 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 270.013 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3017.765 ms |
| MFU(Σ sol_math / 每步实测) | 6.24% |
| MBU(Σ sol_mem / 每步实测)  | 69.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.79 |
| 激活 activations  | 28.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.51** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 90.6% | 2 |
| Attention | 159.908 | 3.7% | 1 |
| MoE 计算 | 128.950 | 3.0% | 1 |
| GEMM | 88.996 | 2.1% | 8 |
| Elementwise / Norm | 29.652 | 0.7% | 4 |
| **合计** | **4325.247** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.757717` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788993` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788993` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.7511` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4963.232 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **361056.0** |
| prefill tokens/s(单 prefill worker) | 361056.0 |
| seq/s(请求速率) | 90.264 |
| seq/s/gpu | 1.4100 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.410 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.92 |
| 激活 activations | 32.67 |
| NCCL / 其他       | 4.20 |
| **合计**          | **58.31** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=7
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4963.232 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 248.578 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3520.315 ms |
| MFU(Σ sol_math / 每步实测) | 5.01% |
| MBU(Σ sol_mem / 每步实测)  | 70.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.92 |
| 激活 activations  | 32.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **58.31** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4570.699 | 92.1% | 2 |
| Attention | 186.559 | 3.8% | 1 |
| MoE 计算 | 100.294 | 2.0% | 1 |
| GEMM | 71.178 | 1.4% | 8 |
| Elementwise / Norm | 34.501 | 0.7% | 4 |
| **合计** | **4963.232** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.763481` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.790547` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.790547` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.757717` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 407.421 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 185.732 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 191.787 ms |
| MFU(Σ sol_math / 每步实测) | 45.59% |
| MBU(Σ sol_mem / 每步实测)  | 47.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 35.6% | 2 |
| MoE 计算 | 108.653 | 26.7% | 1 |
| GEMM | 74.163 | 18.2% | 8 |
| Attention | 67.369 | 16.5% | 1 |
| Elementwise / Norm | 12.134 | 3.0% | 4 |
| **合计** | **407.421** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.701627` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.772908` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.772908` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.687537` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 403.657 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 185.732 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 166.726 ms |
| MFU(Σ sol_math / 每步实测) | 46.01% |
| MBU(Σ sol_mem / 每步实测)  | 41.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 35.9% | 2 |
| MoE 计算 | 108.653 | 26.9% | 1 |
| GEMM | 73.898 | 18.3% | 8 |
| Attention | 67.369 | 16.7% | 1 |
| Elementwise / Norm | 8.635 | 2.1% | 4 |
| **合计** | **403.657** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.666171` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.761743` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.761743` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.648101` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 588.707 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 185.659 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 327.820 ms |
| MFU(Σ sol_math / 每步实测) | 31.54% |
| MBU(Σ sol_mem / 每步实测)  | 55.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 326.479 | 55.5% | 2 |
| MoE 计算 | 108.598 | 18.4% | 1 |
| GEMM | 74.127 | 12.6% | 8 |
| Attention | 67.369 | 11.4% | 1 |
| Elementwise / Norm | 12.134 | 2.1% | 4 |
| **合计** | **588.707** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.701627` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.772908` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.772908` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.687537` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4888.170 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 768.571 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2280.536 ms |
| MFU(Σ sol_math / 每步实测) | 15.72% |
| MBU(Σ sol_mem / 每步实测)  | 46.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3808.916 | 77.9% | 2 |
| MoE 计算 | 449.615 | 9.2% | 1 |
| GEMM | 305.400 | 6.2% | 8 |
| Attention | 278.779 | 5.7% | 1 |
| Elementwise / Norm | 45.459 | 0.9% | 4 |
| **合计** | **4888.170** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.772081` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792833` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792833` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4666.428 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **13716.0** |
| prefill tokens/s(单 prefill worker) | 13716.0 |
| seq/s(请求速率) | 3.429 |
| seq/s/gpu | 0.4290 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.429 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 0.26 |
| 激活 activations | 9.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **93.42** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4666.428 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 461.324 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2221.128 ms |
| MFU(Σ sol_math / 每步实测) | 9.89% |
| MBU(Σ sol_mem / 每步实测)  | 47.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.26 |
| 激活 activations  | 9.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **93.42** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3967.621 | 85.0% | 2 |
| Attention | 284.736 | 6.1% | 1 |
| MoE 计算 | 214.916 | 4.6% | 1 |
| GEMM | 150.013 | 3.2% | 8 |
| Elementwise / Norm | 49.142 | 1.1% | 4 |
| **合计** | **4666.428** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.774129` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793372` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.793372` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.769979` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4060.312 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **23644.0** |
| prefill tokens/s(单 prefill worker) | 23644.0 |
| seq/s(请求速率) | 5.911 |
| seq/s/gpu | 0.7390 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.739 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 137.91 |
| KV cache         | 0.39 |
| 激活 activations | 14.00 |
| NCCL / 其他       | 4.20 |
| **合计**          | **156.51** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4060.312 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2714.608 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 430.255 ms |
| MFU(Σ sol_math / 每步实测) | 66.86% |
| MBU(Σ sol_mem / 每步实测)  | 10.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.39 |
| 激活 activations  | 14.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **156.51** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1588.050 | 39.1% | 1 |
| GEMM | 1067.230 | 26.3% | 8 |
| Attention | 984.654 | 24.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 397.864 | 9.8% | 2 |
| Elementwise / Norm | 22.514 | 0.6% | 4 |
| **合计** | **4060.312** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.744921` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.78548` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.78548` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.73647` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4501.379 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **227484.0** |
| prefill tokens/s(单 prefill worker) | 227484.0 |
| seq/s(请求速率) | 56.871 |
| seq/s/gpu | 0.8890 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.889 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.52 |
| 激活 activations | 18.67 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.91** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4501.379 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1084.390 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2330.300 ms |
| MFU(Σ sol_math / 每步实测) | 24.09% |
| MBU(Σ sol_mem / 每步实测)  | 51.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.52 |
| 激活 activations  | 18.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.91** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2938.307 | 65.3% | 2 |
| Attention | 642.200 | 14.3% | 1 |
| MoE 计算 | 517.870 | 11.5% | 1 |
| GEMM | 356.803 | 7.9% | 8 |
| Elementwise / Norm | 46.198 | 1.0% | 4 |
| **合计** | **4501.379** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.772518` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.76812` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2382.680 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 268.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1123.475 ms |
| MFU(Σ sol_math / 每步实测) | 11.26% |
| MBU(Σ sol_mem / 每步实测)  | 47.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **88.63** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1983.810 | 83.3% | 2 |
| Attention | 159.017 | 6.7% | 1 |
| MoE 计算 | 128.079 | 5.4% | 1 |
| GEMM | 89.666 | 3.8% | 8 |
| Elementwise / Norm | 22.107 | 0.9% | 4 |
| **合计** | **2382.680** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.743954` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785212` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.785212` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.735368` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 579.562 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 275.187 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 301.387 ms |
| MFU(Σ sol_math / 每步实测) | 47.48% |
| MBU(Σ sol_mem / 每步实测)  | 52.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **156.18** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 169.755 | 29.3% | 2 |
| Attention | 156.772 | 27.1% | 1 |
| MoE 计算 | 134.323 | 23.2% | 1 |
| GEMM | 93.910 | 16.2% | 8 |
| Elementwise / Norm | 24.802 | 4.3% | 4 |
| **合计** | **579.562** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.749791` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.786828` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.786828` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.742029` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2588.861 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 410.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1158.499 ms |
| MFU(Σ sol_math / 每步实测) | 15.84% |
| MBU(Σ sol_mem / 每步实测)  | 44.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **88.63** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1983.810 | 76.6% | 2 |
| Attention | 243.169 | 9.4% | 1 |
| MoE 计算 | 195.734 | 7.6% | 1 |
| GEMM | 136.727 | 5.3% | 8 |
| Elementwise / Norm | 29.421 | 1.1% | 4 |
| **合计** | **2588.861** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.757396` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788906` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788906` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.750733` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4981.811 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **179856.0** |
| prefill tokens/s(单 prefill worker) | 179856.0 |
| seq/s(请求速率) | 44.964 |
| seq/s/gpu | 5.6200 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.620 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 3.67 |
| 激活 activations | 130.69 |
| NCCL / 其他       | 4.20 |
| **合计**          | **218.19** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=28
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4981.811 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1251.782 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2920.804 ms |
| MFU(Σ sol_math / 每步实测) | 25.13% |
| MBU(Σ sol_mem / 每步实测)  | 58.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 3.67 |
| 激活 activations  | 130.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.19** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3095.070 | 62.1% | 2 |
| Attention | 741.314 | 14.9% | 1 |
| MoE 计算 | 597.820 | 12.0% | 1 |
| GEMM | 411.258 | 8.3% | 8 |
| Elementwise / Norm | 136.350 | 2.7% | 4 |
| **合计** | **4981.811** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.790547` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797616` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797616` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.788993` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4188.215 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 555.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2024.705 ms |
| MFU(Σ sol_math / 每步实测) | 13.27% |
| MBU(Σ sol_mem / 每步实测)  | 48.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3400.818 | 81.2% | 2 |
| MoE 计算 | 325.138 | 7.8% | 1 |
| GEMM | 221.312 | 5.3% | 8 |
| Attention | 201.904 | 4.8% | 1 |
| Elementwise / Norm | 39.043 | 0.9% | 4 |
| **合计** | **4188.215** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4252.636 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **120396.0** |
| prefill tokens/s(单 prefill worker) | 120396.0 |
| seq/s(请求速率) | 30.099 |
| seq/s/gpu | 0.4700 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.470 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.26 |
| 激活 activations | 9.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **34.32** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4252.636 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 915.858 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2297.484 ms |
| MFU(Σ sol_math / 每步实测) | 21.54% |
| MBU(Σ sol_mem / 每步实测)  | 54.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.26 |
| 激活 activations  | 9.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **34.32** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2938.307 | 69.1% | 2 |
| Attention | 541.693 | 12.7% | 1 |
| MoE 计算 | 437.711 | 10.3% | 1 |
| GEMM | 302.041 | 7.1% | 8 |
| Elementwise / Norm | 32.885 | 0.8% | 4 |
| **合计** | **4252.636** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.761743` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.75572` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4188.215 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 555.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2024.705 ms |
| MFU(Σ sol_math / 每步实测) | 13.27% |
| MBU(Σ sol_mem / 每步实测)  | 48.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3400.818 | 81.2% | 2 |
| MoE 计算 | 325.138 | 7.8% | 1 |
| GEMM | 221.312 | 5.3% | 8 |
| Attention | 201.904 | 4.8% | 1 |
| Elementwise / Norm | 39.043 | 0.9% | 4 |
| **合计** | **4188.215** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762472` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4628.043 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **221260.0** |
| prefill tokens/s(单 prefill worker) | 221260.0 |
| seq/s(请求速率) | 55.315 |
| seq/s/gpu | 0.8640 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.864 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.52 |
| 激活 activations | 18.67 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.91** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 4628.043 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1174.992 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2330.300 ms |
| MFU(Σ sol_math / 每步实测) | 25.39% |
| MBU(Σ sol_mem / 每步实测)  | 50.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.52 |
| 激活 activations  | 18.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.91** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2938.307 | 63.5% | 2 |
| Attention | 695.857 | 15.0% | 1 |
| MoE 计算 | 561.139 | 12.1% | 1 |
| GEMM | 386.543 | 8.4% | 8 |
| Elementwise / Norm | 46.198 | 1.0% | 4 |
| **合计** | **4628.043** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.772518` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.76812` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | h20 | mi355x | mi308x | h100_sxm | ascend_950pr | gb200 | b200_sxm | l20 | rtx_pro_6000 | gb300 | rtx4090_48gb | h20_96gb | h800_sxm | rtx_pro_5000 | h200_sxm | rtx5090 | rtx4090 | ppu_m530 | ppu_m890l | ppu_m890p | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 141 GiB | 288 GiB | 192 GiB | 80 GiB | 128 GiB | 185 GiB | 180 GiB | 48 GiB | 96 GiB | 278 GiB | 48 GiB | 96 GiB | 80 GiB | 72 GiB | 141 GiB | 32 GiB | 24 GiB | 64 GiB | 96 GiB | 144 GiB | h20=0.49×, mi355x=1.00×, mi308x=0.67×, h100_sxm=0.28×, ascend_950pr=0.44×, gb200=0.64×, b200_sxm=0.62×, l20=0.17×, rtx_pro_6000=0.33×, gb300=0.96×, rtx4090_48gb=0.17×, h20_96gb=0.33×, h800_sxm=0.28×, rtx_pro_5000=0.25×, h200_sxm=0.49×, rtx5090=0.11×, rtx4090=0.08×, ppu_m530=0.22×, ppu_m890l=0.33×, ppu_m890p=0.50× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 5.3 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 8.0 TB/s | 0.9 TB/s | 1.6 TB/s | 8.0 TB/s | 1.0 TB/s | 4.1 TB/s | 3.4 TB/s | 1.3 TB/s | 4.8 TB/s | 1.8 TB/s | 1.0 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | h20=0.51×, mi355x=1.00×, mi308x=0.66×, h100_sxm=0.42×, ascend_950pr=0.20×, gb200=1.00×, b200_sxm=1.00×, l20=0.11×, rtx_pro_6000=0.20×, gb300=1.00×, rtx4090_48gb=0.13×, h20_96gb=0.51×, h800_sxm=0.42×, rtx_pro_5000=0.17×, h200_sxm=0.60×, rtx5090=0.23×, rtx4090=0.13×, ppu_m530=0.30×, ppu_m890l=0.42×, ppu_m890p=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2517 TFLOPS | 203 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 468 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 148 TFLOPS | 989 TFLOPS | 274 TFLOPS | 989 TFLOPS | 419 TFLOPS | 330 TFLOPS | 246 TFLOPS | 383 TFLOPS | 415 TFLOPS | h20=0.07×, mi355x=1.12×, mi308x=0.09×, h100_sxm=0.44×, ascend_950pr=0.19×, gb200=1.11×, b200_sxm=1.00×, l20=0.11×, rtx_pro_6000=0.21×, gb300=1.11×, rtx4090_48gb=0.15×, h20_96gb=0.07×, h800_sxm=0.44×, rtx_pro_5000=0.12×, h200_sxm=0.44×, rtx5090=0.19×, rtx4090=0.15×, ppu_m530=0.11×, ppu_m890l=0.17×, ppu_m890p=0.18× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5033 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 1000 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 838 TFLOPS | 661 TFLOPS | 491 TFLOPS | 766 TFLOPS | 830 TFLOPS | h20=0.07×, mi355x=1.12×, mi308x=0.09×, h100_sxm=0.44×, ascend_950pr=0.18×, gb200=1.11×, b200_sxm=1.00×, l20=0.11×, rtx_pro_6000=0.22×, gb300=1.11×, rtx4090_48gb=0.15×, h20_96gb=0.07×, h800_sxm=0.44×, rtx_pro_5000=0.12×, h200_sxm=0.44×, rtx5090=0.19×, rtx4090=0.15×, ppu_m530=0.11×, ppu_m890l=0.17×, ppu_m890p=0.18× |
| FP4 TFLOPS | 13125 TFLOPS | — | 10066 TFLOPS | — | — | 1600 TFLOPS | 10000 TFLOPS | 9000 TFLOPS | — | 2000 TFLOPS | 15000 TFLOPS | — | — | — | 1098 TFLOPS | — | 1678 TFLOPS | — | 982 TFLOPS | 1532 TFLOPS | 1660 TFLOPS | h20=—, mi355x=0.77×, mi308x=—, h100_sxm=—, ascend_950pr=0.12×, gb200=0.76×, b200_sxm=0.69×, l20=—, rtx_pro_6000=0.15×, gb300=1.14×, rtx4090_48gb=—, h20_96gb=—, h800_sxm=—, rtx_pro_5000=0.08×, h200_sxm=—, rtx5090=0.13×, rtx4090=—, ppu_m530=0.07×, ppu_m890l=0.12×, ppu_m890p=0.13× |
| TDP | 1400 W | 400 W | 750 W | 650 W | 700 W | 600 W | 1200 W | 1000 W | 275 W | 600 W | 1400 W | 450 W | 500 W | 700 W | 250 W | 700 W | 575 W | 450 W | 450 W | 850 W | 1000 W | h20=0.29×, mi355x=0.54×, mi308x=0.46×, h100_sxm=0.50×, ascend_950pr=0.43×, gb200=0.86×, b200_sxm=0.71×, l20=0.20×, rtx_pro_6000=0.43×, gb300=1.00×, rtx4090_48gb=0.32×, h20_96gb=0.36×, h800_sxm=0.50×, rtx_pro_5000=0.18×, h200_sxm=0.50×, rtx5090=0.41×, rtx4090=0.32×, ppu_m530=0.32×, ppu_m890l=0.61×, ppu_m890p=0.71× |
| SM 架构版本 | 103 | 90 | 0 | 0 | 90 | 0 | 100 | 100 | 89 | 100 | 103 | 89 | 90 | 90 | 100 | 90 | 100 | 89 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 538 GB/s | 448 GB/s | 450 GB/s | 150 GB/s | 900 GB/s | 900 GB/s | 25 GB/s | 48 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 200 GB/s | 48 GB/s | 450 GB/s | 48 GB/s | 28 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | h20=0.50×, mi355x=0.60×, mi308x=0.50×, h100_sxm=0.50×, ascend_950pr=0.17×, gb200=1.00×, b200_sxm=1.00×, l20=0.03×, rtx_pro_6000=0.05×, gb300=1.00×, rtx4090_48gb=0.03×, h20_96gb=0.50×, h800_sxm=0.22×, rtx_pro_5000=0.05×, h200_sxm=0.50×, rtx5090=0.05×, rtx4090=0.03×, ppu_m530=0.44×, ppu_m890l=0.89×, ppu_m890p=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | h20=0.50×, mi355x=0.50×, mi308x=0.50×, h100_sxm=0.50×, ascend_950pr=0.50×, gb200=9.00×, b200_sxm=1.00×, l20=0.50×, rtx_pro_6000=0.50×, gb300=9.00×, rtx4090_48gb=0.50×, h20_96gb=0.50×, h800_sxm=0.50×, rtx_pro_5000=0.50×, h200_sxm=0.50×, rtx5090=0.50×, rtx4090=0.50×, ppu_m530=4.00×, ppu_m890l=8.00×, ppu_m890p=8.00× |
| 互联拓扑 | nvswitch | nvswitch | fullmesh | fullmesh | nvswitch | fullmesh | nvswitch | nvswitch | pcie | pcie | nvswitch | pcie | nvswitch | nvswitch | pcie | nvswitch | pcie | pcie | icn_switch | icn_switch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | h20=0.50×, mi355x=0.50×, mi308x=0.50×, h100_sxm=0.50×, ascend_950pr=0.50×, gb200=0.50×, b200_sxm=1.00×, l20=0.25×, rtx_pro_6000=0.50×, gb300=0.50×, rtx4090_48gb=0.25×, h20_96gb=0.50×, h800_sxm=0.50×, rtx_pro_5000=0.50×, h200_sxm=0.50×, rtx5090=0.50×, rtx4090=0.25×, ppu_m530=1.00×, ppu_m890l=1.00×, ppu_m890p=1.00× |

## 端到端对比

| 指标 | b300_sxm | h20 | mi355x | mi308x | h100_sxm | ascend_950pr | gb200 | b200_sxm | l20 | rtx_pro_6000 | gb300 | rtx4090_48gb | h20_96gb | h800_sxm | rtx_pro_5000 | h200_sxm | rtx5090 | rtx4090 | ppu_m530 | ppu_m890l | ppu_m890p | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 8 | 8 | 8 | 4 | 64 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | — |
| TTFT | 2738.237 ms | 39760.090 ms | 2906.659 ms | 29205.866 ms | 7019.609 ms | 13399.038 ms | 7259.163 ms | 2837.667 ms | 54689.346 ms | 26631.154 ms | 7164.594 ms | 44788.081 ms | 39760.090 ms | 8469.897 ms | 34309.185 ms | 6991.354 ms | 27951.129 ms | 44788.081 ms | 32172.629 ms | 18996.661 ms | 17992.143 ms | h20=14.52×, mi355x=1.06×, mi308x=10.67×, h100_sxm=2.56×, ascend_950pr=4.89×, gb200=2.65×, b200_sxm=1.04×, l20=19.97×, rtx_pro_6000=9.73×, gb300=2.62×, rtx4090_48gb=16.36×, h20_96gb=14.52×, h800_sxm=3.09×, rtx_pro_5000=12.53×, h200_sxm=2.55×, rtx5090=10.21×, rtx4090=16.36×, ppu_m530=11.75×, ppu_m890l=6.94×, ppu_m890p=6.57×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, mi355x=—, mi308x=—, h100_sxm=—, ascend_950pr=—, gb200=—, b200_sxm=—, l20=—, rtx_pro_6000=—, gb300=—, rtx4090_48gb=—, h20_96gb=—, h800_sxm=—, rtx_pro_5000=—, h200_sxm=—, rtx5090=—, rtx4090=—, ppu_m530=—, ppu_m890l=—, ppu_m890p=—  (越低越好) |
| tokens/s/gpu | 0.365 | 0.025 | 0.344 | 0.034 | 0.142 | 0.075 | 0.138 | 0.352 | 0.018 | 0.038 | 0.140 | 0.022 | 0.025 | 0.118 | 0.029 | 0.143 | 0.036 | 0.022 | 0.031 | 0.053 | 0.056 | h20=0.07×, mi355x=0.94×, mi308x=0.09×, h100_sxm=0.39×, ascend_950pr=0.21×, gb200=0.38×, b200_sxm=0.96×, l20=0.05×, rtx_pro_6000=0.10×, gb300=0.38×, rtx4090_48gb=0.06×, h20_96gb=0.07×, h800_sxm=0.32×, rtx_pro_5000=0.08×, h200_sxm=0.39×, rtx5090=0.10×, rtx4090=0.06×, ppu_m530=0.08×, ppu_m890l=0.15×, ppu_m890p=0.15×  (越高越好) |
| Σ sol_math(SDK 口径) | 1315.450 ms | 25055.413 ms | 1247.222 ms | 18267.001 ms | 3749.445 ms | 7469.009 ms | 1255.495 ms | 1394.994 ms | 15515.486 ms | 6628.828 ms | 1179.566 ms | 11231.752 ms | 25055.413 ms | 3748.863 ms | 11451.460 ms | 3749.445 ms | 7489.400 ms | 11231.752 ms | 12763.810 ms | 8195.137 ms | 7563.223 ms | h20=19.05×, mi355x=0.95×, mi308x=13.89×, h100_sxm=2.85×, ascend_950pr=5.68×, gb200=0.95×, b200_sxm=1.06×, l20=11.79×, rtx_pro_6000=5.04×, gb300=0.90×, rtx4090_48gb=8.54×, h20_96gb=19.05×, h800_sxm=2.85×, rtx_pro_5000=8.71×, h200_sxm=2.85×, rtx5090=5.69×, rtx4090=8.54×, ppu_m530=9.70×, ppu_m890l=6.23×, ppu_m890p=5.75×  (越低越好) |
| Σ sol_mem(SDK 口径) | 548.362 ms | 1164.075 ms | 841.939 ms | 1101.517 ms | 1229.776 ms | 1729.974 ms | 4022.866 ms | 548.362 ms | 17063.571 ms | 8728.310 ms | 4022.866 ms | 15185.596 ms | 1164.075 ms | 2318.038 ms | 8834.921 ms | 1121.278 ms | 8664.438 ms | 15185.596 ms | 9165.332 ms | 4654.810 ms | 4654.810 ms | h20=2.12×, mi355x=1.54×, mi308x=2.01×, h100_sxm=2.24×, ascend_950pr=3.15×, gb200=7.34×, b200_sxm=1.00×, l20=31.12×, rtx_pro_6000=15.92×, gb300=7.34×, rtx4090_48gb=27.69×, h20_96gb=2.12×, h800_sxm=4.23×, rtx_pro_5000=16.11×, h200_sxm=2.04×, rtx5090=15.80×, rtx4090=27.69×, ppu_m530=16.71×, ppu_m890l=8.49×, ppu_m890p=8.49×  (越低越好) |
| MFU | 48.04 % | 63.02 % | 42.91 % | 62.55 % | 53.41 % | 55.74 % | 17.30 % | 49.16 % | 28.37 % | 24.89 % | 16.46 % | 25.08 % | 63.02 % | 44.26 % | 33.38 % | 53.63 % | 26.79 % | 25.08 % | 39.67 % | 43.14 % | 42.04 % | h20=1.31×, mi355x=0.89×, mi308x=1.30×, h100_sxm=1.11×, ascend_950pr=1.16×, gb200=0.36×, b200_sxm=1.02×, l20=0.59×, rtx_pro_6000=0.52×, gb300=0.34×, rtx4090_48gb=0.52×, h20_96gb=1.31×, h800_sxm=0.92×, rtx_pro_5000=0.69×, h200_sxm=1.12×, rtx5090=0.56×, rtx4090=0.52×, ppu_m530=0.83×, ppu_m890l=0.90×, ppu_m890p=0.88×  (越高越好) |
| MBU | 20.03 % | 2.93 % | 28.97 % | 3.77 % | 17.52 % | 12.91 % | 55.42 % | 19.32 % | 31.20 % | 32.77 % | 56.15 % | 33.91 % | 2.93 % | 27.37 % | 25.75 % | 16.04 % | 31.00 % | 33.91 % | 28.49 % | 24.50 % | 25.87 % | h20=0.15×, mi355x=1.45×, mi308x=0.19×, h100_sxm=0.87×, ascend_950pr=0.64×, gb200=2.77×, b200_sxm=0.96×, l20=1.56×, rtx_pro_6000=1.64×, gb300=2.80×, rtx4090_48gb=1.69×, h20_96gb=0.15×, h800_sxm=1.37×, rtx_pro_5000=1.29×, h200_sxm=0.80×, rtx5090=1.55×, rtx4090=1.69×, ppu_m530=1.42×, ppu_m890l=1.22×, ppu_m890p=1.29×  (越高越好) |
| 显存合计 / 容量 | 122.2 / 288 GiB (✅) | 180.5 / 141 GiB (❌ OOM) | 122.2 / 288 GiB (✅) | 180.5 / 192 GiB (✅) | 180.5 / 80 GiB (❌ OOM) | 189.8 / 128 GiB (❌ OOM) | 63.1 / 185 GiB (✅) | 122.2 / 180 GiB (✅) | 180.5 / 48 GiB (❌ OOM) | 122.2 / 96 GiB (❌ OOM) | 63.1 / 278 GiB (✅) | 180.5 / 48 GiB (❌ OOM) | 180.5 / 96 GiB (❌ OOM) | 180.5 / 80 GiB (❌ OOM) | 122.2 / 72 GiB (❌ OOM) | 180.5 / 141 GiB (❌ OOM) | 122.2 / 32 GiB (❌ OOM) | 180.5 / 24 GiB (❌ OOM) | 63.1 / 64 GiB (✅) | 63.1 / 96 GiB (✅) | 63.1 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | h20 | mi355x | mi308x | h100_sxm | ascend_950pr | gb200 | b200_sxm | l20 | rtx_pro_6000 | gb300 | rtx4090_48gb | h20_96gb | h800_sxm | rtx_pro_5000 | h200_sxm | rtx5090 | rtx4090 | ppu_m530 | ppu_m890l | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=1  TPOT=2738.24ms  tok/s/gpu=93504.0 | — | max_bs=1  TPOT=2906.66ms  tok/s/gpu=88064.0 | — | — | — | — | max_bs=1  TPOT=2837.67ms  tok/s/gpu=90208.0 | — | — | — | — | — | — | — | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | b300_sxm | h20 | mi355x | mi308x | h100_sxm | ascend_950pr | gb200 | b200_sxm | l20 | rtx_pro_6000 | gb300 | rtx4090_48gb | h20_96gb | h800_sxm | rtx_pro_5000 | h200_sxm | rtx5090 | rtx4090 | ppu_m530 | ppu_m890l | ppu_m890p | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 580.406 ms | 1160.812 ms | 884.306 ms | 1060.969 ms | 1160.812 ms | 1358.041 ms | 5223.656 ms | 580.406 ms | 30471.327 ms | 15870.483 ms | 5223.656 ms | 27206.542 ms | 1160.812 ms | 2611.828 ms | 15870.483 ms | 1160.812 ms | 15870.483 ms | 27206.542 ms | 11753.226 ms | 5876.613 ms | 5876.613 ms | +580.406 ms | 2.00× |
| Attention | 1895.204 ms | 28812.223 ms | 1694.433 ms | 21005.956 ms | 4311.637 ms | 10033.433 ms | 1705.684 ms | 1895.204 ms | 17841.879 ms | 9111.558 ms | 1705.684 ms | 12921.846 ms | 28812.223 ms | 4311.637 ms | 15562.807 ms | 4311.637 ms | 10177.110 ms | 12921.846 ms | 17334.183 ms | 11133.705 ms | 10275.203 ms | +26917.019 ms | 15.20× |
| MoE 计算 | 130.997 ms | 5808.544 ms | 170.806 ms | 4234.801 ms | 869.226 ms | 1074.581 ms | 171.933 ms | 191.037 ms | 3596.923 ms | 859.665 ms | 114.622 ms | 2601.103 ms | 5808.544 ms | 868.787 ms | 1565.873 ms | 869.226 ms | 1024.630 ms | 2601.103 ms | 1750.844 ms | 1122.277 ms | 1035.740 ms | +5677.548 ms | 44.34× |
| GEMM | 92.279 ms | 3902.251 ms | 117.764 ms | 2845.023 ms | 584.726 ms | 738.434 ms | 118.539 ms | 131.669 ms | 2419.412 ms | 594.535 ms | 81.281 ms | 1750.107 ms | 3902.251 ms | 584.438 ms | 1078.521 ms | 584.461 ms | 705.912 ms | 1750.107 ms | 1204.492 ms | 772.221 ms | 712.743 ms | +3809.972 ms | 42.29× |
| Elementwise / Norm | 39.351 ms | 76.258 ms | 39.351 ms | 59.117 ms | 93.207 ms | 194.549 ms | 39.351 ms | 39.351 ms | 359.805 ms | 194.913 ms | 39.351 ms | 308.483 ms | 76.258 ms | 93.207 ms | 231.501 ms | 65.218 ms | 172.994 ms | 308.483 ms | 129.883 ms | 91.845 ms | 91.845 ms | +36.907 ms | 1.94× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b300_sxm` = **0.4**,后者高 **14.60×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 28812.223  (72.5%) | 1895.204  (69.2%) |
| MoE 计算 | 5808.544  (14.6%) | 130.997  (4.8%) |
| GEMM | 3902.251  (9.8%) | 92.279  (3.4%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812  (2.9%) | 580.406  (21.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **28812.22 ms**,占 72%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 438023.67 ms(省 -409211.44 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **5808.54 ms**,占 15%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 88305.57 ms(省 -82497.03 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **3902.25 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 59324.77 ms(省 -55422.52 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2738.237 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **93504.0** |
| prefill tokens/s(单 prefill worker) | 93504.0 |
| seq/s(请求速率) | 2.922 |
| seq/s/gpu | 0.3650 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.365 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 1.05 |
| 激活 activations | 37.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.22** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2738.237 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1315.450 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 548.362 ms |
| MFU(Σ sol_math / 每步实测) | 48.04% |
| MBU(Σ sol_mem / 每步实测)  | 20.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1895.204 | 69.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 580.406 | 21.2% | 2 |
| MoE 计算 | 130.997 | 4.8% | 1 |
| GEMM | 92.279 | 3.4% | 8 |
| Elementwise / Norm | 39.351 | 1.4% | 4 |
| **合计** | **2738.237** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 39760.090 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25055.413 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1164.075 ms |
| MFU(Σ sol_math / 每步实测) | 63.02% |
| MBU(Σ sol_mem / 每步实测)  | 2.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28812.223 | 72.5% | 1 |
| MoE 计算 | 5808.544 | 14.6% | 1 |
| GEMM | 3902.251 | 9.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 2.9% | 2 |
| Elementwise / Norm | 76.258 | 0.2% | 4 |
| **合计** | **39760.090** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783201` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2906.659 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **88064.0** |
| prefill tokens/s(单 prefill worker) | 88064.0 |
| seq/s(请求速率) | 2.752 |
| seq/s/gpu | 0.3440 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.344 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 1.05 |
| 激活 activations | 37.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.22** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2906.659 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1247.222 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 841.939 ms |
| MFU(Σ sol_math / 每步实测) | 42.91% |
| MBU(Σ sol_mem / 每步实测)  | 28.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1694.433 | 58.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 884.306 | 30.4% | 2 |
| MoE 计算 | 170.806 | 5.9% | 1 |
| GEMM | 117.764 | 4.1% | 8 |
| Elementwise / Norm | 39.351 | 1.4% | 4 |
| **合计** | **2906.659** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 29205.866 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18267.001 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1101.517 ms |
| MFU(Σ sol_math / 每步实测) | 62.55% |
| MBU(Σ sol_mem / 每步实测)  | 3.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21005.956 | 71.9% | 1 |
| MoE 计算 | 4234.801 | 14.5% | 1 |
| GEMM | 2845.023 | 9.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1060.969 | 3.6% | 2 |
| Elementwise / Norm | 59.117 | 0.2% | 4 |
| **合计** | **29205.866** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.778417` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794493` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.794493` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774932` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 7019.609 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3749.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1229.776 ms |
| MFU(Σ sol_math / 每步实测) | 53.41% |
| MBU(Σ sol_mem / 每步实测)  | 17.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4311.637 | 61.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 16.5% | 2 |
| MoE 计算 | 869.226 | 12.4% | 1 |
| GEMM | 584.726 | 8.3% | 8 |
| Elementwise / Norm | 93.207 | 1.3% | 4 |
| **合计** | **7019.609** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786221` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 13399.038 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7469.009 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1729.974 ms |
| MFU(Σ sol_math / 每步实测) | 55.74% |
| MBU(Σ sol_mem / 每步实测)  | 12.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **189.77** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10033.433 | 74.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1358.041 | 10.1% | 2 |
| MoE 计算 | 1074.581 | 8.0% | 1 |
| GEMM | 738.434 | 5.5% | 8 |
| Elementwise / Norm | 194.549 | 1.5% | 4 |
| **合计** | **13399.038** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793359` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798329` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798329` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 7259.163 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1255.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4022.866 ms |
| MFU(Σ sol_math / 每步实测) | 17.30% |
| MBU(Σ sol_mem / 每步实测)  | 55.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5223.656 | 72.0% | 2 |
| Attention | 1705.684 | 23.5% | 1 |
| MoE 计算 | 171.933 | 2.4% | 1 |
| GEMM | 118.539 | 1.6% | 8 |
| Elementwise / Norm | 39.351 | 0.5% | 4 |
| **合计** | **7259.163** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2837.667 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **90208.0** |
| prefill tokens/s(单 prefill worker) | 90208.0 |
| seq/s(请求速率) | 2.819 |
| seq/s/gpu | 0.3520 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.352 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 1.05 |
| 激活 activations | 37.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.22** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 2837.667 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1394.994 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 548.362 ms |
| MFU(Σ sol_math / 每步实测) | 49.16% |
| MBU(Σ sol_mem / 每步实测)  | 19.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1895.204 | 66.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 580.406 | 20.5% | 2 |
| MoE 计算 | 191.037 | 6.7% | 1 |
| GEMM | 131.669 | 4.6% | 8 |
| Elementwise / Norm | 39.351 | 1.4% | 4 |
| **合计** | **2837.667** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 54689.346 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15515.486 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17063.571 ms |
| MFU(Σ sol_math / 每步实测) | 28.37% |
| MBU(Σ sol_mem / 每步实测)  | 31.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 30471.327 | 55.7% | 2 |
| Attention | 17841.879 | 32.6% | 1 |
| MoE 计算 | 3596.923 | 6.6% | 1 |
| GEMM | 2419.412 | 4.4% | 8 |
| Elementwise / Norm | 359.805 | 0.7% | 4 |
| **合计** | **54689.346** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.7964` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799097` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799097` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 26631.154 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6628.828 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8728.310 ms |
| MFU(Σ sol_math / 每步实测) | 24.89% |
| MBU(Σ sol_mem / 每步实测)  | 32.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15870.483 | 59.6% | 2 |
| Attention | 9111.558 | 34.2% | 1 |
| MoE 计算 | 859.665 | 3.2% | 1 |
| GEMM | 594.535 | 2.2% | 8 |
| Elementwise / Norm | 194.913 | 0.7% | 4 |
| **合计** | **26631.154** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793372` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798333` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798333` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.792277` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 7164.594 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1179.566 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4022.866 ms |
| MFU(Σ sol_math / 每步实测) | 16.46% |
| MBU(Σ sol_mem / 每步实测)  | 56.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5223.656 | 72.9% | 2 |
| Attention | 1705.684 | 23.8% | 1 |
| MoE 计算 | 114.622 | 1.6% | 1 |
| GEMM | 81.281 | 1.1% | 8 |
| Elementwise / Norm | 39.351 | 0.5% | 4 |
| **合计** | **7164.594** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 44788.081 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11231.752 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15185.596 ms |
| MFU(Σ sol_math / 每步实测) | 25.08% |
| MBU(Σ sol_mem / 每步实测)  | 33.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27206.542 | 60.7% | 2 |
| Attention | 12921.846 | 28.9% | 1 |
| MoE 计算 | 2601.103 | 5.8% | 1 |
| GEMM | 1750.107 | 3.9% | 8 |
| Elementwise / Norm | 308.483 | 0.7% | 4 |
| **合计** | **44788.081** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 39760.090 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25055.413 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1164.075 ms |
| MFU(Σ sol_math / 每步实测) | 63.02% |
| MBU(Σ sol_mem / 每步实测)  | 2.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28812.223 | 72.5% | 1 |
| MoE 计算 | 5808.544 | 14.6% | 1 |
| GEMM | 3902.251 | 9.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 2.9% | 2 |
| Elementwise / Norm | 76.258 | 0.2% | 4 |
| **合计** | **39760.090** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783201` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 8469.897 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3748.863 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2318.038 ms |
| MFU(Σ sol_math / 每步实测) | 44.26% |
| MBU(Σ sol_mem / 每步实测)  | 27.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4311.637 | 50.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2611.828 | 30.8% | 2 |
| MoE 计算 | 868.787 | 10.3% | 1 |
| GEMM | 584.438 | 6.9% | 8 |
| Elementwise / Norm | 93.207 | 1.1% | 4 |
| **合计** | **8469.897** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786221` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 34309.185 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11451.460 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8834.921 ms |
| MFU(Σ sol_math / 每步实测) | 33.38% |
| MBU(Σ sol_mem / 每步实测)  | 25.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15870.483 | 46.3% | 2 |
| Attention | 15562.807 | 45.4% | 1 |
| MoE 计算 | 1565.873 | 4.6% | 1 |
| GEMM | 1078.521 | 3.1% | 8 |
| Elementwise / Norm | 231.501 | 0.7% | 4 |
| **合计** | **34309.185** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794414` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.793491` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 6991.354 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3749.445 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1121.278 ms |
| MFU(Σ sol_math / 每步实测) | 53.63% |
| MBU(Σ sol_mem / 每步实测)  | 16.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4311.637 | 61.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 16.6% | 2 |
| MoE 计算 | 869.226 | 12.4% | 1 |
| GEMM | 584.461 | 8.4% | 8 |
| Elementwise / Norm | 65.218 | 0.9% | 4 |
| **合计** | **6991.354** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780403` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 27951.129 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7489.400 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8664.438 ms |
| MFU(Σ sol_math / 每步实测) | 26.79% |
| MBU(Σ sol_mem / 每步实测)  | 31.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15870.483 | 56.8% | 2 |
| Attention | 10177.110 | 36.4% | 1 |
| MoE 计算 | 1024.630 | 3.7% | 1 |
| GEMM | 705.912 | 2.5% | 8 |
| Elementwise / Norm | 172.994 | 0.6% | 4 |
| **合计** | **27951.129** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792537` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798121` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798121` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 44788.081 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11231.752 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15185.596 ms |
| MFU(Σ sol_math / 每步实测) | 25.08% |
| MBU(Σ sol_mem / 每步实测)  | 33.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27206.542 | 60.7% | 2 |
| Attention | 12921.846 | 28.9% | 1 |
| MoE 计算 | 2601.103 | 5.8% | 1 |
| GEMM | 1750.107 | 3.9% | 8 |
| Elementwise / Norm | 308.483 | 0.7% | 4 |
| **合计** | **44788.081** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 32172.629 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12763.810 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9165.332 ms |
| MFU(Σ sol_math / 每步实测) | 39.67% |
| MBU(Σ sol_mem / 每步实测)  | 28.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17334.183 | 53.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11753.226 | 36.5% | 2 |
| MoE 计算 | 1750.844 | 5.4% | 1 |
| GEMM | 1204.492 | 3.7% | 8 |
| Elementwise / Norm | 129.883 | 0.4% | 4 |
| **合计** | **32172.629** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797497` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797497` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 18996.661 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8195.137 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4654.810 ms |
| MFU(Σ sol_math / 每步实测) | 43.14% |
| MBU(Σ sol_mem / 每步实测)  | 24.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11133.705 | 58.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5876.613 | 30.9% | 2 |
| MoE 计算 | 1122.277 | 5.9% | 1 |
| GEMM | 772.221 | 4.1% | 8 |
| Elementwise / Norm | 91.845 | 0.5% | 4 |
| **合计** | **18996.661** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786019` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 17992.143 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7563.223 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4654.810 ms |
| MFU(Σ sol_math / 每步实测) | 42.04% |
| MBU(Σ sol_mem / 每步实测)  | 25.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10275.203 | 57.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5876.613 | 32.7% | 2 |
| MoE 计算 | 1035.740 | 5.8% | 1 |
| GEMM | 712.743 | 4.0% | 8 |
| Elementwise / Norm | 91.845 | 0.5% | 4 |
| **合计** | **17992.143** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786019` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | b300_sxm | h20_96gb | h20 | h100_sxm | h800_sxm | ascend_950pr | gb200 | h200_sxm | l20 | rtx_pro_5000 | mi355x | gb300 | rtx4090 | ppu_m890p | mi308x | rtx5090 | rtx_pro_6000 | rtx4090_48gb | ppu_m890l | ppu_m530 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 288 GiB | 96 GiB | 141 GiB | 80 GiB | 80 GiB | 128 GiB | 185 GiB | 141 GiB | 48 GiB | 72 GiB | 288 GiB | 278 GiB | 24 GiB | 144 GiB | 192 GiB | 32 GiB | 96 GiB | 48 GiB | 96 GiB | 64 GiB | b300_sxm=1.60×, h20_96gb=0.53×, h20=0.78×, h100_sxm=0.44×, h800_sxm=0.44×, ascend_950pr=0.71×, gb200=1.03×, h200_sxm=0.78×, l20=0.27×, rtx_pro_5000=0.40×, mi355x=1.60×, gb300=1.54×, rtx4090=0.13×, ppu_m890p=0.80×, mi308x=1.07×, rtx5090=0.18×, rtx_pro_6000=0.53×, rtx4090_48gb=0.27×, ppu_m890l=0.53×, ppu_m530=0.36× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 4.8 TB/s | 0.9 TB/s | 1.3 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 5.3 TB/s | 1.8 TB/s | 1.6 TB/s | 1.0 TB/s | 3.4 TB/s | 2.4 TB/s | b300_sxm=1.00×, h20_96gb=0.51×, h20=0.51×, h100_sxm=0.42×, h800_sxm=0.42×, ascend_950pr=0.20×, gb200=1.00×, h200_sxm=0.60×, l20=0.11×, rtx_pro_5000=0.17×, mi355x=1.00×, gb300=1.00×, rtx4090=0.13×, ppu_m890p=0.42×, mi308x=0.66×, rtx5090=0.23×, rtx_pro_6000=0.20×, rtx4090_48gb=0.13×, ppu_m890l=0.42×, ppu_m530=0.30× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 239 TFLOPS | 274 TFLOPS | 2517 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 415 TFLOPS | 203 TFLOPS | 419 TFLOPS | 468 TFLOPS | 330 TFLOPS | 383 TFLOPS | 246 TFLOPS | b300_sxm=1.00×, h20_96gb=0.07×, h20=0.07×, h100_sxm=0.44×, h800_sxm=0.44×, ascend_950pr=0.19×, gb200=1.11×, h200_sxm=0.44×, l20=0.11×, rtx_pro_5000=0.12×, mi355x=1.12×, gb300=1.11×, rtx4090=0.15×, ppu_m890p=0.18×, mi308x=0.09×, rtx5090=0.19×, rtx_pro_6000=0.21×, rtx4090_48gb=0.15×, ppu_m890l=0.17×, ppu_m530=0.11× |
| FP8 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 549 TFLOPS | 5033 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 830 TFLOPS | 406 TFLOPS | 838 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 766 TFLOPS | 491 TFLOPS | b300_sxm=1.00×, h20_96gb=0.07×, h20=0.07×, h100_sxm=0.44×, h800_sxm=0.44×, ascend_950pr=0.18×, gb200=1.11×, h200_sxm=0.44×, l20=0.11×, rtx_pro_5000=0.12×, mi355x=1.12×, gb300=1.11×, rtx4090=0.15×, ppu_m890p=0.18×, mi308x=0.09×, rtx5090=0.19×, rtx_pro_6000=0.22×, rtx4090_48gb=0.15×, ppu_m890l=0.17×, ppu_m530=0.11× |
| FP4 TFLOPS | 9000 TFLOPS | 13125 TFLOPS | — | — | — | — | 1600 TFLOPS | 10000 TFLOPS | — | — | 1098 TFLOPS | 10066 TFLOPS | 15000 TFLOPS | — | 1660 TFLOPS | — | 1678 TFLOPS | 2000 TFLOPS | — | 1532 TFLOPS | 982 TFLOPS | b300_sxm=1.46×, h20_96gb=—, h20=—, h100_sxm=—, h800_sxm=—, ascend_950pr=0.18×, gb200=1.11×, h200_sxm=—, l20=—, rtx_pro_5000=0.12×, mi355x=1.12×, gb300=1.67×, rtx4090=—, ppu_m890p=0.18×, mi308x=—, rtx5090=0.19×, rtx_pro_6000=0.22×, rtx4090_48gb=—, ppu_m890l=0.17×, ppu_m530=0.11× |
| TDP | 1000 W | 1400 W | 500 W | 400 W | 700 W | 700 W | 600 W | 1200 W | 700 W | 275 W | 250 W | 750 W | 1400 W | 450 W | 1000 W | 650 W | 575 W | 600 W | 450 W | 850 W | 450 W | b300_sxm=1.40×, h20_96gb=0.50×, h20=0.40×, h100_sxm=0.70×, h800_sxm=0.70×, ascend_950pr=0.60×, gb200=1.20×, h200_sxm=0.70×, l20=0.28×, rtx_pro_5000=0.25×, mi355x=0.75×, gb300=1.40×, rtx4090=0.45×, ppu_m890p=1.00×, mi308x=0.65×, rtx5090=0.57×, rtx_pro_6000=0.60×, rtx4090_48gb=0.45×, ppu_m890l=0.85×, ppu_m530=0.45× |
| SM 架构版本 | 100 | 103 | 90 | 90 | 90 | 90 | 0 | 100 | 90 | 89 | 100 | 0 | 103 | 89 | 0 | 0 | 100 | 100 | 89 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 200 GB/s | 150 GB/s | 900 GB/s | 450 GB/s | 25 GB/s | 48 GB/s | 538 GB/s | 900 GB/s | 28 GB/s | 800 GB/s | 448 GB/s | 48 GB/s | 48 GB/s | 28 GB/s | 800 GB/s | 400 GB/s | b300_sxm=1.00×, h20_96gb=0.50×, h20=0.50×, h100_sxm=0.50×, h800_sxm=0.22×, ascend_950pr=0.17×, gb200=1.00×, h200_sxm=0.50×, l20=0.03×, rtx_pro_5000=0.05×, mi355x=0.60×, gb300=1.00×, rtx4090=0.03×, ppu_m890p=0.89×, mi308x=0.50×, rtx5090=0.05×, rtx_pro_6000=0.05×, rtx4090_48gb=0.03×, ppu_m890l=0.89×, ppu_m530=0.44× |
| 节点间单 GPU 带宽 | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | b300_sxm=1.00×, h20_96gb=0.50×, h20=0.50×, h100_sxm=0.50×, h800_sxm=0.50×, ascend_950pr=0.50×, gb200=9.00×, h200_sxm=0.50×, l20=0.50×, rtx_pro_5000=0.50×, mi355x=0.50×, gb300=9.00×, rtx4090=0.50×, ppu_m890p=8.00×, mi308x=0.50×, rtx5090=0.50×, rtx_pro_6000=0.50×, rtx4090_48gb=0.50×, ppu_m890l=8.00×, ppu_m530=4.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | pcie | fullmesh | nvswitch | pcie | icn_switch | fullmesh | pcie | pcie | pcie | icn_switch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | b300_sxm=1.00×, h20_96gb=0.50×, h20=0.50×, h100_sxm=0.50×, h800_sxm=0.50×, ascend_950pr=0.50×, gb200=0.50×, h200_sxm=0.50×, l20=0.25×, rtx_pro_5000=0.50×, mi355x=0.50×, gb300=0.50×, rtx4090=0.25×, ppu_m890p=1.00×, mi308x=0.50×, rtx5090=0.50×, rtx_pro_6000=0.50×, rtx4090_48gb=0.25×, ppu_m890l=1.00×, ppu_m530=1.00× |

## 端到端对比

| 指标 | b200_sxm | b300_sxm | h20_96gb | h20 | h100_sxm | h800_sxm | ascend_950pr | gb200 | h200_sxm | l20 | rtx_pro_5000 | mi355x | gb300 | rtx4090 | ppu_m890p | mi308x | rtx5090 | rtx_pro_6000 | rtx4090_48gb | ppu_m890l | ppu_m530 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 64 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 8 | 8 | 8 | 64 | 64 | — |
| TTFT | 9464.824 ms | 9265.963 ms | 137143.358 ms | 137143.358 ms | 22661.063 ms | 25561.640 ms | 46862.554 ms | 17928.774 ms | 22604.819 ms | 145058.500 ms | 99741.246 ms | 9201.264 ms | 17739.546 ms | 115416.389 ms | 56533.276 ms | 100422.538 ms | 76254.294 ms | 71483.032 ms | 115416.389 ms | 60259.317 ms | 99011.849 ms | b300_sxm=0.98×, h20_96gb=14.49×, h20=14.49×, h100_sxm=2.39×, h800_sxm=2.70×, ascend_950pr=4.95×, gb200=1.89×, h200_sxm=2.39×, l20=15.33×, rtx_pro_5000=10.54×, mi355x=0.97×, gb300=1.87×, rtx4090=12.19×, ppu_m890p=5.97×, mi308x=10.61×, rtx5090=8.06×, rtx_pro_6000=7.55×, rtx4090_48gb=12.19×, ppu_m890l=6.37×, ppu_m530=10.46×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, h20_96gb=—, h20=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, gb200=—, h200_sxm=—, l20=—, rtx_pro_5000=—, mi355x=—, gb300=—, rtx4090=—, ppu_m890p=—, mi308x=—, rtx5090=—, rtx_pro_6000=—, rtx4090_48gb=—, ppu_m890l=—, ppu_m530=—  (越低越好) |
| tokens/s/gpu | 0.106 | 0.108 | 0.007 | 0.007 | 0.044 | 0.039 | 0.021 | 0.056 | 0.044 | 0.007 | 0.010 | 0.109 | 0.056 | 0.009 | 0.018 | 0.010 | 0.013 | 0.014 | 0.009 | 0.017 | 0.010 | b300_sxm=1.02×, h20_96gb=0.07×, h20=0.07×, h100_sxm=0.42×, h800_sxm=0.37×, ascend_950pr=0.20×, gb200=0.53×, h200_sxm=0.42×, l20=0.07×, rtx_pro_5000=0.09×, mi355x=1.03×, gb300=0.53×, rtx4090=0.08×, ppu_m890p=0.17×, mi308x=0.09×, rtx5090=0.12×, rtx_pro_6000=0.13×, rtx4090_48gb=0.08×, ppu_m890l=0.16×, ppu_m530=0.09×  (越高越好) |
| Σ sol_math(SDK 口径) | 5064.233 ms | 4905.144 ms | 84685.479 ms | 84685.479 ms | 12672.852 ms | 12671.688 ms | 26978.132 ms | 4557.809 ms | 12672.852 ms | 52441.217 ms | 41578.280 ms | 4527.763 ms | 4405.952 ms | 37969.712 ms | 27456.683 ms | 61741.138 ms | 27191.327 ms | 24191.521 ms | 37969.712 ms | 29750.714 ms | 46328.630 ms | b300_sxm=0.97×, h20_96gb=16.72×, h20=16.72×, h100_sxm=2.50×, h800_sxm=2.50×, ascend_950pr=5.33×, gb200=0.90×, h200_sxm=2.50×, l20=10.36×, rtx_pro_5000=8.21×, mi355x=0.89×, gb300=0.87×, rtx4090=7.50×, ppu_m890p=5.42×, mi308x=12.19×, rtx5090=5.37×, rtx_pro_6000=4.78×, rtx4090_48gb=7.50×, ppu_m890l=5.87×, ppu_m530=9.15×  (越低越好) |
| Σ sol_mem(SDK 口径) | 1086.330 ms | 1086.330 ms | 2292.605 ms | 2292.605 ms | 2416.050 ms | 4592.573 ms | 3362.645 ms | 8043.271 ms | 2212.194 ms | 33958.469 ms | 17607.975 ms | 1673.485 ms | 8043.271 ms | 30226.614 ms | 9303.830 ms | 2175.536 ms | 17282.682 ms | 17404.553 ms | 30226.614 ms | 9303.830 ms | 18322.462 ms | b300_sxm=1.00×, h20_96gb=2.11×, h20=2.11×, h100_sxm=2.22×, h800_sxm=4.23×, ascend_950pr=3.10×, gb200=7.40×, h200_sxm=2.04×, l20=31.26×, rtx_pro_5000=16.21×, mi355x=1.54×, gb300=7.40×, rtx4090=27.82×, ppu_m890p=8.56×, mi308x=2.00×, rtx5090=15.91×, rtx_pro_6000=16.02×, rtx4090_48gb=27.82×, ppu_m890l=8.56×, ppu_m530=16.87×  (越低越好) |
| MFU | 53.51 % | 52.94 % | 61.75 % | 61.75 % | 55.92 % | 49.57 % | 57.57 % | 25.42 % | 56.06 % | 36.15 % | 41.69 % | 49.21 % | 24.84 % | 32.90 % | 48.57 % | 61.48 % | 35.66 % | 33.84 % | 32.90 % | 49.37 % | 46.79 % | b300_sxm=0.99×, h20_96gb=1.15×, h20=1.15×, h100_sxm=1.05×, h800_sxm=0.93×, ascend_950pr=1.08×, gb200=0.48×, h200_sxm=1.05×, l20=0.68×, rtx_pro_5000=0.78×, mi355x=0.92×, gb300=0.46×, rtx4090=0.61×, ppu_m890p=0.91×, mi308x=1.15×, rtx5090=0.67×, rtx_pro_6000=0.63×, rtx4090_48gb=0.61×, ppu_m890l=0.92×, ppu_m530=0.87×  (越高越好) |
| MBU | 11.48 % | 11.72 % | 1.67 % | 1.67 % | 10.66 % | 17.97 % | 7.18 % | 44.86 % | 9.79 % | 23.41 % | 17.65 % | 18.19 % | 45.34 % | 26.19 % | 16.46 % | 2.17 % | 22.66 % | 24.35 % | 26.19 % | 15.44 % | 18.51 % | b300_sxm=1.02×, h20_96gb=0.15×, h20=0.15×, h100_sxm=0.93×, h800_sxm=1.57×, ascend_950pr=0.63×, gb200=3.91×, h200_sxm=0.85×, l20=2.04×, rtx_pro_5000=1.54×, mi355x=1.58×, gb300=3.95×, rtx4090=2.28×, ppu_m890p=1.43×, mi308x=0.19×, rtx5090=1.97×, rtx_pro_6000=2.12×, rtx4090_48gb=2.28×, ppu_m890l=1.35×, ppu_m530=1.61×  (越高越好) |
| 显存合计 / 容量 | 160.6 / 180 GiB (✅) | 160.6 / 288 GiB (✅) | 218.9 / 96 GiB (❌ OOM) | 218.9 / 141 GiB (❌ OOM) | 218.9 / 80 GiB (❌ OOM) | 218.9 / 80 GiB (❌ OOM) | 228.2 / 128 GiB (❌ OOM) | 101.5 / 185 GiB (✅) | 218.9 / 141 GiB (❌ OOM) | 218.9 / 48 GiB (❌ OOM) | 160.6 / 72 GiB (❌ OOM) | 160.6 / 288 GiB (✅) | 101.5 / 278 GiB (✅) | 218.9 / 24 GiB (❌ OOM) | 101.5 / 144 GiB (✅) | 218.9 / 192 GiB (❌ OOM) | 160.6 / 32 GiB (❌ OOM) | 160.6 / 96 GiB (❌ OOM) | 218.9 / 48 GiB (❌ OOM) | 101.5 / 96 GiB (❌ OOM) | 101.5 / 64 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | b200_sxm | b300_sxm | h20_96gb | h20 | h100_sxm | h800_sxm | ascend_950pr | gb200 | h200_sxm | l20 | rtx_pro_5000 | mi355x | gb300 | rtx4090 | ppu_m890p | mi308x | rtx5090 | rtx_pro_6000 | rtx4090_48gb | ppu_m890l | ppu_m530 | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 7580.816 ms | 7580.816 ms | 115248.894 ms | 115248.894 ms | 17246.548 ms | 17246.548 ms | 40133.732 ms | 6822.735 ms | 17246.548 ms | 71367.516 ms | 62251.227 ms | 6777.730 ms | 6822.735 ms | 51687.383 ms | 41100.810 ms | 84023.824 ms | 40708.440 ms | 36446.231 ms | 51687.383 ms | 44534.821 ms | 69336.733 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 ms | 1160.812 ms | 2321.625 ms | 2321.625 ms | 2321.625 ms | 5223.656 ms | 2716.082 ms | 10447.312 ms | 2321.625 ms | 60942.655 ms | 31740.966 ms | 1768.611 ms | 10447.312 ms | 54413.084 ms | 11753.226 ms | 2121.939 ms | 31740.966 ms | 31740.966 ms | 54413.084 ms | 11753.226 ms | 23506.452 ms | 0.000 ms | 1.00× |
| MoE 计算 | 382.073 ms | 261.993 ms | 11617.088 ms | 11617.088 ms | 1738.452 ms | 1737.574 ms | 2149.161 ms | 343.866 ms | 1738.452 ms | 7193.846 ms | 3131.747 ms | 341.611 ms | 229.244 ms | 5202.206 ms | 2071.481 ms | 8469.601 ms | 2049.260 ms | 1719.329 ms | 5202.206 ms | 2244.555 ms | 3501.689 ms | -120.080 ms | 0.69× |
| GEMM | 262.971 ms | 184.191 ms | 7803.787 ms | 7803.787 ms | 1168.576 ms | 1167.999 ms | 1475.033 ms | 236.711 ms | 1168.311 ms | 4835.426 ms | 2154.857 ms | 235.161 ms | 162.104 ms | 3497.301 ms | 1424.621 ms | 5689.492 ms | 1410.193 ms | 1187.231 ms | 3497.301 ms | 1543.578 ms | 2407.761 ms | -78.780 ms | 0.70× |
| Elementwise / Norm | 78.151 ms | 78.151 ms | 151.964 ms | 151.964 ms | 185.862 ms | 185.862 ms | 388.546 ms | 78.151 ms | 129.883 ms | 719.059 ms | 462.449 ms | 78.151 ms | 78.151 ms | 616.415 ms | 183.137 ms | 117.682 ms | 345.435 ms | 389.274 ms | 616.415 ms | 183.137 ms | 259.214 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`b200_sxm` 单卡吞吐(tokens/s/gpu)= **0.1**,`b300_sxm` = **0.1**,后者高 **1.02×**。问:为什么 `b200_sxm` 吞吐更低?

### 第一步:`b200_sxm` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `b200_sxm` 的 TTFT?

| 算子大类 | `b200_sxm` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 7580.816  (80.1%) | 7580.816  (81.8%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812  (12.3%) | 1160.812  (12.5%) |
| MoE 计算 | 382.073  (4.0%) | 261.993  (2.8%) |
| GEMM | 262.971  (2.8%) | 184.191  (2.0%) |

### 第三步:根因 —— 哪个硬件轴让 `b200_sxm` 受限?

- **Attention**(`b200_sxm` 耗 **7580.82 ms**,占 80%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `b200_sxm` 此轴 = 4.500e+15,`b300_sxm` = 4.500e+15(差 **1.00×**)。  若 `b200_sxm` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 7580.82 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`b200_sxm` 耗 **1160.81 ms**,占 12%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `b200_sxm` 此轴 = 8.000e+12,`b300_sxm` = 8.000e+12(差 **1.00×**)。  若 `b200_sxm` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 1160.81 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 180 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 9000 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 9464.824 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5064.233 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 53.51% |
| MBU(Σ sol_mem / 每步实测)  | 11.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7580.816 | 80.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 12.3% | 2 |
| MoE 计算 | 382.073 | 4.0% | 1 |
| GEMM | 262.971 | 2.8% | 8 |
| Elementwise / Norm | 78.151 | 0.8% | 4 |
| **合计** | **9464.824** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2250 TFLOPS |
| FP8 TFLOPS | 4500 TFLOPS |
| FP4 TFLOPS | 13125 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 100 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 9265.963 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4905.144 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 52.94% |
| MBU(Σ sol_mem / 每步实测)  | 11.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7580.816 | 81.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 12.5% | 2 |
| MoE 计算 | 261.993 | 2.8% | 1 |
| GEMM | 184.191 | 2.0% | 8 |
| Elementwise / Norm | 78.151 | 0.8% | 4 |
| **合计** | **9265.963** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 500 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 137143.358 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 84685.479 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2292.605 ms |
| MFU(Σ sol_math / 每步实测) | 61.75% |
| MBU(Σ sol_mem / 每步实测)  | 1.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 115248.894 | 84.0% | 1 |
| MoE 计算 | 11617.088 | 8.5% | 1 |
| GEMM | 7803.787 | 5.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 1.7% | 2 |
| Elementwise / Norm | 151.964 | 0.1% | 4 |
| **合计** | **137143.358** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797861` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797861` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.1 TB/s |
| BF16/FP16 TFLOPS | 148 TFLOPS |
| FP8 TFLOPS | 296 TFLOPS |
| TDP | 400 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 137143.358 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 84685.479 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2292.605 ms |
| MFU(Σ sol_math / 每步实测) | 61.75% |
| MBU(Σ sol_mem / 每步实测)  | 1.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 115248.894 | 84.0% | 1 |
| MoE 计算 | 11617.088 | 8.5% | 1 |
| GEMM | 7803.787 | 5.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 1.7% | 2 |
| Elementwise / Norm | 151.964 | 0.1% | 4 |
| **合计** | **137143.358** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797861` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797861` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 22661.063 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12672.852 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2416.050 ms |
| MFU(Σ sol_math / 每步实测) | 55.92% |
| MBU(Σ sol_mem / 每步实测)  | 10.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17246.548 | 76.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 10.2% | 2 |
| MoE 计算 | 1738.452 | 7.7% | 1 |
| GEMM | 1168.576 | 5.2% | 8 |
| Elementwise / Norm | 185.862 | 0.8% | 4 |
| **合计** | **22661.063** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798251` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798251` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 80 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1979 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 200 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 25561.640 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12671.688 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4592.573 ms |
| MFU(Σ sol_math / 每步实测) | 49.57% |
| MBU(Σ sol_mem / 每步实测)  | 17.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17246.548 | 67.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5223.656 | 20.4% | 2 |
| MoE 计算 | 1737.574 | 6.8% | 1 |
| GEMM | 1167.999 | 4.6% | 8 |
| Elementwise / Norm | 185.862 | 0.7% | 4 |
| **合计** | **25561.640** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798251` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798251` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791904` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 128 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 425 TFLOPS |
| FP8 TFLOPS | 800 TFLOPS |
| FP4 TFLOPS | 1600 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 150 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 46862.554 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26978.132 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3362.645 ms |
| MFU(Σ sol_math / 每步实测) | 57.57% |
| MBU(Σ sol_mem / 每步实测)  | 7.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 147.18 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **228.16** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40133.732 | 85.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2716.082 | 5.8% | 2 |
| MoE 计算 | 2149.161 | 4.6% | 1 |
| GEMM | 1475.033 | 3.1% | 8 |
| Elementwise / Norm | 388.546 | 0.8% | 4 |
| **合计** | **46862.554** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799164` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799164` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 185 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 10000 TFLOPS |
| TDP | 1200 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 17928.774 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4557.809 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8043.271 ms |
| MFU(Σ sol_math / 每步实测) | 25.42% |
| MBU(Σ sol_mem / 每步实测)  | 44.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10447.312 | 58.3% | 2 |
| Attention | 6822.735 | 38.1% | 1 |
| MoE 计算 | 343.866 | 1.9% | 1 |
| GEMM | 236.711 | 1.3% | 8 |
| Elementwise / Norm | 78.151 | 0.4% | 4 |
| **合计** | **17928.774** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 141 GiB |
| HBM 带宽 | 4.8 TB/s |
| BF16/FP16 TFLOPS | 989 TFLOPS |
| FP8 TFLOPS | 1978 TFLOPS |
| TDP | 700 W |
| SM 架构版本 | 90 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 450 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 22604.819 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12672.852 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2212.194 ms |
| MFU(Σ sol_math / 每步实测) | 56.06% |
| MBU(Σ sol_mem / 每步实测)  | 9.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17246.548 | 76.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 10.3% | 2 |
| MoE 计算 | 1738.452 | 7.7% | 1 |
| GEMM | 1168.311 | 5.2% | 8 |
| Elementwise / Norm | 129.883 | 0.6% | 4 |
| **合计** | **22604.819** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797497` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797497` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.78845` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 0.9 TB/s |
| BF16/FP16 TFLOPS | 239 TFLOPS |
| FP8 TFLOPS | 478 TFLOPS |
| TDP | 275 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 25 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 145058.500 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 52441.217 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33958.469 ms |
| MFU(Σ sol_math / 每步实测) | 36.15% |
| MBU(Σ sol_mem / 每步实测)  | 23.41% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 71367.516 | 49.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 60942.655 | 42.0% | 2 |
| MoE 计算 | 7193.846 | 5.0% | 1 |
| GEMM | 4835.426 | 3.3% | 8 |
| Elementwise / Norm | 719.059 | 0.5% | 4 |
| **合计** | **145058.500** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.798196` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799548` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799548` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 72 GiB |
| HBM 带宽 | 1.3 TB/s |
| BF16/FP16 TFLOPS | 274 TFLOPS |
| FP8 TFLOPS | 549 TFLOPS |
| FP4 TFLOPS | 1098 TFLOPS |
| TDP | 250 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 99741.246 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41578.280 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17607.975 ms |
| MFU(Σ sol_math / 每步实测) | 41.69% |
| MBU(Σ sol_mem / 每步实测)  | 17.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 62251.227 | 62.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31740.966 | 31.8% | 2 |
| MoE 计算 | 3131.747 | 3.1% | 1 |
| GEMM | 2154.857 | 2.2% | 8 |
| Elementwise / Norm | 462.449 | 0.5% | 4 |
| **合计** | **99741.246** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797197` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799297` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799297` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 288 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2517 TFLOPS |
| FP8 TFLOPS | 5033 TFLOPS |
| FP4 TFLOPS | 10066 TFLOPS |
| TDP | 750 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 538 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 9201.264 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4527.763 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1673.485 ms |
| MFU(Σ sol_math / 每步实测) | 49.21% |
| MBU(Σ sol_mem / 每步实测)  | 18.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6777.730 | 73.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1768.611 | 19.2% | 2 |
| MoE 计算 | 341.611 | 3.7% | 1 |
| GEMM | 235.161 | 2.6% | 8 |
| Elementwise / Norm | 78.151 | 0.8% | 4 |
| **合计** | **9201.264** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 278 GiB |
| HBM 带宽 | 8.0 TB/s |
| BF16/FP16 TFLOPS | 2500 TFLOPS |
| FP8 TFLOPS | 5000 TFLOPS |
| FP4 TFLOPS | 15000 TFLOPS |
| TDP | 1400 W |
| SM 架构版本 | 103 |
| 每节点 GPU 数 | 4 |
| 节点内单 GPU 带宽 | 900 GB/s |
| 节点间单 GPU 带宽 | 900 GB/s |
| 互联拓扑 | nvswitch |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 17739.546 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4405.952 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8043.271 ms |
| MFU(Σ sol_math / 每步实测) | 24.84% |
| MBU(Σ sol_mem / 每步实测)  | 45.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10447.312 | 58.9% | 2 |
| Attention | 6822.735 | 38.5% | 1 |
| MoE 计算 | 229.244 | 1.3% | 1 |
| GEMM | 162.104 | 0.9% | 8 |
| Elementwise / Norm | 78.151 | 0.4% | 4 |
| **合计** | **17739.546** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 24 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 115416.389 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 37969.712 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30226.614 ms |
| MFU(Σ sol_math / 每步实测) | 32.90% |
| MBU(Σ sol_mem / 每步实测)  | 26.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 54413.084 | 47.1% | 2 |
| Attention | 51687.383 | 44.8% | 1 |
| MoE 计算 | 5202.206 | 4.5% | 1 |
| GEMM | 3497.301 | 3.0% | 8 |
| Elementwise / Norm | 616.415 | 0.5% | 4 |
| **合计** | **115416.389** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799473` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799473` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 144 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 415 TFLOPS |
| FP8 TFLOPS | 830 TFLOPS |
| FP4 TFLOPS | 1660 TFLOPS |
| TDP | 1000 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 56533.276 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27456.683 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9303.830 ms |
| MFU(Σ sol_math / 每步实测) | 48.57% |
| MBU(Σ sol_mem / 每步实测)  | 16.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41100.810 | 72.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11753.226 | 20.8% | 2 |
| MoE 计算 | 2071.481 | 3.7% | 1 |
| GEMM | 1424.621 | 2.5% | 8 |
| Elementwise / Norm | 183.137 | 0.3% | 4 |
| **合计** | **56533.276** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798225` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798225` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 192 GiB |
| HBM 带宽 | 5.3 TB/s |
| BF16/FP16 TFLOPS | 203 TFLOPS |
| FP8 TFLOPS | 406 TFLOPS |
| TDP | 650 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 448 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | fullmesh |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 100422.538 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 61741.138 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2175.536 ms |
| MFU(Σ sol_math / 每步实测) | 61.48% |
| MBU(Σ sol_mem / 每步实测)  | 2.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 84023.824 | 83.7% | 1 |
| MoE 计算 | 8469.601 | 8.4% | 1 |
| GEMM | 5689.492 | 5.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2121.939 | 2.1% | 2 |
| Elementwise / Norm | 117.682 | 0.1% | 4 |
| **合计** | **100422.538** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.789061` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797237` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797237` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.787267` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 32 GiB |
| HBM 带宽 | 1.8 TB/s |
| BF16/FP16 TFLOPS | 419 TFLOPS |
| FP8 TFLOPS | 838 TFLOPS |
| FP4 TFLOPS | 1678 TFLOPS |
| TDP | 575 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 76254.294 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27191.327 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17282.682 ms |
| MFU(Σ sol_math / 每步实测) | 35.66% |
| MBU(Σ sol_mem / 每步实测)  | 22.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40708.440 | 53.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31740.966 | 41.6% | 2 |
| MoE 计算 | 2049.260 | 2.7% | 1 |
| GEMM | 1410.193 | 1.8% | 8 |
| Elementwise / Norm | 345.435 | 0.5% | 4 |
| **合计** | **76254.294** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796251` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799059` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799059` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795629` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 1.6 TB/s |
| BF16/FP16 TFLOPS | 468 TFLOPS |
| FP8 TFLOPS | 1000 TFLOPS |
| FP4 TFLOPS | 2000 TFLOPS |
| TDP | 600 W |
| SM 架构版本 | 100 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 48 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 64 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 71483.032 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 24191.521 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17404.553 ms |
| MFU(Σ sol_math / 每步实测) | 33.84% |
| MBU(Σ sol_mem / 每步实测)  | 24.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36446.231 | 51.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31740.966 | 44.4% | 2 |
| MoE 计算 | 1719.329 | 2.4% | 1 |
| GEMM | 1187.231 | 1.7% | 8 |
| Elementwise / Norm | 389.274 | 0.5% | 4 |
| **合计** | **71483.032** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796672` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799165` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799165` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.79612` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 48 GiB |
| HBM 带宽 | 1.0 TB/s |
| BF16/FP16 TFLOPS | 330 TFLOPS |
| FP8 TFLOPS | 661 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 89 |
| 每节点 GPU 数 | 8 |
| 节点内单 GPU 带宽 | 28 GB/s |
| 节点间单 GPU 带宽 | 50 GB/s |
| 互联拓扑 | pcie |
| PCIe 带宽 | 32 GB/s |


### 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 115416.389 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 37969.712 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30226.614 ms |
| MFU(Σ sol_math / 每步实测) | 32.90% |
| MBU(Σ sol_mem / 每步实测)  | 26.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 54413.084 | 47.1% | 2 |
| Attention | 51687.383 | 44.8% | 1 |
| MoE 计算 | 5202.206 | 4.5% | 1 |
| GEMM | 3497.301 | 3.0% | 8 |
| Elementwise / Norm | 616.415 | 0.5% | 4 |
| **合计** | **115416.389** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799473` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.799473` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797547` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 96 GiB |
| HBM 带宽 | 3.4 TB/s |
| BF16/FP16 TFLOPS | 383 TFLOPS |
| FP8 TFLOPS | 766 TFLOPS |
| FP4 TFLOPS | 1532 TFLOPS |
| TDP | 850 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 800 GB/s |
| 节点间单 GPU 带宽 | 800 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 60259.317 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 29750.714 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9303.830 ms |
| MFU(Σ sol_math / 每步实测) | 49.37% |
| MBU(Σ sol_mem / 每步实测)  | 15.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 44534.821 | 73.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11753.226 | 19.5% | 2 |
| MoE 计算 | 2244.555 | 3.7% | 1 |
| GEMM | 1543.578 | 2.6% | 8 |
| Elementwise / Norm | 183.137 | 0.3% | 4 |
| **合计** | **60259.317** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798225` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798225` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

### 关键硬件规格(来自 system YAML)

| 指标 | 值 |
|---|---|
| HBM 容量 | 64 GiB |
| HBM 带宽 | 2.4 TB/s |
| BF16/FP16 TFLOPS | 246 TFLOPS |
| FP8 TFLOPS | 491 TFLOPS |
| FP4 TFLOPS | 982 TFLOPS |
| TDP | 450 W |
| SM 架构版本 | 0 |
| 每节点 GPU 数 | 64 |
| 节点内单 GPU 带宽 | 400 GB/s |
| 节点间单 GPU 带宽 | 400 GB/s |
| 互联拓扑 | icn_switch |
| PCIe 带宽 | 128 GB/s |


### 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

## 端到端(prefill)

| 指标 | 数值 |
|---|---|
| TTFT(单请求 prefill) | 99011.849 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 46328.630 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18322.462 ms |
| MFU(Σ sol_math / 每步实测) | 46.79% |
| MBU(Σ sol_mem / 每步实测)  | 18.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 69336.733 | 70.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 23506.452 | 23.7% | 2 |
| MoE 计算 | 3501.689 | 3.5% | 1 |
| GEMM | 2407.761 | 2.4% | 8 |
| Elementwise / Norm | 259.214 | 0.3% | 4 |
| **合计** | **99011.849** | 100.0% | 16 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798746` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.798746` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

