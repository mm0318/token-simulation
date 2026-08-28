# Kimi K2.5/K2.6 模型支持方案设计

## 📋 现状分析

### ✅ 已支持部分

当前 aiconfigurator **已经实现了 KimiK25 的基础架构支持**：

| 组件 | 状态 | 说明 |
|------|------|------|
| **模型家族** | ✅ 已注册 | `KIMIK25` 在 `ModelFamily` 中 |
| **架构映射** | ✅ 已完成 | `KimiK25ForConditionalGeneration → KIMIK25` |
| **MLA 注意力** | ✅ 已实现 | 复用 DeepSeek 的 MLA KV cache 计算逻辑 |
| **后端支持** | ✅ 已实现 | SGLang、TRT-LLM 后端均包含 KIMIK25 分支 |
| **MoE 通信** | ✅ 已实现 | DeepEP/WideEP 路径已包含 KIMIK25 |

### ❌ 缺失部分

| 组件 | 状态 | 问题 |
|------|------|------|
| **DefaultHFModels** | ❌ 未注册 | 没有默认的 HuggingFace 模型路径 |
| **模型配置文件** | ❌ 缺失 | `model_configs/` 目录无 Kimi 配置 |
| **K2.6 支持** | ❌ 完全缺失 | 仅支持 K2.5，无 K2.6 相关代码 |
| **性能数据** | ❌ 未采集 | 无实测性能数据用于 EMPIRICAL 模式 |

---

## 🎯 Kimi K2.5/K2.6 技术架构

### Kimi K2.5 架构参数（基于公开资料）

| 参数 | 值 | 说明 |
|------|-----|------|
| **总参数** | 1T (1万亿) | MoE 架构 |
| **激活参数** | 32B | 每 token 激活 |
| **架构类型** | MoE + MLA | 混合专家 + 多头潜在注意力 |
| **专家数** | 384 | 推测（类似 DeepSeek-V3） |
| **Top-K** | 8 | 每 token 激活专家数 |
| **层数** | ~60-80 | 推测 |
| **Hidden Size** | ~6144 | 推测 |
| **上下文长度** | 256K | 超长上下文 |
| **注意力** | MLA | Multi-Latent Attention |
| **KV Cache** | 压缩 | MLA 低秩压缩 |
| **多模态** | ✅ | MoonViT 视觉编码器 |

### Kimi K2.6 架构（2026-04-20 发布）

| 参数 | 值 | 说明 |
|------|-----|------|
| **架构** | 原生多模态智能体 | Natively Multimodal Agent |
| **增强能力** | 长周期编程、代码驱动设计 | Agent 性能提升 |
| **基础模型** | 基于 K2.5 | 增量训练 |
| **开源状态** | ✅ 已开源 | 可获取配置 |

---

## 📐 支持方案设计

### Phase 1: 基础配置支持（1-2 天）

#### 1.1 添加 HuggingFace 模型路径

**文件**: `src/aiconfigurator/sdk/common.py`

```python
# 在 DefaultHFModels 中添加（约第 431 行后）
# Kimi Models
"moonshotai/Kimi-K2-Instruct",          # Kimi K2 Base
"moonshotai/Kimi-K2.5-Instruct",        # Kimi K2.5
"moonshotai/Kimi-K2.5-Base",            # Kimi K2.5 Base
"moonshotai/Kimi-K2.6-Instruct",        # Kimi K2.6 (新)
"moonshotai/Kimi-K2.6-Base",            # Kimi K2.6 Base (新)
```

#### 1.2 添加架构映射（如果需要）

**文件**: `src/aiconfigurator/sdk/common.py`

检查 `ARCHITECTURE_TO_MODEL_FAMILY` 是否需要添加：

```python
# 如果 K2.6 使用不同的架构名
"KimiK26ForConditionalGeneration": "KIMIK25",  # 复用 KIMIK25 家族
```

**注意**: 如果 K2.6 架构与 K2.5 相同，则无需修改。

#### 1.3 创建模型配置文件

需要从 HuggingFace 下载或手动创建：

