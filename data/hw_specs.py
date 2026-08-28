"""
GPU 硬件规格数据库 v4 — 基于 2026-04-09 核实调研

来源优先级:
  [L1] 官方 NVIDIA whitepaper / NVIDIA dev blog / NVIDIA 官方规格页
  [L2] Chips and Cheese (C&C) 实测微基准
  [L3] 用户提供 Excel (355spec.xlsx) — B300/MI355X 对比
  [L4] Verda.com / 其他第三方对比页
  [EST] 估算值 — 无直接来源

变更日志 v2→v3:
  B200_SXM: SMs 160→148 [L2], HBM BW 8.0→7.7 TB/s [L2/L3],
             L2 128→126 MB [L2], Clock 1.5→1.83 GHz [L2]
  GB200:     SMs 160→148 [L2] (同 B200 die)
  GB300:     HBM BW 12.0→8.0 TB/s [L1], FP4 算力从 fp8×2 改为独立字段
  新增:      fp4_flops 独立字段 (FP4 ≠ FP8×2)

变更日志 v3→v4:
  新增三个字段: mem_type, interconnect, interconnect_bw_GBps
  全部 15 个 GPU 填写显存类型 / 互联总线类型 / 互联总线带宽

变更日志 v4→v5:
  新增两个字段: gpus_per_node, interconnect_topology
  全部 15 个 GPU 填写单机卡数和拓我 (NVSwitch/PCIe/XGMI)
"""

from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class GPUSpec:
    name: str

    # HBM specs
    hbm_bw: float          # Bytes/s (peak, from spec sheet)          [L1]
    hbm_capacity: int      # Bytes

    # Compute specs (dense, non-sparse)
    fp16_flops: float      # FP16/BF16 Tensor Core TFLOPS             [L1]
    fp8_flops: float       # FP8 Tensor Core TFLOPS (0=not supported) [L1]
    fp4_flops: float       # FP4 Tensor Core TFLOPS (0=not supported) [L1/L3]
    int8_flops: float      # INT8 Tensor Core TOPS                    [L1]

    # Cache hierarchy
    num_sms: int
    l1_per_sm_bytes: int   # L1/SMEM combined per SM (bytes)          [L1/L2]
    l2_total_bytes: int    # L2 total (bytes)                         [L1/L2]
    l1_bw: float           # L1 aggregate BW = 118/128 B/cyc × clock × SMs [EST]
    l2_bw: float           # L2 BW — full cache (bytes/s)            [EST]
    l2_bw_near: float      # L2 near-partition BW (split arch only)  [EST]

    # Clock
    clock_ghz: float       # Boost clock (GHz)                        [L1/L2]

    # Kernel launch overhead
    constant_latency_s: float = 3e-6

    # Architecture notes
    l2_split: bool = False   # L2 split into partitions (A100/H100)

    # Memory & Interconnect
    mem_type: str = ""                  # "HBM2e", "HBM3", "HBM3e", "GDDR6", "GDDR6X", "GDDR7"
    interconnect: str = ""              # "NVLink 3.0", "NVLink 4.0", "NVLink 5.0", "PCIe Gen4", "PCIe Gen5", "XGMI"
    interconnect_bw_GBps: float = 0.0
    # ↑ 单位: GB/s = Gigabytes/s（字节 Bytes，非比特 bits；1 GB = 10^9 B）
    # ↑ 方向: 双向总带宽 (bidirectional total = TX + RX)
    #   NVLink / XGMI: GPU↔GPU 链路双向总带宽
    #   PCIe:          host↔GPU 双向总带宽（×16 lane，PCIe 4.0 ≈ 64 GB/s，PCIe 5.0 ≈ 128 GB/s）
    gpus_per_node: int = 1              # 标准单机（或机架）GPU 数量
    interconnect_topology: str = ""     # GPU 间互联拓扑; "NVSwitch 全互联" / "PCIe 星形" / "XGMI 全互联"

    @property
    def hbm_bw_eff(self) -> float:
        """Effective HBM bandwidth — now equals peak spec (no empirical discount)."""
        return self.hbm_bw

    @property
    def ridge_point_fp16(self) -> float:
        return self.fp16_flops / self.hbm_bw_eff

    @property
    def l1_bytes_per_cycle(self) -> float:
        if self.num_sms > 0 and self.clock_ghz > 0:
            return self.l1_bw / (self.num_sms * self.clock_ghz * 1e9)
        return 128.0

    def get_flops(self, dtype: str) -> float:
        dtype = dtype.lower()
        if dtype == 'nvfp4':
            # FP4 ≠ FP8×2; use dedicated fp4_flops if available
            if self.fp4_flops > 0:
                return self.fp4_flops
            else:
                # GPU 不支持 FP4，退而求其次: FP8 或 FP16（不用 ×2）
                return self.fp8_flops if self.fp8_flops > 0 else self.fp16_flops
        elif dtype in ('fp8', 'fp8_block'):
            return self.fp8_flops if self.fp8_flops > 0 else self.fp16_flops
        elif dtype in ('int8', 'int8_wo', 'sq'):
            return self.int8_flops
        elif dtype in ('int4_wo',):
            return self.int8_flops * 2
        else:
            return self.fp16_flops

    def get_dtype_bytes(self, dtype: str) -> float:
        dtype = dtype.lower()
        if dtype in ('float16', 'bfloat16'):
            return 2.0
        elif dtype in ('fp8', 'fp8_block'):
            return 1.0
        elif dtype in ('int8', 'int8_wo', 'sq'):
            return 1.0
        elif dtype in ('int4_wo', 'nvfp4'):
            return 0.5
        else:
            return 2.0


# ============================================================================
# A100 SXM 80GB (GA100, Ampere)
# ============================================================================
# L1: 192 KB/SM  [L1: NVIDIA A100 whitepaper]
# L2: 40 MB      [L1: NVIDIA A100 whitepaper, Hot Chips 2020]
# SMs: 108        [L1: NVIDIA A100 whitepaper]
# HBM: 2039 GB/s, 80 GB HBM2  [L1: official spec]
# FP16: 312 TF dense  [L1: official]
# FP8: 不支持    INT8: 624 TOPS
# L2 BW note: Hot Chips 2020 幻灯片: 80 slices × 64 B/clk = 5120 B/clk
#   @ 1.41 GHz → 理论 7.22 TB/s; 实测有效约 4.5-5 TB/s [EST]
# L1 BW: 128 B/cyc/SM @ 1.41 GHz × 108 SMs = 19.5 TB/s [EST: 无直接来源]
A100_SXM = GPUSpec(
    name="A100_SXM",
    hbm_bw=2039e9,
    hbm_capacity=80 * (1024**3),
    fp16_flops=312e12,
    fp8_flops=0,
    fp4_flops=0,
    int8_flops=624e12,
    num_sms=108,
    l1_per_sm_bytes=192 * 1024,
    l2_total_bytes=40 * (1024**2),
    l1_bw=128 * 1.41e9 * 108,    # ~19.5 TB/s [EST]
    l2_bw=4.5e12,                  # ~4.5 TB/s full L2 [EST]
    l2_bw_near=5.0e12,             # ~5 TB/s near partition [EST]
    clock_ghz=1.41,
    l2_split=True,
    mem_type="HBM2e",
    interconnect="NVLink 3.0",
    interconnect_bw_GBps=600,            # NVLink 3.0 双向总带宽 600 GB/s（字节，TX＋RX；单向 300 GB/s）[L1: A100 whitepaper]
    gpus_per_node=8,                            # DGX A100: 8 GPU/node [L1: DGX A100 datasheet]
    interconnect_topology="NVSwitch 全互联",       # 12×NVLink 3.0/GPU; NVSwitch crossbar all-to-all [L1]
)

