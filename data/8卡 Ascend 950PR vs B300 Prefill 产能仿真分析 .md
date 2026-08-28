# 8卡 Ascend 950PR vs B300 Prefill 产能仿真分析 

## 执行总结（Qwen3.5-397B-A17B, 权重/MoE=FP4, Attention/KV/通信=FP8）

> **TTFT 延迟约束**: ≤ 5s (5000ms), FP4

| 卡型 | 模式 | **总体产能**<br>**（未考虑kv hit）** | ISL=1k<br>TPS | MFU | ISL=4k<br>TPS | MFU | ISL=16k<br>TPS | MFU | ISL=64k<br>TPS | MFU | 通信占比 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 950PR | SOL | **~7k TPS** | 9,527 | **20.8%** | 12,510 | **28.5%** | 12,278 | **32.6%** | 10,461 | **43.5%** | 51-64% |
| 950PR | HYBRID |  | 4,722 | **10.3%** | 6,702 | **15.2%** | 6,658 | **17.7%** | 5,754 | **23.9%** | 57-69% |
| B300 | SOL | **~50k TPS** | 65,248 | **17.3%** | 75,952 | **21.1%** | 72,536 | **23.5%** | 60,761 | **30.8%** | 50-64% |
| B300 | HYBRID |  | 44,889 | **11.9%** | 60,744 | **16.9%** | 57,528 | **18.6%** | 45,856 | **23.3%** | 38-51% |

> HYBRID vs SOL 差异说明

*   **HYBRID**：考虑实际硬件效率损失（scale\_factor，例如moe的算力效率40%，通信效率50%），更接近真实性能
    
*   **SOL**：speed of light，假设 100% 硬件效率，是理论上限（仍然考虑通信开销、算子依赖等，MFU不会是100%）
    
*   950PR：HYBRID平均比 SOL  慢 0.86×（scale\_factor 导致的效率损失）
    
*   B300：HYBRID平均比 SOL  慢 慢 0.76×（scale\_factor 导致的效率损失）
    

### 卡型差异分析

**关键差异****：950PR 使用** **PCIe 互联****，B300 使用 NVSwitch 互联。NVSwitch 提供远高于 PCIe 的互联带宽，使得通信密集型 MoE 模型在 NVSwitch 平台上通信延迟大幅降低，计算/通信比显著改善。**

**950PR vs B300**

*   **算力**：950PR FP4 1600 TFLOPS vs B300 FP4 13125 TFLOPS（8.2×）
    
*   **互联**：950PR UB-fullmesh vs B300 NVSwitch
    
*   **显存**：950PR 128 GiB vs B300 288 GiB
    

逐 ISL 对比（SOL 模式，BS=1）：

| ISL | 950PR TTFT | B300 TTFT | 倍数 | 950PR 通信占比 | B300 通信占比 | 差异根因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1024 | 90.5 ms | 15.7 ms | 5.8× | 63.8% | 63.9% | 计算 5.8×，通信 5.8× |
| 4096 | 320.1 ms | 53.9 ms | 5.9× | 63.2% | 62.6% | 计算 5.9×，通信 6.0× |
| 16384 | 1,334.4 ms | 225.9 ms | 5.9× | 60.4% | 59.5% | 计算 5.8×，通信 6.0× |
| 65536 | 6,264.7 ms | 1,078.6 ms | 5.8× | 51.4% | 49.8% | 计算 5.6×，通信 6.0× |

通信类型细分对比（BS=1）：

| ISL | 950PR AlltoAll | 950PR AllReduce | B300 AlltoAll | B300 AllReduce |
| --- | --- | --- | --- | --- |
| 1024 | 57.7ms (63.8%) | 0.0ms (0.0%) | 9.9ms (63.9%) | 0.0ms (0.0%) |
| 4096 | 202.1ms (63.2%) | 0.0ms (0.0%) | 33.7ms (62.6%) | 0.0ms (0.0%) |
| 16384 | 806.0ms (60.4%) | 0.0ms (0.0%) | 134.4ms (59.5%) | 0.0ms (0.0%) |
| 65536 | 3,221.7ms (51.4%) | 0.0ms (0.0%) | 536.9ms (49.8%) | 0.0ms (0.0%) |

---

## 配置

| 参数 | 值 |
| --- | --- |
| 系统 | Ascend 950Pr × 8（PCIe star，FP4 1600 TFLOPS，128 GiB HBM） |
| 系统 | B300 Sxm × 8（NVSwitch，FP4 13125 TFLOPS，288 GiB HBM） |
| 模型 | Qwen3.5-397B-A17B-FP8（45 GDN层 + 15 Full Attention层，512 expert，top-10） |
| 并行 | TP=1, DP=8, EP=8<br>950：（TP=1, DP=4, EP=4） \*2 |
| 量化 | FP4（权重/MoE=FP4, Attention/KV/通信=FP8） |
| TTFT SLO | 5 秒 |
| ISL | 1024, 4096, 16384, 65536 |

## SDK 性能估算模式