```bash
# 下载配置
python3 << 'PYEOF'
from transformers import AutoConfig
import json
from pathlib import Path

models = [
    "moonshotai/Kimi-K2.5-Instruct",
    "moonshotai/Kimi-K2.6-Instruct",
]

config_dir = Path("src/aiconfigurator/model_configs")

for model_name in models:
    print(f"下载 {model_name} 配置...")
    try:
        config = AutoConfig.from_pretrained(model_name, trust_remote_code=True)
        
        # 保存配置
        safe_name = model_name.replace("/", "--")
        config_path = config_dir / f"{safe_name}_config.json"
        
        config_dict = config.to_dict()
        with open(config_path, 'w') as f:
            json.dump(config_dict, f, indent=2, ensure_ascii=False)
        
        print(f"  ✅ 已保存: {config_path}")
        
        # 打印关键参数
        print(f"  架构: {config.architectures}")
        print(f"  层数: {getattr(config, 'num_hidden_layers', 'N/A')}")
        print(f"  Hidden: {getattr(config, 'hidden_size', 'N/A')}")
        print(f"  专家数: {getattr(config, 'num_experts', 'N/A')}")
        print(f"  Top-K: {getattr(config, 'num_experts_per_tok', 'N/A')}")
        
    except Exception as e:
        print(f"  ❌ 失败: {e}")

PYEOF
```

**预期生成的文件**:
- `moonshotai--Kimi-K2.5-Instruct_config.json`
- `moonshotai--Kimi-K2.6-Instruct_config.json`

#### 1.4 多模态配置处理

Kimi K2.5/K2.6 是**多模态模型**（支持视觉），需要配置文本配置提取：

**文件**: `src/aiconfigurator/sdk/common.py`

```python
MULTIMODAL_TEXT_CONFIG_KEY = {
    # ... 现有配置 ...
    "KimiK25ForConditionalGeneration": "text_config",  # ✅ 已存在
    "KimiK26ForConditionalGeneration": "text_config",  # ← 新增（如果需要）
}
```

---

### Phase 2: 算子仿真建模（3-5 天）

#### 2.1 MLA 注意力仿真（已有基础）

**现状**: KimiK25 已复用 DeepSeek 的 MLA 实现

**关键代码位置**: `src/aiconfigurator/sdk/models.py` 第 628 行

```python
def get_kvcache_elements_per_token(self) -> int:
    """KV cache size per token (per GPU) summed over all layers, in elements."""
    if self.model_family in ("DEEPSEEK", "DEEPSEEKV32", "KIMIK25"):
        # MLA 模型的 KV cache 是共享的，不按 attention TP 分片
        kv_lora_rank, qk_rope_head_dim = 0, 0
        if isinstance(self.extra_params, dict):
            kv_lora_rank = self.extra_params.get("kv_lora_rank") or 0
            qk_rope_head_dim = self.extra_params.get("qk_rope_head_dim") or 0
        if kv_lora_rank == 0:
            kv_lora_rank = 512  # 默认值
        if qk_rope_head_dim == 0:
            qk_rope_head_dim = 64  # 默认值
        return self._num_layers * (kv_lora_rank + qk_rope_head_dim)
```

**需要验证**:
- [ ] Kimi K2.5 的 `kv_lora_rank` 实际值（可能不同于 DeepSeek 的 512）
- [ ] Kimi K2.5 的 `qk_rope_head_dim` 实际值
- [ ] Kimi K2.6 是否使用相同的 MLA 配置

**验证方法**:
```python
# 从配置文件中提取
import json
with open("moonshotai--Kimi-K2.5-Instruct_config.json") as f:
    config = json.load(f)
    print("kv_lora_rank:", config.get("kv_lora_rank"))
    print("qk_rope_head_dim:", config.get("qk_rope_head_dim"))
    print("qk_nope_head_dim:", config.get("qk_nope_head_dim"))
```

#### 2.2 MoE 专家路由仿真

**现状**: 已实现（复用 DeepSeek 路径）

**关键参数需要确认**:
- [ ] 专家数 (num_experts): 384? 256?
- [ ] Top-K (num_experts_per_tok): 8?
- [ ] MoE 中间层大小 (moe_inter_size)
- [ ] 专家负载均衡策略

**仿真公式**（已有）:
```python
# MoE 计算延迟
moe_compute_ms = (
    2 * batch_size * seq_len * hidden_size * moe_inter_size * topk / 
    (peak_tflops * efficiency)
)

# MoE 通信延迟（DeepEP）
moe_comm_ms = query_moe_alltoall_normal(msg_size, ep_degree, quant_mode)
```

#### 2.3 MoonViT 视觉编码器仿真（**新增**）

**这是 Kimi K2.5/K2.6 特有的算子！**

MoonViT 是 Kimi 的视觉编码器，类似于 CLIP/ViT，但针对多模态 Agent 优化。

**需要实现的算子**:

1. **ViT Patch Embedding**
   ```python
   # Conv2d: (C, P*P) → D
   # P = patch size (通常 14 或 16)
   # C = 3 (RGB)
   # D = vision hidden size
   
   flops = 2 * C * P * P * D * (H/P) * (W/P)
   ```

