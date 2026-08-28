<!--
STYLE REFERENCE ONLY — DO NOT COPY DATA OR METHODOLOGY

这份 demo 是用户指定的"报告长什么样"的参考,来自 main 分支的分析产物。
保留它是为了:
  - 看清段落顺序、表格列名、中文术语、对比逻辑的叙述方式
  - 在加新段时对照"这个位置原本该怎么写"

严禁复用它的:
  - 数据源:这个 demo 的数字来自 main 分支的自造 roofline(手写 FLOPS /
    带宽公式,不读 SDK tracer),数值和 `aiconfigurator cli estimate` 无法
    对账 —— 正是我们要改掉的问题。
  - 公式:demo 里"in_proj: 2×H×(3×16×128+2×64×128)" 这类硬编码 shape
    来自手写分析,不通用(换 model 就崩)。我们的工具所有数字必须从
    TraceEntry.inputs / hw / intermediates 里读。

用法示例(新增段时):
  1. 在本文件里找最接近的段落,理解它要回答什么问题
  2. 在 SKILL.md 的"canonical 结构"里找对应位置
  3. 实现渲染函数,输入 `PhaseRun`,输出同款结构,但数据走 tracer
  4. 对账:Σ 大类 ms ≈ SDK TPOT(decode) 或 ≈ SDK TTFT(prefill)
-->

# 8卡 Ascend 950PR vs B300 Prefill 产能仿真分析

## 执行总结(Qwen3.5-397B-A17B, 权重/MoE=FP4, Attention/KV/通信=FP8)

> **TTFT 延迟约束**: ≤ 5s (5000ms), FP4

| 卡型 | 模式 | **总体产能**<br>**(未考虑kv hit)** | ISL=1k<br>TPS | MFU | ISL=4k<br>TPS | MFU | ISL=16k<br>TPS | MFU | ISL=64k<br>TPS | MFU | 通信占比 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 950PR | SOL | **~7k TPS** | 9,527 | **20.8%** | 12,510 | **28.5%** | 12,278 | **32.6%** | 10,461 | **43.5%** | 51-64% |
| 950PR | HYBRID |  | 4,722 | **10.3%** | 6,702 | **15.2%** | 6,658 | **17.7%** | 5,754 | **23.9%** | 57-69% |
| B300 | SOL | **~50k TPS** | 65,248 | **17.3%** | 75,952 | **21.1%** | 72,536 | **23.5%** | 60,761 | **30.8%** | 50-64% |
| B300 | HYBRID |  | 44,889 | **11.9%** | 60,744 | **16.9%** | 57,528 | **18.6%** | 45,856 | **23.3%** | 38-51% |

> HYBRID vs SOL 差异说明

*   **HYBRID**:考虑实际硬件效率损失(scale_factor,例如moe的算力效率40%,通信效率50%),更接近真实性能
*   **SOL**:speed of light,假设 100% 硬件效率,是理论上限(仍然考虑通信开销、算子依赖等,MFU不会是100%)

### 卡型差异分析

**关键差异:950PR 使用 PCIe 互联,B300 使用 NVSwitch 互联。NVSwitch 提供远高于 PCIe 的互联带宽,使得通信密集型 MoE 模型在 NVSwitch 平台上通信延迟大幅降低,计算/通信比显著改善。**

**950PR vs B300**

*   **算力**:950PR FP4 1600 TFLOPS vs B300 FP4 13125 TFLOPS(8.2×)
*   **互联**:950PR UB-fullmesh vs B300 NVSwitch
*   **显存**:950PR 128 GiB vs B300 288 GiB

逐 ISL 对比(SOL 模式,BS=1):

| ISL | 950PR TTFT | B300 TTFT | 倍数 | 950PR 通信占比 | B300 通信占比 | 差异根因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1024 | 90.5 ms | 15.7 ms | 5.8× | 63.8% | 63.9% | 计算 5.8×,通信 5.8× |
| 4096 | 320.1 ms | 53.9 ms | 5.9× | 63.2% | 62.6% | 计算 5.9×,通信 6.0× |
| 16384 | 1,334.4 ms | 225.9 ms | 5.9× | 60.4% | 59.5% | 计算 5.8×,通信 6.0× |
| 65536 | 6,264.7 ms | 1,078.6 ms | 5.8× | 51.4% | 49.8% | 计算 5.6×,通信 6.0× |