| 模式 | 说明 |
| --- | --- |
| **SOL** | Speed-of-Light，假设所有算子 100% 硬件效率（理论上限） |
| **HYBRID** | 优先用卡型实测数据，无数据时回退 empirical (SOL/scale\_factor) |

HYBRID/EMPIRICAL 模式下的 empirical scale\_factor：

| 算子类型 | scale\_factor | 含义 | 延迟放大 |
| --- | --- | --- | --- |
| gemm (GEMM projections) | 0.8 | 80% 效率 | ×1.25 |
| context\_attention (Prefill FMHA) | 0.6 | 60% 效率 | ×1.67 |
| generation\_attention (Decode FMHA) | 0.8 | 80% 效率 | ×1.25 |
| moe\_compute (MoE expert GEMM) | 0.4 | 40% 效率 | ×2.50 |
| alltoall (MoE AlltoAll dispatch) | 0.5 | 50% 效率 | ×2.00 |
| custom\_allreduce (TP AllReduce) | 0.8 | 80% 效率 | ×1.25 |
| nccl (NCCL collectives) | 0.8 | 80% 效率 | ×1.25 |

---

## 总览（BS=1，950PR-SOL vs 950PR-HYB vs B300-SOL vs B300-HYB）

| ISL | 950PR-SOL TTFT | tok/s/gpu | MFU | 950PR-HYB TTFT | tok/s/gpu | MFU | B300-SOL TTFT | tok/s/gpu | MFU | B300-HYB TTFT | tok/s/gpu | MFU |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1024 | 158.1 ms | 6,476 | 14.1% | 191.7 ms | 5,342 | 11.7% | 15.7 ms | 65,248 | 17.3% | 22.8 ms | 44,889 | 11.9% |
| 4096 | 590.6 ms | 6,935 | 15.8% | 662.0 ms | 6,187 | 14.1% | 53.9 ms | 75,952 | 21.1% | 67.4 ms | 60,744 | 16.9% |
| 16384 | 2,416.5 ms | 6,780 | 18.0% | 2,737.8 ms | 5,984 | 15.9% | 225.9 ms | 72,536 | 23.5% | 284.8 ms | 57,528 | 18.6% |
| 65536 | 10,593.2 ms | 6,187 | 25.8% | 12,496.1 ms | 5,244 | 21.8% | 1,078.6 ms | 60,761 | 30.8% | 1,429.2 ms | 45,856 | 23.3% |

## SLO ≤ 5s 满足情况

| ISL | 950PR-SOL | 950PR-HYB | B300-SOL | B300-HYB |
| --- | --- | --- | --- | --- |
| 1024 | BS=32, TTFT=4,690.5ms, 6,986 tok/s/gpu, MFU=15.2% | BS=30, TTFT=4,908.3ms, 6,259 tok/s/gpu, MFU=13.7% | BS=32, TTFT=425.0ms, 77,108 tok/s/gpu, MFU=20.5% | BS=32, TTFT=523.8ms, 62,552 tok/s/gpu, MFU=16.6% |
| 4096 | BS=8, TTFT=4,716.1ms, 6,948 tok/s/gpu, MFU=15.8% | BS=7, TTFT=4,620.2ms, 6,206 tok/s/gpu, MFU=14.1% | BS=32, TTFT=1,717.8ms, 76,301 tok/s/gpu, MFU=21.2% | BS=32, TTFT=2,124.0ms, 61,682 tok/s/gpu, MFU=17.1% |
| 16384 | BS=2, TTFT=4,831.8ms, 6,782 tok/s/gpu, MFU=18.0% | BS=1, TTFT=2,737.8ms, 5,984 tok/s/gpu, MFU=15.9% | BS=22, TTFT=4,963.9ms, 72,614 tok/s/gpu, MFU=23.5% | BS=17, TTFT=4,824.7ms, 57,730 tok/s/gpu, MFU=18.7% |
| 65536 | 不满足（BS=1 已 10,593.2ms） | 不满足（BS=1 已 12,496.1ms） | BS=4, TTFT=4,313.6ms, 60,772 tok/s/gpu, MFU=30.8% | BS=3, TTFT=4,285.4ms, 45,879 tok/s/gpu, MFU=23.3% |

---

## 各 ISL 详细拆解（SOL 模式，BS=1）