# ============================================================================
# H100 SXM5 80GB (GH100, Hopper)
# ============================================================================
# L1: 256 KB/SM  [L1: H100 whitepaper; L2: C&C "H100 brings L1/SM to 256 KB"]
# L2: 50 MB      [L1: NVIDIA official blog + whitepaper "50 MB L2 cache"]
#   注: 完整 GH100 die = 60 MB L2; H100 SXM5 (132 SM) = 50 MB
# SMs: 132        [L1: "8 GPCs, 66 TPCs, 2 SMs/TPC, 132 SMs per GPU"]
# HBM: 3350 GB/s, 80 GB HBM3  [L1: official "over 3 TB/sec"]
# FP16: 989 TF, FP8: 1978 TF  [L1: official]
# L2 BW: C&C 实测 H100 PCIe = 3.8 TB/s (full)、5.5 TB/s (near partition)
#   SXM5 时钟更高，full L2 估约 5-6 TB/s [EST]
H100_SXM = GPUSpec(
    name="H100_SXM",
    hbm_bw=3350e9,
    hbm_capacity=80 * (1024**3),
    fp16_flops=989e12,
    fp8_flops=1978e12,
    fp4_flops=0,
    int8_flops=1978e12,
    num_sms=132,
    l1_per_sm_bytes=256 * 1024,
    l2_total_bytes=50 * (1024**2),
    l1_bw=128 * 1.83e9 * 132,    # ~30.9 TB/s [EST]
    l2_bw=5.5e12,                  # ~5.5 TB/s SXM (PCIe 实测 3.8) [EST]
    l2_bw_near=7.0e12,
    clock_ghz=1.83,
    l2_split=True,
    mem_type="HBM3",
    interconnect="NVLink 4.0",
    interconnect_bw_GBps=900,            # NVLink 4.0 双向总带宽 900 GB/s（字节，TX＋RX；单向 450 GB/s）[L1: H100 whitepaper]
    gpus_per_node=8,                            # DGX H100: 8 GPU/node [L1: DGX H100 datasheet]
    interconnect_topology="NVSwitch 全互联",       # 18×NVLink 4.0/GPU; NVSwitch crossbar all-to-all [L1]
)

# ============================================================================
# H200 SXM 141GB (GH100 die, Hopper, HBM3e)
# ============================================================================
# 同 H100 die，仅 HBM 升级为 HBM3e  [L1: H200 product page]
H200_SXM = GPUSpec(
    name="H200_SXM",
    hbm_bw=4800e9,
    hbm_capacity=141 * (1024**3),
    fp16_flops=989e12,
    fp8_flops=1978e12,
    fp4_flops=0,
    int8_flops=1978e12,
    num_sms=132,
    l1_per_sm_bytes=256 * 1024,
    l2_total_bytes=50 * (1024**2),
    l1_bw=128 * 1.83e9 * 132,
    l2_bw=5.5e12,
    l2_bw_near=7.0e12,
    clock_ghz=1.83,
    l2_split=True,
    mem_type="HBM3e",
    interconnect="NVLink 4.0",
    interconnect_bw_GBps=900,            # NVLink 4.0 双向总带宽 900 GB/s（字节，TX＋RX）[L1: H200 product page]
    gpus_per_node=8,                            # DGX H200: 8 GPU/node [L1: H200 product page]
    interconnect_topology="NVSwitch 全互联",       # 18×NVLink 4.0/GPU; NVSwitch crossbar all-to-all [L1]
)

# ============================================================================
# B200 SXM (GB100 dual-die, Blackwell)
# ============================================================================
# SMs: 148         [L2: C&C 实测 "74 SMs per die, 148 total"; v2 错误值 160 已修正]
# L1:  256 KB/SM   [L2: C&C "L1/Shared Memory capacity unchanged from H100, stays at 256 KB"]
# L2:  126 MB      [L2: C&C 实测 "126 MB of total capacity"; v2 错误值 128 MB 已修正]
#   注: GB200 CUDA Tuning Guide 写 126 MB，与实测一致
#   注: L2 是 split 结构 (同 A100/H100); C&C 确认有 cross-partition latency penalty
# HBM BW: 7.7 TB/s [L3: 用户 Excel; L4: verda.com "B200: 7.7 TB/s vs B300: 8 TB/s"]
#   v2 的 8.0 TB/s 是错误的，已修正
# HBM 容量: 192 GB [L1: NVIDIA dev blog "Max HBM capacity: 192 GB HBM3E"]
#   注: DGX B200 产品实际 180 GB/GPU (1440 GB / 8); 此处用 max spec 192 GB
#   如需与 DGX B200 对齐，请改为 180 * (1024**3)
# FP16: 2250 TF    [L3: Excel; L4: verda.com "B200: 2.25 PFLOPS dense FP16"]
# FP8:  4500 TF    [L3: Excel; L4: verda.com "B200: 4.5 PFLOPS dense FP8"]
# FP4: 10000 TF    [L1: NVIDIA GB200 NVL72 官方: 720 PFLOPS dense FP4 / 72 GPUs = 10 PFLOPS]
#   FP4 ≠ FP8×2; 实际比值 10000/4500 ≈ 2.22×
# Clock: ~1.83 GHz [L2: C&C "clock speeds similar to H100's high power SXM5 variant"]
#   v2 的 1.5 GHz 是错误的，已修正
# L1 BW: 118 B/cyc/SM @ 1.83 GHz × 148 SMs ≈ 31.9 TB/s [L2 partial, EST]
B200_SXM = GPUSpec(
    name="B200_SXM",
    hbm_bw=7700e9,                   # ← 修正: 7.7 TB/s (原 8.0)
    hbm_capacity=192 * (1024**3),    # max spec; DGX B200 产品用 180 GB
    fp16_flops=2250e12,
    fp8_flops=4500e12,
    fp4_flops=10000e12,               # ← 修正: 独立字段 (原 fp8×2=9000)
    int8_flops=4500e12,
    num_sms=148,                      # ← 修正: C&C 实测 (原 160)
    l1_per_sm_bytes=256 * 1024,
    l2_total_bytes=126 * (1024**2),   # ← 修正: C&C 实测 (原 128 MB)
    l1_bw=118 * 1.83e9 * 148,        # ← 修正: 1.83 GHz, 148 SMs (原 1.5 GHz×160)
    l2_bw=10.0e12,                    # [EST] Blackwell L2 更大，BW 估计 ~10 TB/s
    l2_bw_near=12.0e12,
    clock_ghz=1.83,                   # ← 修正: C&C 确认 (原 1.5 GHz)
    l2_split=True,                    # C&C 确认 B200 L2 仍是 split 结构
    mem_type="HBM3e",
    interconnect="NVLink 5.0",
    interconnect_bw_GBps=1800,           # NVLink 5.0 双向总带宽 1800 GB/s（字节，TX＋RX；单向 900 GB/s）[L1: B200 whitepaper]
    gpus_per_node=8,                            # DGX B200: 8 GPU/node [L1: B200 datasheet]
    interconnect_topology="NVSwitch 全互联",       # 18×NVLink 5.0/GPU; NVSwitch crossbar all-to-all [L1]
)

