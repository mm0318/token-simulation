# 百炼LLM、Wan分离部署配置讨论（26.4.20）

# 背景

百炼卡型-资源匹配建议，需要讨论是否合理

![image.png](https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/r4mlQ5bE8Gzwalxo/img/bfeb9675-8419-42bf-83a9-ad217f57c45d.png)

# LLM

*   **整体判断：基本可行。**AScend-950PR、L20P作为PCIe卡，适合Prefill，搭配Nv卡作decode
    
*   **Concern**：
    
    *   950PR是4卡UB互联，只适合作4卡推理，GLM5这种700B级别的prefill不行
        
    *   Ascend-NV的PD传输需要考虑通信库适配问题 $\color{#0089FF}{@张弛(玉景)}$ 
        
        *   需要确认网卡型号. 同型号网卡互联问题不大. 
            
        *   Ascend 网卡需要测试.
            
    *   为什么Decode是H20而不是L20D等其他B系列卡，需要解释一下
        

# Wan DiT/VaE分离

**注：今天线上未分离部署，但分离是合适的。**

| **大类** | **选型** | **分析** | **评价** |
| --- | --- | --- | --- |
| **合理配置** | VaE  L20P | *   96GB 显存够用。单卡即可，PCIe劣势被隐藏。即使 1080P 15s 超长视频也仅用 42GB,有 2 倍裕量<br>    <br>*   FP8 算力 1000 TF,对 VAE 足够且不会浪费很多<br>    <br>*   HH 实测 Pro 6000 跑 VAE Decode:基模场景，**耗时仅为L20D的1.6x，性价比高**。 1.32 - 2.41s(5s、10s 视频),超分 1080P 场景 4.85-13.71s(5s-15s 视频) | *   性能满足<br>    <br>*   性价比好 |
|  | DiT  MI355X 8 卡 | *   显存 288GB 大size，可以放单卡**，****无需 FSDP，可额外获得 10-40% 的性能提升**<br>    <br>*   实测 Wan 2.2 paifuser 框架 8 卡 94% of B300,推算端到端 40~45s<br>    <br>*   MI355X FP8 sustained 2740 TF 是 B300 的 61%,配合 XGMI TP8 通信(537.6 GB/s,是 B300 的 60%),整体效率一致<br>    <br>*   性价比好 | *   性能满足<br>    <br>*   性价比好<br>    <br>*   算力+通信比例一致,整体效率匹配<br>    <br>*   大显存可以**无需 FSDP，**可额外获得 10-41% 的性能提升 |
| **存疑点** | DiT  MI308X | *   M1/M2一起用，性能分层：MI308X FP8 只有 406 TFLOPS,是 B300(4500)的 9%，和Mi355也相差很远，<br>    <br>*   MI308X不支持FP4<br>    <br>*   **通信有fullmesh瓶颈**，DiT开Ulysses需要AlltoAll通信 | *   **算力太差**<br>    <br>*   **通信也有fullmesh瓶颈**，DiT开Ulysses需要AlltoAll通信<br>    <br>*   M1/M2一起用，性能分层 |
|  | VAE L20D | *   HH 实际测试：B300 跑 VAE decode 加速比仅 1.4~1.7× vs Pro 6000,远低于硬件算力比 4.8× | *   **算力浪费严重**<br>    <br>*   HBM带宽浪费<br>    <br>*   NVSwitch 完全闲置，无需通信 |

## Wan-MoE 特征

Wan 2.2 A14B 是 MoE 架构,和 HH 模型推理负载形态基本一致

| **Item** | **分析** |
| --- | --- |
| 总参 / 激活参 | 27B / 14B |
| DiT 主干 | dim=5120, ffn=13824, 40 head × 40 layer(沿用 2.1) |
| 权重占用(FP8) | 总 ~27 GB,激活 expert ~14 GB |
| VAE | 127M, 3D 因果卷积, 4×16×16 压缩(2.2 TI2V-5B 是这个,A14B 仍 4×8×8) |
| 视频规格 | 720P 5s 24fps → N ≈ 111k token |
| 50 步去噪 | 50 步(部分场景 10 步 cfg=1) |

## Dit vs VAE 资源需求对比

| 大类 | 维度 | **DiT(A14B MoE)** | **VAE Decode(127M)** |
| --- | --- | --- | --- |
| 显存Size | 权重显存(FP8) | ~27 GB(双 expert) | ~0.13 GB |
|  | 单步激活峰值 | ~10 GB | 20~40 GB(分辨率相关) |
|  | 综合显存占用 | 40 GB | 45 GB（激活主导） |
| 算力 | 单次总计算量(5s 视频) | ~~~2000 PFLOPs(50 步累计)~~ | ~~~50 PFLOPs(一次过)~~ |
|  | 算力需求（以HH算） |  |  |
|  | 运行特性 | 50 步循环 | 跑 1 次 |
| 显存带宽 | HBM 带宽 | 高(MoE 权重搬运) | 极高(feature map 搬运) |
| 互联通信 | 卡间互联、通信 | **高(Ulysses AlltoAll+ FSDP AllGather)** | **不需要(单卡跑完)** |

## 候选卡型SPEC

| 卡型 | 显存 | HBM 带宽 | FP8 TFLOPS | 卡间互联 | 拓扑 |
| --- | --- | --- | --- | --- | --- |
| L20D | 288 GB HBM3e | 8.0 TB/s | 4500 | 1800 GB/s NVLink | NVSwitch 全互联 |
| MI355X | 288 GB HBM3e | 8.0 TB/s(实测 93.6%) | 2740 sustained / 3757 peak | 537.6 GB/s(TP8) | XGMI full-mesh,无 switch |
| MI308X | 192 GB HBM3 | 5.3 TB/s | 406 | 896 GB/s | 有 switch |
| L20P | 96 GB GDDR7 | 1.597 TB/s | 1000 | 128 GB/s PCIe 5.0 | 无 NVLink |

### 2.1 MI355X 的通信拓扑特殊性(POC 数据)

MI355X 采用 XGMI full-mesh(无 switch),卡间带宽随使用卡数**非线性衰减**:

**MI355X、Mi308x 只在 TP8 场景下有竞争力,TP4/TP2 通信会严重掉性能。**

| 并行度 | MI355X 实测带宽 | B300 NVSwitch | MI355X/B300 |
| --- | --- | --- | --- |
| TP8 | 537.6 GB/s | 900 GB/s | **59.7%** |
| TP4 | 230.4 GB/s | 900 GB/s | **25.6%** |
| TP2 | 76.8 GB/s | 900 GB/s | **8.5%** |

NCCL 实测集合通信(这是 Ulysses all-to-all 的实际表现):

|  | MI355X | B300 | MI355X/B300 |
| --- | --- | --- | --- |
| All reduce 8 卡 | 407.13 GB/s | 833.4 GB/s | 48.9% |
| All reduce 4 卡 | 170.53 GB/s | 686.03 GB/s | 24.9% |
| All-to-All 8 卡 | 362.22 GB/s | 675.2 GB/s | 53.6% |
| All-to-All 4 卡 | 162.52 GB/s | 675.83 GB/s | 24.0% |

## 实测数据

### MI355X vs L20D (Wan 2.2 实测)

Paifuser 框架下 MI355X 相对 B300 的 Wan 2.2 性能比:

*   8 卡:**94.0%**
    
*   4 卡:**86.7%**
    
*   2 卡:**75.2%**
    

xDIT 框架下差距更大:

*   8 卡:87.1%
    
*   4 卡:79.4%
    
*   2 卡:65.7%
    

###  B300 vs Pro 6000 （HappyHorse 实测）

#### DiT 阶段加速比(B300 / Pro 6000)

| 场景 | FSDP=true | FSDP=false |
| --- | --- | --- |
| 基模 I2V 5s | 7.10× | 4.72× |
| 基模 I2V 10s | 4.41× | 4.28× |
| 基模 I2V 15s | 4.14× | 4.00× |
| 超分 720P 5s | 4.53× | 4.04× |
| 超分 1080P 5s | 4.53× | 4.04× |

硬件基准(HH 报告):B300 vs Pro 6000 算力比 4.81×,带宽比 4.46×。

**核心洞察**:

*   **FSDP=true 5s 视频加速比 7.1× 远超算力比** —— 因为 Pro 6000 在 allgather 通信上 SM Activity 只有 38%,NVLink vs PCIe 的通信差距被**非线性放大**
    
*   长视频 + FSDP=false 场景下加速比回归到 4× 左右,接近纯算力比
    

#### VAE Decode 阶段加速比

| 场景 | B300 / Pro 6000 加速比 |
| --- | --- |
| 基模 5s | 1.70× |
| 基模 15s | 1.58× |
| 超分 720P 各时长 | 1.55~1.60× |

**Insight**：**VAE 加速仅 1.4~1.7×,远低于硬件算力比 4.8×**。HH 报告直接指出这是因为 VAE 计算规模小,B300 的大 SM 阵列远未饱和。

#### 显存占用(基模 I2V)

*   B300 FSDP=true:27 GB;FSDP=false:81~85 GB
    
*   Pro 6000 FSDP=true:27 GB;FSDP=false:79~82 GB
    
*   超分 1080P 15s FSDP=false 峰值 96~102 GB
    

### HappyHorse 通信瓶颈

Pro 5000 和 Pro 6000 同为 PCIe 5.0 无 NVLink 的卡,硬件规格差异:

*   Pro 6000:96 GB / 1597 GB/s / 1000 TF FP8
    
*   Pro 5000:72 GB / 1344 GB/s / 549 TF FP8
    
*   理论算力比 1.8×
    

关键实测结果:

| 场景 | Pro 6000 相对 Pro 5000 端到端提升 |
| --- | --- |
| 基模 10s 视频 | +32.5% |
| 基模 15s 视频 | +36.0% |
| 超分 720P | +28~36% |
| 超分 1080P | +35~40% |
| **基模 5s 视频(反常)** | **\-4.9%(反而更慢)** |

**反常点的深层原因(从 Trace 分析)**:

*   Pro 6000 在 5s 基模场景 SM Activity 仅 38%,而 Pro 5000 达 75%
    
*   AllGather kernel 只分配 2 个 thread block,Pro 6000 SM 更多反而**利用率更低**
    
*   通信 kernel 占单步时长 99%,Pro 6000 计算 kernel 的 1.7× 优势完全被通信掩盖
    

**Insight**:对 PCIe 卡(无 NVLink),**FSDP 的 AllGather 开销会完全吃掉算力优势**,在短序列 / 小计算量场景下更强的卡反而更慢。

### Pro 6000 关闭 FSDP 的额外收益

| 配置 | Pro 6000 端到端 |
| --- | --- |
| 50 step, FSDP=true, 5s | 245.22 s |
| 50 step, FSDP=false, 5s | 145.92 s(+40.5%) |
| 50 step, FSDP=true, 15s | 769.70 s |
| 50 step, FSDP=false, 15s | 729.30 s(+5.2%) |

**Pro 6000 96GB 显存兜住了 FSDP=false 所需的 82GB 峰值**,短视频场景消除通信瓶颈后加速 40%。这是 Pro 6000 相对 Pro 5000(只能 FSDP=true)的**关键差异化能力**。

**Insight**:**关闭 FSDP 的收益**：由于6000更大显存优势，PRO 6000 在关闭 FSDP 后，5s短视频场景可额外获得 **39-41%（相对）** 的性能提升。10-15s视频可以获取额外**4.9-6.9%**性能提升。

## 分离后,卡型资源适配

###  DiT 阶段各卡适配

| 卡型 | 显存 | FP8 算力 | 卡间通信 | 实测/推算 1 分钟目标下能否达成 | 结论 |
| --- | --- | --- | --- | --- | --- |
| **B300(L20D)** 8 卡 | 远富余(双 expert 用 27GB) | 4500 TF × 8 = 36 PF | NVLink 顶配 | HH 实测 B300 基模 5s 仅 7s,50 步推算 35s,远低于 60s 目标 | 最优 |
| **MI355X** 8 卡 TP8 | 同 B300 | 2740 TF × 8 = 22 PF | XGMI 537.6 GB/s,POC 94% of B300 | 推算 40~45s,满足 60s 目标 | 可行，通信有点损失 |
| **MI308X** 8 卡 | 够 | **406 TF × 8 = 3.25 PF** | 896 GB/s 有 switch | 算力是 B300 的 9%,即使 B300 7s,外推也要 70s+,短视频 OK 但边界 | 勉强可行，计算、通信有点损失 |
| **Pro 6000(L20P)** 8 卡 | 96 GB × 8,FSDP=false 时 82GB 单卡能装 | 1000 TF × 8 = 8 PF | **PCIe 5.0 无 NVLink** | HH 实测 5s 基模 50 step FSDP=false 146s,**不满足 60s 目标** | ✗ 通信瓶颈 |

###  VAE Decode 阶段各卡适配

| 卡型 | 显存 | FP8 算力(利用率) | 实测表现 | 结论 |
| --- | --- | --- | --- | --- |
| **B300(L20D)** | 过剩 2880% | 4500 TF,利用率 <2% | HH 实测加速比仅 1.4~1.7× | 算力、显存浪费 |
| **MI355X** | 过剩 | 2740 TF,利用率低 | 无针对性优化 | 算力、显存浪费 |
| **MI308X** | 富余 | 406 TF,够用 | AMD 生态 VAE 优化差 | 可用，考虑生态劣势 |
| **Pro 6000(L20P)** | 96GB 够 1080P | 1000 TF,利用率健康 | HH 实测 Pro 6000 跑 VAE Decode:基模场景 1.32~2.41s(5s~10s 视频),超分 1080P 场景 4.85~13.71s(5s~15s 视频) | 最优选择 |

# Reference

[《HH 5000 Pro和6000 Pro性能对比》](https://alidocs.dingtalk.com/i/nodes/ydxXB52LJqPvwoK0IMljZrrkVqjMp697)

[《HappyHorse：RTX Pro 5000/6000 推理实测》](https://alidocs.dingtalk.com/i/nodes/dQPGYqjpJYZnRbNYCZwpew5R8akx1Z5N)

[《HappyHorse：B300 与 6000 Pro推理性能分析(WIP)》](https://alidocs.dingtalk.com/i/nodes/6LeBq413JA9BOdm2irNA0p2dJDOnGvpb)

[《AMD MI355X 性能测试报告.adoc》](https://alidocs.dingtalk.com/document/preview?cid=584642421:636385791&type=d&docKey=4j6OJ5jXzXZARq3p&dentryKey=jWma0DqlUQWAvvVA&utm_source=im&utm_medium=im_card&dontjump=true&chInfo=im)