### ISL=1024, 950PR (SOL), BS=1, TTFT=158.1ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 16.0 | 10.1% | 45层 × (in\_proj + conv1d + scan + out\_proj + norm)<br>in\_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out\_proj: 2×(64×128)×4096<br>含 conv1d + scan（线性注意力） |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1（无 AllReduce） |
| GDN MoE AlltoAll | 95.5 | 60.4% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 1024×10×4096×3 = 126M Bytes<br>拓扑: PCIe star (无 GPU 直连)，标称 64 GB/s，有效 64 GB/s<br>SOL/层 = 126M ÷ 64GB/s = 1.966ms<br>45层合计 SOL = 88.47ms |
| GDN MoE Compute | 7.4 | 4.7% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 1024×10×4096×1024×6÷8÷1 = 32.2G FLOPs<br>SOL = 32.2G ÷ 3400T × 1000 = 0.01ms/层<br>45层合计 SOL = 0.4ms |
| GDN Router + Norm | 1.5 | 0.9% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×1024×4096×512 |
| GDN Shared Expert | 0.6 | 0.4% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 2.2 | 1.4% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm)<br>QKV: 2×S×H×(32×256+2×2×256) per token<br>FMHA: 4×32×256×S²（O(S²) 二次方）<br>Proj: 2×(32×256)×4096 |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1（无 AllReduce） |
| Full MoE AlltoAll | 31.8 | 20.1% | 15层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 1024×10×4096×3 = 126M Bytes<br>拓扑: PCIe star (无 GPU 直连)，标称 64 GB/s，有效 64 GB/s<br>SOL/层 = 126M ÷ 64GB/s = 1.966ms<br>15层合计 SOL = 29.49ms |
| Full MoE Compute | 2.5 | 1.6% | 15层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 1024×10×4096×1024×6÷8÷1 = 32.2G FLOPs<br>SOL = 32.2G ÷ 3400T × 1000 = 0.01ms/层<br>15层合计 SOL = 0.1ms |
| Full Router + Norm | 0.5 | 0.3% | 15层 × (router H→512 + FFN norm)<br>Router GEMM: 2×1024×4096×512 |
| Full Shared Expert | 0.2 | 0.1% | 15层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Logits + Other | 0.0 | 0.0% | Embedding + LM head projection |
| **总计** | **158.2** | **100%** |  |

> 通信合计: 127.3 ms (80.5%) — 计算合计: 28.1 ms (17.8%) — 通信/计算 = 4.5×

### ISL=4096, 950PR (SOL), BS=1, TTFT=590.6ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 59.0 | 10.0% | 45层 × (in\_proj + conv1d + scan + out\_proj + norm)<br>in\_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out\_proj: 2×(64×128)×4096<br>含 conv1d + scan（线性注意力） |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1（无 AllReduce） |
| GDN MoE AlltoAll | 354.7 | 60.1% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 4096×10×4096×3 = 503M Bytes<br>拓扑: PCIe star (无 GPU 直连)，标称 64 GB/s，有效 64 GB/s<br>SOL/层 = 503M ÷ 64GB/s = 7.864ms<br>45层合计 SOL = 353.89ms |
| GDN MoE Compute | 27.3 | 4.6% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 4096×10×4096×1024×6÷8÷1 = 128.8G FLOPs<br>SOL = 128.8G ÷ 3400T × 1000 = 0.04ms/层<br>45层合计 SOL = 1.7ms |
| GDN Router + Norm | 5.6 | 0.9% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×4096×4096×512 |
| GDN Shared Expert | 2.4 | 0.4% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 11.6 | 2.0% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm)<br>QKV: 2×S×H×(32×256+2×2×256) per token<br>FMHA: 4×32×256×S²（O(S²) 二次方）<br>Proj: 2×(32×256)×4096 |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1（无 AllReduce） |
| Full MoE AlltoAll | 118.2 | 20.0% | 15层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 4096×10×4096×3 = 503M Bytes<br>拓扑: PCIe star (无 GPU 直连)，标称 64 GB/s，有效 64 GB/s<br>SOL/层 = 503M ÷ 64GB/s = 7.864ms<br>15层合计 SOL = 117.96ms |
| Full MoE Compute | 9.1 | 1.5% | 15层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 4096×10×4096×1024×6÷8÷1 = 128.8G FLOPs<br>SOL = 128.8G ÷ 3400T × 1000 = 0.04ms/层<br>15层合计 SOL = 0.6ms |
| Full Router + Norm | 1.9 | 0.3% | 15层 × (router H→512 + FFN norm)<br>Router GEMM: 2×4096×4096×512 |
| Full Shared Expert | 0.8 | 0.1% | 15层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Logits + Other | 0.0 | 0.0% | Embedding + LM head projection |
| **总计** | **590.6** | **100%** |  |

> 通信合计: 472.9 ms (80.1%) — 计算合计: 107.0 ms (18.1%) — 通信/计算 = 4.4×

