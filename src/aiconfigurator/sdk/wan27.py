# SPDX-FileCopyrightText: Copyright (c) 2025-2026 Alibaba. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Wan 2.7 (万相 2.7) image generation model simulation.

Wan 2.7 is a next-generation image generation model supporting:
  - Text-to-Image (T2I): 50 steps Flow Matching
  - Image-to-Image (I2I): 16 steps Flow Matching
  - Text+Image-to-Group (TI2G): 50 steps with batching

Key components:
  1. **PlusViTDense**: 32-layer Vision Encoder with Window/Full Attention
  2. **GPTDense**: 7B/32B MLLM with dual-stream (Text + Vision) Attention
  3. **ImageVAEMoE**: VAE with 16×16 compression, MoE architecture
  4. **GPTDenseRefiner**: Optional 4-step refinement model

Architecture highlights:
  - Dual-stream Transformer (Text GQA + Vision MHA)
  - Flow Matching sampling (16/50 steps)
  - Window Attention in ViT (112×112 window, 4/32 layers full attention)
  - Tensor Parallel (TP=4 default), CFG Parallel (×2)

Design decisions:
  1. Vision Attention O(N²) modeled with FlashAttention efficiency
  2. Window Attention reduces complexity from O(N²) to O(N·W²)
  3. VAE MoE simplified to average expert computation
  4. All communication uses query_nccl() for empirical measurements
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any

from aiconfigurator.sdk import common, perf_database, perf_trace

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Parallel configuration
# ---------------------------------------------------------------------------


@dataclass
class Wan27ParallelConfig:
    """Multi-GPU parallelization spec for Wan 2.7 inference.

    Parallel dimensions:
      - TP (Tensor Parallel): Shard attention heads / FFN dimensions
      - SP (Sequence Parallel): Shard sequence dimension (Ulysses)
      - CFG Parallel: cond/uncond on separate GPUs

    num_gpus = tp_size × sp_degree × cfg_parallel
    """

    num_gpus: int = 4
    tp_size: int = 4
    sp_degree: int = 1
    cfg_parallel: int = 1

    def __post_init__(self) -> None:
        for name, val in (
            ("tp_size", self.tp_size),
            ("sp_degree", self.sp_degree),
            ("cfg_parallel", self.cfg_parallel),
        ):
            if val < 1:
                raise ValueError(f"{name} must be >= 1, got {val}")

        expected_gpus = self.tp_size * self.sp_degree * self.cfg_parallel
        if expected_gpus != self.num_gpus:
            raise ValueError(
                f"num_gpus ({self.num_gpus}) must equal "
                f"tp_size ({self.tp_size}) × sp_degree ({self.sp_degree}) × "
                f"cfg_parallel ({self.cfg_parallel}) = {expected_gpus}."
            )


# ---------------------------------------------------------------------------
# Runtime configuration
# ---------------------------------------------------------------------------


@dataclass
class Wan27RuntimeConfig:
    """Per-workload spec for Wan 2.7 simulation.

    Args:
        task_type: "t2i", "i2i", "t2g", or "ti2g"
        height: Output image height (e.g., 1440)
        width: Output image width (e.g., 1440)
        num_inference_steps: Flow Matching steps (16 for I2I, 50 for T2I)
        num_output_images: Number of images to generate (1 for T2I/I2I, N for T2G/TI2G)
        text_seq_len: Text prompt sequence length (tokens)
        use_cfg: Enable Classifier-Free Guidance (×2 forward)
        guide_scale: CFG guidance scale (1.0 for I2I, 4.0 for T2I)
        use_refiner: Enable 4-step refinement
        flop_efficiency: Compute efficiency [0, 1]
        mem_bw_efficiency: Memory BW efficiency [0, 1]
        flash_attn_efficiency: FlashAttention efficiency [0, 1]
        parallel: Multi-GPU parallel config
    """

    task_type: str = "i2i"
    height: int = 1440
    width: int = 1440
    num_inference_steps: int = 16
    num_output_images: int = 1
    text_seq_len: int = 100
    use_cfg: bool = True
    guide_scale: float = 1.0
    use_refiner: bool = False
    flop_efficiency: float = 0.5
    mem_bw_efficiency: float = 0.8
    flash_attn_efficiency: float = 0.4
    parallel: Wan27ParallelConfig = field(default_factory=Wan27ParallelConfig)

    def __post_init__(self) -> None:
        if self.task_type not in ("t2i", "i2i", "t2g", "ti2g"):
            raise ValueError(f"task_type must be t2i/i2i/t2g/ti2g, got {self.task_type}")
        if self.height < 512 or self.width < 512:
            raise ValueError(f"height/width must be >= 512, got {self.height}×{self.width}")
        if self.height > 4096 or self.width > 4096:
            raise ValueError(f"height/width must be <= 4096, got {self.height}×{self.width}")

    @property
    def vae_latent_height(self) -> int:
        """VAE latent height (16×16 compression)."""
        return self.height // 16

    @property
    def vae_latent_width(self) -> int:
        """VAE latent width (16×16 compression)."""
        return self.width // 16

    @property
    def image_seq_len(self) -> int:
        """Image sequence length (VAE latent tokens)."""
        return self.vae_latent_height * self.vae_latent_width

    @property
    def total_seq_len(self) -> int:
        """Total sequence length (text + image)."""
        return self.text_seq_len + self.image_seq_len


