# 面向Maas场景软硬件匹配的推理Simulation

## 1. 背景与目标

百炼MaaS场景推理性能极致优化有以下需求：

**卡型规划**：GPU 卡型采购周期长（6–18 个月），单笔采购规模大。在未实际到货前，需要提前评估每种卡型在不同模型和服务负载下的性能表现，以指导采购决策。真机 A/B 测试不仅周期长，而且无法覆盖尚未发布的卡型（如 Vera Rubin、GB300 等）。仿真是可行的前瞻性评估手段。

**卡型-模型匹配**：百炼模型 Zoo 中同时存在数十种在线模型，不同模型对计算、内存带宽、互联拓扑的敏感度差异显著。例如，稠密模型在 HBM 带宽受限阶段的表现，与 MoE 模型在EP通信受限阶段的瓶颈不同。系统性地为每个模型找到最优卡型分配，需要对整个<模型, 卡型, 并行策略>三维空间进行系统性扫描——这在真机上几乎不可操作，但仿真系统可以在分钟级完成。

**优化进展追踪**：对于计算、通信、存储每项优化，需要量化其在不同配置下的性能收益，并与理论天花板（ceiling）对比，评估是否存在进一步的提升空间。仿真系统是实现优化收益 vs. Oracle 上限量化分析的系统性工具。

**单 token 极致成本优化**：MaaS 场景的核心商业指标是 token/s/$ 和 $/M-tokens。在满足 TPOT SLO 约束的前提下，最大化 decode 吞吐、最小化单位成本，需要在延迟约束和吞吐之间寻找帕累托最优点。这本质上是一个参数空间极大的优化问题（卡型 × 并行策略 × batch 策略 × 模型量化），仿真系统加速搜索。

除了硬件架构演进，Agent场景中中多轮对话、工具调用、自反思，导致请求的 prefill/decode 比例高度不均匀，传统 batch 行为假设不再成立。128K–1M token 上下文场景下，KV cache 内存压力和 attention 算子的计算量呈超线性增长，PD 分离的 per-layer KV 传输开销成为端到端性能的决定性因素。

**输入**：

*   模型 config：架构参数（层数、hidden size、头数、FFN 类型、专家数等）
    
*   卡型 spec：峰值 FLOPS、HBM 容量/带宽、NVLink/PCIe 带宽、功耗 TDP
    
*   推理框架：vLLM、SGLang、TRT-LLM（决定调度策略、kernel 选择、并行策略）
    
*   上下文长度分布：prefill 长度 / decode 长度分布（可以是 trace 或统计参数）
    
*   TPOT SLO：如 20ms/token（decode 阶段端到端延迟约束）
    

**输出**：

*   在给定 TPOT SLO 约束下，最大支持的 decode 吞吐（req/s 或 token/s）
    
*   帕累托前沿曲线：<TPOT 延迟约束 vs. 最大吞吐>
    
*   性能拆解：每层 breakdown（计算耗时、内存访问、通信、调度开销）
    
*   与 Oracle ceiling 的 gap 分析（可选）
    
*   成本指标：token/s/$ 或 $/M-tokens（结合卡价和功耗）
    

## 2. 目标拆解

### 2.1  算子 + 框架层仿真

**目标**：对已有卡型实现端到端推理性能仿真，精度达到 < 5% 误差。

**算子级 Profile 数据库构建**

*   输入：目标卡型+ 目标模型的算子 shape 枚举
    
*   实现：通过 AWP 系统在生产集群采集，补充实验室环境精细 profiling
    
*   数据维度：每个算子在每个 shape 下的耗时（P50/P95/P99）、MFU、HBM 访存量、stall 分析、L2 cache 命中率
    
*   输出：结构化算子性能 CSV/数据库（对齐 LLMServingSim 2.0 格式，同时扩展微架构维度）
    

**框架级离散事件仿真引擎**

*   输入：算子 profile 数据库 + 模型 config + 请求到达 trace + 并行策略配置
    
*   实现：基于离散事件驱动，建模 continuous batching、chunked prefill、KV cache 管理、TP/PP/EP 通信
    
*   支持特性：PD 分离（per-layer KV 传输建模）、PagedAttention、prefix caching、MoE EP
    
*   输出：时序吞吐曲线、P99 TPOT、内存使用轨迹
    

### 2.2 Ceiling 解析层 + 完整框架层仿真

基础上新增算子级理论天花板分析，实现「优化空间量化」。

**多维 Roofline Ceiling 解析**

*   输入：卡型 spec（峰值 FLOPS、HBM BW、NVLink BW 等）+ 算子类型 + 执行 shape
    
*   实现：从硬件规格出发，计算计算 bound、内存 bound、通信 bound、微架构 bound（L2 cache、指令缓存、SFU 等）的理论上限
    
*   输出：每个算子的多维 ceiling 向量，以及 profile 与 ceiling 的 gap 分解
    

**Gap 可视化与优化诊断**