### ISL=16384, 950PR (SOL), BS=1, TTFT=2,416.5ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 235.1 | 9.7% | 45层 × (in\_proj + conv1d + scan + out\_proj + norm)<br>in\_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out\_proj: 2×(64×128)×4096<br>含 conv1d + scan（线性注意力） |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1（无 AllReduce） |
| GDN MoE AlltoAll | 1,416.3 | 58.6% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 16384×10×4096×3 = 2.0G Bytes<br>拓扑: PCIe star (无 GPU 直连)，标称 64 GB/s，有效 64 GB/s<br>SOL/层 = 2.0G ÷ 64GB/s = 31.457ms<br>45层合计 SOL = 1415.58ms |
| GDN MoE Compute | 109.2 | 4.5% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 16384×10×4096×1024×6÷8÷1 = 515.4G FLOPs<br>SOL = 515.4G ÷ 3400T × 1000 = 0.15ms/层<br>45层合计 SOL = 6.8ms |
| GDN Router + Norm | 22.4 | 0.9% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×16384×4096×512 |
| GDN Shared Expert | 9.6 | 0.4% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 104.6 | 4.3% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm)<br>QKV: 2×S×H×(32×256+2×2×256) per token<br>FMHA: 4×32×256×S²（O(S²) 二次方）<br>Proj: 2×(32×256)×4096 |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1（无 AllReduce） |
| Full MoE AlltoAll | 472.1 | 19.5% | 15层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 16384×10×4096×3 = 2.0G Bytes<br>拓扑: PCIe star (无 GPU 直连)，标称 64 GB/s，有效 64 GB/s<br>SOL/层 = 2.0G ÷ 64GB/s = 31.457ms<br>15层合计 SOL = 471.86ms |
| Full MoE Compute | 36.4 | 1.5% | 15层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 16384×10×4096×1024×6÷8÷1 = 515.4G FLOPs<br>SOL = 515.4G ÷ 3400T × 1000 = 0.15ms/层<br>15层合计 SOL = 2.3ms |
| Full Router + Norm | 7.5 | 0.3% | 15层 × (router H→512 + FFN norm)<br>Router GEMM: 2×16384×4096×512 |
| Full Shared Expert | 3.2 | 0.1% | 15层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Logits + Other | 0.1 | 0.0% | Embedding + LM head projection |
| **总计** | **2,416.5** | **100%** |  |

> 通信合计: 1,888.4 ms (78.1%) — 计算合计: 485.3 ms (20.1%) — 通信/计算 = 3.9×

### ISL=65536, 950PR (SOL), BS=1, TTFT=10,593.2ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 939.7 | 8.9% | 45层 × (in\_proj + conv1d + scan + out\_proj + norm)<br>in\_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out\_proj: 2×(64×128)×4096<br>含 conv1d + scan（线性注意力） |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1（无 AllReduce） |
| GDN MoE AlltoAll | 5,662.9 | 53.5% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 65536×10×4096×3 = 8.1G Bytes<br>拓扑: PCIe star (无 GPU 直连)，标称 64 GB/s，有效 64 GB/s<br>SOL/层 = 8.1G ÷ 64GB/s = 125.829ms<br>45层合计 SOL = 5662.31ms |
| GDN MoE Compute | 436.6 | 4.1% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 65536×10×4096×1024×6÷8÷1 = 2.06T FLOPs<br>SOL = 2.06T ÷ 3400T × 1000 = 0.61ms/层<br>45层合计 SOL = 27.3ms |
| GDN Router + Norm | 89.5 | 0.8% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×65536×4096×512 |
| GDN Shared Expert | 38.5 | 0.4% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 1,349.7 | 12.7% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm)<br>QKV: 2×S×H×(32×256+2×2×256) per token<br>FMHA: 4×32×256×S²（O(S²) 二次方）<br>Proj: 2×(32×256)×4096 |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1（无 AllReduce） |
| Full MoE AlltoAll | 1,887.6 | 17.8% | 15层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 65536×10×4096×3 = 8.1G Bytes<br>拓扑: PCIe star (无 GPU 直连)，标称 64 GB/s，有效 64 GB/s<br>SOL/层 = 8.1G ÷ 64GB/s = 125.829ms<br>15层合计 SOL = 1887.44ms |
| Full MoE Compute | 145.5 | 1.4% | 15层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 65536×10×4096×1024×6÷8÷1 = 2.06T FLOPs<br>SOL = 2.06T ÷ 3400T × 1000 = 0.61ms/层<br>15层合计 SOL = 9.1ms |
| Full Router + Norm | 29.8 | 0.3% | 15层 × (router H→512 + FFN norm)<br>Router GEMM: 2×65536×4096×512 |
| Full Shared Expert | 12.8 | 0.1% | 15层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Logits + Other | 0.5 | 0.0% | Embedding + LM head projection |
| **总计** | **10,593.1** | **100%** |  |

> 通信合计: 7,550.5 ms (71.3%) — 计算合计: 2,871.5 ms (27.1%) — 通信/计算 = 2.6×