# ---------------------------------------------------------------------------
# Model configuration (from wanx_pipeline)
# ---------------------------------------------------------------------------


@dataclass
class Wan27ModelConfig:
    """Wan 2.7 model architecture.

    Supports both 7B and 32B variants.
    """

    model_size: str = "7B"  # "7B" or "32B"
    
    # MLLM (GPTDense)
    mllm_dim: int = 3584  # 7B: 3584, 32B: 5120
    mllm_mlp_dim: int = 18944  # 7B: 18944, 32B: 27648
    mllm_num_heads: int = 28  # 7B: 28, 32B: 40
    mllm_num_kv_heads_txt: int = 4  # 7B: 4, 32B: 8 (GQA)
    mllm_num_kv_heads_vis: int = 28  # 7B: 28, 32B: 40 (MHA)
    mllm_num_layers_txt: int = 28  # 7B: 28, 32B: 64
    mllm_num_layers_vis: int = 28  # 7B: 28, 32B: 64
    mllm_vocab_size: int = 152064
    mllm_in_dim: int = 48  # VAE latent input dim
    
    # ViT (PlusViTDense)
    vit_depth: int = 32
    vit_hidden_size: int = 1280
    vit_num_heads: int = 16
    vit_intermediate_size: int = 3420  # 7B: 3420, 32B: 3456
    vit_patch_size: int = 14
    vit_window_size: int = 112
    vit_fullatt_block_indexes: tuple[int, ...] = (7, 15, 23, 31)
    vit_out_hidden_size: int = 3584  # 7B: 3584, 32B: 5120
    
    # VAE (ImageVAEMoE)
    vae_type: str = "f16z48_png"
    vae_in_channels: int = 4
    vae_dim: int = 288
    vae_z_dim: int = 48
    vae_dim_mult: tuple[int, ...] = (1, 2, 4, 4)
    vae_num_res_blocks: tuple[int, ...] = (6, 10, 6, 6)
    vae_patch_size: int = 2
    vae_spatial_compression: int = 16
    
    # Refiner
    refiner_steps: int = 4
    refiner_guide_scale: float = 1.0

    def __post_init__(self) -> None:
        if self.model_size not in ("7B", "32B"):
            raise ValueError(f"model_size must be 7B or 32B, got {self.model_size}")
        
        # Auto-configure based on model size
        if self.model_size == "7B":
            object.__setattr__(self, "mllm_dim", 3584)
            object.__setattr__(self, "mllm_mlp_dim", 18944)
            object.__setattr__(self, "mllm_num_heads", 28)
            object.__setattr__(self, "mllm_num_kv_heads_txt", 4)
            object.__setattr__(self, "mllm_num_kv_heads_vis", 28)
            object.__setattr__(self, "mllm_num_layers_txt", 28)
            object.__setattr__(self, "mllm_num_layers_vis", 28)
            object.__setattr__(self, "vit_intermediate_size", 3420)
            object.__setattr__(self, "vit_out_hidden_size", 3584)
        else:  # 32B
            object.__setattr__(self, "mllm_dim", 5120)
            object.__setattr__(self, "mllm_mlp_dim", 27648)
            object.__setattr__(self, "mllm_num_heads", 40)
            object.__setattr__(self, "mllm_num_kv_heads_txt", 8)
            object.__setattr__(self, "mllm_num_kv_heads_vis", 40)
            object.__setattr__(self, "mllm_num_layers_txt", 64)
            object.__setattr__(self, "mllm_num_layers_vis", 64)
            object.__setattr__(self, "vit_intermediate_size", 3456)
            object.__setattr__(self, "vit_out_hidden_size", 5120)


