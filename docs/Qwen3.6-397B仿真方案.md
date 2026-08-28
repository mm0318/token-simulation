# Qwen3.6-397B 仿真方案

> **文档版本**: v1.0  
> **创建时间**: 2026-05-07  
> **状态**: 待审批

---

## 📋 一、模型概况

### 1.1 基本信息

| 配置项 | Qwen3.6-397B | Qwen3.5-397B-A17B | 差异 |
|--------|--------------|-------------------|------|
| **架构** | Qwen3_5MoeForConditionalGeneration | Qwen3_5MoeForConditionalGeneration | ✅ 相同 |
| **总参数** | 397B | 397B | ✅ 相同 |
| **激活参数** | ~17B (10/512 专家) | ~17B (10/512 专家) | ✅ 相同 |
| **隐藏层数** | 60 | 60 | ✅ 相同 |
| **隐藏维度** | 4096 | 4096 | ✅ 相同 |
| **专家数量** | 512 | 512 | ✅ 相同 |
| **Top-K** | 10 | 10 | ✅ 相同 |
| **最大位置编码** | **65,536** | 262,144 | ⚠️ **不同** (4x 缩小) |
| **MoE 中间维度** | 1024 | 1024 | ✅ 相同 |
| **共享专家中间维度** | 1024 | 1024 | ✅ 相同 |

### 1.2 核心架构特征

```
Qwen3.6-397B 架构:
├─ Hybrid MoE (512 专家, Top-10)
│  └─ 激活率: 10/512 = 1.95%
│  └─ 激活参数: ~17B
│
├─ Linear Attention (GDN) - 48 层 (80%)
│  └─ linear_num_key_heads: 16
│  └─ linear_num_value_heads: 64
│  └─ linear_conv_kernel_dim: 4
│
└─ Full Attention - 12 层 (20%)
   └─ 每 4 层出现一次 (layer_types[3,7,11,...,59])
```

### 1.3 量化配置

```json
{
  "quantization_config": {
    "activation_scheme": "dynamic",
    "fmt": "e4m3",
    "quant_method": "fp8",
    "modules_to_not_convert": [...]  // 视觉模块不量化
  }
}
```

**说明**: 
- 文本部分使用 FP8 (e4m3) 量化
- 视觉编码器 (27 层 ViT) 不量化
- 仿真时应使用 `--quant best` 自动选择

---

## 🎯 二、仿真目标

### 2.1 主要目标

1. **Prefill 性能评估**
   - 测量不同 ISL (4k/32k/64k) 下的吞吐量
   - 分析 Linear Attention 在长序列下的优势
   - 评估 60 层 Hybrid MoE 的计算效率

2. **Decode 性能评估**
   - 测量不同 ISL 下的并发吞吐 (tok/s/gpu)
   - 分析 512 专家 MoE 的稀疏性影响
   - 评估 FP8 量化在 decode 阶段的稳定性

3. **硬件对比**
   - H20 (baseline, 141GB HBM3e)
   - B300 SXM (NVFP4 支持, 288GB HBM3e)
   - 可选: H100 SXM, H200 SXM

### 2.2 关键指标

| 指标 | Prefill | Decode |
|------|---------|--------|
| **主要指标** | tok/s/gpu, TTFT | tok/s/gpu, TPOT |
| **辅助指标** | MFU, MBU | MFU, MBU, Batch Size |
| **约束条件** | TTFT < 5s (SLO) | TPOT < 50ms (SLO) |
| **显存监控** | 峰值显存 < 显存容量 | KV Cache 显存占用 |

---

## 🔧 三、仿真配置

### 3.1 模型配置文件

**需要创建的文件**:
```
token-simulation/src/aiconfigurator/model_configs/
├── Qwen--Qwen3.6-397B_config.json          (BF16 版)
└── Qwen--Qwen3.6-397B-FP8_config.json      (FP8 量化版，可选)
```

**配置来源**: 
- 直接使用 `/Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/results/qwen3.6-397B.json`
- 需要清理 `quantization_config` 字段 (根据记忆中的经验)