*   输出：「实测 profile vs. ceiling」的瀑布图，定位每个配置的主要优化方向
    
*   应用：为 TRE 内核优化团队提供方向性指引
    

**完整框架层仿真（对齐 vLLM/SGLang/TRT-LLM 语义差异）**

*   在 M1 基础上，精细化建模三大推理框架的差异：调度策略（chunked prefill、eager vs. graph mode）、kernel 选择（FA2 vs. FA3、不同 GEMM 实现）、通信原语（NCCL 版本差异）
    

### 2.3 未见硬件预测 + L2 集群级自动化分析

仅凭硬件 spec 预测新硬件性能；集群级帕累托前沿自动化生成。

**Spec-Only 算子性能预测**

*   输入：目标硬件的 spec（仅含 FLOPS/BW/内存容量/拓扑，无实测数据）
    
*   实现：混合解析模型 + ML 校准（参考 SynPerf 方法）
    
*   输出：目标硬件上的算子耗时估计，误差目标 < 15%（对比同代已知硬件校准集）
    

**集群级参数空间扫描**

*   输入：模型 zoo × 卡型 pool × 框架 × {TP度, PP度, EP度, batch策略, 上下文长度}
    
*   实现：自动化参数扫描 + 并行仿真
    
*   输出：每个<模型, 卡型, 框架>组合在不同 TPOT SLO 下的最大吞吐，绘制帕累托前沿，计算 token/s/$ 成本指标
    

**What-If 分析接口**

*   支持用户自定义假设性硬件 spec（如「H100 HBM BW 提升 2×」或「Vera Rubin 参数」）
    
*   输出：性能预测报告 + 与现有卡型的对比
    

---

## 3. 业界先进

本章对 LLM 推理性能仿真相关的业界先进工作进行系统性梳理，按仿真层次由底向上组织：硬件微架构仿真 → 算子/kernel 级性能预测 → LLM serving 系统级仿真 → 训练/通信仿真，最后总结关键空白。

### 3.1 硬件微架构仿真

#### 3.1.1 NVArchSim（HPCA'21，NVIDIA）

NVArchSim（NVAS）是 NVIDIA 内部的混合 trace/execution driven、松散周期精确（loose cycle accuracy）的单/多 GPU 系统级仿真器，代表了工业级 GPU 仿真方法论的最高水平。

**核心设计哲学**：NVAS 的立场是 GPU 是吞吐导向（throughput-oriented）设备，对微架构延迟的容忍度远高于 CPU。因此无需追求逐周期精确（cycle-accurate），而应将精力聚焦于系统级可信性（trustworthiness）——仿真结果对架构决策具有指导价值，哪怕单点精度不完美。NVAS 明确区分了精度（accuracy，与 silicon 的数值吻合度）和可信性（predictive value，架构趋势判断的正确性）。

**技术方法**：NVAS 采用 SASS 级 binary instrumentation（NVBit-based NVTracer）采集 warp 级指令 trace，绝大多数指令以 trace replay 方式执行（约 99% 以上），仅对 spinloop 等非确定性区域做局部功能执行（< 1% 指令）。仿真引擎采用单线程事件驱动，百万级 events/sec，禁止 retry logic 以避免事件爆炸。

NVAS 对各组件采用差异化 fidelity 等级（fidelity ladder）：

*   SM pipeline：中等精度（指令吞吐 + 延迟 + 依赖追踪）
    
*   Cache/TLB：高精度（tag + data bank 级建模）
    
*   片上互联（NVLink/NVSwitch）：低精度（latency + BW 建模）
    
*   DRAM：完整 timing 建模（因为 case study 表明 DRAM 精度提升对整体 MAE 改善 2–3%，值得投入）
    

多 GPU 仿真支持 PCIe/NVLink/NVSwitch 拓扑。跨代适配仅需调整指令延迟/吞吐和架构参数（如 cache 大小），无需重构仿真器。

**验证结果**：在 955 个 benchmark（Rodinia、Polybench、Industry HPC、CUBLAS、CUTLASS、Deepbench、MLPerf v0.6）上，以 Tesla GV100 SXM2 为目标，整体 MAE = 17%，Pearson = 0.953。各子集 MAE 在 10%–19%，Pearson 0.935–0.999。与 GPGPU-Sim v4.0 相比，NVAS 快 **40–250×**。跨代验证（Volta → Turing）MAE 同样维持在 17%，Pearson = 0.992。

**对我们方案的启发**：NVAS 的 fidelity 分级哲学直接启发了我们的分层仿真架构——在 L0 算子层，对不同组件采用不同精度：内存访问高精度建模，通信 BW+latency 简化建模，这与 NVAS 的权衡取舍一脉相承。NVAS 证明了「松散精度 + 系统级」路线比「高精度 + 局部」路线在工程决策中更有价值。

**局限性**：NVAS 闭源，学术界不可复现；验证停留在 Volta/Turing 代，未覆盖 Ampere/Hopper/Blackwell；不涉及 LLM 推理 serving 框架层（batching、调度、KV cache 等）；trace-driven 方法无法仿真未见硬件。