2. **Vision Transformer Layers**
   ```python
   # 标准 ViT block:
   # - Multi-Head Self-Attention (MHSA)
   # - MLP (FFN)
   
   # MHSA FLOPs
   mhsa_flops = 2 * N * (
       D * D * 3 +  # Q, K, V projection
       D * D +      # Attention scores
       D * D        # Output projection
   )
   
   # MLP FLOPs
   mlp_flops = 2 * N * D * (4*D) * 2  # D→4D→D
   ```

3. **Vision-Language Projection**
   ```python
   # 将 visual tokens 映射到 LLM 的 embedding space
   # Linear: vision_hidden → llm_hidden
   
   flops = 2 * N_vision_tokens * vision_hidden * llm_hidden
   ```

**实现位置**: 创建新文件 `src/aiconfigurator/sdk/kimi.py`

```python
"""Kimi K2.5/K2.6 specific model implementations."""

from dataclasses import dataclass
from typing import Optional
from .models import BaseModel


class KimiK25Model(BaseModel):
    """Kimi K2.5 multimodal MoE model with MLA + MoonViT."""
    
    def __init__(
        self,
        topk: int,
        num_experts: int,
        moe_inter_size: int,
        # MoonViT 参数
        vision_hidden_size: int = 1024,
        vision_num_layers: int = 24,
        vision_num_heads: int = 16,
        patch_size: int = 14,
        image_size: int = 448,
        *args
    ) -> None:
        super().__init__(topk, num_experts, moe_inter_size, *args)
        
        # MoonViT 参数
        self.vision_hidden_size = vision_hidden_size
        self.vision_num_layers = vision_num_layers
        self.vision_num_heads = vision_num_heads
        self.patch_size = patch_size
        self.image_size = image_size
        
        # 计算 visual tokens 数量
        num_patches = (image_size // patch_size) ** 2
        self.num_visual_tokens = num_patches
    
    def estimate_vision_encoder_flops(self, num_images: int = 1) -> float:
        """估算 MoonViT 的 FLOPs。"""
        # Patch embedding
        patch_embed_flops = (
            2 * 3 * self.patch_size ** 2 * self.vision_hidden_size * 
            (self.image_size // self.patch_size) ** 2
        )
        
        # ViT layers
        N = self.num_visual_tokens
        D = self.vision_hidden_size
        per_layer_flops = 2 * N * (3 * D * D + D * D + D * D) + 2 * N * D * (4*D) * 2
        
        vision_flops = patch_embed_flops + per_layer_flops * self.vision_num_layers
        
        return vision_flops * num_images
    
    def estimate_vision_projection_flops(self) -> float:
        """估算 vision-language projection 的 FLOPs。"""
        return 2 * self.num_visual_tokens * self.vision_hidden_size * self._hidden_size
```

**集成到模型工厂**:

**文件**: `src/aiconfigurator/sdk/models.py`

```python
def create_model(architecture: str, model_config, backend_name: str) -> BaseModel:
    # ... 现有代码 ...
    
    elif architecture == "KimiK25ForConditionalGeneration":
        # 从配置中提取 MoonViT 参数
        vision_config = hf_config.get("vision_config", {})
        return KimiK25Model(
            topk=topk,
            num_experts=num_experts,
            moe_inter_size=moe_inter_size,
            vision_hidden_size=vision_config.get("hidden_size", 1024),
            vision_num_layers=vision_config.get("num_hidden_layers", 24),
            vision_num_heads=vision_config.get("num_attention_heads", 16),
            patch_size=vision_config.get("patch_size", 14),
            image_size=vision_config.get("image_size", 448),
            **model_kwargs
        )
```

#### 2.4 长上下文仿真（256K）

**挑战**: 256K 上下文的 KV cache 非常大

**优化策略**:
1. **MLA 压缩**: 已实现（低秩 KV）
2. **滑动窗口**: 可能使用（需确认）
3. **分层注意力**: 可能使用（需确认）

**显存估算**:
```python
# 对于 256K 上下文
seq_len = 256 * 1024  # 262144

# MLA KV cache（压缩后）
kv_lora_rank = 512
qk_rope_head_dim = 64
kv_elements_per_token = num_layers * (kv_lora_rank + qk_rope_head_dim)

# 假设 num_layers=60, FP8 量化
kv_cache_bytes = (
    seq_len * kv_elements_per_token * 
    kvcache_quant_mode.value.memory  # FP8 = 1 byte
)
# ≈ 262144 * 60 * 576 * 1 = 9.0 GB per sequence
```

---

### Phase 3: 性能数据采集（2-3 天）

#### 3.1 实测数据采集

**目标**: 为 EMPIRICAL 模式采集性能数据