### 3.2 白名单注册

**需要修改的文件**: `token-simulation/src/aiconfigurator/sdk/common.py`

```python
DefaultHFModels = {
    # ... 现有模型 ...
    "Qwen/Qwen3.6-397B",  # ← 新增
}
```

### 3.3 仿真参数

#### Prefill 配置

```bash
--system h20 b300_sxm                          # GPU 平台
--model Qwen/Qwen3.6-397B                      # 模型 ID
--best-parallel                                # 自动最优并行
--wordy                                        # 详细输出
--quant best                                   # 自动量化选择
--db-mode sol empirical                        # SOL + EMPIRICAL 双模式
--ttft-slo 5                                   # TTFT < 5s
--isl 4000 32000 64000                        # 3 档输入序列长度
--report results/llm-prefill-Qwen3.6-397B.md  # 输出报告
```

#### Decode 配置

```bash
--system h20 b300_sxm                          # GPU 平台
--model Qwen/Qwen3.6-397B                      # 模型 ID
--best-parallel                                # 自动最优并行
--wordy                                        # 详细输出
--quant best                                   # 自动量化选择
--db-mode sol empirical                        # SOL + EMPIRICAL 双模式
--tpot-slo 50                                  # TPOT < 50ms
--isl 4000 32000 64000                        # 3 档输入序列长度
--osl 200                                      # 固定输出序列长度
--report results/llm-decode-Qwen3.6-397B.md   # 输出报告
```

---

## ⚠️ 四、需要额外确认的信息

### 4.1 必需信息 (阻塞项)

| # | 信息 | 来源 | 状态 | 影响 |
|---|------|------|------|------|
| 1 | **模型 ID 确认** | 私有模型 | ❓ 待确认 | 决定 `--model` 参数 |
| 2 | **配置文件完整性** | qwen3.6-397B.json | ✅ 已获取 | 可创建本地配置 |
| 3 | **quantization_config 清理** | 经验记忆 | ⚠️ 需处理 | 可能导致加载失败 |
| 4 | **ModelScope/HF 可访问性** | 私有仓库 | ❓ 待确认 | 决定是否走本地加载 |

### 4.2 推荐信息 (优化项)

| # | 信息 | 用途 | 优先级 |
|---|------|------|--------|
| 5 | **实测 kernel 数据** | 校准 EMPIRICAL 模式 | P1 |
| 6 | **显存占用实测** | 验证显存估算准确性 | P1 |
| 7 | **MoE 通信开销** | 验证 All-to-All 建模 | P2 |
| 8 | **Linear Attention 实测** | 验证 GDN 算子延迟 | P2 |

### 4.3 可选信息 (增强项)

| # | 信息 | 用途 | 优先级 |
|---|------|------|--------|
| 9 | **视觉编码器配置** | 多模态仿真 (如需) | P3 |
| 10 | **MTP (Multi-Token Prediction)** | 高级特性仿真 | P3 |
| 11 | **3D RoPE 视频场景** | 视频理解仿真 | P3 |

---

## 📐 五、仿真实施细节

### 5.1 步骤 1: 创建模型配置文件

**操作**:
```bash
# 1. 复制并清理配置文件
cd /Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation
cp results/qwen3.6-397B.json \
   src/aiconfigurator/model_configs/Qwen--Qwen3.6-397B_config.json

# 2. 清理 quantization_config (避免冲突)
python3 << 'PYEOF'
import json

config_path = "src/aiconfigurator/model_configs/Qwen--Qwen3.6-397B_config.json"
with open(config_path, 'r') as f:
    config = json.load(f)

# 清理 quantization_config
if "quantization_config" in config:
    del config["quantization_config"]
    print("✅ 已清理 quantization_config")

# 保存清理后的配置
with open(config_path, 'w') as f:
    json.dump(config, f, indent=4, ensure_ascii=False)

print(f"✅ 配置文件已保存: {config_path}")
PYEOF
```

### 5.2 步骤 2: 注册到白名单