# ---------------------------------------------------------------------------
# Analytical operator modeling
# ---------------------------------------------------------------------------


@dataclass
class Wan27AnalyticalOp:
    """Single analytical operator for Wan 2.7.

    Uses roofline model: max(compute_time, memory_time).
    """

    name: str
    flops: int  # Total FLOPs
    memory_bytes: int  # Memory access (read + write)
    parallel_factor: int = 1  # Number of GPUs sharing the work

    def compute_ms(self, peak_tflops: float, efficiency: float) -> float:
        """Compute-bound latency."""
        if peak_tflops <= 0:
            return 0.0
        return (self.flops / (peak_tflops * 1e12 * self.parallel_factor)) * efficiency * 1000.0

    def memory_ms(self, peak_bw_gbs: float, efficiency: float) -> float:
        """Memory-bound latency."""
        if peak_bw_gbs <= 0:
            return 0.0
        return (self.memory_bytes / (peak_bw_gbs * 1e9 * self.parallel_factor)) * efficiency * 1000.0

    def roofline_ms(
        self,
        peak_tflops: float,
        peak_bw_gbs: float,
        compute_efficiency: float,
        memory_efficiency: float,
    ) -> float:
        """Roofline model: max(compute_time, memory_time)."""
        return max(
            self.compute_ms(peak_tflops, compute_efficiency),
            self.memory_ms(peak_bw_gbs, memory_efficiency),
        )


# ---------------------------------------------------------------------------
# Operator builders
# ---------------------------------------------------------------------------


def _flops_matmul(m: int, k: int, n: int) -> int:
    """FLOPs for matrix multiplication: M×K @ K×N → M×N."""
    return 2 * m * k * n


def _flops_attention(seq_len: int, hidden: int, num_heads: int) -> int:
    """FLOPs for Attention: QK^T + SoftmaxV."""
    head_dim = hidden // num_heads
    # QK^T: (S×H) @ (H×S) → S×S
    qk_flops = 2 * seq_len * hidden * seq_len
    # SV: (S×S) @ (S×H) → S×H
    sv_flops = 2 * seq_len * seq_len * hidden
    return qk_flops + sv_flops


def _flops_conv2d(
    in_channels: int,
    out_channels: int,
    kernel_h: int,
    kernel_w: int,
    height: int,
    width: int,
) -> int:
    """FLOPs for Conv2d."""
    return 2 * in_channels * out_channels * kernel_h * kernel_w * height * width


def _memory_conv2d(
    in_channels: int,
    out_channels: int,
    kernel_h: int,
    kernel_w: int,
    height: int,
    width: int,
) -> int:
    """Memory access for Conv2d (input + weights + output)."""
    input_mem = in_channels * height * width * 2  # BF16
    weight_mem = in_channels * out_channels * kernel_h * kernel_w * 2
    output_mem = out_channels * height * width * 2
    return input_mem + weight_mem + output_mem


# ---------------------------------------------------------------------------
# ViT (PlusViTDense) operator builders
# ---------------------------------------------------------------------------