### ISL=1024, B300 (SOL), BS=1, TTFT=15.7ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 2.8 | 18.1% | 45层 × (in\_proj + conv1d + scan + out\_proj + norm)<br>in\_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out\_proj: 2×(64×128)×4096<br>含 conv1d + scan（线性注意力） |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1（无 AllReduce） |
| GDN MoE AlltoAll | 7.4 | 47.7% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 1024×10×4096×3 = 126M Bytes<br>拓扑: NVSwitch (full bisection)，标称 900 GB/s，有效 900 GB/s<br>SOL/层 = 126M ÷ 900GB/s = 0.140ms<br>45层合计 SOL = 6.29ms |
| GDN MoE Compute | 1.5 | 9.7% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 1024×10×4096×1024×6÷8÷1 = 32.2G FLOPs<br>SOL = 32.2G ÷ 18000T × 1000 = 0.00ms/层<br>45层合计 SOL = 0.1ms |
| GDN Router + Norm | 0.3 | 1.9% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×1024×4096×512 |
| GDN Shared Expert | 0.1 | 0.6% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 0.3 | 1.9% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm)<br>QKV: 2×S×H×(32×256+2×2×256) per token<br>FMHA: 4×32×256×S²（O(S²) 二次方）<br>Proj: 2×(32×256)×4096 |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1（无 AllReduce） |
| Full MoE AlltoAll | 2.5 | 16.1% | 15层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 1024×10×4096×3 = 126M Bytes<br>拓扑: NVSwitch (full bisection)，标称 900 GB/s，有效 900 GB/s<br>SOL/层 = 126M ÷ 900GB/s = 0.140ms<br>15层合计 SOL = 2.10ms |
| Full MoE Compute | 0.5 | 3.2% | 15层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 1024×10×4096×1024×6÷8÷1 = 32.2G FLOPs<br>SOL = 32.2G ÷ 18000T × 1000 = 0.00ms/层<br>15层合计 SOL = 0.0ms |
| Full Router + Norm | 0.1 | 0.6% | 15层 × (router H→512 + FFN norm)<br>Router GEMM: 2×1024×4096×512 |
| Full Shared Expert | 0.0 | 0.0% | 15层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Logits + Other | 0.0 | 0.0% | Embedding + LM head projection |
| **总计** | **15.5** | **100%** |  |

> 通信合计: 9.9 ms (63.9%) — 计算合计: 5.1 ms (32.9%) — 通信/计算 = 1.9×

### ISL=4096, B300 (SOL), BS=1, TTFT=53.9ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 9.5 | 17.7% | 45层 × (in\_proj + conv1d + scan + out\_proj + norm)<br>in\_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out\_proj: 2×(64×128)×4096<br>含 conv1d + scan（线性注意力） |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1（无 AllReduce） |
| GDN MoE AlltoAll | 25.3 | 47.0% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 4096×10×4096×3 = 503M Bytes<br>拓扑: NVSwitch (full bisection)，标称 900 GB/s，有效 900 GB/s<br>SOL/层 = 503M ÷ 900GB/s = 0.559ms<br>45层合计 SOL = 25.17ms |
| GDN MoE Compute | 5.2 | 9.7% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 4096×10×4096×1024×6÷8÷1 = 128.8G FLOPs<br>SOL = 128.8G ÷ 18000T × 1000 = 0.01ms/层<br>45层合计 SOL = 0.3ms |
| GDN Router + Norm | 1.1 | 2.0% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×4096×4096×512 |
| GDN Shared Expert | 0.3 | 0.6% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 1.8 | 3.3% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm)<br>QKV: 2×S×H×(32×256+2×2×256) per token<br>FMHA: 4×32×256×S²（O(S²) 二次方）<br>Proj: 2×(32×256)×4096 |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1（无 AllReduce） |
| Full MoE AlltoAll | 8.4 | 15.6% | 15层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 4096×10×4096×3 = 503M Bytes<br>拓扑: NVSwitch (full bisection)，标称 900 GB/s，有效 900 GB/s<br>SOL/层 = 503M ÷ 900GB/s = 0.559ms<br>15层合计 SOL = 8.39ms |
| Full MoE Compute | 1.7 | 3.2% | 15层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 4096×10×4096×1024×6÷8÷1 = 128.8G FLOPs<br>SOL = 128.8G ÷ 18000T × 1000 = 0.01ms/层<br>15层合计 SOL = 0.1ms |
| Full Router + Norm | 0.4 | 0.7% | 15层 × (router H→512 + FFN norm)<br>Router GEMM: 2×4096×4096×512 |
| Full Shared Expert | 0.1 | 0.2% | 15层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Logits + Other | 0.0 | 0.0% | Embedding + LM head projection |
| **总计** | **53.8** | **100%** |  |

> 通信合计: 33.7 ms (62.6%) — 计算合计: 18.2 ms (33.8%) — 通信/计算 = 1.9×

### ISL=16384, B300 (SOL), BS=1, TTFT=225.9ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 38.0 | 16.8% | 45层 × (in\_proj + conv1d + scan + out\_proj + norm)<br>in\_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out\_proj: 2×(64×128)×4096<br>含 conv1d + scan（线性注意力） |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1（无 AllReduce） |
| GDN MoE AlltoAll | 100.8 | 44.6% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 16384×10×4096×3 = 2.0G Bytes<br>拓扑: NVSwitch (full bisection)，标称 900 GB/s，有效 900 GB/s<br>SOL/层 = 2.0G ÷ 900GB/s = 2.237ms<br>45层合计 SOL = 100.66ms |
| GDN MoE Compute | 20.6 | 9.1% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 16384×10×4096×1024×6÷8÷1 = 515.4G FLOPs<br>SOL = 515.4G ÷ 18000T × 1000 = 0.03ms/层<br>45层合计 SOL = 1.3ms |
| GDN Router + Norm | 4.4 | 1.9% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×16384×4096×512 |
| GDN Shared Expert | 1.3 | 0.6% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 18.4 | 8.1% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm)<br>QKV: 2×S×H×(32×256+2×2×256) per token<br>FMHA: 4×32×256×S²（O(S²) 二次方）<br>Proj: 2×(32×256)×4096 |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1（无 AllReduce） |
| Full MoE AlltoAll | 33.6 | 14.9% | 15层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 16384×10×4096×3 = 2.0G Bytes<br>拓扑: NVSwitch (full bisection)，标称 900 GB/s，有效 900 GB/s<br>SOL/层 = 2.0G ÷ 900GB/s = 2.237ms<br>15层合计 SOL = 33.55ms |
| Full MoE Compute | 6.9 | 3.1% | 15层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 16384×10×4096×1024×6÷8÷1 = 515.4G FLOPs<br>SOL = 515.4G ÷ 18000T × 1000 = 0.03ms/层<br>15层合计 SOL = 0.4ms |
| Full Router + Norm | 1.5 | 0.7% | 15层 × (router H→512 + FFN norm)<br>Router GEMM: 2×16384×4096×512 |
| Full Shared Expert | 0.4 | 0.2% | 15层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Logits + Other | 0.0 | 0.0% | Embedding + LM head projection |
| **总计** | **225.9** | **100%** |  |