# ============================================================================
# GB200 (GB100 dual-die, NVL 配置)
# ============================================================================
# 同 B200 die，因此 L1/L2/SM/算力完全相同
# L2: 126 MB per C&C 实测 + GB200 CUDA Tuning Guide 确认
# GB200 NVL72 官方规格:
#   FP4 dense: 720 PFLOPS / 72 GPUs = 10 PFLOPS/GPU = 10000 TF  [L1]
#   FP16 dense: 360 PFLOPS sparse / 72 = 5 PFLOPS sparse → 2.5 PFLOPS dense = 2500 TF
#   注: NVIDIA 规格页标注 "Dense is one-half sparse spec shown"
#   但用户 Excel 列 B300 FP16=2250，与 verda.com 的 B200=2.25 PFLOPS=2250 TF 一致
#   此处沿用 B200 die 标准规格 2250 TF
GB200 = GPUSpec(
    name="GB200",
    hbm_bw=7700e9,                   # ← 同 B200: 7.7 TB/s
    hbm_capacity=192 * (1024**3),
    fp16_flops=2250e12,
    fp8_flops=4500e12,
    fp4_flops=10000e12,               # NVL72 官方: 10 PFLOPS dense per GPU [L1]
    int8_flops=4500e12,
    num_sms=148,                      # ← 修正: 同 B200 (原 160)
    l1_per_sm_bytes=256 * 1024,
    l2_total_bytes=126 * (1024**2),   # GB200 CUDA Tuning Guide 确认 [L1]
    l1_bw=118 * 1.83e9 * 148,
    l2_bw=10.0e12,
    l2_bw_near=12.0e12,
    clock_ghz=1.83,
    l2_split=True,
    mem_type="HBM3e",
    interconnect="NVLink 5.0",
    interconnect_bw_GBps=1800,           # NVLink 5.0 双向总带宽 1800 GB/s（字节，TX＋RX）[L1: GB200 product page]
    gpus_per_node=72,                           # GB200 NVL72: 72 GPU/rack [L1: GB200 NVL72 datasheet]
    interconnect_topology="NVSwitch 全互联 (NVL72)", # 18×NVLink 5.0/GPU; NVSwitch full-mesh, rack-scale [L1]
)

# ============================================================================
# GB300 (Blackwell Ultra, B300 die)
# ============================================================================
# SMs: 160         [L1: NVIDIA Blackwell Ultra dev blog "up to 160 SMs across two dies"]
#   注: "up to 160" 含 SKU 差异，满配是 160
# L1: 256 KB/SM    [L1: 同 Hopper/Blackwell 架构，未变]
# L2: 192 MB       [L1: NVIDIA dev blog 描述更大 L2] — 无精确实测，存疑
#   注: 若有精确 C&C 实测数据，应以实测为准
# HBM BW: 8.0 TB/s [L1: NVIDIA Blackwell Ultra dev blog "B300: 8 TB/s per GPU, 2.4x over H100"]
#   v2 的 12.0 TB/s 是错误的，已修正; 与 MI355X (8 TB/s) 一致
# HBM 容量: 288 GB  [L1: NVIDIA dev blog "288 GB HBM3e, 12-high stacks"]
# FP16: 2250 TF    [L3: 用户 Excel "2250 TF"]
#   注: verda.com 写 2500 TF (+11%); 以 Excel 为准
# FP8:  4500 TF    [L3: 用户 Excel "4500 TF"]
#   注: verda.com 写 5000 TF; 以 Excel 为准
# FP4: 13500 TF    [L3: 用户 Excel "13500 TF 理论peak"]
#   注: NVIDIA dev blog 写 15 PFLOPS = 15000 TF; 来源分歧, 以 Excel 为准
# Clock: ~1.83 GHz  [EST: 基于 B200 clock; B300 TDP 更高 (1.4 kW vs 1.0 kW)，
#   实际可能更高，但无直接来源，保守使用 1.83 GHz]
GB300 = GPUSpec(
    name="GB300",
    hbm_bw=8000e9,                   # ← 修正: 8.0 TB/s (原 12.0 TB/s) [L1]
    hbm_capacity=288 * (1024**3),
    fp16_flops=2250e12,               # [L3: Excel]
    fp8_flops=4500e12,                # [L3: Excel]
    fp4_flops=13500e12,               # ← 修正: 独立字段 [L3: Excel] (原 fp8×2=9000)
    int8_flops=4500e12,
    num_sms=160,                      # [L1: NVIDIA dev blog "up to 160 SMs"]
    l1_per_sm_bytes=256 * 1024,
    l2_total_bytes=192 * (1024**2),   # [L1: NVIDIA dev blog; 无实测确认]
    l1_bw=118 * 1.83e9 * 160,        # [EST: 假设与 B200 同 clock 先行估算]
    l2_bw=12.0e12,                    # [EST: 更大 L2 + 更多 slices]
    l2_bw_near=15.0e12,
    clock_ghz=1.83,                   # [EST]
    l2_split=False,
    mem_type="HBM3e",
    interconnect="NVLink 5.0",
    interconnect_bw_GBps=1800,           # NVLink 5.0 双向总带宽 1800 GB/s（字节，TX＋RX）[L1: B300 whitepaper]
    gpus_per_node=72,                           # GB300 NVL72: 72 GPU/rack [EST: 同 GB200 形态]
    interconnect_topology="NVSwitch 全互联 (NVL72)", # 18×NVLink 5.0/GPU; NVSwitch full-mesh, rack-scale [EST]
)