#### 3.1.2 GPGPU-Sim

GPGPU-Sim 是学术界广泛使用的开源 GPU 微架构仿真器，支持 PTX 级 execution driven 仿真，具备完整的 SIMT core、内存系统、互联建模。但其 PTX 级仿真（而非 SASS 级）导致无法准确建模生产库（cuBLAS、cuDNN 等）的优化 kernel，对现代 LLM 算子的预测精度较差；且仿真速度极慢（比 NVAS 慢 40–250×），MLPerf 级别 workload 的完整仿真不可行。这两个根本性局限使其不适合作为 LLM 推理性能仿真的底层。

### 3.2 算子/Kernel 级性能预测

#### 3.2.1 SynPerf（ISCA'26）

混合解析-ML kernel 性能预测框架，面向未见 GPU 场景。其方法论分两层：首先用解析模型（roofline + 硬件 spec 参数）计算理论上界，然后用 ML（树模型 + 特征工程）学习 profile 数据与解析预测之间的残差。在已知 GPU 上，kernel 级误差 6.1%；对未见 GPU（仅知 spec），误差 11.4%。SynPerf 的方法论是我们 M3-A 子目标（spec-only 算子性能预测）的直接参考。

#### 3.2.2 NeuSight（ASPLOS'25）

将 kernel 执行分解为「tile 粒度」的执行块，分别预测每个 tile 的耗时，再聚合为整体 kernel 性能。在 GPT-3 on H100 上，误差仅 **3.8%**，是目前 LLM 算子性能预测精度最高的公开工作。NeuSight 的 tile 分解思路对我们的 ceiling 解析建模有直接借鉴价值——tile 粒度恰好对应 warp 调度和 DRAM 访问的基本单元。

#### 3.2.3 AMALI（ISCA'25）

AMALI 专注于 GPU 中长期被忽视的指令缓存（instruction cache）和 constant cache 的性能建模。对于 LLM 推理中的大型 kernel（如多头注意力和大 GEMM），指令缓存 miss 是不可忽视的性能开销来源。AMALI 提供了这两类 cache 的解析建模方法，可直接集成进我们的 L0 ceiling 计算层，补全微架构 bound 分析的完整性。

#### 3.2.4 LIFE（2025）

LIFE 提出了 hardware efficiency factor（HEF）建模框架，将真实硬件与理想 roofline 之间的差距分解为多个可解释因子（warp 占用率、bank conflict、内存访问对齐、流水线气泡等），并为每个因子建立解析或统计模型。这与我们「ceiling – profile = 优化空间」的分析目标高度契合——LIFE 的 HEF 框架可以作为 L0 gap 分析的理论基础。

#### 3.2.5 SOL-ExecBench

SOL-ExecBench 是一套针对算子性能优化的 benchmark 框架，专注于量化算子与硬件理论上限之间的差距，并系统性地评估各类优化技术的有效性范围。其 benchmark 设计方法对我们构建 L0 验证 benchmark suite 有直接参考价值。

### 3.3 LLM Serving 系统级仿真

这是与本方案最直接相关的研究方向，近两年涌现出多个重要工作。

#### 3.3.1 LLMServingSim v1（IISWC'24，KAIST）

LLMServingSim v1 是**首个将 LLM 推理 serving 的软件层（batching、请求调度）与硬件层（算子耗时、通信、内存）耦合在同一仿真框架中的工具**

**技术架构**：底层基于 ASTRA-Sim + Chakra（Execution Graph 前端）建模通信和同步；性能模型通过 TensorRT-LLM 编译 + Nsight Systems profiling 获取每层算子延迟，存为 CSV；Serving 层支持动态 batch 和持续推理。

**局限性**：仅支持单实例仿真，仅支持 GPT-3 6.7B on RTX 3090；不支持 MoE、prefix caching、PD 分离、异构硬件、功耗建模；模型和硬件覆盖面极窄，缺乏系统性验证结果。

#### 3.3.2 LLMServingSim 2.0（arXiv'26，KAIST）

LLMServingSim 2.0 是对 v1 的全面重构，是目前**功能最完整、精度最高**的公开 LLM serving 仿真器，也是我们方案在框架层仿真设计上的最重要参考。

**核心架构**：2.0 的核心是一个 runtime-driven 仿真循环（runtime loop），通过 Execution Planner 一次性初始化 Model Serving Group（MSG）并配置设备池和并行策略；每个 MSG 内含 Request Queue → Batch Scheduler → Operation Mapper → Operation Scheduler 的完整调度链路；System Simulator（基于扩展的 ASTRA-Sim + Chakra）执行 MSG 产生的算子 DAG，建模同步开销、网络竞争和跨设备通信。

**Profile-based 算子建模**：基于 PyTorch/HuggingFace 的 Operator-level Profiler，单卡 + 单个 decode block 即可完成一次性 profiling（如 Llama 3.1-70B on H100 约 2.1 小时），profile 可复用并支持导入外部硬件仿真器数据。