**测试矩阵**:

| GPU | 量化 | Batch Size | ISL | 指标 |
|-----|------|------------|-----|------|
| H20 | FP8 | 1, 8, 32 | 1K, 4K, 8K | TPOT, tok/s, MFU |
| H20 | NVFP4 | 1, 8, 32 | 1K, 4K, 8K | TPOT, tok/s, MFU |
| H100 | FP8 | 1, 8, 32 | 1K, 4K, 8K | TPOT, tok/s, MFU |

**执行命令**:
```bash
# 单卡测试
python3 -m tools.decode_breakdown.analyze \
    --system h20 \
    --model moonshotai/Kimi-K2.5-Instruct \
    --best-parallel \
    --quant fp8 \
    --db-mode sol \
    --isl 4000 \
    --batch-size 32

# 多卡测试（MoE EP）
python3 -m tools.decode_breakdown.analyze \
    --system h20 \
    --model moonshotai/Kimi-K2.5-Instruct \
    --tp 1 --dp 1 --ep 8 \
    --quant fp8 \
    --db-mode sol \
    --isl 4000 \
    --batch-size 32
```

#### 3.2 视觉编码器性能测试

**需要单独测试 MoonViT**:

```python
# 测试不同图像数量的延迟
for num_images in [1, 4, 16, 64]:
    result = kimi_model.simulate(
        batch_size=1,
        input_len=4000,
        output_len=200,
        num_images=num_images
    )
    print(f"Images: {num_images}, Latency: {result.total_ms:.1f}ms")
```

---

### Phase 4: K2.6 特殊支持（2-3 天）

#### 4.1 K2.6 vs K2.5 差异分析

**需要确认的差异**:
- [ ] 架构是否相同？（可能只是权重更新）
- [ ] 是否有新的算子？（Agent 相关）
- [ ] 上下文长度是否增加？
- [ ] 多模态能力是否增强？（支持视频？）

**如果架构相同**:
- 直接复用 K2.5 的配置和仿真逻辑
- 仅需添加新的模型路径和配置文件

**如果有新算子**:
- 参考 Phase 2 的流程实现新算子仿真

#### 4.2 Agent 模式仿真（如果 K2.6 支持）

K2.6 强调 Agent 能力，可能需要仿真：
- **Tool Calling**: 工具调用延迟
- **Code Execution**: 代码执行循环
- **Multi-turn Dialog**: 多轮对话累积延迟

**仿真策略**:
```python
def estimate_agent_mode_latency(
    num_tool_calls: int,
    avg_code_exec_time: float,
    num_turns: int
) -> float:
    """估算 Agent 模式的端到端延迟。"""
    # LLM 推理延迟
    llm_latency = estimate_llm_latency()
    
    # 工具调用延迟
    tool_latency = num_tool_calls * avg_tool_call_time
    
    # 代码执行延迟
    code_latency = num_tool_calls * avg_code_exec_time
    
    # 多轮对话
    total_latency = llm_latency * num_turns + tool_latency + code_latency
    
    return total_latency
```

---

### Phase 5: 测试与验证（1-2 天）

#### 5.1 单元测试

```python
# tests/test_kimi_support.py
import pytest
from aiconfigurator.sdk.models import create_model
from aiconfigurator.sdk.common import DefaultHFModels

def test_kimi_k25_registered():
    """测试 Kimi K2.5 是否已注册。"""
    assert "moonshotai/Kimi-K2.5-Instruct" in DefaultHFModels

def test_kimi_k26_registered():
    """测试 Kimi K2.6 是否已注册。"""
    assert "moonshotai/Kimi-K2.6-Instruct" in DefaultHFModels

def test_kimi_model_creation():
    """测试 Kimi 模型创建。"""
    model = create_model(
        "KimiK25ForConditionalGeneration",
        model_config,
        "sglang"
    )
    assert model is not None
    assert model.model_family == "KIMIK25"

def test_moonvit_flops():
    """测试 MoonViT FLOPs 计算。"""
    model = create_model(...)
    vision_flops = model.estimate_vision_encoder_flops(num_images=4)
    assert vision_flops > 0
```

#### 5.2 集成测试

```bash
# 测试 CLI 支持
aiconfigurator cli support \
    --model-path moonshotai/Kimi-K2.5-Instruct \
    --system h20

# 测试默认配置生成
aiconfigurator cli generate \
    --model-path moonshotai/Kimi-K2.5-Instruct \
    --total-gpus 8 \
    --system h20

# 测试完整仿真
aiconfigurator cli default \
    --model-path moonshotai/Kimi-K2.5-Instruct \
    --total-gpus 32 \
    --system h20 \
    --isl 4000 \
    --osl 500
```