**操作**:
```bash
# 编辑 common.py，添加模型 ID
python3 << 'PYEOF'
import re

common_path = "src/aiconfigurator/sdk/common.py"
with open(common_path, 'r') as f:
    content = f.read()

# 查找 DefaultHFModels 集合
pattern = r'(DefaultHFModels\s*=\s*\{[^}]*"Qwen/Qwen3\.5-397B-A17B",)'
replacement = r'\1\n    "Qwen/Qwen3.6-397B",'

new_content = re.sub(pattern, replacement, content)

with open(common_path, 'w') as f:
    f.write(new_content)

print("✅ 已将 Qwen/Qwen3.6-397B 添加到 DefaultHFModels 白名单")
PYEOF
```

### 5.3 步骤 3: 验证配置加载

**测试命令**:
```bash
python3 << 'PYEOF'
from aiconfigurator.sdk.utils import get_model_info
from aiconfigurator.sdk.common import DefaultHFModels

# 1. 检查白名单
model_id = "Qwen/Qwen3.6-397B"
assert model_id in DefaultHFModels, f"❌ {model_id} 不在白名单中"
print(f"✅ {model_id} 已在白名单中")

# 2. 尝试加载配置
try:
    model_info = get_model_info(model_id)
    print(f"✅ 配置加载成功:")
    print(f"   - 架构: {model_info.architecture}")
    print(f"   - 层数: {model_info.num_hidden_layers}")
    print(f"   - 专家: {model_info.num_experts}")
    print(f"   - Top-K: {model_info.topk}")
    print(f"   - 隐藏维度: {model_info.hidden_size}")
except Exception as e:
    print(f"❌ 配置加载失败: {e}")
    raise
PYEOF
```

### 5.4 步骤 4: 运行 Prefill 仿真

**完整命令**:
```bash
cd /Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation

python3 -m tools.prefill_breakdown.analyze \
  --system h20 b300_sxm \
  --model Qwen/Qwen3.6-397B \
  --best-parallel --wordy --quant best \
  --db-mode sol empirical \
  --ttft-slo 5 \
  --isl 4000 32000 64000 \
  --report results/llm-prefill-Qwen3.6-397B.md \
  2>&1 | tee logs/prefill-qwen3.6-397b.log
```

**预期输出**:
```
Wrote results/llm-prefill-Qwen3.6-397B.md  (XXX bytes)
```

**验证要点**:
- [ ] 无 "config.json not found" 错误
- [ ] 无 "quantization_config" 冲突警告
- [ ] 紧凑汇总表包含 2 GPU × 2 模式 × 3 ISL = 12 行数据
- [ ] MFU 在合理范围 (Prefill: 60-95%)

### 5.5 步骤 5: 运行 Decode 仿真

**完整命令**:
```bash
cd /Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation

python3 -m tools.decode_breakdown.analyze \
  --system h20 b300_sxm \
  --model Qwen/Qwen3.6-397B \
  --best-parallel --wordy --quant best \
  --db-mode sol empirical \
  --tpot-slo 50 \
  --isl 4000 32000 64000 \
  --osl 200 \
  --report results/llm-decode-Qwen3.6-397B.md \
  2>&1 | tee logs/decode-qwen3.6-397b.log
```

**预期输出**:
```
Wrote results/llm-decode-Qwen3.6-397B.md  (XXX bytes)
```

**验证要点**:
- [ ] 无 OOM 错误
- [ ] 紧凑汇总表包含 12 行数据
- [ ] Batch Size 在合理范围 (Decode: 50-2000)
- [ ] MFU 在合理范围 (Decode: 20-60%)

### 5.6 步骤 6: 生成分析报告

**后处理命令**:
```bash
# 提取紧凑汇总表
cd /Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/results

# Prefill 汇总
sed -n '/^# 紧凑汇总/,/^# /p' llm-prefill-Qwen3.6-397B.md > prefill-summary.md

# Decode 汇总
sed -n '/^# 紧凑汇总/,/^# /p' llm-decode-Qwen3.6-397B.md > decode-summary.md

# 生成对比报告 (可选)
python3 << 'PYEOF'
# 这里可以编写脚本生成 Markdown 对比报告
print("✅ 分析报告生成完成")
PYEOF
```