# ============================================================================
# H20 141GB (GH100 die, Hopper, HBM3e 141 GB, 出口限制版)
# ============================================================================
# H20 = H100 同 die，但计算能力被限制（出口管制）
# 时钟降低至 ~1.30 GHz 使 FP16 TC = 148 TF [EST: 44 TF FP32 / (132×256) = 1.30 GHz]
# 内存升级: 141 GB HBM3e at 4.8 TB/s (同 H200) [L3: 内部表格]
# FP16 TC: 148 TF, FP8 TC: 296 TF, INT8: 296 TOPS  [L1: H20 官方规格]
# FP4: 不支持 (Hopper 无 FP4)
H20_141GB = GPUSpec(
    name="H20_141GB",
    hbm_bw=4800e9,
    hbm_capacity=141 * (1024**3),
    fp16_flops=148e12,              # H20 限制版 [L1: NVIDIA H20 官方]
    fp8_flops=296e12,
    fp4_flops=0,
    int8_flops=296e12,
    num_sms=132,                    # GH100 = H100 同 die [L1]
    l1_per_sm_bytes=256 * 1024,
    l2_total_bytes=50 * (1024**2),
    l1_bw=128 * 1.30e9 * 132,      # [EST: 降频后]
    l2_bw=4.0e12,
    l2_bw_near=5.0e12,
    clock_ghz=1.30,                 # [EST]
    l2_split=True,
    mem_type="HBM3e",
    interconnect="NVLink 4.0",
    interconnect_bw_GBps=900,            # NVLink 4.0 双向总带宽 900 GB/s（字节，TX＋RX；同 GH100 die）[L1]
    gpus_per_node=8,                            # HGX H20: 8 GPU/node [L1]
    interconnect_topology="NVSwitch 全互联",       # 18×NVLink 4.0/GPU; 算力限制不影响 NVLink 拓扑 [L1]
)

# ============================================================================
# NVIDIA L20 (AD102, Ada Lovelace, PCIe, 48 GB GDDR6)
# ============================================================================
# L40S 同 die (AD102), SM 数量减少 + 时钟略低
# SMs: 96 [EST: FP32=59.8 TF / (256 FP32/SM/cyc × 2.52 GHz) ≈ 92; 取整 96 = 48 TPC × 2]
# L1: 128 KB/SM [L1: Ada whitepaper]
# L2: 96 MB  [L1: AD102 professional die 全容量]
# GDDR6: 48 GB, 864 GB/s  [L1: NVIDIA L20 官方]
# FP16 TC: 239 TF dense  [L1: NVIDIA L20 官方 "239.3 TFLOPS" dense]
# FP8 TC: 478 TF dense   [L1: NVIDIA L20 官方 "478.6 TFLOPS" dense]
# 注: 内部表格中 FP16 TC=119.5 / FP8=239 与官方不符，以官方为准
L20 = GPUSpec(
    name="L20",
    hbm_bw=864e9,
    hbm_capacity=48 * (1024**3),
    fp16_flops=239e12,              # dense [L1]
    fp8_flops=478e12,               # dense [L1]
    fp4_flops=0,
    int8_flops=478e12,
    num_sms=96,                     # [EST]
    l1_per_sm_bytes=128 * 1024,
    l2_total_bytes=96 * (1024**2),
    l1_bw=128 * 2.52e9 * 96,       # [EST]
    l2_bw=5.0e12,
    l2_bw_near=7.0e12,
    clock_ghz=2.52,                 # [EST: 以 L40S 同 die 估算]
    l2_split=False,
    mem_type="GDDR6",
    interconnect="PCIe Gen4",
    interconnect_bw_GBps=64,             # PCIe 4.0 ×16 双向总带宽 ~64 GB/s（字节，TX＋RX；单向 ~32 GB/s）[L1: PCIe 4.0 spec]
    gpus_per_node=2,                            # 用户指定: 2×L20/node
    interconnect_topology="PCIe 星形，无 GPU 直连",   # 所有 GPU 经 PCIe switch→CPU; 无 GPU↔GPU 直连链路 [L1]
)

# ============================================================================
# GeForce RTX 4090 (AD102, Ada Lovelace, GDDR6X)
# ============================================================================
# SMs: 128  [L1: 16,384 CUDA cores / 128 = 128 SMs; 验证: 128×256×2.52GHz=82.6TF ✓]
# L1: 128 KB/SM  [L1: Ada whitepaper]
# L2: 72 MB  [L1: NVIDIA Ada consumer whitepaper; L40S=96MB 因为 professional die 更多 L2 slices]
# GDDR6X: 24 GB, 1008 GB/s  [L1: RTX 4090 官方]
# FP16 TC: 330 TF dense  [L1: NVIDIA "330.3 TFLOPS"]
# FP8 TC: 661 TF dense   [L1: NVIDIA "660.6 TFLOPS"]
RTX4090 = GPUSpec(
    name="RTX4090",
    hbm_bw=1008e9,
    hbm_capacity=24 * (1024**3),
    fp16_flops=330e12,
    fp8_flops=661e12,
    fp4_flops=0,
    int8_flops=661e12,
    num_sms=128,
    l1_per_sm_bytes=128 * 1024,
    l2_total_bytes=72 * (1024**2),  # [L1: 72 MB, Ada consumer die]
    l1_bw=128 * 2.52e9 * 128,
    l2_bw=4.5e12,                   # [EST]
    l2_bw_near=6.0e12,
    clock_ghz=2.52,
    l2_split=False,
    mem_type="GDDR6X",
    interconnect="PCIe Gen4",
    interconnect_bw_GBps=64,             # PCIe 4.0 ×16 双向总带宽 ~64 GB/s（字节，TX＋RX；单向 ~32 GB/s）[L1: PCIe 4.0 spec]
    gpus_per_node=4,                            # 高端工作站/服务器: 通常 1-4 [EST]
    interconnect_topology="PCIe 星形，无 GPU 直连",   # AD102 无 NVLink connector; 无 GPU↔GPU 直连 [L1]
)

# ============================================================================
# GeForce RTX 5090 (GB202, Blackwell consumer)
# ============================================================================
# SMs: 170  [L1: 21,760 CUDA cores / 128 = 170; 验证: 170×256×2.41GHz=105.0TF≈104.8TF ✓]
# L1: 128 KB/SM  [L2: C&C 实测 GB202 (RTX PRO 6000) = 128 KB; 数据中心 GB100 = 256 KB]
# L2: 96 MB  [L1: GB202 die 官方; C&C 实测确认]
# GDDR7: 32 GB, 1800 GB/s  [L1: RTX 5090 官方]
# FP16 TC: 419 TF dense  [L3: 内部表格 = 官方值]
# FP8 TC: 838 TF dense   [L3]
# FP4 TC: 1678 TF dense  [L3]
# Boost clock: 2.41 GHz  [L1: NVIDIA 官方]
RTX5090 = GPUSpec(
    name="RTX5090",
    hbm_bw=1800e9,
    hbm_capacity=32 * (1024**3),
    fp16_flops=419e12,
    fp8_flops=838e12,
    fp4_flops=1678e12,
    int8_flops=838e12,
    num_sms=170,
    l1_per_sm_bytes=128 * 1024,
    l2_total_bytes=96 * (1024**2),
    l1_bw=118 * 2.41e9 * 170,      # [L2: C&C 118 B/cyc × 2.41GHz × 170 SMs]
    l2_bw=8.7e12,                   # [L2: C&C 实测 GB202 L2 BW]
    l2_bw_near=10.0e12,
    clock_ghz=2.41,
    l2_split=False,
    mem_type="GDDR7",
    interconnect="PCIe Gen5",
    interconnect_bw_GBps=128,            # PCIe 5.0 ×16 双向总带宽 ~128 GB/s（字节，TX＋RX；单向 ~64 GB/s）[L1: PCIe 5.0 spec]
    gpus_per_node=4,                            # 高端工作站: 通常 1-4 [EST]
    interconnect_topology="PCIe 星形，无 GPU 直连",   # GB202 consumer die 无 NVLink connector [L1]
)

