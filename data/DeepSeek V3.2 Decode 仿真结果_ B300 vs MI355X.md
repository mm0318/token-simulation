# DeepSeek V3.2 Decode 仿真结果: B300 vs MI355X

# 1. 仿真结论：MI355X vs B300 单卡吞吐对比

DeepSeek V3.2 (671B/37B), FP8/FP4, PD 分离 Decode, EP8/TP8, TPOT SLO ≤ 50ms, 8卡节点

*   **长上下文**：Mi355为 **104%**的B300
    
*   **短上下文**：Mi355为 **60-80%**的B300
    

### Context = 1K tokens

| 配置 | B300 单卡吞吐 | MI355X 单卡吞吐 | MI355X / B300 |
| --- | --- | --- | --- |
| **EP8 / FP8** | 4,560 tok/s | 2,743 tok/s | **60.2%** |
| **EP8 / FP4** | 4,582 tok/s | 2,757 tok/s | **60.2%** |
| **TP8 / FP8** | 9,689 tok/s | 8,086 tok/s | **83.5%** |
| **TP8 / FP4** | **11,342 tok/s** | **9,584 tok/s** | **84.5%** |

### Context = 100K tokens

| 配置 | B300 单卡吞吐 | MI355X 单卡吞吐 | MI355X / B300 |
| --- | --- | --- | --- |
| **EP8 / FP8** | 153.0 tok/s | **158.7 tok/s** | **103.7%** |
| **EP8 / FP4** | 185.8 tok/s | **192.7 tok/s** | **103.7%** |
| **TP8 / FP8** | 154.8 tok/s | **160.3 tok/s** | **103.6%** |
| **TP8 / FP4** | 186.3 tok/s | **192.8 tok/s** | **103.5%** |

### Key Insights

*   **1K 和 100K 场景反转**。1K context 下 B300 性能优势 (MI355 仅为 B300 的 60~85%); 100K context 下 MI355X 略好 (~104%)。根因: **短 context 是 compute + communication bound, 长 context 是 HBM bandwidth bound**。
    
    *   1K: batch 大 (1800~4000), 通信数据量大, B300 的 NVSwitch (AllReduce 833 GB/s, All2All 675 GB/s) 碾压 MI355X 的 fullmesh XGMI (407 / 362 GB/s)
        
    *   100K: batch 仅 58~71 (受 288GB HBM 限制), 每步需从 HBM 搬 271GB 数据, HBM 带宽 (MI355X  B300 持平) 主导
        
*   **EP8 vs TP8 的优劣取决于 context 长度**:
    
    *   **1K context: TP8 >> EP8** — EP8 的 All2All 通信量 = `2×BS×topk×H×2B` = 418MB/layer (BS=1824), 远超 expert 权重加载时间, overlap 无法完全消化, 通信占 TPOT 的 45-71%; 而 TP8 AllReduce 数据量仅为 All2All 的 1/16, 通信占 TPOT 仅 17-34%
        
    *   **100K context: EP8 ≈ TP8** — batch 小 (58~71), All2All 数据量降至 13MB/layer, 可被 expert 计算完全 overlap (effective comm ≈ 0)
        
*   **FP4 比 FP8 提升 ~21% 吞吐 (100K) / ~24% (1K)**。两种 context 下 FP4 的提升机制不同:
    
    *   100K: weight 减半释放 HBM → 更多 KV cache → 更大 batch → 更高吞吐 (内存效益)
        
    *   1K: weight 减半 → 更少的 HBM 读取 + 更高的 FP4 compute throughput (2x) → TPOT 下降 → 可支撑更大 batch (算力+内存双重效益)
        
*   **MI355X 的 fullmesh XGMI 是其在 1K 场景的核心瓶颈**:
    
    *   EP8/FP8 下 MI355X 通信占 TPOT 57.5% (vs B300 的 45.4%) — 通信成为绝对主导
        
    *   即使选 TP8, MI355X 通信仍占 28-34% (vs B300 的 17-19%)
        
    *   **结论: MI355X 在 ≤4K 短 context decode 场景下, 互联带宽是致命短板**
        
*   **B300 算力优势只在 1K 短 context 下发挥作用**: compute 占 TPOT 在 1K 下为 5-11% (B300) / 4-16% (MI355), 在 100K 下仅 2-6%。B300 FP8 9000 vs MI355X 5033 TFLOPS (1.79x) 的差距在 1K 下贡献约 5% 的 TPOT 差异。
    