---

## 📊 六、预期结果与基准对比

### 6.1 与 Qwen3.5-397B-A17B 对比

基于已知的 Qwen3.5-397B 仿真结果，预期 Qwen3.6-397B 性能：

| 指标 | Qwen3.5-397B (预期) | Qwen3.6-397B (预期) | 差异原因 |
|------|---------------------|---------------------|----------|
| **架构** | 相同 | 相同 | 无差异 |
| **Prefill MFU** | 80-90% | 80-90% | 相同架构 |
| **Decode MFU** | 20-40% | 20-40% | 相同架构 |
| **ISL 支持** | 262K | **64K** | ⚠️ 位置编码缩小 |
| **长序列性能** | 优秀 | 优秀 | 64K 内无差异 |

### 6.2 与 Qwen3.5-35B-A3B 对比

| 指标 | Qwen3.5-35B-A3B | Qwen3.6-397B | 差异 |
|------|-----------------|--------------|------|
| **激活参数** | 3B | 17B | 5.67x 更大 |
| **Prefill tok/s** | 41K (H20) | ~8-10K (预估) | 4-5x 慢 |
| **Decode tok/s** | 17K (H20) | ~3-5K (预估) | 3-5x 慢 |
| **专家数** | 256 | 512 | 2x |
| **Top-K** | 8 | 10 | 1.25x |

---

## ⚡ 七、关键技术挑战与解决方案

### 7.1 挑战 1: 私有模型无法从 HuggingFace 下载

**问题**: `Qwen/Qwen3.6-397B` 可能不在公开 HuggingFace

**解决方案**:
```python
# 仿真器会优先从本地 model_configs/ 加载
# 只要满足:
# 1. 配置文件在 model_configs/Qwen--Qwen3.6-397B_config.json
# 2. 模型 ID 在 DefaultHFModels 白名单中
# 就不会走远程下载
```

### 7.2 挑战 2: quantization_config 冲突

**问题**: 原配置包含视觉模块的量化豁免列表，可能导致冲突

**解决方案**:
```python
# 在创建配置文件时删除 quantization_config
# 仿真器会自动选择最优量化模式 (--quant best)
if "quantization_config" in config:
    del config["quantization_config"]
```

### 7.3 挑战 3: 60 层 Hybrid MoE 的仿真精度

**问题**: 60 层 × (48 Linear + 12 Full) × 512 专家，计算图复杂

**解决方案**:
- 使用 `--wordy` 输出详细 breakdown
- 验证每层算子类型正确 (LinearAttention vs FullAttention)
- 检查 MoE 通信开销是否合理 (All-to-All with EP=8)

### 7.4 挑战 4: 最大位置编码 64K 的限制

**问题**: ISL=64k 刚好在边界，可能触发位置编码外推

**解决方案**:
- 当前配置 ISL 最大 64k，正好在限制内
- 如需测试更长序列，需调整 rope_parameters
- 仿真器应能正确处理边界情况

---

## 📁 八、输出文件清单

### 8.1 核心输出

| 文件 | 大小 (预期) | 内容 |
|------|-------------|------|
| `results/llm-prefill-Qwen3.6-397B.md` | 200-500K | Prefill 完整报告 |
| `results/llm-decode-Qwen3.6-397B.md` | 200-500K | Decode 完整报告 |
| `results/Qwen3.6-397B仿真报告.md` | 10-20K | 对比分析报告 |
| `results/Qwen3.6-397B快速参考.md` | 5-10K | 快速参考卡片 |

### 8.2 日志文件

| 文件 | 内容 |
|------|------|
| `logs/prefill-qwen3.6-397b.log` | Prefill 仿真日志 |
| `logs/decode-qwen3.6-397b.log` | Decode 仿真日志 |