# ============================================================================
# NVIDIA RTX Pro 5000 (Blackwell 专业卡, 72 GB GDDR7)
# ============================================================================
# 内部称为 RTX5000 或 RTX Pro 5000-72G  [L3: 内部表格]
# FP32: 68.6 TF, FP16 TC: 274 TF, FP8 TC: 549 TF, FP4 TC: 1098 TF  [L3]
# GDDR7: 72 GB, 1344 GB/s  [L3]
# SMs: ~112 [EST: 68.6e12 / (256 × 2.4e9) = 111.8 ≈ 112]
# L1: 128 KB/SM [EST: consumer Blackwell die]
# L2: ~64 MB [EST: 部分使能 die]
RTXPro5000 = GPUSpec(
    name="RTXPro5000",
    hbm_bw=1344e9,
    hbm_capacity=72 * (1024**3),
    fp16_flops=274e12,              # dense [L3]
    fp8_flops=549e12,               # dense [L3]
    fp4_flops=1098e12,              # dense [L3]
    int8_flops=549e12,              # [EST: 同 FP8]
    num_sms=112,                    # [EST]
    l1_per_sm_bytes=128 * 1024,
    l2_total_bytes=64 * (1024**2),  # [EST]
    l1_bw=118 * 2.4e9 * 112,
    l2_bw=5.5e12,                   # [EST]
    l2_bw_near=7.0e12,
    clock_ghz=2.4,                  # [EST]
    l2_split=False,
    mem_type="GDDR7",
    interconnect="PCIe Gen5",
    interconnect_bw_GBps=128,            # PCIe 5.0 ×16 双向总带宽 ~128 GB/s（字节，TX＋RX；单向 ~64 GB/s）[L1: PCIe 5.0 spec]
    gpus_per_node=4,                            # 专业工作站: 通常 1-4 [EST]
    interconnect_topology="PCIe 星形，无 GPU 直连",   # Blackwell consumer die 无 NVLink [EST]
)

# ============================================================================
# AMD MI355X (CDNA4, 8 XCDs)
# ============================================================================
# AMD CDNA4 架构，8 XCD compute dies
# CU: 256  [L1: AMD ROCm 官方文档: "MI355X: 256 (32 per XCD) CUs"]
# LDS/CU: 160 KB  [L1: ROCm docs + C&C CDNA4 文章: "CDNA 4 increases the LDS capacity to 160 KB"]
# L1 vector cache/CU: 32 KB  [L1: ROCm docs + AMD MI350X datasheet: "32 KB of L1 cache per CU"]
# Total per-CU on-chip: 160+32 = 192 KB (LDS+L1)
# L2: 4 MB per XCD × 8 XCDs = 32 MB total  [L1: C&C CDNA4: "4 MB L2 per die"; ROCm docs: "32 (4 per XCD)"]
# Infinity Cache (L3): 256 MB  [L1: ROCm docs + C&C: "256 MB of L3 Cache"]
# Clock: 2.4 GHz  [L1: C&C + ServeTheHome "Peak engine clock of 2.4GHz"]
# HBM: 288 GB HBM3E, 8 TB/s  [L1: AMD 官方; L3: 用户 Excel]
# FP16: 2516.6 TF, FP8: 5033 TF, FP4: 10066 TF  [L1: AMD 官方; L3: 用户 Excel]
# Interconnect: PCIe 5.0 × 16 | XGMI 1075 GB/s (7 × 153.6 GB/s, fullmesh 拓扑)  [L3: 用户 Excel]
# 
# L2 BW 注记 [L1/C&C]:
#   C&C CDNA3 实测: 每 XCD L2 = 16 slices × 128 B/clk × 2.1 GHz = 4.3 TB/s per XCD
#   CDNA4 2.4 GHz: ~4.9 TB/s per XCD × 8 XCDs = ~39 TB/s total L2 [EST]
#   Infinity Cache 带宽: C&C 称 MI300X 在 4.75 FLOP/B 时达到全速 FP64 
#     MI355X FP64=78.6 TF → IC_BW ≈ 78.6/4.75 = 16.5 TB/s? [EST: C&C 公式应用不展开]
#     更可信估算: 参照 MI300X IC_BW≈34 TB/s × (2.4/2.1) = 38.9 TB/s [EST]
MI355X = GPUSpec(
    name="MI355X",
    hbm_bw=8000e9,                   # 8 TB/s [L1: AMD 官方]
    hbm_capacity=288 * (1024**3),    # 288 GB HBM3E [L1]
    fp16_flops=2516.6e12,            # [L3: 用户 Excel = AMD 官方]
    fp8_flops=5033e12,
    fp4_flops=10066e12,              # [L3: 用户 Excel]
    int8_flops=5033e12,
    num_sms=256,                     # CU count [L1: ROCm docs "256 (32 per XCD)"]
    l1_per_sm_bytes=192 * 1024,      # LDS 160KB + L1 vector 32KB per CU [L1]
    l2_total_bytes=256 * (1024**2),  # 256 MB Infinity Cache (类似 NVIDIA L2的功能) [L1: ROCm docs]
    #   注: 实际 L2 per XCD = 4 MB × 8 = 32 MB; IC 是额外的 256 MB共享 cache
    l1_bw=256 * 2.4e9 * 256,        # 256 B/cyc (doubled CDNA4) × 2.4GHz × 256 CUs [L1: C&C CDNA4]
    l2_bw=35.0e12,                   # Infinity Cache BW ~35 TB/s [EST: C&C 公式外推]
    l2_bw_near=39.0e12,              # 单 XCD 内 L2 BW (~4.9 TB/s/XCD × 8) [EST]
    clock_ghz=2.4,                   # [L1: AMD 官方 + C&C]
    l2_split=False,                  # AMD Infinity Cache 是共享结构，不是 NVIDIA 式 split
    mem_type="HBM3e",
    interconnect="XGMI",
    interconnect_bw_GBps=1075,           # XGMI 双向总带宽 ~1075 GB/s（字节，7链路×153.6 GB/s；TX＋RX）[L3: 用户 Excel]
    gpus_per_node=8,                            # AMD OAM 服务器: 8 GPU/node [L1: AMD MI355X datasheet]
    interconnect_topology="XGMI 全互联 (7 直连链路)",  # 每 GPU 7 条 XGMI 直连其余 7 GPU; full-mesh all-to-all [L1]
)