*   **最优配置**:
    
    *   1K context: **B300 TP8/FP4**, 11,342 tok/s/GPU (MI355X 的 TP8/FP4: 9,584, 仅为 B300 的 85%)
        
    *   100K context: **MI355X EP8/FP4**, 192.7 tok/s/GPU (B300 的 EP8/FP4: 185.8, MI355X 胜 3.7%)
        

---

## 2. 仿真设置

### 模型配置

**模型:** DeepSeek V3.2 (671B 总参数, 37B activated 参数)

*   **架构层数:** 61 层 (3 层 Dense + 58 层 MoE)
    
*   **MLA:** 128 heads, `kv_lora_rank=512`, `qk_rope_head_dim=64`, `head_dim=128`
    
*   **MoE:** 256 routed experts, `topk=8`, 1 shared expert, 每 expert `inter_size=2048`
    
*   **Dense FFN:** `inter_size=18432`
    
*   **与 V3 架构差异:** V3.2 引入 DeepSeek Sparse Attention (DSA) 提升长上下文效率, 但 MoE/MLA 核心参数不变
    

### 硬件对比

| 参数 | B300 HGX | MI355X 8-OAM |
| --- | --- | --- |
| FP4 TFLOPS/GPU | 13,500 | 10,066 |
| FP8 TFLOPS/GPU | 9,000 | 5,033 |
| HBM 容量/GPU | 288 GB | 288 GB |
| HBM 带宽/GPU | 7.7 TB/s | 8.0 TB/s |
| 互联拓扑 | NVSwitch | fullmesh XGMI |
| All-Reduce 8 卡 (GB/s) | 833.4 | 407.13 (48.9%) |
| All2All 8 卡 (GB/s) | 675.2 | 362.22 (53.6%) |

### 四种并行/精度配置

| 配置 | MoE 并行 | 权重精度 | MoE 通信类型 |
| --- | --- | --- | --- |
| EP8/FP8 | Expert Parallel 8 | FP8 (1B) | All2All (async, overlap) |
| EP8/FP4 | Expert Parallel 8 | FP4 (0.5B) | All2All (async, overlap) |
| TP8/FP8 | Tensor Parallel 8 | FP8 (1B) | AllReduce (blocking) |
| TP8/FP4 | Tensor Parallel 8 | FP4 (0.5B) | AllReduce (blocking) |

---

## 3. 完整性能数据

### Context = 1K

| 配置 | BS | TPOT | TPS/GPU | Comp% | Mem% | Comm% | Weight | KV | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B300/EP8/FP8 | 1824 | 50.0ms | 4,561 | 6.9% | 54.5% | 45.4% | 81.2 | 59.7 | 140.9 |
| B300/EP8/FP4 | 1832 | 50.0ms | 4,582 | 4.6% | 40.5% | 59.5% | 40.6 | 59.9 | 100.6 |
| B300/TP8/FP8 | 3875 | 50.0ms | 9,689 | 10.7% | 83.3% | 16.6% | 79.2 | 126.8 | 206.0 |
| B300/TP8/FP4 | 4096 | 45.1ms | 11,342 | 8.4% | 80.5% | 19.4% | 39.6 | 134.0 | 173.6 |
| MI355/EP8/FP8 | 1097 | 50.0ms | 2,743 | 7.4% | 42.4% | 57.5% | 81.2 | 35.9 | 117.1 |
| MI355/EP8/FP4 | 1102 | 50.0ms | 2,757 | 3.7% | 28.9% | 71.1% | 40.6 | 36.1 | 76.7 |
| MI355/TP8/FP8 | 3234 | 50.0ms | 8,086 | 16.0% | 71.3% | 28.3% | 79.2 | 105.8 | 185.0 |
| MI355/TP8/FP4 | 3833 | 50.0ms | 9,584 | 9.5% | 66.3% | 33.5% | 39.6 | 125.4 | 165.0 |

### Context = 100K