> 通信合计: 134.4 ms (59.5%) — 计算合计: 83.9 ms (37.1%) — 通信/计算 = 1.6×

### ISL=65536, B300 (SOL), BS=1, TTFT=1,078.6ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 151.7 | 14.1% | 45层 × (in\_proj + conv1d + scan + out\_proj + norm)<br>in\_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out\_proj: 2×(64×128)×4096<br>含 conv1d + scan（线性注意力） |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1（无 AllReduce） |
| GDN MoE AlltoAll | 402.7 | 37.3% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 65536×10×4096×3 = 8.1G Bytes<br>拓扑: NVSwitch (full bisection)，标称 900 GB/s，有效 900 GB/s<br>SOL/层 = 8.1G ÷ 900GB/s = 8.948ms<br>45层合计 SOL = 402.65ms |
| GDN MoE Compute | 82.5 | 7.6% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 65536×10×4096×1024×6÷8÷1 = 2.06T FLOPs<br>SOL = 2.06T ÷ 18000T × 1000 = 0.11ms/层<br>45层合计 SOL = 5.2ms |
| GDN Router + Norm | 17.6 | 1.6% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×65536×4096×512 |
| GDN Shared Expert | 5.3 | 0.5% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 249.3 | 23.1% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm)<br>QKV: 2×S×H×(32×256+2×2×256) per token<br>FMHA: 4×32×256×S²（O(S²) 二次方）<br>Proj: 2×(32×256)×4096 |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1（无 AllReduce） |
| Full MoE AlltoAll | 134.2 | 12.4% | 15层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 65536×10×4096×3 = 8.1G Bytes<br>拓扑: NVSwitch (full bisection)，标称 900 GB/s，有效 900 GB/s<br>SOL/层 = 8.1G ÷ 900GB/s = 8.948ms<br>15层合计 SOL = 134.22ms |
| Full MoE Compute | 27.5 | 2.5% | 15层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe\_tp<br>\= 65536×10×4096×1024×6÷8÷1 = 2.06T FLOPs<br>SOL = 2.06T ÷ 18000T × 1000 = 0.11ms/层<br>15层合计 SOL = 1.7ms |
| Full Router + Norm | 5.9 | 0.5% | 15层 × (router H→512 + FFN norm)<br>Router GEMM: 2×65536×4096×512 |
| Full Shared Expert | 1.8 | 0.2% | 15层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Logits + Other | 0.1 | 0.0% | Embedding + LM head projection |
| **总计** | **1,078.6** | **100%** |  |

> 通信合计: 536.9 ms (49.8%) — 计算合计: 511.0 ms (47.4%) — 通信/计算 = 1.1×

---

## 通信 vs 计算汇总

### 950PR（SOL）

| ISL | 通信延迟 | 通信占比 | 计算延迟 | 计算占比 | 通信/计算 |
| --- | --- | --- | --- | --- | --- |
| 1024 | 127.3 ms | 80.5% | 28.1 ms | 17.8% | 4.5× |
| 4096 | 472.9 ms | 80.1% | 107.0 ms | 18.1% | 4.4× |
| 16384 | 1,888.4 ms | 78.1% | 485.3 ms | 20.1% | 3.9× |
| 65536 | 7,550.5 ms | 71.3% | 2,871.5 ms | 27.1% | 2.6× |

### B300（SOL）

| ISL | 通信延迟 | 通信占比 | 计算延迟 | 计算占比 | 通信/计算 |
| --- | --- | --- | --- | --- | --- |
| 1024 | 9.9 ms | 63.9% | 5.1 ms | 32.9% | 1.9× |
| 4096 | 33.7 ms | 62.6% | 18.2 ms | 33.8% | 1.9× |
| 16384 | 134.4 ms | 59.5% | 83.9 ms | 37.1% | 1.6× |
| 65536 | 536.9 ms | 49.8% | 511.0 ms | 47.4% | 1.1× |