def _build_vit_ops(
    model: Wan27ModelConfig,
    runtime: Wan27RuntimeConfig,
) -> list[Wan27AnalyticalOp]:
    """Build ViT operators for a single forward pass."""
    ops = []
    
    # Input image resolution
    H, W = runtime.height, runtime.width
    patch_size = model.vit_patch_size
    num_patches = (H // patch_size) * (W // patch_size)
    
    # 1. Patch Embedding: Conv2d(3→1280, kernel=14, stride=14)
    patch_embed_flops = _flops_conv2d(3, model.vit_hidden_size, patch_size, patch_size, H // patch_size, W // patch_size)
    patch_embed_mem = _memory_conv2d(3, model.vit_hidden_size, patch_size, patch_size, H // patch_size, W // patch_size)
    ops.append(Wan27AnalyticalOp(
        name="vit_patch_embed",
        flops=patch_embed_flops,
        memory_bytes=patch_embed_mem,
    ))
    
    # 2. ViT Layers (32 layers)
    window_size = model.vit_window_size
    patches_per_window = (window_size // patch_size) ** 2
    
    for layer_idx in range(model.vit_depth):
        layer_prefix = f"vit_l{layer_idx}"
        is_full_attn = layer_idx in model.vit_fullatt_block_indexes
        
        # Window/Full Attention
        if is_full_attn:
            # Full Attention: O(N²)
            attn_flops = _flops_attention(num_patches, model.vit_hidden_size, model.vit_num_heads)
            attn_mem = num_patches * model.vit_hidden_size * 2 * 4  # Q,K,V,O
            ops.append(Wan27AnalyticalOp(
                name=f"{layer_prefix}_full_attn",
                flops=attn_flops,
                memory_bytes=attn_mem,
            ))
        else:
            # Window Attention: O(N·W²)
            num_windows = num_patches // patches_per_window
            attn_flops = num_windows * _flops_attention(patches_per_window, model.vit_hidden_size, model.vit_num_heads)
            attn_mem = num_patches * model.vit_hidden_size * 2 * 4
            ops.append(Wan27AnalyticalOp(
                name=f"{layer_prefix}_window_attn",
                flops=attn_flops,
                memory_bytes=attn_mem,
            ))
        
        # FFN: Linear(H→4H) → GELU → Linear(4H→H)
        ffn_inter = model.vit_intermediate_size
        ffn_flops = (
            _flops_matmul(num_patches, model.vit_hidden_size, ffn_inter) +  # up
            _flops_matmul(num_patches, ffn_inter, model.vit_hidden_size)    # down
        )
        ffn_mem = num_patches * (model.vit_hidden_size + ffn_inter + model.vit_hidden_size) * 2
        ops.append(Wan27AnalyticalOp(
            name=f"{layer_prefix}_ffn",
            flops=ffn_flops,
            memory_bytes=ffn_mem,
        ))
    
    return ops


# ---------------------------------------------------------------------------
# MLLM (GPTDense) operator builders
# ---------------------------------------------------------------------------


def _build_mllm_ops(
    model: Wan27ModelConfig,
    runtime: Wan27RuntimeConfig,
) -> list[Wan27AnalyticalOp]:
    """Build MLLM operators for a single forward pass (cond or uncond)."""
    return _build_mllm_ops_with_seq_len(
        model,
        text_seq_len=runtime.text_seq_len,
        image_seq_len=runtime.image_seq_len,
        total_seq_len=runtime.total_seq_len,
    )


def _build_mllm_ops_with_seq_len(
    model: Wan27ModelConfig,
    text_seq_len: int,
    image_seq_len: int,
    total_seq_len: int,
) -> list[Wan27AnalyticalOp]:
    """Build MLLM operators with explicit sequence lengths.
    
    This allows Refiner to use different sequence lengths without
    modifying the runtime config.
    """
    ops = []
    
    dim = model.mllm_dim
    mlp_dim = model.mllm_mlp_dim
    
    # Text Attention layers (GQA)
    for layer_idx in range(model.mllm_num_layers_txt):
        layer_prefix = f"mllm_txt_l{layer_idx}"
        
        # Q/K/V projection (GQA: Q=MHA, KV=GQA)
        kv_dim = dim // model.mllm_num_heads * model.mllm_num_kv_heads_txt
        q_proj_flops = _flops_matmul(text_seq_len, dim, dim)  # Q: MHA
        kv_proj_flops = 2 * _flops_matmul(text_seq_len, dim, kv_dim)  # K,V: GQA
        out_proj_flops = _flops_matmul(text_seq_len, dim, dim)
        
        # FlashAttention
        attn_flops = _flops_attention(text_seq_len, dim, model.mllm_num_heads)
        
        # Total attention flops
        txt_attn_flops = q_proj_flops + kv_proj_flops + attn_flops + out_proj_flops
        txt_attn_mem = text_seq_len * dim * 2 * 6  # Q,K,V,O + residual
        
        ops.append(Wan27AnalyticalOp(
            name=f"{layer_prefix}_attn",
            flops=txt_attn_flops,
            memory_bytes=txt_attn_mem,
        ))
        
        # FFN (SwiGLU)
        ffn_flops = (
            _flops_matmul(text_seq_len, dim, mlp_dim) +  # gate
            _flops_matmul(text_seq_len, dim, mlp_dim) +  # up
            _flops_matmul(text_seq_len, mlp_dim, dim)    # down
        )
        ffn_mem = text_seq_len * (dim + mlp_dim + dim) * 2
        ops.append(Wan27AnalyticalOp(
            name=f"{layer_prefix}_ffn",
            flops=ffn_flops,
            memory_bytes=ffn_mem,
        ))
    
    # Vision Attention layers (MHA)
    for layer_idx in range(model.mllm_num_layers_vis):
        layer_prefix = f"mllm_vis_l{layer_idx}"
        
        # Q/K/V projection (MHA)
        qkv_proj_flops = 3 * _flops_matmul(image_seq_len, dim, dim)
        out_proj_flops = _flops_matmul(image_seq_len, dim, dim)
        
        # FlashAttention (bottleneck!)
        attn_flops = _flops_attention(image_seq_len, dim, model.mllm_num_heads)
        
        # Total attention flops
        vis_attn_flops = qkv_proj_flops + attn_flops + out_proj_flops
        vis_attn_mem = image_seq_len * dim * 2 * 6
        
        ops.append(Wan27AnalyticalOp(
            name=f"{layer_prefix}_attn",
            flops=vis_attn_flops,
            memory_bytes=vis_attn_mem,
        ))
        
        # FFN (SwiGLU)
        ffn_flops = (
            _flops_matmul(image_seq_len, dim, mlp_dim) +
            _flops_matmul(image_seq_len, dim, mlp_dim) +
            _flops_matmul(image_seq_len, mlp_dim, dim)
        )
        ffn_mem = image_seq_len * (dim + mlp_dim + dim) * 2
        ops.append(Wan27AnalyticalOp(
            name=f"{layer_prefix}_ffn",
            flops=ffn_flops,
            memory_bytes=ffn_mem,
        ))
    
    return ops


# ---------------------------------------------------------------------------
# VAE (ImageVAEMoE) operator builders
# ---------------------------------------------------------------------------


def _build_vae_ops(
    model: Wan27ModelConfig,
    runtime: Wan27RuntimeConfig,
    is_encode: bool = True,
) -> list[Wan27AnalyticalOp]:
    """Build VAE encoder or decoder operators."""
    ops = []
    
    H, W = runtime.height, runtime.width
    latent_h = runtime.vae_latent_height
    latent_w = runtime.vae_latent_width
    dim = model.vae_dim
    z_dim = model.vae_z_dim
    
    if is_encode:
        # Encoder: Image → Latent
        # Conv2d(4→288)
        conv_flops = _flops_conv2d(model.vae_in_channels, dim, 3, 3, H, W)
        conv_mem = _memory_conv2d(model.vae_in_channels, dim, 3, 3, H, W)
        ops.append(Wan27AnalyticalOp(
            name="vae_enc_init_conv",
            flops=conv_flops,
            memory_bytes=conv_mem,
        ))
        
        # ResBlocks at each resolution
        current_h, current_w = H, W
        current_dim = dim
        
        for stage_idx, (num_blocks, mult) in enumerate(zip(model.vae_num_res_blocks, model.vae_dim_mult)):
            stage_dim = dim * mult
            
            for block_idx in range(num_blocks):
                # ResBlock: 2× Conv2d + GroupNorm + SiLU
                res_flops = 2 * _flops_conv2d(current_dim if block_idx == 0 else stage_dim, stage_dim, 3, 3, current_h, current_w)
                res_mem = 2 * _memory_conv2d(current_dim if block_idx == 0 else stage_dim, stage_dim, 3, 3, current_h, current_w)
                ops.append(Wan27AnalyticalOp(
                    name=f"vae_enc_stage{stage_idx}_res{block_idx}",
                    flops=res_flops,
                    memory_bytes=res_mem,
                ))
            
            # Downsample (except last stage)
            if stage_idx < len(model.vae_num_res_blocks) - 1:
                # Downsample: stride=2 → output size halved
                down_h = current_h // 2
                down_w = current_w // 2
                down_flops = _flops_conv2d(stage_dim, stage_dim, 3, 3, down_h, down_w)
                down_mem = _memory_conv2d(stage_dim, stage_dim, 3, 3, down_h, down_w)
                ops.append(Wan27AnalyticalOp(
                    name=f"vae_enc_stage{stage_idx}_down",
                    flops=down_flops,
                    memory_bytes=down_mem,
                ))
                current_h //= 2
                current_w //= 2
            
            current_dim = stage_dim
        
        # quant_conv → z_dim
        quant_flops = _flops_conv2d(current_dim, z_dim, 3, 3, latent_h, latent_w)
        quant_mem = _memory_conv2d(current_dim, z_dim, 3, 3, latent_h, latent_w)
        ops.append(Wan27AnalyticalOp(
            name="vae_enc_quant_conv",
            flops=quant_flops,
            memory_bytes=quant_mem,
        ))
    
    else:
        # Decoder: Latent → Image
        # post_quant_conv
        post_flops = _flops_conv2d(z_dim, dim, 3, 3, latent_h, latent_w)
        post_mem = _memory_conv2d(z_dim, dim, 3, 3, latent_h, latent_w)
        ops.append(Wan27AnalyticalOp(
            name="vae_dec_post_conv",
            flops=post_flops,
            memory_bytes=post_mem,
        ))
        
        # ResBlocks at each resolution (reverse order)
        current_h, current_w = latent_h, latent_w
        current_dim = dim * model.vae_dim_mult[-1]
        
        for stage_idx, (num_blocks, mult) in enumerate(zip(reversed(model.vae_num_res_blocks), reversed(model.vae_dim_mult))):
            stage_dim = dim * mult
            
            for block_idx in range(num_blocks):
                res_flops = 2 * _flops_conv2d(current_dim if block_idx == 0 else stage_dim, stage_dim, 3, 3, current_h, current_w)
                res_mem = 2 * _memory_conv2d(current_dim if block_idx == 0 else stage_dim, stage_dim, 3, 3, current_h, current_w)
                ops.append(Wan27AnalyticalOp(
                    name=f"vae_dec_stage{stage_idx}_res{block_idx}",
                    flops=res_flops,
                    memory_bytes=res_mem,
                ))
            
            # Upsample (except last stage)
            if stage_idx < len(model.vae_num_res_blocks) - 1:
                # Upsample: output size doubled
                up_h = current_h * 2
                up_w = current_w * 2
                up_flops = _flops_conv2d(stage_dim, stage_dim, 3, 3, up_h, up_w)
                up_mem = _memory_conv2d(stage_dim, stage_dim, 3, 3, up_h, up_w)
                ops.append(Wan27AnalyticalOp(
                    name=f"vae_dec_stage{stage_idx}_up",
                    flops=up_flops,
                    memory_bytes=up_mem,
                ))
                current_h *= 2
                current_w *= 2
            
            current_dim = stage_dim
        
        # Final conv to output channels
        final_flops = _flops_conv2d(dim, model.vae_in_channels, 3, 3, H, W)
        final_mem = _memory_conv2d(dim, model.vae_in_channels, 3, 3, H, W)
        ops.append(Wan27AnalyticalOp(
            name="vae_dec_final_conv",
            flops=final_flops,
            memory_bytes=final_mem,
        ))
    
    return ops


# ---------------------------------------------------------------------------
# Refiner operator builder
# ---------------------------------------------------------------------------


def _build_refiner_ops(
    model: Wan27ModelConfig,
    runtime: Wan27RuntimeConfig,
) -> list[Wan27AnalyticalOp]:
    """Build Refiner operators (4-step distilled sampling)."""
    ops = []
    
    # Refiner uses same MLLM architecture but with 2× input (concat original)
    # Create a temporary runtime with modified parameters
    refiner_image_seq_len = runtime.image_seq_len * 2
    refiner_total_seq_len = runtime.text_seq_len + refiner_image_seq_len
    
    # Create a temporary runtime config for Refiner
    refiner_runtime = Wan27RuntimeConfig(
        task_type=runtime.task_type,
        height=runtime.height,
        width=runtime.width,
        num_inference_steps=model.refiner_steps,
        num_output_images=runtime.num_output_images,
        text_seq_len=runtime.text_seq_len,
        use_cfg=False,  # Refiner doesn't use CFG
        guide_scale=model.refiner_guide_scale,
        use_refiner=False,  # No nested refiner
        flop_efficiency=runtime.flop_efficiency,
        mem_bw_efficiency=runtime.mem_bw_efficiency,
        flash_attn_efficiency=runtime.flash_attn_efficiency,
        parallel=runtime.parallel,
    )
    
    # Manually override the computed properties by modifying underlying values
    # We need to rebuild MLLM ops with the refiner sequence length
    refiner_ops = _build_mllm_ops_with_seq_len(
        model,
        text_seq_len=runtime.text_seq_len,
        image_seq_len=refiner_image_seq_len,
        total_seq_len=refiner_total_seq_len,
    )
    
    for op in refiner_ops:
        ops.append(Wan27AnalyticalOp(
            name=f"refiner_{op.name}",
            flops=op.flops,
            memory_bytes=op.memory_bytes,
        ))
    
    return ops


# ---------------------------------------------------------------------------
# Complete model builder
# ---------------------------------------------------------------------------


@dataclass
class Wan27Model:
    """Complete Wan 2.7 model (ViT + MLLM + VAE + Refiner)."""

    model_path: str
    model_config: Wan27ModelConfig
    runtime: Wan27RuntimeConfig
    ops: list[Wan27AnalyticalOp] = field(default_factory=list)
    step_breakdown_ms: dict[str, float] = field(default_factory=dict)
    total_latency_ms: float = 0.0

    def build_ops(self) -> None:
        """Build all operators for the model."""
        self.ops = []
        
        # 1. ViT (one-time)
        self.ops.extend(_build_vit_ops(self.model_config, self.runtime))
        
        # 2. VAE Encode (one-time for I2I/TI2G)
        if self.runtime.task_type in ("i2i", "ti2g"):
            self.ops.extend(_build_vae_ops(self.model_config, self.runtime, is_encode=True))
        
        # 3. MLLM (num_inference_steps × CFG×2)
        cfg_factor = 2 if self.runtime.use_cfg else 1
        mllm_ops = _build_mllm_ops(self.model_config, self.runtime)
        
        for step in range(self.runtime.num_inference_steps):
            for cfg_idx in range(cfg_factor):
                cfg_label = "cond" if cfg_idx == 0 else "uncond"
                for op in mllm_ops:
                    self.ops.append(Wan27AnalyticalOp(
                        name=f"step{step}_{cfg_label}_{op.name}",
                        flops=op.flops,
                        memory_bytes=op.memory_bytes,
                    ))
        
        # 4. VAE Decode (always)
        self.ops.extend(_build_vae_ops(self.model_config, self.runtime, is_encode=False))
        
        # 5. Refiner (optional)
        if self.runtime.use_refiner:
            self.ops.extend(_build_refiner_ops(self.model_config, self.runtime))

    def simulate(
        self,
        system_name: str,
        systems_paths: str | list[str] | None = None,
    ) -> "Wan27SimulationResult":
        """Run simulation on specified hardware.

        Args:
            system_name: Hardware name (e.g., 'h100_sxm', 'ppu_m890p')
            systems_paths: Optional custom systems directory paths

        Returns:
            Wan27SimulationResult with latency breakdown
        """
        if not self.ops:
            self.build_ops()

        # Get database and system spec
        db = perf_database.get_database(system_name, "trtllm", perf_database.SIMULATION_VERSION)
        if db is None:
            raise FileNotFoundError(
                f"no systems/{system_name}.yaml found in {perf_database.get_systems_paths()}"
            )
        system_spec = db.system_spec

        # Get hardware constants
        gpu_spec = system_spec["gpu"]
        peak_tflops = float(gpu_spec["float16_tc_flops"])
        peak_bw = float(gpu_spec["mem_bw"]) / 1e9  # Convert to GB/s

        # Simulate each operator
        op_latencies = {}
        total_ms = 0.0

        for op in self.ops:
            ms = op.roofline_ms(
                peak_tflops=peak_tflops,
                peak_bw_gbs=peak_bw,
                compute_efficiency=self.runtime.flop_efficiency,
                memory_efficiency=self.runtime.mem_bw_efficiency,
            )
            op_latencies[op.name] = ms
            total_ms += ms

        # Group by component
        vit_ms = sum(v for k, v in op_latencies.items() if k.startswith("vit_"))
        vae_enc_ms = sum(v for k, v in op_latencies.items() if k.startswith("vae_enc_"))
        mllm_ms = sum(v for k, v in op_latencies.items() if "mllm_" in k or k.startswith("step"))
        vae_dec_ms = sum(v for k, v in op_latencies.items() if k.startswith("vae_dec_"))
        refiner_ms = sum(v for k, v in op_latencies.items() if k.startswith("refiner_"))

        self.step_breakdown_ms = {
            "vit": vit_ms,
            "vae_encode": vae_enc_ms,
            "mllm": mllm_ms,
            "vae_decode": vae_dec_ms,
            "refiner": refiner_ms,
        }
        self.total_latency_ms = total_ms

        return Wan27SimulationResult(
            model_config=self.model_config,
            runtime=self.runtime,
            system_name=system_name,
            total_latency_ms=total_ms,
            step_breakdown_ms=self.step_breakdown_ms,
            op_latencies=op_latencies,
        )


# ---------------------------------------------------------------------------
# Simulation result
# ---------------------------------------------------------------------------


@dataclass
class Wan27SimulationResult:
    """Simulation result for Wan 2.7 model."""

    model_config: Wan27ModelConfig
    runtime: Wan27RuntimeConfig
    system_name: str
    total_latency_ms: float
    step_breakdown_ms: dict[str, float]
    op_latencies: dict[str, float]

    def summary(self) -> str:
        """Generate human-readable summary."""
        lines = [
            f"Wan 2.7 Simulation Result",
            f"========================",
            f"Model: {self.model_config.model_size}",
            f"Task: {self.runtime.task_type.upper()}",
            f"Resolution: {self.runtime.height}×{self.runtime.width}",
            f"Steps: {self.runtime.num_inference_steps}",
            f"CFG: {'On' if self.runtime.use_cfg else 'Off'} (×{2 if self.runtime.use_cfg else 1})",
            f"Refiner: {'On' if self.runtime.use_refiner else 'Off'}",
            f"System: {self.system_name}",
            f"",
            f"Total Latency: {self.total_latency_ms:.2f} ms ({self.total_latency_ms/1000:.2f} s)",
            f"",
            f"Component Breakdown:",
        ]

        for comp, ms in self.step_breakdown_ms.items():
            pct = (ms / self.total_latency_ms * 100) if self.total_latency_ms > 0 else 0
            lines.append(f"  {comp:15s}: {ms:8.2f} ms ({pct:5.1f}%)")

        lines.append("")
        lines.append(f"Sequence Lengths:")
        lines.append(f"  Text:  {self.runtime.text_seq_len}")
        lines.append(f"  Image: {self.runtime.image_seq_len}")
        lines.append(f"  Total: {self.runtime.total_seq_len}")

        return "\n".join(lines)


# ---------------------------------------------------------------------------
# High-level simulate function
# ---------------------------------------------------------------------------


def simulate(
    model: Wan27Model,
    system: str,
) -> Wan27SimulationResult:
    """Run Wan 2.7 simulation.

    Args:
        model: Built Wan27Model
        system: System name (e.g., 'h100_sxm', 'ppu_m890p')

    Returns:
        Wan27SimulationResult with latency breakdown
    """
    runtime = model.runtime
    par = runtime.parallel

    # Get database and system spec
    db = perf_database.get_database(system, "trtllm", perf_database.SIMULATION_VERSION)
    if db is None:
        raise FileNotFoundError(
            f"no systems/{system}.yaml found in {perf_database.get_systems_paths()}"
        )
    system_spec = db.system_spec

    # Get hardware constants from system spec
    gpu_spec = system_spec["gpu"]
    peak_tflops = float(gpu_spec["float16_tc_flops"])
    peak_bw = float(gpu_spec["mem_bw"])

    # Apply TP parallel factor
    tp_factor = par.tp_size

    # Simulate operators
    op_latencies = {}
    total_ms = 0.0

    for op in model.ops:
        ms = op.roofline_ms(
            peak_tflops=peak_tflops,
            peak_bw_gbs=peak_bw / 1e9,
            compute_efficiency=runtime.flop_efficiency,
            memory_efficiency=runtime.mem_bw_efficiency,
        )
        # Apply TP speedup
        ms /= tp_factor
        op_latencies[op.name] = ms
        total_ms += ms

    # Group by component
    vit_ms = sum(v for k, v in op_latencies.items() if k.startswith("vit_"))
    vae_enc_ms = sum(v for k, v in op_latencies.items() if k.startswith("vae_enc_"))
    mllm_ms = sum(v for k, v in op_latencies.items() if "mllm_" in k or k.startswith("step"))
    vae_dec_ms = sum(v for k, v in op_latencies.items() if k.startswith("vae_dec_"))
    refiner_ms = sum(v for k, v in op_latencies.items() if k.startswith("refiner_"))

    step_breakdown_ms = {
        "vit": vit_ms,
        "vae_encode": vae_enc_ms,
        "mllm": mllm_ms,
        "vae_decode": vae_dec_ms,
        "refiner": refiner_ms,
    }

    return Wan27SimulationResult(
        model_config=model.model_config,
        runtime=model.runtime,
        system_name=system,
        total_latency_ms=total_ms,
        step_breakdown_ms=step_breakdown_ms,
        op_latencies=op_latencies,
    )