**支持的 Serving 特性**：PD 分离、Attention/FFN 分离、异构设备池（GPU + NPU + PIM + CXL）、DP/TP/PP/EP 全并行策略、PagedAttention、prefix caching、Expert Offloading、7 组件功耗建模。

**验证结果**：

*   吞吐 & 延迟聚合误差：RTX A6000 **0.99%**，H100 **1.54%**
    
*   时序吞吐误差：RTX A6000 5.14%，H100 3.29%
    
*   功耗误差：RTX A6000 总能耗 **1.34%**
    
*   Prefix 命中率误差：单实例 **0.93%**，多实例 **0.41%**
    
*   TPU 扩展：TPU-v6e-1 TPS/TPOT/ITL 几何平均误差 **0.30%**
    
*   仿真速度：复杂配置约 **10 分钟**级
    
*   Case Study：256 通道 HBM2 PIM 系统，decode 阶段吞吐提升 **1.43×**，J/token 降低 **14.8%**
    

**对我们方案的启发与差距**：LLMServingSim 2.0 是目前最接近我们目标的参考基线，其 profile-based + runtime loop 架构可直接借鉴用于我们的 L1 框架层。但它有三个对我们至关重要的空白：（1）不支持 spec-only 的未见硬件预测（必须有实测 profile）；（2）不涉及算子级微架构 ceiling 分析；（3）未验证 NVL72 级 scale-up 场景（验证平台最大 8 GPU NVLink）。

#### 3.3.3 Vidur（MLSys'24，Microsoft）

Vidur 是微软开源的 LLM 推理仿真框架，专注于 serving 层调度和配置搜索。其误差 < 9%，支持 TP/PP，覆盖主流模型（GPT/LLaMA 系列）。Vidur 的优势在于系统设计完整、开源易用、CI/CD 支持良好，是学术界引用率最高的 LLM serving 仿真工作之一。局限：不支持 MoE EP、PD 分离、prefix caching、异构硬件，聚焦传统 scale-out 拓扑，不涉及 NVL72 级 scale-up。

#### 3.3.5 TokenSim（arXiv'25）

TokenSim 是针对 PD 分离场景设计的离散事件仿真器，对 prefill-decode 解耦架构有专门建模。但内存抽象较简化（不支持 PagedAttention 完整语义），对 MoE EP 和异构硬件无支持，精度未系统验证。

#### 3.3.6 MIST（arXiv'26）

**来源**：MIST: Multi-stage LLM Inference Service Simulator, arXiv 2026。

MIST 将仿真范围扩展到多阶段 LLM 服务管道（RAG 检索、Reranker、KV 检索、Reward Model），支持阶段间并发和资源竞争建模，仿真精度 < 6%。对于百炼 MaaS 中的 RAG 场景，MIST 的多阶段建模思路有一定借鉴价值，但其对单阶段 LLM 核心推理的建模深度（尤其是内核级别）不足。

### 3.7 Gap

综合以上分析，当前业界工作存在三个关键空白：

**空白一：算子级微架构 ceiling 分析缺失**。所有 LLM serving 仿真工作（包括 LLMServingSim 2.0）只回答「运行多快」，而不回答「离天花板多远、优化空间在哪」。NVArchSim 有微架构精度，但面向通用计算，不建模 LLM serving 语义。这一空白是我们最独特的差异化贡献。

**空白二：Scale-Up 超节点缺乏系统性验证**。现有 serving 仿真工作的验证平台最大仅到 8–16 GPU NVLink，没有任何工作针对 NVL72/GB200 NVL72 等超节点场景进行系统性验证和针对性优化，Wide EP 和 disaggregated serving 在超节点上的系统行为几乎是空白。

**空白三：未见硬件预测能力薄弱**。除 SynPerf 外，几乎没有工作支持仅凭 spec 预测算子性能；现有 serving 仿真工具（Vidur、LLMServingSim 2.0 等）均依赖真机 profile 数据，无法支持对未发布硬件（Vera Rubin 等）的前瞻性分析。

## 4. 模块详细设计

### 4.1 整体架构

系统采用三层仿真栈架构，各层职责清晰，接口对齐，支持独立验证和逐层升级：