通信包括：Attn AllReduce (TP) + MoE AlltoAll (DeepEP Normal, EP) 计算包括：Attn Compute (GEMM+FMHA+conv1d+scan) + MoE Compute (Expert GEMM)

通信细分：

**950PR：**

| ISL | Attn AllReduce | MoE AlltoAll | 合计 |
| --- | --- | --- | --- |
| 1024 | 0.0 ms (0.0%) | 127.3 ms (80.5%) | 127.3 ms (80.5%) |
| 4096 | 0.0 ms (0.0%) | 472.9 ms (80.1%) | 472.9 ms (80.1%) |
| 16384 | 0.0 ms (0.0%) | 1,888.4 ms (78.1%) | 1,888.4 ms (78.1%) |
| 65536 | 0.0 ms (0.0%) | 7,550.5 ms (71.3%) | 7,550.5 ms (71.3%) |

**B300：**

| ISL | Attn AllReduce | MoE AlltoAll | 合计 |
| --- | --- | --- | --- |
| 1024 | 0.0 ms (0.0%) | 9.9 ms (63.9%) | 9.9 ms (63.9%) |
| 4096 | 0.0 ms (0.0%) | 33.7 ms (62.6%) | 33.7 ms (62.6%) |
| 16384 | 0.0 ms (0.0%) | 134.4 ms (59.5%) | 134.4 ms (59.5%) |
| 65536 | 0.0 ms (0.0%) | 536.9 ms (49.8%) | 536.9 ms (49.8%) |

---

## FLOPs 计算推导（ISL=4096, BS=1）

### 模型参数

*   Hidden size H = 4096
    
*   GDN 层: 45层, nk=16, hk=128, nv=64, hv=128
    
*   Full Attention 层: 15层, n\_heads=32, n\_kv=2, d=256
    
*   MoE: 512 expert, top-10, inter=1024, shared\_inter=1024
    
*   Vocab = 248,320
    
*   S = BS × ISL = 1 × 4096 = 4,096 tokens
    

### 各分量 FLOPs/token

**GDN Attention 投影：**

```plaintext
in_proj_out = 3×(16×128) + 2×(64×128) = 6,144 + 16,384 = 22,528
in_proj FLOPs = 2 × 4096 × 22,528 = 184,549,376
out_proj FLOPs = 2 × (64×128) × 4096 = 67,108,864
GDN Attn/token = 251,658,240

```

**Full Attention 投影 + Score：**

```plaintext
QKV_out = 32×256 + 2×2×256 = 8,192 + 1,024 = 9,216
QKV FLOPs = 2 × 4096 × 9,216 = 75,497,472
Proj FLOPs = 2 × (32×256) × 4096 = 67,108,864
Attn Score = 4 × 32 × 256 × 4096 = 134,217,728  (O(ISL²) 二次方项)
Full Attn/token = 276,824,064

```

**MoE FFN（每层，所有层共享）：**

```plaintext
Router = 2 × 4096 × 512 = 4,194,304
Expert = 10 × 3 × 2 × 4096 × 1024 = 251,658,240
Shared = 3 × 2 × 4096 × 1024 = 25,165,824
MoE/token = 281,018,368

```

### 总 FLOPs

```plaintext
GDN 每 token: 45 × (251,658,240 + 281,018,368) = 23,970,447,360
Full 每 token: 15 × (276,824,064 + 281,018,368) = 8,367,636,480
Embed + LM head: 2 × 2 × S × vocab × H = 2×2×4096×248320×4096

Total ≈ 149.1 TFLOP

```

### MFU 计算（950PR）（BS=1, ISL=4096, TTFT=590.6ms）

```plaintext
per_gpu_FLOPs = 149.1T / 1 (TP=1) = 149.12 TFLOP
effective TFLOPS = 149.12T / 0.5906s = 252.5 TFLOPS
MFU = 252.5 / 1600 = 15.8%

```

### MFU 计算（B300）（BS=1, ISL=4096, TTFT=53.9ms）

```plaintext
per_gpu_FLOPs = 149.1T / 1 (TP=1) = 149.12 TFLOP
effective TFLOPS = 149.12T / 0.0539s = 2765.1 TFLOPS
MFU = 2765.1 / 13125 = 21.1%

```
---

## 显存分析

### 950PR（128 GiB HBM）

| ISL | Max Local BS | 权重 (GiB) | KV Cache | Activation | 其他 | 总计 / 128 |
| --- | --- | --- | --- | --- | --- | --- |
| 1024 | 425 | 33.1 | 24.9 | 66.4 | 3.5 | 128.0 |
| 4096 | 106 | 33.1 | 24.9 | 66.2 | 3.5 | 127.7 |
| 16384 | 26 | 33.1 | 24.4 | 65.0 | 3.5 | 126.0 |
| 65536 | 6 | 33.1 | 22.5 | 60.0 | 3.5 | 119.1 |

### B300（288 GiB HBM）