---

## 配置

| 参数 | 值 |
| --- | --- |
| 系统 | Ascend 950Pr × 8(PCIe star,FP4 1600 TFLOPS,128 GiB HBM) |
| 系统 | B300 Sxm × 8(NVSwitch,FP4 13125 TFLOPS,288 GiB HBM) |
| 模型 | Qwen3.5-397B-A17B-FP8(45 GDN层 + 15 Full Attention层,512 expert,top-10) |
| 并行 | TP=1, DP=8, EP=8 |
| 量化 | FP4(权重/MoE=FP4, Attention/KV/通信=FP8) |
| TTFT SLO | 5 秒 |
| ISL | 1024, 4096, 16384, 65536 |

## SDK 性能估算模式

| 模式 | 说明 |
| --- | --- |
| **SOL** | Speed-of-Light,假设所有算子 100% 硬件效率(理论上限) |
| **HYBRID** | 优先用卡型实测数据,无数据时回退 empirical (SOL/scale_factor) |

HYBRID/EMPIRICAL 模式下的 empirical scale_factor:

| 算子类型 | scale_factor | 含义 | 延迟放大 |
| --- | --- | --- | --- |
| gemm (GEMM projections) | 0.8 | 80% 效率 | ×1.25 |
| context_attention (Prefill FMHA) | 0.6 | 60% 效率 | ×1.67 |
| generation_attention (Decode FMHA) | 0.8 | 80% 效率 | ×1.25 |
| moe_compute (MoE expert GEMM) | 0.4 | 40% 效率 | ×2.50 |
| alltoall (MoE AlltoAll dispatch) | 0.5 | 50% 效率 | ×2.00 |
| custom_allreduce (TP AllReduce) | 0.8 | 80% 效率 | ×1.25 |
| nccl (NCCL collectives) | 0.8 | 80% 效率 | ×1.25 |

---

## 各 ISL 详细拆解(SOL 模式,BS=1)

### ISL=1024, 950PR (SOL), BS=1, TTFT=158.1ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
| --- | --- | --- | --- |
| GDN Attn Compute | 16.0 | 10.1% | 45层 × (in_proj + conv1d + scan + out_proj + norm)<br>in_proj: 2×H×(3×16×128+2×64×128) = 2×4096×22528<br>out_proj: 2×(64×128)×4096<br>含 conv1d + scan(线性注意力) |
| GDN Attn AllReduce | 0.0 | 0.0% | 45层 × TP=1(无 AllReduce) |
| GDN MoE AlltoAll | 95.5 | 60.4% | 45层 × DeepEP Normal alltoall (dispatch+combine)<br>通信量/层: tokens×topk×H×(1B+2B) = 1024×10×4096×3 = 126M Bytes<br>拓扑: PCIe star (无 GPU 直连),标称 64 GB/s,有效 64 GB/s<br>SOL/层 = 126M ÷ 64GB/s = 1.966ms<br>45层合计 SOL = 88.47ms |
| GDN MoE Compute | 7.4 | 4.7% | 45层 × top-10/512 expert GEMM (gate+up+down)<br>每层FLOPs = tokens×topk×H×inter×3×2÷EP÷moe_tp<br>= 1024×10×4096×1024×6÷8÷1 = 32.2G FLOPs<br>SOL = 32.2G ÷ 3400T × 1000 = 0.01ms/层<br>45层合计 SOL = 0.4ms |
| GDN Router + Norm | 1.5 | 0.9% | 45层 × (router H→512 + FFN norm)<br>Router GEMM: 2×1024×4096×512 |
| GDN Shared Expert | 0.6 | 0.4% | 45层 × shared expert SwiGLU<br>3 GEMM: gate(4096→1024) + up + down |
| Full Attn Compute | 2.2 | 1.4% | 15层 × (QKV GEMM + FMHA + proj GEMM + norm) |
| Full Attn AllReduce | 0.0 | 0.0% | 15层 × TP=1(无 AllReduce) |
| Full MoE AlltoAll | 31.8 | 20.1% | 15层 × DeepEP Normal alltoall (dispatch+combine) |
| Full MoE Compute | 2.5 | 1.6% | 15层 × top-10/512 expert GEMM |
| Full Router + Norm | 0.5 | 0.3% | 15层 × (router H→512 + FFN norm) |
| Full Shared Expert | 0.2 | 0.1% | 15层 × shared expert SwiGLU |
| Logits + Other | 0.0 | 0.0% | Embedding + LM head projection |
| **总计** | **158.2** | **100%** |  |