```plaintext
╔══════════════════════════════════════════════════════════════════════════╗
║                    LLM 推理性能仿真系统（整体架构）                         ║
╠══════════════════════════════════════════════════════════════════════════╣
║                                                                          ║
║  输入层                                                                   ║
║  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────────┐  ║
║  │  模型 Config │ │  卡型 Spec  │ │  框架选择   │ │ 请求 Trace/分布 │  ║
║  └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └────────┬────────┘  ║
║         └───────────────┴───────────────┴─────────────────┘            ║
║                                    │                                     ║
║  ─────────────────────────────────────────────────────────────────────  ║
║                                                                          ║
║  L2: 集群级分析层                                                          ║
║  ┌──────────────────────────────────────────────────────────────────┐   ║
║  │  参数空间扫描引擎   │   帕累托前沿绘制   │   成本模型（$/M-tokens）   │   ║
║  │  (模型×卡型×框架×TP×EP×BS)   │   What-if 分析      │              │   ║
║  └──────────────────────────────┬───────────────────────────────────┘   ║
║                                  │ 调用                                   ║
║  ─────────────────────────────────────────────────────────────────────  ║
║                                                                          ║
║  L1: 框架级 Serving 仿真层                                                 ║
║  ┌──────────────────────────────────────────────────────────────────┐   ║
║  │  离散事件仿真引擎                                                    │   ║
║  │  ┌──────────┐ ┌───────────┐ ┌──────────────┐ ┌──────────────┐  │   ║
║  │  │ Request  │ │ Scheduler │ │  Execution   │ │   Memory     │  │   ║
║  │  │Generator │→│ /Batcher  │→│   Engine     │→│   Manager    │  │   ║
║  │  └──────────┘ └───────────┘ └──────┬───────┘ └──────────────┘  │   ║
║  │                                     │ 通信层                       │   ║
║  │  ┌─────────────────────────────────┴─────────────────────────┐  │   ║
║  │  │  Communication Model: TP AllReduce / EP All-to-All /       │  │   ║
║  │  │  PD per-layer KV transfer / PP pipeline                    │  │   ║
║  │  └────────────────────────────────────────────────────────────┘  │   ║
║  └──────────────────────────────┬───────────────────────────────────┘   ║
║                                  │ 查询算子耗时                            ║
║  ─────────────────────────────────────────────────────────────────────  ║
║                                                                          ║
║  L0: 算子级仿真层                                                          ║
║  ┌──────────────────────────────────────────────────────────────────┐   ║
║  │  ┌──────────────────────────┐  ┌──────────────────────────────┐ │   ║
║  │  │  Profile-based 路径       │  │  Ceiling 解析路径             │ │   ║
║  │  │  AWP 采集 → Profile DB   │  │  Spec → 多维 Roofline        │ │   ║
║  │  │  (已知硬件，高精度)        │  │  计算/内存/通信/微架构 Bound  │ │   ║
║  │  └──────────┬───────────────┘  └──────────────┬───────────────┘ │   ║
║  │             └─────────────────┬────────────────┘                 │   ║
║  │                     ┌─────────┴──────────┐                       │   ║
║  │                     │  统一算子性能 API    │                       │   ║
║  │                     │  (耗时, ceiling,    │                       │   ║
║  │                     │   gap, 未见硬件预测)│                       │   ║
║  │                     └────────────────────┘                       │   ║
║  └──────────────────────────────────────────────────────────────────┘   ║
║                                                                          ║
╠══════════════════════════════════════════════════════════════════════════╣
║  输出层: 帕累托前沿 │ 性能 Breakdown │ Ceiling Gap │ 成本报告 │ Dashboard   ║
╚══════════════════════════════════════════════════════════════════════════╝

```

三层之间通过清晰的 API 边界隔离：L0 暴露「算子性能查询」接口，L1 消费 L0 接口驱动离散事件仿真，L2 批量调用 L1 完成参数空间扫描。每层均设计独立的验证回路（calibration loop），确保逐层精度可追溯。

### 4.2 L0：算子级仿真层

L0 是整个仿真栈的性能数据地基，提供每个算子在每种 shape 下的性能预测。其核心设计是**两条路径统一**：profile-based 路径和 ceiling 解析路径并存，profile 是 ceiling 的一个实例（受真实硬件状态约束），ceiling 是 profile 的上限（硬件理论极限）。Gap = ceiling – profile，量化当前实现与理论最优的距离，即可追求的优化空间。

#### 4.2.1 Profile-Based 路径

**数据采集** 从生产集群和实验室环境自动采集算子 profile 数据。采集维度不仅包含延迟（延续 PIPEWEAVE 的做法），还增加：

*   MFU（Model FLOPs Utilization）：量化计算效率
    
*   HBM 访存量与带宽利用率：量化内存瓶颈
    
*   PC Sampling 数据：函数/指令级热点分布
    
*   PM Sampling 数据：Warp stall 原因分析（memory dependency、pipe busy、not selected 等）
    
*   L2 cache 命中率、访存延迟分布
    
*   SM occupancy、warp efficiency
    

**Profile 数据库**：按 (卡型, 算子类型, shape, 框架后端) 四元组索引，支持精确匹配和最近邻插值。格式兼容 LLMServingSim 2.0 的 CSV 格式，同时扩展微架构维度字段。

**采集策略**：参考 LLMServingSim 2.0 的 single-card, single decode block 方法（对 Llama 3.1-70B on H100 约 2.1 小时），本方案在此基础上增加 PM Sampling 采集（约 3–4 小时/卡型），通过 AWP 的分布式采集能力将总采集时间控制在合理范围。

#### 4.2.2 Ceiling 解析路径