| ISL | Max Local BS | 权重 (GiB) | KV Cache | Activation | 其他 | 总计 / 288 |
| --- | --- | --- | --- | --- | --- | --- |
| 1024 | 1169 | 33.1 | 68.6 | 182.7 | 3.5 | 287.8 |
| 4096 | 292 | 33.1 | 68.5 | 182.5 | 3.5 | 287.6 |
| 16384 | 73 | 33.1 | 68.4 | 182.5 | 3.5 | 287.6 |
| 65536 | 18 | 33.1 | 67.5 | 180.0 | 3.5 | 284.1 |

---

## 瓶颈分析

### 1. 通信占 TTFT 的 71-80%（950PR）

所有 ISL 下，通信（Attn AllReduce + MoE AlltoAll）占 TTFT 的 71-80%，计算仅占 18-27%。

通信瓶颈：

*   **MoE AlltoAll (DeepEP Normal)**：占 71-80%，512 expert × top-10 路由，PCIe star 拓扑
    

### 2. 通信占 TTFT 的 50-64%（B300）

所有 ISL 下，通信（Attn AllReduce + MoE AlltoAll）占 TTFT 的 50-64%，计算仅占 33-47%。

通信瓶颈：

*   **MoE AlltoAll (DeepEP Normal)**：占 50-64%，512 expert × top-10 路由，NVSwitch 拓扑
    

### 3. ISL 越长，Full Attention 计算占比上升

Full Attn Compute 从 ISL=1024 的 1.4% 增长到 ISL=65536 的 12.7%（attention score O(ISL²)），但通信占比缓慢下降（80.5% → 71.3%）。

### 4. MFU（14.1-30.8%）

*   950PR: MFU 14.1-25.8%（FP4 1600 TFLOPS）
    
*   B300: MFU 17.3-30.8%（FP4 13125 TFLOPS）
    

### 5. 跨卡型对比

**950PR vs B300：**

*   **算力差异**：B300 算力是 950PR 的 8.2× (FP4 13125 TFLOPS vs FP4 1600 TFLOPS)
    
*   **互联差异**：950PR PCIe star vs B300 NVSwitch
    
*   **通信占比**：950PR 平均 77% vs B300 平均 59%
    
*   **根因**：950PR 通信占比显著高于 B300，PCIe fullmesh 带宽远低于 NVSwitch，导致 DeepEP AlltoAll 成为主要瓶颈
    

### 6. SOL vs HYBRID 差距

**950PR**：

*   ISL=1024: SOL 158.1ms vs HYBRID 191.7ms（0.83×）
    
*   ISL=4096: SOL 590.6ms vs HYBRID 662.0ms（0.89×）
    
*   ISL=16384: SOL 2,416.5ms vs HYBRID 2,737.8ms（0.88×）
    
*   ISL=65536: SOL 10,593.2ms vs HYBRID 12,496.1ms（0.85×）
    

**B300**：

*   ISL=1024: SOL 15.7ms vs HYBRID 22.8ms（0.69×）
    
*   ISL=4096: SOL 53.9ms vs HYBRID 67.4ms（0.80×）
    
*   ISL=16384: SOL 225.9ms vs HYBRID 284.8ms（0.79×）
    
*   ISL=65536: SOL 1,078.6ms vs HYBRID 1,429.2ms（0.75×）
    

### 7. 优化建议

*   RDMA 高速互联替代 PCIe（解决 AlltoAll + AllReduce 双重瓶颈）
    
*   MoE expert 本地化策略减少 AlltoAll 通信量
    
*   优先选择 NVSwitch 互联平台部署 MoE 模型（通信占比大幅降低）
    

---

## 结论

1.  **ISL ≤ 1024**：可满足 5s SLO（950PR-SOL MFU 14.1-15.2%，950PR-HYB MFU 11.7-13.7%，B300-SOL MFU 17.3-20.5%，B300-HYB MFU 11.9-16.6%）
    
2.  **ISL ≤ 4096**：可满足 5s SLO（950PR-SOL MFU 15.8-15.8%，950PR-HYB MFU 14.1-14.1%，B300-SOL MFU 21.1-21.2%，B300-HYB MFU 16.9-17.1%）
    
3.  **ISL ≤ 16384**：可满足 5s SLO（950PR-SOL MFU 18.0-18.0%，950PR-HYB MFU 15.9-15.9%，B300-SOL MFU 23.5-23.5%，B300-HYB MFU 18.6-18.7%）
    
4.  **ISL = 65536**：950PR-SOL 不满足（BS=1 已 10,593.2ms），950PR-HYB 不满足（BS=1 已 12,496.1ms），B300-SOL 满足（MFU 30.8-30.8%），B300-HYB 满足（MFU 23.3-23.3%）
    
5.  **核心瓶颈**：通信占 50-80%，其中 MoE AlltoAll 约 68%
    
6.  **卡型对比**：NVSwitch 互联平台（如 B300）在 MoE 模型上通信延迟显著低于 PCIe 平台，计算/通信比大幅改善
    
7.  **优化方向**：
    
    *   RDMA 高速互联替代 PCIe（解决 AlltoAll + AllReduce 双重瓶颈）
        
    *   MoE expert 本地化策略减少 AlltoAll 通信量