# ============================================================================
# AMD MI308X (CDNA3, 4 XCDs)
# ============================================================================
# CDNA3 架构，4 XCD compute dies
# 性能数据全部来自用户提供的 Excel/image [L3]
# 
# 注意: MI308X 性能远低于同为 CDNA3 的 MI300X (FP16 203 vs 1307 TF)
#   可能原因: 临界功耗 650W (vs MI300X 750W) 带来的低时钟配置
#   分析: FP32=26 TF, 若 clock≈1.8 GHz, 有效 CU ≈1.8e9/(26e12/128/2) ≈8 个/XCD [EST]
#   FP64:FP16:FP8 = 26:203:406 = 1:7.8:15.6 ≈ 1:8:16, 符合 CDNA3 matrix 加速比例
# 
# Cache (CDNA3 架构重用 [L1: ROCm docs + AMD CDNA3 whitepaper]):
#   LDS per CU: 64 KB  [L1: AMD CDNA3 whitepaper "LDS remain at 64KB similar to CDNA2"]
#   L1 vector cache per CU: 32 KB  [L1: AMD CDNA3 whitepaper]
#   L2 per XCD: 4 MB  [L1: C&C CDNA3: "A 4 MB L2 cache sits on the XCD"]
#   Infinity Cache (L3): ~128 MB [EST: MI300X 是 256 MB for 8 XCDs; 4 XCDs 估算 128 MB]
#     注: IC 在 IOD 上，不在 XCD 上; 实际大小不确定
# CU 数量: 有效 CU 数远低于 4×38=152 的理论值，具体无官方数据 [EST]
MI308X = GPUSpec(
    name="MI308X",
    hbm_bw=5300e9,                   # 5.3 TB/s HBM3 [L3: 用户 image]
    hbm_capacity=192 * (1024**3),    # 192 GB HBM3 [L3]
    fp16_flops=203e12,               # [L3: 用户 image]
    fp8_flops=406e12,                # [L3]
    fp4_flops=0,                     # CDNA3 不支持 FP4
    int8_flops=406e12,               # [L3]
    num_sms=48,                      # [EST: FP32 性能公式推算; 实际 CU 数量无公开数据]
    l1_per_sm_bytes=96 * 1024,       # LDS 64KB + L1 32KB per CU [L1: CDNA3 官方]
    l2_total_bytes=128 * (1024**2),  # ~128 MB Infinity Cache [EST: MI300X 256 MB / 2个 XCD内联]
    l1_bw=128 * 1.8e9 * 48,         # 128 B/cyc × 1.8 GHz估算 × 48 CUs [EST]
    l2_bw=17.0e12,                   # ~17 TB/s IC BW [EST: MI300X 34 TB/s 的一半]
    l2_bw_near=20.0e12,
    clock_ghz=1.8,                   # [EST: 容量套算推对; 无官方数据]
    l2_split=False,
    mem_type="HBM3",
    interconnect="XGMI",
    interconnect_bw_GBps=896,            # XGMI 双向总带宽 ~896 GB/s（字节，7链路×128 GB/s；TX＋RX）[EST]
    gpus_per_node=8,                            # AMD OAM 服务器: 8 GPU/node [L3]
    interconnect_topology="XGMI 全互联 (7 直连链路)",  # 7 条 XGMI 链路; full-mesh all-to-all [EST]
)

# ============================================================================
# B60 (entry Blackwell, consumer die)
# ============================================================================
# 注: 数据极少，全部为估算 [EST]
B60 = GPUSpec(
    name="B60",
    hbm_bw=1200e9,
    hbm_capacity=48 * (1024**3),
    fp16_flops=500e12,
    fp8_flops=1000e12,
    fp4_flops=2000e12,            # [EST]
    int8_flops=1000e12,
    num_sms=96,
    l1_per_sm_bytes=128 * 1024,   # [EST: consumer Blackwell die; 数据中心 B200 是 256 KB]
    l2_total_bytes=48 * (1024**2),
    l1_bw=118 * 1.5e9 * 96,
    l2_bw=5.0e12,
    l2_bw_near=6.0e12,
    clock_ghz=1.5,
    l2_split=False,
    mem_type="GDDR7",
    interconnect="PCIe Gen5",
    interconnect_bw_GBps=128,            # PCIe 5.0 ×16 双向总带宽 ~128 GB/s（字节，TX＋RX）[EST]
    gpus_per_node=8,                            # PCIe 服务器: 通常 4-8 [EST]
    interconnect_topology="PCIe 星形，无 GPU 直连",   # 无 NVLink; PCIe Gen5 host↔GPU only [EST]
)

# ============================================================================
# RTX Pro 6000 (GB202 die, 4-GPU workstation SKU per 内部 Excel)
# ============================================================================
# SMs: 188         [L2: C&C 实测 GB202 满 die; 保留]
# L2:  128 MB      [L2: C&C 实测 GB202]
# HBM: GDDR7 ~25 Gbps × 512-bit → 1597 GB/s [L3: Excel 卡型spec.xlsx "RTX Pro 6000"]
#   注: 4 卡/机, 600 W 的 workstation 变体 [L3]
# FP16 TC: 468 TF dense  [L3: Excel]
# FP8 TC: 1000 TF dense  [L3: Excel]
# FP4 TC: 2000 TF dense  [L3: Excel]
# FP32: 117 TF            [L3: Excel, 记录供参考]
# INT8: 取 = FP8 TC (Excel 标记 NA) [EST]
# 注: 原 RTXPRO6000_BLACKWELL_SERVER 条目已删除 (来源存疑, 与 xlsx 不一致)
RTX_PRO_6000 = GPUSpec(
    name="RTX_PRO_6000",
    hbm_bw=1597e9,                # [L3: Excel]
    hbm_capacity=96 * (1024**3),  # [L3: Excel 96 GB]
    fp16_flops=468e12,            # [L3: Excel FP16 Tensor Core]
    fp8_flops=1000e12,            # [L3: Excel FP8 Tensor Core]
    fp4_flops=2000e12,            # [L3: Excel FP4 Tensor Core]
    int8_flops=1000e12,           # [EST: Excel NA, 取 = FP8]
    num_sms=188,                  # [L2: GB202 满 die]
    l1_per_sm_bytes=128 * 1024,   # [EST: consumer Blackwell]
    l2_total_bytes=128 * (1024**2),  # [L2: C&C 实测 128 MB]
    l1_bw=118 * 2.0e9 * 188,     # [EST]
    l2_bw=8.7e12,                 # [L2: C&C 实测]
    l2_bw_near=10.0e12,
    clock_ghz=2.0,                # [EST]
    l2_split=False,
    mem_type="GDDR7",
    interconnect="PCIe Gen5",
    interconnect_bw_GBps=128,            # PCIe 5.0 ×16 双向总带宽 ~128 GB/s [L1]
    gpus_per_node=4,                            # [L3: Excel "单机卡数 4"]
    interconnect_topology="PCIe 星形，无 GPU 直连",   # GB202 die 无 NVLink [L1]
)