Ceiling 解析路径从硬件 spec 出发，自底向上计算每个算子的多维理论上界，形成多维 roofline 分析。

**计算 Bound**：

```plaintext
T_compute = FLOPs(op, shape) / (peak_FLOPS × MFU_model)

```

MFU\_model 由算子类型（GEMM、attention、element-wise）和卡型的 MFU 经验分布参数化，参考 NeuSight 的 tile 粒度建模方法。

**内存 Bound**：

```plaintext
T_memory = DataVolume(op, shape, precision) / (HBM_BW × efficiency_model)

```

efficiency\_model 建模内存访问对齐、bank conflict、写放大等因子，参考 LIFE 的 hardware efficiency factor 框架。

**通信 Bound**：

```plaintext
T_comm = CommVolume(op, parallel_strategy) / (NVLink_BW / topology_factor)

```

topology\_factor 建模 All-to-All（EP）、AllReduce（TP）、点对点（PD KV transfer）的算法效率，参考 SimAI 的通信拓扑建模方法。

**微架构 Bound**：

```plaintext
T_arch = max(T_icache, T_ccache, T_sfu, T_warp_sched)

```

*   T\_icache：指令缓存 miss 开销，参考 AMALI（ISCA'25）的解析建模方法
    
*   T\_ccache：constant cache 开销，同上
    
*   T\_sfu：Special Function Unit 吞吐限制（影响 softmax、layernorm 等）
    
*   T\_warp\_sched：warp 调度 overhead，建模 SM occupancy 约束
    

**统一算子性能公式**：

```plaintext
T_actual = max(T_compute, T_memory, T_comm, T_arch)  ← ceiling（理论下界）
T_profile = T_actual × (1 + overhead_factors)         ← profile（真实观测）
Gap = T_profile - T_actual                            ← 可优化空间

```

#### 4.2.3 未见硬件预测（Spec-Only 路径）

当目标卡型无法进行 profiling 时（如尚未发布的 Vera Rubin），采用混合解析-ML 方法预测算子性能：

**第一步 - 解析估算**：以目标卡型 spec 为输入，执行 ceiling 解析计算，得到理论上界。

**第二步 - ML 校准**：以解析预测 / 真实 profile的比值为训练目标，训练跨卡型迁移模型（参考 SynPerf 思路）。特征包括：算子类型、shape、卡型 spec 参数（FLOPS、BW、L2 size、SM count 等）的归一化比值。

**第三步 - 置信度估计**：基于目标卡型与训练集卡型的 spec 距离，估计预测置信区间。

误差目标：对同代相似架构（如 H100 → H200）< 8%；对跨代架构（如 H100 → Vera Rubin）< 15%，与 SynPerf 的未见 GPU 11.4% 误差对标。

### 4.3 L1：框架级 Serving 仿真层

基于离散事件驱动仿真引擎，精确建模 LLM serving 框架的运行时行为。

#### 4.3.1 离散事件仿真引擎

仿真引擎以时间为轴，驱动各组件状态转换。事件类型包括：请求到达（RequestArrival）、batch 启动（BatchStart）、算子完成（OpComplete）、KV 迁移完成（KVMigrateComplete）、通信完成（CommComplete）等。引擎设计参考 hisim（阿里内部）和 LLMServingSim 2.0 的 runtime loop 设计，核心循环如下：

```plaintext
while not simulation_end:
    event = event_queue.pop_min_time()
    dispatch(event) → 触发状态更新
    generated_events = state.advance()
    event_queue.push_all(generated_events)

```

全局仿真时钟以纳秒精度推进，支持多 GPU（TP/PP/EP）并发事件的依赖追踪。

#### 4.3.2 核心组件设计

**Request Generator**：从请求 trace 文件（ShareGPT 格式、Azure Conversation 格式）或参数化分布（Poisson 到达、对数正态 prefill/decode 长度分布）生成请求流，支持突发流量模拟。

**Scheduler/Batcher**：

*   Continuous batching：动态将新请求插入正在执行的 batch
    
*   Chunked prefill：将长 prefill 切分为固定大小 chunk，与 decode 请求混合 batch
    
*   动态 batch sizing：根据当前 KV cache 剩余容量和 SLO 约束动态调整 max\_batch\_size
    
*   优先级调度：SLO-aware 抢占和重排序
    

**Execution Engine**：按层顺序推进模型执行，从 L0 查询每个算子的耗时（profile 数据或 ceiling 估算），建模：

*   层间流水线（PP pipeline bubble 建模）
    
*   CUDA Graph 区域：对 graph capture 覆盖的层，合并 kernel launch overhead（约 10–30μs/kernel），建模 graph replay 的固定开销
    
*   Expert routing（MoE）：建模 token 到 expert 的路由延迟，以及 EP 下 All-to-All 的通信分段
    

**Memory Manager**：

*   PagedAttention：按 block 分配 KV cache，建模 block 分配/释放/迁移延迟
    
*   Prefix caching：基于哈希的 prefix 匹配，命中率与 cache 大小的联合建模
    