---

## 📊 实施时间线

| Phase | 任务 | 预计时间 | 优先级 |
|-------|------|---------|--------|
| **Phase 1** | 基础配置支持 | 1-2 天 | 🔴 P0 |
| **Phase 2** | 算子仿真建模 | 3-5 天 | 🔴 P0 |
| **Phase 3** | 性能数据采集 | 2-3 天 | 🟡 P1 |
| **Phase 4** | K2.6 特殊支持 | 2-3 天 | 🟡 P1 |
| **Phase 5** | 测试与验证 | 1-2 天 | 🟢 P2 |
| **总计** | | **9-15 天** | |

---

## 🔧 关键技术挑战

### 挑战 1: MoonViT 视觉编码器

**问题**: 这是 Kimi 特有的组件，没有现成的仿真模型

**解决方案**:
1. 基于标准 ViT 实现 roofline 仿真
2. 使用类似模型（CLIP-ViT-L/14）的性能数据校准
3. 实测采集关键配置点的延迟

### 挑战 2: 256K 超长上下文

**问题**: 显存占用巨大，可能导致 OOM

**解决方案**:
1. MLA 压缩已实现（低秩 KV）
2. 验证是否需要额外的优化（滑动窗口、分层注意力）
3. 显存估算需要考虑压缩比

### 挑战 3: 多模态 Agent 延迟建模

**问题**: K2.6 强调 Agent 能力，涉及工具调用和代码执行

**解决方案**:
1. LLM 推理延迟：已有仿真
2. 工具调用延迟：使用网络延迟估算（~50-200ms）
3. 代码执行延迟：使用沙箱执行时间统计
4. 端到端延迟 = LLM + Tool + Code 的累积

### 挑战 4: 性能数据缺失

**问题**: 没有 Kimi 模型的实测性能数据

**解决方案**:
1. 短期：使用 DeepSeek-V3 的数据作为近似（架构相似）
2. 中期：采集关键配置点的实测数据
3. 长期：建立完整的性能数据库

---

## ✅ 验收标准

### 基础支持（Phase 1-2）
- [ ] Kimi K2.5/K2.6 在 `DefaultHFModels` 中注册
- [ ] 模型配置文件存在且可加载
- [ ] 模型创建成功（`create_model()` 返回有效对象）
- [ ] MLA 注意力仿真正确（与 DeepSeek-V3 对比验证）
- [ ] MoE 专家路由仿真正确

### MoonViT 支持（Phase 2）
- [ ] MoonViT FLOPs 计算正确
- [ ] 视觉编码器延迟估算合理
- [ ] Vision-language projection 仿真正确

### 性能验证（Phase 3-5）
- [ ] SOL 模式可运行（无报错）
- [ ] EMPIRICAL 模式有性能数据（至少 H20）
- [ ] 仿真结果与实测误差 < 30%
- [ ] CLI 工具支持 Kimi 模型

### 文档
- [ ] 添加 Kimi K2.5/K2.6 使用说明
- [ ] 更新支持矩阵（support_matrix.csv）
- [ ] 提供示例配置和命令

---

## 📝 附录

### A. Kimi 模型配置文件模板

```json
{
  "architectures": ["KimiK25ForConditionalGeneration"],
  "model_type": "kimi",
  "hidden_size": 6144,
  "num_hidden_layers": 60,
  "num_attention_heads": 48,
  "num_key_value_heads": 48,
  "intermediate_size": 16384,
  "num_experts": 384,
  "num_experts_per_tok": 8,
  "kv_lora_rank": 512,
  "qk_rope_head_dim": 64,
  "qk_nope_head_dim": 128,
  "max_position_embeddings": 262144,
  "vocab_size": 150000,
  "vision_config": {
    "hidden_size": 1024,
    "num_hidden_layers": 24,
    "num_attention_heads": 16,
    "patch_size": 14,
    "image_size": 448
  }
}
```

### B. 参考资源

- Kimi K2.5 技术报告: https://arxiv.org/abs/xxxx.xxxxx (待补充)
- MoonViT 论文: 待发布
- DeepSeek-V3 MLA 实现: `src/aiconfigurator/sdk/models.py` DeepSeekModel 类
- 多模态模型示例: `Qwen/Qwen3-VL-2B-Thinking-FP8`

### C. 联系人

- 模型架构咨询: Moonshot AI 团队
- 性能数据采集: 需要 H20/H100 GPU 资源
- 仿真验证: token-simulation 团队

---

**文档版本**: v1.0  
**创建日期**: 2026-05-07  
**状态**: 待审核