# ============================================================================
# Huawei Ascend 950PR (Atlas 350 标卡, 昇腾架构, 主要对标 RTX Pro 5000-72G)
# ============================================================================
# Ascend 950PR = 华为昇腾 950PR, Q1 2026 发布, 推理优化芯片 (Prefill & Recommendation)
# 配套加速卡: Atlas 350 标卡 (600W TDP)
# 来源:
#   [L3] 用户提供 Excel/截图 (卡型spec): FP16/FP8/FP4/显存/带宽/互联/TDP
#   [L1] TrendForce 2026/03 + Tom's Hardware — 补充字段
#
# [L3] 数据:
#   显存: 128 GB, 1600 GB/s
#   互联: PCIe 5.0 ×16
#   TDP: 600W
#   FP16 TC: 425 TF, FP8 TC: 800 TF (mxfp8), FP4 TC: 1600 TF (mxfp4)
#
# 注意:
#   1. FP8/FP4 为 MXFP (microscaling) 格式, 非标准 IEEE FP8
#   2. Da Vinci SIMD+SIMT 核数未公开, 64 为粗略估算 [EST]
#   3. Cache 层次结构与 NVIDIA 不同 (Unified Buffer), 以下为粗略等效映射 [EST]
#   4. 显存类型可能为 HiBL 1.0 (华为自研类 HBM) [L1: TrendForce]
#   5. 姊妹型号 Ascend 950DT (Decode & Training) 预计 Q4 2026, 144GB HiZQ 2.0, 4.0 TB/s
ASCEND_950PR = GPUSpec(
    name="Ascend_950PR",
    hbm_bw=1600e9,                   # 1600 GB/s [L3: 用户截图]
    hbm_capacity=128 * (1024**3),    # 128 GB [L3: 用户截图]
    fp16_flops=425e12,               # 425 TF [L3: 用户截图]
    fp8_flops=800e12,                # 800 TF mxfp8 [L3: 用户截图]
    fp4_flops=1600e12,               # 1600 TF mxfp4 [L3: 用户截图]
    int8_flops=800e12,               # [EST: ≈FP8; 华为未公开]
    num_sms=64,                      # [EST: Da Vinci SIMD+SIMT 核数未公开; 粗略估算]
    l1_per_sm_bytes=512 * 1024,      # [EST: Da Vinci Unified Buffer ~512 KB/core]
    l2_total_bytes=96 * (1024**2),   # [EST: 参考 910C ~84 MB on-chip SRAM; 950PR 工艺升级]
    l1_bw=256 * 2.0e9 * 64,         # [EST: 256 B/cyc × 2.0 GHz × 64 cores]
    l2_bw=8.0e12,                    # [EST]
    l2_bw_near=10.0e12,              # [EST]
    clock_ghz=2.0,                   # [EST: 910B3 为 1.8 GHz; SMIC N+3 工艺提升]
    l2_split=False,
    mem_type="HiBL_1.0",             # [L1: TrendForce; 华为自研类 HBM]
    interconnect="PCIe Gen5",
    interconnect_bw_GBps=128,            # PCIe 5.0 ×16 双向总带宽 ~128 GB/s [L3: 用户截图 "PCIe5.0×16"]
    gpus_per_node=8,                            # Super A860 A5 服务器: 8× Atlas 350 [L1: chinabizinsider]
    interconnect_topology="PCIe 星形，无 GPU 直连",   # PCIe 5.0 host↔NPU [L3]
)

# ============================================================================
# H800 SXM 80GB (GH100 die, Hopper, 中国出口版本)
# ============================================================================
# H100 同 die，互联带宽降低 (NVLink 降至 400 GB/s bidi)，符合出口管制
# 计算能力不变: FP16=989 TF, FP8=1978 TF (同 H100 SXM)
# 显存: 80 GB HBM3, 3350 GB/s (同 H100 SXM)
# 互联: NVLink 400 GB/s bidi (H100 SXM 是 900 GB/s bidi)
H800_SXM = GPUSpec(
    name="H800_SXM",
    hbm_bw=3350e9,                   # 3350 GB/s [L3: 用户 Excel]
    hbm_capacity=80 * (1024**3),     # 80 GB
    fp16_flops=989e12,               # 同 H100 SXM [L3]
    fp8_flops=1979e12,               # [L3: 用户 Excel]
    fp4_flops=0,                     # Hopper 无 FP4
    int8_flops=1979e12,              # [L3]
    num_sms=132,                     # GH100 同 die [L1]
    l1_per_sm_bytes=256 * 1024,
    l2_total_bytes=50 * (1024**2),
    l1_bw=128 * 1.83e9 * 132,
    l2_bw=5.5e12,
    l2_bw_near=7.0e12,
    clock_ghz=1.83,
    l2_split=True,
    mem_type="HBM3",
    interconnect="NVLink 4.0 (限制版)",
    interconnect_bw_GBps=400,            # NVLink 双向总带宽 400 GB/s（出口限制；H100 SXM 为 900 GB/s）[L3]
    gpus_per_node=8,
    interconnect_topology="NVSwitch 全互联",
)

# ============================================================================
# H20-SXM5-96GB (GH100 die, Hopper, HBM3e 96 GB, 出口限制版变种)
# ============================================================================
# H20 变种，96 GB HBM3e，带宽 4022 GB/s
# 计算能力同 H20 (出口管制限制): FP16=148 TF, FP8=296 TF
# 互联: NVLink 900 GB/s bidi (同 H100/H200 标准)
H20_96GB = GPUSpec(
    name="H20_96GB",
    hbm_bw=4100e9,                   # 4.1 TB/s HBM3e [L3: 用户修正]
    hbm_capacity=96 * (1024**3),     # 96 GB
    fp16_flops=148e12,               # H20 限制版 [L3]
    fp8_flops=296e12,
    fp4_flops=0,                     # Hopper 无 FP4
    int8_flops=296e12,
    num_sms=132,                     # GH100 同 die
    l1_per_sm_bytes=256 * 1024,
    l2_total_bytes=50 * (1024**2),
    l1_bw=128 * 1.30e9 * 132,       # [EST: 同 H20 降频]
    l2_bw=4.0e12,
    l2_bw_near=5.0e12,
    clock_ghz=1.30,                  # [EST: 同 H20]
    l2_split=True,
    mem_type="HBM3e",
    interconnect="NVLink 4.0",
    interconnect_bw_GBps=900,            # NVLink 4.0 双向总带宽 900 GB/s [L3]
    gpus_per_node=8,
    interconnect_topology="NVSwitch 全互联",
)