*   多层存储：GPU HBM → CPU DRAM → CXL → NVMe 的四级 KV cache 层次，建模 Expert Offloading 的 PCIe 传输开销
    

**Communication Model**：

*   TP AllReduce/AllGather：基于 Ring-AllReduce 算法，建模 NVLink/NVSwitch 拓扑下的实际带宽利用率（参考 SimAI 的通信建模）
    
*   EP All-to-All：Wide EP（EP 度 32–128）下的 All-to-All 分段建模，建模 NVSwitch 拓扑的 all-to-all 效率
    
*   PD 分离 per-layer KV transfer：建模每层 attention 的 KV cache 从 Prefill 实例传输到 Decode 实例的网络延迟（支持 InfiniBand 和 RoCE 网络，以及 NVSwitch 同节点传输）
    
*   PP bubble：建模 pipeline 并行的 bubble 开销和 micro-batch 切分
    

#### 4.3.3 多框架后端建模

vLLM、SGLang、TRT-LLM 三种框架在以下维度存在行为差异，均需在 L1 中差异化建模：

| 差异维度 | vLLM | SGLang | TRT-LLM |
| --- | --- | --- | --- |
| Attention kernel | FlashAttention-2 / FA-3 | FA-3 (RadixAttention) | FP8 Fused MHA |
| GEMM 实现 | cuBLAS + custom | Triton-based | cuBLAS-LT |
| Prefill chunking | 支持 | 支持 | 限制 |
| CUDA Graph | 有条件启用 | 默认启用 | 默认启用 |
| 调度粒度 | per-request | per-request + RadixCache | static batch |
| Prefix caching | KV Cache Block Hash | Radix Tree | 部分支持 |

各框架的 kernel 性能差异通过 L0 profile 数据库中的 (框架后端) 维度区分；调度和批次行为差异通过 L1 的 Scheduler 配置文件参数化，避免硬编码框架逻辑。

### 4.4 L2：集群级分析层

L2 是面向决策者的分析层，将 L1 的单次仿真能力扩展为大规模参数空间自动扫描，输出业务可直接使用的结论。

#### 4.4.1 参数空间扫描

L2 以笛卡尔积方式枚举参数空间：

```plaintext
扫描空间 = 模型 Zoo × 卡型 Pool × 框架 × {TP度: 1,2,4,8,...}
           × {EP度: 1,2,4,8,16,32,...}
           × {上下文长度: 4K,8K,32K,128K,...}
           × {TPOT SLO: 10ms,20ms,50ms,100ms,...}

```

对每个参数组合，L1 以「二分搜索 + 仿真验证」的方式找到满足 TPOT SLO 的最大稳定吞吐（类似在线压测的自动化版本）。对于无效配置（内存不足、通信 bound 过重），提前剪枝（pruning）避免无效仿真。估计总参数组合数 ~100K，单次仿真 10 分钟级，通过并行化（100+ worker）可在 12–24 小时内完成全量扫描。

#### 4.4.2 帕累托前沿绘制

对每个<模型, 卡型, 框架>组合，绘制帕累托前沿：

```plaintext
X 轴: TPOT SLO 约束 (ms)
Y 轴: 最大 decode 吞吐 (token/s)

帕累托点: (TPOT_SLO_i, MaxThroughput_i) for each SLO 约束

```

多卡型的帕累托前沿叠加在同一图中，直观展示不同卡型在不同 SLO 约束下的相对优劣。

#### 4.4.3 成本模型

```plaintext
cost_per_M_tokens = (num_gpus × gpu_price × usage_time) / total_tokens_generated

token_per_sec_per_dollar = max_throughput / (num_gpus × hourly_rental_cost)

```

其中 gpu\_price 可配置为采购成本（资本支出视角）或租用成本（运营支出视角），num\_gpus 由 TP/PP/EP 度决定。功耗成本建模参考 LLMServingSim 2.0 的 7 组件功耗分解方法（可选，Phase 2 后引入）。

#### 4.4.4 典型用例

**用例 1：卡型选型**

*   输入：目标模型（如 Qwen3-72B）+ TPOT SLO = 30ms + 候选卡型列表
    
*   输出：各卡型的最大吞吐排序 + token/s/$ 排序 + 推荐并行策略
    

**用例 2：模型-卡型匹配**

*   输入：百炼模型 Zoo（20+ 模型）+ 可用卡型池（5+ 卡型）
    
*   输出：最优分配矩阵，每个模型在每种卡型上的性价比热力图
    

**用例 3：优化追踪**

*   输入：同一<模型, 卡型>配置 + 不同优化版本的 profile 数据
    
*   输出：优化进展曲线，每次迭代的 profile vs. ceiling gap 变化
    

**用例 4：What-If 分析**

*   输入：假设性硬件 spec（如「HBM BW 提升 1.5×」或「Vera Rubin 预测 spec」）
    
*   输出：基于 spec-only 预测的性能估计 + 置信区间 + 与现有卡型的对比
    