### 8.3 配置文件

| 文件 | 用途 |
|------|------|
| `model_configs/Qwen--Qwen3.6-397B_config.json` | 模型结构配置 |
| `sdk/common.py` (修改) | 白名单注册 |

---

## ⏱️ 九、时间估算

| 步骤 | 耗时 | 备注 |
|------|------|------|
| **1. 配置文件准备** | 5 分钟 | 复制 + 清理 |
| **2. 白名单注册** | 2 分钟 | 修改 common.py |
| **3. 配置加载验证** | 3 分钟 | 冒烟测试 |
| **4. Prefill 仿真** | 10-20 分钟 | 2 GPU × 2 模式 × 3 ISL |
| **5. Decode 仿真** | 10-20 分钟 | 2 GPU × 2 模式 × 3 ISL |
| **6. 报告生成** | 10 分钟 | 后处理 + 对比分析 |
| **总计** | **40-70 分钟** | 首次执行 |

---

## ✅ 十、验收标准

### 10.1 功能验收

- [ ] 配置文件正确加载，无报错
- [ ] Prefill 仿真完成，生成紧凑汇总表 (12 行)
- [ ] Decode 仿真完成，生成紧凑汇总表 (12 行)
- [ ] MFU/MBU 在合理范围
- [ ] Batch Size 符合预期 (Prefill: 1-100, Decode: 50-2000)

### 10.2 精度验收

- [ ] Prefill MFU: 60-95% (SOL), 40-70% (EMPIRICAL)
- [ ] Decode MFU: 20-60% (SOL), 15-45% (EMPIRICAL)
- [ ] MBU: 接近 100% (Memory-Bound 场景)
- [ ] 显存估算: 误差 < 10% (如有实测数据对比)

### 10.3 性能验收

- [ ] Prefill 吞吐量 (H20, ISL=4k): > 5,000 tok/s/gpu
- [ ] Decode 吞吐量 (H20, ISL=4k): > 2,000 tok/s/gpu
- [ ] B300 vs H20 加速比: > 3x (Prefill), > 2x (Decode)

---

## 🚨 十一、风险与应对

### 11.1 高风险

| 风险 | 概率 | 影响 | 应对 |
|------|------|------|------|
| **配置文件加载失败** | 中 | 高 | 检查白名单 + 文件路径 |
| **quantization_config 冲突** | 高 | 中 | 提前清理该字段 |
| **OOM (显存不足)** | 低 | 高 | 降低 Batch Size 或 ISL |

### 11.2 中风险

| 风险 | 概率 | 影响 | 应对 |
|------|------|------|------|
| **MFU 异常低 (< 20%)** | 中 | 中 | 检查算子建模是否正确 |
| **仿真时间过长 (> 30min)** | 低 | 低 | 减少 GPU 数量或 ISL 档位 |
| **报告格式错误** | 低 | 低 | 检查 Markdown 生成逻辑 |

---

## 📝 十二、后续扩展

### 12.1 可选仿真场景

1. **更多 GPU 平台**
   ```bash
   --system h20 b300_sxm h100_sxm h200_sxm mi355x
   ```

2. **更长序列**
   ```bash
   --isl 4000 16000 32000 64000 128000
   ```

3. **不同 OSL**
   ```bash
   --osl 128 200 512 1024
   ```

4. **量化模式对比**
   ```bash
   # 分别测试 FP8 和 NVFP4
   --quant fp8
   --quant nvfp4  # 仅 B300 支持
   ```

### 12.2 多模态仿真 (如需)

Qwen3.6-397B 支持视觉编码器，可进行:
- 图像理解仿真 (Image Token)
- 视频理解仿真 (Video Token, temporal_patch_size=2)
- 多模态混合序列仿真

---

## 📞 十三、联系方式

**方案制定**: AI Assistant  
**审批人**: [待填写]  
**执行人**: [待填写]  
**预计开始时间**: [待填写]

---

*方案版本: v1.0*  
*最后更新: 2026-05-07 20:45 CST*