# ============================================================================
# GeForce RTX 4090 48GB (AD102, Ada Lovelace, GDDR6X, 48 GB 变种)
# ============================================================================
# 4090 同 die，显存翻倍至 48 GB，其余规格不变
# FP16 TC: 330.3 TF, FP8 TC: 660.6 TF (同 RTX 4090)
# 带宽: 1008 GB/s (同 RTX 4090)
RTX4090_48GB = GPUSpec(
    name="RTX4090_48GB",
    hbm_bw=1008e9,                   # 1008 GB/s GDDR6X [L3]
    hbm_capacity=48 * (1024**3),     # 48 GB (翻倍)
    fp16_flops=330e12,               # 同 RTX 4090 [L3]
    fp8_flops=661e12,                # [L3]
    fp4_flops=0,                     # Ada 无 FP4
    int8_flops=661e12,
    num_sms=128,                     # AD102 同 die
    l1_per_sm_bytes=128 * 1024,
    l2_total_bytes=72 * (1024**2),
    l1_bw=128 * 2.52e9 * 128,
    l2_bw=4.5e12,
    l2_bw_near=6.0e12,
    clock_ghz=2.52,
    l2_split=False,
    mem_type="GDDR6X",
    interconnect="PCIe Gen4",
    interconnect_bw_GBps=64,
    gpus_per_node=8,                 # [L3: 用户 Excel "8卡"]
    interconnect_topology="PCIe 星形，无 GPU 直连",
)

# ============================================================================
# PPU-ZW810 (国产 GPU, 96 GB, 8卡/节点)
# ============================================================================
# FP16 TC: 501.3 TF, INT8: 1002.7 TOPS, 无 FP8
# 显存: 96 GB, 2765 GB/s
# 互联: 450 GB/s bidi
PPU_ZW810 = GPUSpec(
    name="PPU_ZW810",
    hbm_bw=2765e9,                   # 2765 GB/s [L3: 用户 Excel]
    hbm_capacity=96 * (1024**3),     # 96 GB
    fp16_flops=501.3e12,             # [L3]
    fp8_flops=0,                     # 不支持 FP8
    fp4_flops=0,                     # 不支持 FP4
    int8_flops=1002.7e12,            # [L3]
    num_sms=64,                      # [EST: 无公开数据]
    l1_per_sm_bytes=256 * 1024,      # [EST]
    l2_total_bytes=64 * (1024**2),   # [EST]
    l1_bw=128 * 2.0e9 * 64,         # [EST]
    l2_bw=5.0e12,                    # [EST]
    l2_bw_near=6.0e12,
    clock_ghz=2.0,                   # [EST]
    l2_split=False,
    mem_type="HBM",                  # [EST: 国产 HBM]
    interconnect="专用互联",
    interconnect_bw_GBps=450,            # 双向总带宽 450 GB/s [L3]
    gpus_per_node=8,                 # [L3]
    interconnect_topology="专用互联拓扑",  # [EST]
)

# ============================================================================
# PPU-ZW810E (国产 GPU, 96 GB, 16卡/节点)
# ============================================================================
# FP16 TC: 118 TF (range 95-120), INT8: 236 TOPS, 无 FP8
# 显存: 96 GB, 2765 GB/s
# 互联: 700 GB/s bidi, 16卡/节点
PPU_ZW810E = GPUSpec(
    name="PPU_ZW810E",
    hbm_bw=2765e9,                   # 2765 GB/s [L3]
    hbm_capacity=96 * (1024**3),     # 96 GB
    fp16_flops=118e12,               # [L3: range 95-120, 取 118]
    fp8_flops=0,                     # 不支持 FP8
    fp4_flops=0,                     # 不支持 FP4
    int8_flops=236e12,               # [L3]
    num_sms=64,                      # [EST: 无公开数据]
    l1_per_sm_bytes=256 * 1024,      # [EST]
    l2_total_bytes=64 * (1024**2),   # [EST]
    l1_bw=128 * 1.5e9 * 64,         # [EST]
    l2_bw=4.0e12,                    # [EST]
    l2_bw_near=5.0e12,
    clock_ghz=1.5,                   # [EST]
    l2_split=False,
    mem_type="HBM",                  # [EST]
    interconnect="专用互联",
    interconnect_bw_GBps=700,            # 双向总带宽 700 GB/s [L3]
    gpus_per_node=16,                # [L3: 16卡/节点]
    interconnect_topology="专用互联拓扑",  # [EST]
)

# ============================================================================
# PPU-ZW610 (国产 GPU, 48 GB, 2-8卡/节点)
# ============================================================================
# FP16 TC: 419.4 TF, INT8: 838.9 TOPS, 无 FP8
# 显存: 48 GB, 1382 GB/s
# 互联: 100-400 GB/s bidi (取 400 GB/s 作为 8卡配置)
PPU_ZW610 = GPUSpec(
    name="PPU_ZW610",
    hbm_bw=1382e9,                   # 1382 GB/s [L3]
    hbm_capacity=48 * (1024**3),     # 48 GB
    fp16_flops=419.4e12,             # [L3]
    fp8_flops=0,                     # 不支持 FP8
    fp4_flops=0,                     # 不支持 FP4
    int8_flops=838.9e12,             # [L3]
    num_sms=64,                      # [EST: 无公开数据]
    l1_per_sm_bytes=256 * 1024,      # [EST]
    l2_total_bytes=48 * (1024**2),   # [EST]
    l1_bw=128 * 2.0e9 * 64,         # [EST]
    l2_bw=4.0e12,                    # [EST]
    l2_bw_near=5.0e12,
    clock_ghz=2.0,                   # [EST]
    l2_split=False,
    mem_type="HBM",                  # [EST]
    interconnect="专用互联",
    interconnect_bw_GBps=400,            # 双向总带宽 100-400 GB/s, 取 400 (8卡配置) [L3]
    gpus_per_node=8,                 # [L3: 2 or 8, 取 8 卡]
    interconnect_topology="专用互联拓扑",  # [EST]
)


# ============================================================================
# Lookup
# ============================================================================
GPU_SPECS: Dict[str, GPUSpec] = {
    # NVIDIA Data Center
    "a100_sxm": A100_SXM,
    "h100_sxm": H100_SXM,
    "h200_sxm": H200_SXM,
    "h20_141gb": H20_141GB,
    "b200_sxm": B200_SXM,
    "gb200": GB200,
    "gb300": GB300,
    # NVIDIA Ada / Consumer
    "l20": L20,
    "rtx4090": RTX4090,
    "rtx5090": RTX5090,
    "rtxpro5000": RTXPro5000,
    "b60": B60,
    "rtx_pro_6000": RTX_PRO_6000,
    # AMD
    "mi355x": MI355X,
    "mi308x": MI308X,
    # Huawei Ascend
    "ascend_950pr": ASCEND_950PR,
    # H800 (H100 出口版)
    "h800_sxm": H800_SXM,
    # H20 96GB 变种
    "h20_96gb": H20_96GB,
    # RTX 4090 48GB 变种
    "rtx4090_48gb": RTX4090_48GB,
    # 国产 GPU
    "ppu_zw810": PPU_ZW810,
    "ppu_zw810e": PPU_ZW810E,
    "ppu_zw610": PPU_ZW610,
}


def get_gpu_spec(name: str) -> GPUSpec:
    key = name.lower().replace("-", "_").replace(" ", "_")
    if key in GPU_SPECS:
        return GPU_SPECS[key]
    for k, v in GPU_SPECS.items():
        if k in key or key in k:
            return v
    raise ValueError(f"Unknown GPU: {name}. Available: {list(GPU_SPECS.keys())}")