### 4.5 关键实现细节

#### 4.5.1 端到端数据流

```plaintext
生产集群 AWP 采集
    │
    ▼
Profile DB（算子 × shape × 卡型 × 框架）
    │
    ├──────────────────────────────────────────────┐
    │                                              │
    ▼                                              ▼
L0 Profile 路径                             L0 Ceiling 解析路径
(精确耗时 + 微架构维度)                      (硬件 spec → 多维 bound)
    │                                              │
    └────────────────┬─────────────────────────────┘
                     │ 统一算子性能 API
                     ▼
             L1 离散事件仿真引擎
             (请求调度 + 框架层行为)
                     │
                     ▼
             L2 参数空间扫描
             (并行化 × 自动二分)
                     │
                     ▼
        帕累托前沿 + 成本报告 + Dashboard

```

#### 4.5.2 可验证性设计

每层仿真均设计对应的真机校准回路：

*   **L0 校准**：profile 数据本身即为真机测量值；ceiling 解析与 profile 的 gap 分析可通过 stall 数据验证（gap 应与 stall 原因一致）
    
*   **L1 校准**：选取 2–3 个代表性模型在真机上跑 vLLM 基准测试，对比 L1 仿真的时序吞吐曲线；误差 > 5% 触发自动 flagging
    
*   **L2 校准**：帕累托前沿的几个关键 SLO 点（如 20ms、50ms）与真机压测结果比对；成本模型与实际账单比对
    

#### 4.5.3 工程实现路径

**Phase 1（0–3 个月）**：profile-based L0（AWP 集成 + 算子 DB 构建）+ 基础 L1（continuous batching + TP/PP + PD 分离 KV 传输建模）。交付：H100/H20 上 Qwen3-72B 和 DeepSeek-V3 端到端仿真，误差 < 10%。

**Phase 2（3–6 个月）**：Ceiling 解析 L0（多维 roofline + AMALI/LIFE 集成 + gap 可视化）+ 完整 L1（MoE EP、prefix caching、CUDA Graph 建模、三框架差异化）。交付：优化空间量化报告 + 三框架对比仿真，误差 < 5%。

**Phase 3（6–12 个月）**：Spec-only 未见硬件预测（SynPerf 方法论集成）+ L2 自动化扫描（帕累托前沿生成）+ Scale-Up 专项验证（NVL72 场景）。交付：百炼 MaaS 卡型规划报告 + 首篇学术论文初稿。

---

## 5. 风险与挑战

### 5.1 算子 Profiling 的覆盖度与维护成本

LLM 算子 shape 空间极大（batch size × sequence length × hidden size × head num × 量化位宽），全量 profiling 不现实。需要通过分析模型推理路径枚举「关键 shape 集合」（critical shapes），并对非关键 shape 采用插值或解析估算。维护成本方面，随着模型架构快速迭代（新 Attention 变体、新 FFN 结构），profile DB 需要持续更新。缓解措施：将 AWP 采集流程自动化，并建立增量更新机制（新模型上线时自动触发 profiling）。

### 5.2 框架层仿真的版本跟随问题

vLLM、SGLang 的迭代速度极快（周级更新），每次主要版本升级可能改变调度策略、kernel 选择、CUDA Graph 行为。L1 仿真层对这些行为的建模依赖文档和代码分析，难以实时跟随。缓解措施：将框架层行为参数化为「配置文件」（scheduling policy config），通过 A/B 真机实验周期性校准，而非逐行解析框架源码。对于 hisim（阿里内部），可直接与框架团队协作维护仿真层对应实现。

### 5.3 Ceiling 模型在新架构上的适用性

Hopper 引入了 Transformer Engine（FP8 MMA）和 Tensor Memory Accelerator（TMA），Blackwell 进一步引入 FMHA unit 和 NVLink 5.0。这些新微架构特性可能导致现有 ceiling 解析模型（基于 Ampere 假设）出现系统性偏差。AMALI（ISCA'25）对 Instruction Cache 的建模尚未覆盖 Hopper 的 L1 指令缓存新机制。缓解措施：与 NVIDIA 保持技术同步，对每代新架构做专项 ceiling 模型适配验证；将无法精确建模的新特性纳入 ML 残差修正模型。

### 5.4 仿真精度与速度的权衡

L1 离散事件仿真在高并发（大 batch、多实例、Wide EP）场景下事件队列规模急剧增长，可能导致仿真速度不可接受。参考 NVArchSim 的设计经验——禁止 retry logic，所有组件只在有工作时被 tick——可有效控制事件总量。对于 L2 全参数扫描，通过剪枝（内存不足配置提前排除）和并行化（多 worker 并发仿真）保证总体吞吐。精度目标（< 5%）和速度目标（分钟级）的权衡通过 fidelity 开关实现：快速模式（ceiling-only L0 + 简化通信模型）供 L2 扫描，精确模式（profile L0 + 完整通信模型）供单点验证和报告生成。