| 配置 | BS | TPOT | TPS/GPU | Comp% | Mem% | Comm% | Weight | KV | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B300/EP8/FP8 | 58 | 47.4ms | 153 | 3.1% | 99.9% | 0.1% | 81.2 | 189.8 | 271.0 |
| B300/EP8/FP4 | 71 | 47.8ms | 186 | 2.5% | 99.8% | 0.2% | 40.6 | 232.3 | 273.0 |
| B300/TP8/FP8 | 59 | 47.6ms | 155 | 3.1% | 99.7% | 0.3% | 79.2 | 193.1 | 272.2 |
| B300/TP8/FP4 | 71 | 47.6ms | 186 | 2.5% | 99.7% | 0.3% | 39.6 | 232.3 | 271.9 |
| MI355/EP8/FP8 | 58 | 45.7ms | 159 | 5.7% | 99.7% | 0.3% | 81.2 | 189.8 | 271.0 |
| MI355/EP8/FP4 | 71 | 46.1ms | 193 | 3.5% | 99.6% | 0.4% | 40.6 | 232.3 | 273.0 |
| MI355/TP8/FP8 | 59 | 46.0ms | 160 | 5.7% | 99.4% | 0.6% | 79.2 | 193.1 | 272.2 |
| MI355/TP8/FP4 | 71 | 46.0ms | 193 | 3.4% | 99.3% | 0.7% | 39.6 | 232.3 | 271.9 |

---

## 4. EP8 vs TP8 分析

### 关键数据

| 卡型/精度 | Context | EP8 TPS/GPU | TP8 TPS/GPU | EP8/TP8 | EP8 Comm | TP8 Comm |
| --- | --- | --- | --- | --- | --- | --- |
| B300/FP8 | 1K | 4,561 | 9,689 | **47.1%** | 22.7ms | 8.3ms |
| B300/FP4 | 1K | 4,582 | 11,342 | **40.4%** | 29.7ms | 8.8ms |
| MI355/FP8 | 1K | 2,743 | 8,086 | **33.9%** | 28.7ms | 14.2ms |
| MI355/FP4 | 1K | 2,757 | 9,584 | **28.8%** | 35.5ms | 16.8ms |
| B300/FP8 | 100K | 153 | 155 | **98.9%** | 0.07ms | 0.13ms |
| B300/FP4 | 100K | 186 | 186 | **99.8%** | 0.08ms | 0.15ms |
| MI355/FP8 | 100K | 159 | 160 | **99.0%** | 0.14ms | 0.26ms |
| MI355/FP4 | 100K | 193 | 193 | **99.9%** | 0.17ms | 0.31ms |

### 分析

**1K context: TP8 完胜 EP8 (2~3.5x)**

原因: BS=1800~4000 时, EP8 的 All2All 数据量 = `2 × BS × topk × H × 2B`:

*   BS=1824: `2 × 1824 × 8 × 7168 × 2 = 418 MB/layer`, 58 层 = 24.3 GB 总通信
    
*   All2All 时间 0.62ms/layer (B300) / 1.16ms/layer (MI355), 远超 expert weight load 0.23ms → overlap 无法完全消化
    
*   未被 overlap 的通信: B300 22.7ms, MI355X 28.7ms → 占 TPOT 45-57%
    

TP8 的 AllReduce 数据量 = `B × H × 2B`:

*   BS=3875: `3875 × 7168 × 2 = 55.5 MB/layer`, 仅为 EP8 All2All 的 1/7.5
    
*   通信占比 17-34%, 允许更大 batch
    

**100K context: EP8 ≈ TP8 (±1%)**

原因: BS=58~71, All2All 数据量降至 `2 × 71 × 8 × 7168 × 2 = 16.3 MB/layer`, 时间 0.02ms, 完全被 expert weight load 0.23ms overlap。

### 结论

*   短 context (≤4K): 强烈建议 **TP8** — EP8 的 All2All 成为瓶颈
    
*   长 context (≥32K): **EP8 和 TP8 均可**, EP8 的 All2All 可被 overlap, 且 expert GEMM 保持完整 inter=2048 比 TP8 的 inter/8=256 有更好的 Tensor Core 利用率
    
*   MI355X 上 EP8 劣势更大: All2All BW 仅为 B300 的 54%, 1K 下 EP8 通信占 TPOT 高达 71%
    

---

## 5. FP8 vs FP4 分析