> 通信合计: 127.3 ms (80.5%) — 计算合计: 28.1 ms (17.8%) — 通信/计算 = 4.5×

### (省略 ISL=4096 / 16384 / 65536 / B300 的四张表,结构完全相同)

---

## 通信 vs 计算汇总

### 950PR(SOL)

| ISL | 通信延迟 | 通信占比 | 计算延迟 | 计算占比 | 通信/计算 |
| --- | --- | --- | --- | --- | --- |
| 1024 | 127.3 ms | 80.5% | 28.1 ms | 17.8% | 4.5× |
| 4096 | 472.9 ms | 80.1% | 107.0 ms | 18.1% | 4.4× |
| 16384 | 1,888.4 ms | 78.1% | 485.3 ms | 20.1% | 3.9× |
| 65536 | 7,550.5 ms | 71.3% | 2,871.5 ms | 27.1% | 2.6× |

### B300(SOL)(同结构省略)

---

## 显存分析

### 950PR(128 GiB HBM)

| ISL | Max Local BS | 权重 (GiB) | KV Cache | Activation | 其他 | 总计 / 128 |
| --- | --- | --- | --- | --- | --- | --- |
| 1024 | 425 | 33.1 | 24.9 | 66.4 | 3.5 | 128.0 |
| 4096 | 106 | 33.1 | 24.9 | 66.2 | 3.5 | 127.7 |

### B300(288 GiB HBM)(同结构省略)

---

## 瓶颈分析

### 1. 通信占 TTFT 的 71-80%(950PR)

所有 ISL 下,通信(Attn AllReduce + MoE AlltoAll)占 TTFT 的 71-80%,计算仅占 18-27%。

通信瓶颈:
*   **MoE AlltoAll (DeepEP Normal)**:占 71-80%,512 expert × top-10 路由,PCIe star 拓扑

### 2. 通信占 TTFT 的 50-64%(B300)

所有 ISL 下,通信占 TTFT 的 50-64%,计算占 33-47%。

### 3. ISL 越长,Full Attention 计算占比上升

Full Attn Compute 从 ISL=1024 的 1.4% 增长到 ISL=65536 的 12.7%(attention score O(ISL²)),但通信占比缓慢下降(80.5% → 71.3%)。

### 4. MFU(14.1-30.8%)

*   950PR: MFU 14.1-25.8%(FP4 1600 TFLOPS)
*   B300: MFU 17.3-30.8%(FP4 13125 TFLOPS)

### 5. 跨卡型对比

**950PR vs B300**:
*   算力差异:B300 算力是 950PR 的 8.2×
*   互联差异:950PR PCIe star vs B300 NVSwitch
*   通信占比:950PR 平均 77% vs B300 平均 59%
*   根因:950PR 通信占比显著高于 B300,PCIe fullmesh 带宽远低于 NVSwitch,导致 DeepEP AlltoAll 成为主要瓶颈

### 6. SOL vs HYBRID 差距

**950PR**:0.83-0.89×  **B300**:0.69-0.80×

### 7. 优化建议

*   RDMA 高速互联替代 PCIe
*   MoE expert 本地化策略减少 AlltoAll 通信量
*   优先选择 NVSwitch 互联平台部署 MoE 模型

---

## 结论

1.  **ISL ≤ 1024 / 4096 / 16384**:可满足 5s SLO
2.  **ISL = 65536**:950PR 不满足(BS=1 已超 10s),B300 SOL/HYBRID 均满足
3.  **核心瓶颈**:通信占 50-80%,其中 MoE AlltoAll 约 68%
4.  **卡型对比**:NVSwitch 互联平台在 MoE 模型上通信延迟显著低于 PCIe 平台
5.  **优化方向**:RDMA 高速互联、MoE expert 本地化