| 卡型/并行 | Context | FP8 TPS | FP4 TPS | FP4/FP8 | FP8 Weight | FP4 Weight |
| --- | --- | --- | --- | --- | --- | --- |
| B300/EP8 | 1K | 4,561 | 4,582 | **100.5%** | 81.2 | 40.6 |
| B300/TP8 | 1K | 9,689 | 11,342 | **117.1%** | 79.2 | 39.6 |
| MI355/EP8 | 1K | 2,743 | 2,757 | **100.5%** | 81.2 | 40.6 |
| MI355/TP8 | 1K | 8,086 | 9,584 | **118.5%** | 79.2 | 39.6 |
| B300/EP8 | 100K | 153 | 186 | **121.4%** | 81.2 | 40.6 |
| B300/TP8 | 100K | 155 | 186 | **120.4%** | 79.2 | 39.6 |
| MI355/EP8 | 100K | 159 | 193 | **121.4%** | 81.2 | 40.6 |
| MI355/TP8 | 100K | 160 | 193 | **120.3%** | 79.2 | 39.6 |

FP4 在 EP8/1K 下几乎无提升 (100.5%): 因为 EP8 此时通信瓶颈主导, FP4 减小 weight 不影响通信量。在 TP8/1K 下 FP4 提升 17-19%: weight 减半 → TPOT 下降 → 可支撑更大 batch。在 100K 下一致提升 ~20%: 完全来自内存释放。

---

## 6. 通信瓶颈详解

| 配置 | Context | MoE 通信 | MoE 通信/TPOT | 通信类型 |
| --- | --- | --- | --- | --- |
| B300/EP8/FP8 | 1K | 35.9ms (All2All) | 71.8% | 瓶颈 |
| B300/TP8/FP8 | 1K | 8.0ms (AllReduce) | 16.0% | 次要 |
| MI355/EP8/FP8 | 1K | 40.3ms (All2All) | 80.6% | 严重瓶颈 |
| MI355/TP8/FP8 | 1K | 8.5ms (AllReduce) | 17.0% | 次要 |
| B300/EP8/FP8 | 100K | 0ms (overlapped) | 0% | 无 |
| B300/TP8/FP8 | 100K | 0.06ms (AllReduce) | 0.1% | 可忽略 |
| MI355/EP8/FP8 | 100K | 0ms (overlapped) | 0% | 无 |
| MI355/TP8/FP8 | 100K | 0.12ms (AllReduce) | 0.3% | 可忽略 |

**核心结论:** MI355X 的 fullmesh XGMI 互联劣势在 1K 短 context 下是决定性的 (EP8 通信占 TPOT 71-80%), 在 100K 长 context 下完全被稀释 (<1%)。

---

## 7. 内存分布

### MLA 压缩 KV Cache

每 token 每层: `(kv_lora_rank + rope_dim) × 1B = (512+64) × 1 = 576 bytes`

每请求 KV cache:

*   1K context: `576 × 61 × 1000 = 33.5 MB`
    
*   100K context: `576 × 61 × 100000 = 3.516 GB`
    

### Batch Size 由内存决定

| 配置 | 可用 HBM | Weight | KV/请求 | 估算 BS (1K) | 估算 BS (100K) |
| --- | --- | --- | --- | --- | --- |
| EP8/FP8 | 273.6 GB | 81.2 GB | 33.5MB / 3.52GB | 5,743 | 54.7 |
| TP8/FP8 | 273.6 GB | 79.2 GB | 33.5MB / 3.52GB | 5,802 | 55.3 |
| EP8/FP4 | 273.6 GB | 40.6 GB | 33.5MB / 3.52GB | 6,954 | 66.3 |
| TP8/FP4 | 273.6 GB | 39.6 GB | 33.5MB / 3.52GB | 6,984 | 66.5 |

> 实际 BS 低于估算值, 因为受 TPOT SLO ≤ 50ms 约束, 1K context 下通信/计算成为限制因素。

---

## 8. 仿真方法

$T\_{\\text{kernel}} = \\max(T\_{\\text{compute}}, T\_{\\text{memory}}) + T\_{\\text{comm}}$

*   EP8 MoE: All2All 为 async, `T_comm = max(0, T_{All2All} - T_{overlap\_window})`
    
*   TP8 MoE: AllReduce 为 blocking, `T_comm = T_{AllReduce}`
    
*   HBM 效率: 0.80 (含 BDP 修正)
    
*   KV cache: MLA compressed latent (576 bytes/token/layer)