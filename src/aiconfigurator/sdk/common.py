# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

import csv
from collections import namedtuple
from dataclasses import dataclass
from enum import Enum
from functools import cache
from importlib import resources as pkg_resources


@dataclass(frozen=True)
class BlockConfig:
    """
    Configuration for a single transformer block in NemotronNas.

    Attributes:
        attn_n_heads_in_group (int): Number of attention heads in the group for this block
        attn_no_op (bool): If True, skip attention operations for this block
        ffn_ffn_mult (float): Multiplier for FFN intermediate size relative to hidden size
        ffn_no_op (bool): If True, skip FFN operations for this block
        num_inst (int): number of ocurrances of the given block
    """

    attn_n_heads_in_group: int = 8
    attn_no_op: bool = False
    ffn_ffn_mult: float = 3.5
    ffn_no_op: bool = False
    num_inst: int = 0


@dataclass(frozen=True)
class NemotronHConfig:
    """
    Configuration for NemotronH hybrid model (Mamba + MoE + Transformer).

    Only includes fields unique to NemotronH that are not in standard model parameters.
    Standard fields (num_attention_heads, num_key_value_heads, n_routed_experts,
    num_experts_per_tok, moe_intermediate_size) are already in the base model config.

    Attributes:
        hybrid_override_pattern (str): Pattern string defining layer types.
            'M' = Mamba layer, 'E' = MoE layer, '*' = Transformer layer, '-' = MLP layer
        mamba_num_heads (int): Number of heads in Mamba2 layers
        mamba_head_dim (int): Head dimension for Mamba2 layers
        ssm_state_size (int): SSM state size (d_state) for Mamba2
        conv_kernel (int): Convolution kernel size for Mamba2
        n_groups (int): Number of groups for Mamba2
        chunk_size (int): Chunk size for Mamba2 chunked scan
        moe_shared_expert_intermediate_size (int): Intermediate size for shared expert
    """

    hybrid_override_pattern: str
    mamba_num_heads: int
    mamba_head_dim: int
    ssm_state_size: int
    conv_kernel: int
    n_groups: int
    chunk_size: int
    moe_shared_expert_intermediate_size: int = 0  # Optional: 0 for non-MoE NemotronH models


@dataclass(frozen=True)
class HybridMoEConfig:
    """
    Unified config for hybrid attention (SWA/local + global) + mixed FFN (MoE + dense) models.
    Covers MiMo-V2-Flash, Llama 4 Scout/Maverick, and similar architectures.

    Both patterns are stored as normalized per-layer tuples of length num_layers:
        attn_layer_pattern: 0 = SWA/local attention, 1 = global (full) attention
        moe_layer_freq:     0 = dense SwiGLU FFN,    1 = MoE FFN

    SWA/local attention dims — set to 0 to fall back to model-level defaults
    (head_dim / num_kv_heads). MiMo-V2-Flash has different dims per attention type;
    Llama 4 uses the same dims for all layers so all four fields are 0.
        swa_num_kv_heads: KV heads for SWA/local layers  (0 → num_kv_heads)
        swa_head_dim:     Q/K head dim for SWA layers     (0 → head_dim)
        swa_v_head_dim:   V head dim for SWA layers       (0 → head_dim)
        global_v_head_dim: V head dim for global layers   (0 → head_dim)

    sliding_window_size: token window for SWA/local attention layers
    dense_inter_size: intermediate size for dense FFN layers (0 → use inter_size)
    """

    attn_layer_pattern: tuple[int, ...]  # per-layer: 0=SWA/local, 1=global
    moe_layer_freq: tuple[int, ...]  # per-layer: 0=dense, 1=MoE
    swa_num_kv_heads: int = 0
    swa_head_dim: int = 0
    swa_v_head_dim: int = 0
    global_v_head_dim: int = 0
    sliding_window_size: int = 0
    dense_inter_size: int = 0


@dataclass(frozen=True)
class Qwen35Config:
    """Config for Qwen3.5 hybrid GDN + full-attention model (dense and MoE).

    layer_types: per-layer tuple of "linear_attention" (GDN) or "full_attention" (standard GQA)
    linear_*: GDN layer dimensions (linear_key_head_dim=128, linear_value_head_dim=128,
              linear_conv_kernel_dim=4, linear_num_key_heads=16 across all current models)
    MoE fields default to 0 for the dense 27B; populated for 35B-A3B and 397B-A17B.
    """

    layer_types: tuple[str, ...]  # per-layer: "linear_attention" (GDN) or "full_attention"
    linear_num_key_heads: int  # K heads for GDN layers
    linear_key_head_dim: int  # K/Q head dim for GDN layers
    linear_num_value_heads: int  # V heads for GDN layers
    linear_value_head_dim: int  # V head dim for GDN layers
    linear_conv_kernel_dim: int  # Conv1D kernel size for GDN layers
    # MoE fields (0 for dense models)
    topk: int = 0
    num_experts: int = 0
    moe_inter_size: int = 0
    shared_expert_inter_size: int = 0


@dataclass(frozen=True)
class WanDitConfig:
    """Config for Wan diffusion-transformer (DiT) video models.

    Wan2.x is a bidirectional 3D DiT with iterative denoising, fundamentally
    different from causal-LM workloads. Fields mirror the Diffusers
    WanTransformer3DModel schema plus Wan2.2-specific two-expert MoE metadata.

    - patch_size/in_channels/out_channels/text_dim/image_dim/added_kv_proj_dim
      drive per-step op shapes. image_dim/added_kv_proj_dim are None for T2V.
    - sample_steps/step_split_high_low encodes the Wan2.2 two-expert switch:
      high-noise expert for early steps, low-noise for late steps (SNR gated,
      approximated as a fixed 32+8 split per user decision).
    - vae_stride/frame_num record *training* defaults; the runtime frame/H/W
      comes from CLI (per user decision) and is carried on ModelConfig at A2.
    """

    patch_size: tuple[int, int, int]
    num_attention_heads: int
    attention_head_dim: int
    num_layers: int
    ffn_dim: int
    in_channels: int
    out_channels: int
    text_dim: int
    freq_dim: int
    rope_max_seq_len: int
    qk_norm: str | None
    cross_attn_norm: bool
    # I2V-only (None for T2V)
    image_dim: int | None = None
    added_kv_proj_dim: int | None = None
    pos_embed_seq_len: int | None = None
    # Wan2.2 two-expert temporal MoE (both experts = full transformer, NOT token-level routing).
    num_experts: int = 1
    step_split_high_low: tuple[int, int] = (0, 0)  # (high_noise_steps, low_noise_steps)
    # Diffusion defaults (training-time; runtime overridable).
    sample_steps: int = 0
    vae_stride: tuple[int, int, int] = (1, 1, 1)
    train_frame_num: int = 0


@dataclass(frozen=True)
class VisionTowerConfig:
    """Vision-Transformer tower config for VL-style multimodal models.

    Populated from the HF `vision_config` sub-dict when an architecture
    declares one (e.g. ``Qwen3VLForConditionalGeneration``). Kept separate
    from the LLM-side parsed fields — the text backbone continues to flow
    through the standard _parse_hf_config_json / LLAMAModel path.

    Fields follow the Qwen3-VL / Qwen2.5-VL naming convention:
      - hidden_size / intermediate_size / num_attention_heads /
        num_hidden_layers describe the ViT encoder blocks
      - patch_size / spatial_merge_size / temporal_patch_size describe
        how an input image (or video frames) is tokenized
      - out_hidden_size is the merger / projector output dim; when it
        differs from the LLM hidden size there is an implicit projection
        to text_hidden_size in the model (treated as a trailing GEMM)
      - deepstack_visual_indexes lists ViT layers whose features are
        additionally merged and injected into early LLM layers (DeepStack)
    """

    hidden_size: int
    intermediate_size: int
    num_attention_heads: int
    num_hidden_layers: int
    patch_size: int
    spatial_merge_size: int = 1
    temporal_patch_size: int = 1
    in_channels: int = 3
    out_hidden_size: int | None = None
    num_position_embeddings: int = 0
    hidden_act: str = "gelu"
    deepstack_visual_indexes: tuple[int, ...] = ()


@dataclass(frozen=True)
class DeepSeekV4Config:
    """Config fields unique to DeepSeek-V4 compressed attention + mHC models."""

    q_lora_rank: int
    o_lora_rank: int
    o_groups: int
    head_dim: int
    qk_rope_head_dim: int
    index_head_dim: int
    index_n_heads: int
    index_topk: int
    sliding_window: int
    compress_ratios: tuple[int, ...]
    compress_rope_theta: int
    num_hash_layers: int
    hc_mult: int
    hc_sinkhorn_iters: int
    hc_eps: float
    n_shared_experts: int = 1


def indexer_cache_entry_bytes(index_head_dim: int) -> int:
    """Bytes per token in the FP8 indexer KV cache, including one scale per 128 values."""
    return index_head_dim + ((index_head_dim + 127) // 128) * 4


def deepseek_v4_indexer_cache_entry_bytes(index_head_dim: int) -> float:
    """Bytes per compressed token in DeepSeek-V4's FP4 indexer KV cache."""
    return index_head_dim * 0.5


DEEPSEEK_V4_HF_MODELS = frozenset(
    {
        "deepseek-ai/DeepSeek-V4-Flash",
        "deepseek-ai/DeepSeek-V4-Pro",
        "sgl-project/DeepSeek-V4-Flash-FP8",
        "sgl-project/DeepSeek-V4-Pro-FP8",
    }
)


def _get_support_matrix_resource():
    """Get the support_matrix.csv as a Traversable resource."""
    return pkg_resources.files("aiconfigurator") / "systems" / "support_matrix.csv"


@cache
def get_support_matrix() -> list[dict[str, str]]:
    """
    Get the support matrix as a list of dictionaries.

    Returns:
        list[dict[str, str]]: List of rows from support_matrix.csv.
    """
    csv_resource = _get_support_matrix_resource()
    results = []
    # Use as_file() context manager for proper package resource access
    with pkg_resources.as_file(csv_resource) as csv_path, open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            results.append(row)
    return results


@dataclass
class SupportResult:
    """Result of a support check with explanation details."""

    agg_supported: bool
    disagg_supported: bool
    exact_match: bool  # True if model was found in matrix, False if inferred from architecture
    architecture: str | None = None  # Architecture used for inference (if not exact match)
    agg_pass_count: int = 0  # Number of passing agg tests (for majority vote)
    agg_total_count: int = 0  # Total agg tests (for majority vote)
    disagg_pass_count: int = 0  # Number of passing disagg tests (for majority vote)
    disagg_total_count: int = 0  # Total disagg tests (for majority vote)

    def __iter__(self):
        """Support tuple unpacking: agg, disagg = check_support(...)"""
        return iter((self.agg_supported, self.disagg_supported))


def check_support(
    model: str,
    system: str,
    backend: str | None = None,
    version: str | None = None,
    architecture: str | None = None,
) -> SupportResult:
    """
    Check if a model/system combination is supported for agg and disagg modes.
    If the model exists in the support matrix, support is determined by the
    matrix entries for that specific model. Otherwise, support is determined
    by a majority vote of PASS status for models sharing the same architecture.

    Args:
        model: HuggingFace model ID or local path.
        system: System/hardware name.
        backend: Optional backend name to filter by.
        version: Optional backend version to filter by.
        architecture: Optional architecture name. If not provided and model is
            not in matrix, it will be resolved if possible.

    Returns:
        SupportResult: Contains (agg_supported, disagg_supported) plus explanation details.
            Supports tuple unpacking for backward compatibility.
    """
    matrix = get_support_matrix()

    def _matches_filters(row: dict, backend: str | None, version: str | None) -> bool:
        if backend and row["Backend"] != backend:
            return False
        return not (version and row["Version"] != version)

    # 1. Check for exact model+system matches
    exact_matches = [
        row
        for row in matrix
        if row["HuggingFaceID"].lower() == model.lower()
        and row["System"].lower() == system.lower()
        and _matches_filters(row, backend, version)
    ]

    # Resolve architecture from matrix if model is found anywhere
    matrix_arch = next((row["Architecture"] for row in matrix if row["HuggingFaceID"] == model), None)

    if exact_matches:
        return SupportResult(
            agg_supported=any(row["Status"] == "PASS" for row in exact_matches if row["Mode"] == "agg"),
            disagg_supported=any(row["Status"] == "PASS" for row in exact_matches if row["Mode"] == "disagg"),
            exact_match=True,
        )

    # 2. Fallback to architecture-based inference
    # Use provided architecture or the one found in the matrix
    architecture = architecture or matrix_arch
    if not architecture:
        return SupportResult(agg_supported=False, disagg_supported=False, exact_match=False)

    arch_matches = [
        row
        for row in matrix
        if row["Architecture"] == architecture and row["System"] == system and _matches_filters(row, backend, version)
    ]

    agg_results = [row["Status"] == "PASS" for row in arch_matches if row["Mode"] == "agg"]
    disagg_results = [row["Status"] == "PASS" for row in arch_matches if row["Mode"] == "disagg"]

    def is_majority_pass(results: list[bool]) -> bool:
        # We use majority vote to infer support for an untested model of a known architecture.
        # This provides a balanced estimate: not too optimistic (any) nor too pessimistic (all).
        return sum(results) > len(results) / 2 if results else False

    return SupportResult(
        agg_supported=is_majority_pass(agg_results),
        disagg_supported=is_majority_pass(disagg_results),
        exact_match=False,
        architecture=architecture,
        agg_pass_count=sum(agg_results),
        agg_total_count=len(agg_results),
        disagg_pass_count=sum(disagg_results),
        disagg_total_count=len(disagg_results),
    )


@cache
def get_supported_architectures() -> set[str]:
    """
    Get the set of supported architectures from support_matrix.csv.

    Returns:
        set[str]: Set of architecture names that have at least one PASSing configuration.
    """
    matrix = get_support_matrix()
    return {row["Architecture"] for row in matrix if row["Status"] == "PASS"}


@cache
def get_default_models() -> set[str]:
    """
    Get the set of default HuggingFace model IDs.

    Returns:
        set[str]: Set of unique HuggingFace model IDs from the support matrix
            plus locally cached default model configs.
    """
    csv_resource = _get_support_matrix_resource()
    models = set()
    # Use as_file() context manager for proper package resource access
    with pkg_resources.as_file(csv_resource) as csv_path, open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            models.add(row["HuggingFaceID"])
    models.update(DefaultHFModels)
    return models


"""
Cached HuggingFace model configs - these are pre-downloaded and stored in model_configs/
Model parameters are parsed from these configs via get_model_config_from_model_path() in utils.py
The list of default models for testing is derived from support_matrix.csv and this set via get_default_models()
"""
DefaultHFModels = {
    # Llama 3.1 Models
    "meta-llama/Meta-Llama-3.1-8B",
    "meta-llama/Meta-Llama-3.1-70B",
    "meta-llama/Meta-Llama-3.1-405B",
    "nvidia/Llama-3.1-70B-Instruct-FP8",
    # DeepSeek V3/V3.1 Models
    "deepseek-ai/DeepSeek-V3",
    "nvidia/DeepSeek-V3.1-NVFP4",
    # DeepSeek V4
    "deepseek-ai/DeepSeek-V4",
    # DeepSeek V3.2 / GLM-5 (DEEPSEEKV32 family)
    "deepseek-ai/DeepSeek-V3.2",
    "zai-org/GLM-5",
    "zai-org/GLM-5.1",
    # DeepSeek V4
    *DEEPSEEK_V4_HF_MODELS,
    # Qwen 3 Models
    "Qwen/Qwen3-0.6B",
    "Qwen/Qwen3-1.7B",
    "Qwen/Qwen3-8B",
    "Qwen/Qwen3-32B",
    "Qwen/Qwen3-32B-FP8",
    "Qwen/Qwen3-30B-A3B",
    "Qwen/Qwen3-30B-A3B-FP8",
    "Qwen/Qwen3-235B-A22B",
    "Qwen/Qwen3-235B-A22B-FP8",
    "Qwen/Qwen3-Coder-480B-A35B-Instruct",
    "nvidia/Qwen3-235B-A22B-NVFP4",
    "Qwen/Qwen3-32B-FP8-Static-PerTensor",
    # MiniMax Models
    "MiniMaxAI/MiniMax-M2.5",
    "nvidia/MiniMax-M2.5-NVFP4",
    "MiniMaxAI/MiniMax-M2.7",
    "nvidia/MiniMax-M2.7-NVFP4",
    # Kimi Models (Moonshot AI)
    "moonshotai/Kimi-K2",
    "moonshotai/Kimi-K2.5",
    "moonshotai/Kimi-K2.6",
    # GPT-OSS Models
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
    # Llama 4 Models
    "meta-llama/Llama-4-Scout-17B-16E-Instruct",
    "meta-llama/Llama-4-Maverick-17B-128E-Instruct",
    # Qwen3.5 Models
    "Qwen/Qwen3.5-27B",
    "Qwen/Qwen3.5-35B-A3B",
    "Qwen/Qwen3.5-397B-A17B",
    "Qwen/Qwen3.6-Plus",
    "Qwen/Qwen3.6-Flash",
    "Qwen/Qwen3.6-Max",
    # MiMo Models
    "XiaomiMiMo/MiMo-V2-Flash",
    "XiaomiMiMo/MiMo-7B-Base",
    # NVIDIA Nemotron
    "nvidia/Llama-3_3-Nemotron-Super-49B-v1",
    "nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16",
    "nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-NVFP4",
    "nvidia/Nemotron-H-56B-Base-8K",
    # Wan video diffusion (image-to-video, two-expert temporal MoE)
    "Wan-AI/Wan2.2-I2V-A14B",
    "Wan-AI/Wan2.1-I2V-14B-480P",
    # Qwen3-VL (vision-language, ViT tower + Qwen3 LLM backbone)
    "Qwen/Qwen3-VL-2B-Thinking-FP8",
    # Bench coverage: additional LLMs referenced in bench/ground_truth/
    "meta-llama/Llama-2-13b-hf",
    "meta-llama/Llama-2-70b-hf",
    "meta-llama/Llama-3.1-70B-Instruct",
    "meta-llama/Llama-3.1-405B-Instruct",
    "meta-llama/Llama-3.3-70B-Instruct",
    "mistralai/Mixtral-8x7B-v0.1",
    "deepseek-ai/DeepSeek-R1",
    "deepseek-ai/DeepSeek-V3.2-Exp",
    "nvidia/DeepSeek-V3.2-NVFP4",
    "Qwen/Qwen3-235B-A22B-Instruct-2507",
    # VL coverage (bench/ground_truth/d3_e2e_latency/vl.jsonl)
    "Qwen/Qwen2.5-VL-7B-Instruct",
    "Qwen/Qwen2.5-VL-72B-Instruct",
    "openbmb/MiniCPM-V-4",
    "OpenGVLab/InternVL3_5-2B",
    "OpenGVLab/InternVL3_5-4B",
    # Video-gen coverage (bench/ground_truth/d3_e2e_latency/video_gen.jsonl)
    "tencent/HunyuanVideo",
    "BestWishYsh/ConsisID-preview",
}

"""
Supported systems (GPU types)
"""
SupportedSystems = {
    # NVIDIA Data Center
    "a100_sxm",
    "h100_sxm",
    "h200_sxm",
    "h20",
    "b200_sxm",
    "gb200",
    "gb300",
    "vera_rubin",
    "l40s",
    "b60",
    # NVIDIA Consumer / Workstation
    "l20",
    "rtx4090",
    "rtx5090",
    "rtx_pro_5000",
    "rtx_pro_6000",
    # AMD
    "mi355x",
    "mi308x",
    # Huawei Ascend
    "ascend_950pr",
}

"""
Model family for model definition
"""
ModelFamily = {
    "GPT",
    "LLAMA",
    "MOE",
    "DEEPSEEK",
    "DEEPSEEKV32",
    "DEEPSEEKV4",
    "KIMIK25",
    "NEMOTRONNAS",
    "NEMOTRONH",
    "HYBRIDMOE",
    "QWEN35",
    "WAN_DIT",
}
ARCHITECTURE_TO_MODEL_FAMILY = {
    "LlamaForCausalLM": "LLAMA",
    "Qwen2ForCausalLM": "LLAMA",
    "Qwen3ForCausalLM": "LLAMA",
    "MiMoForCausalLM": "LLAMA",
    "DeepSeekForCausalLM": "DEEPSEEK",
    "DeepseekV3ForCausalLM": "DEEPSEEK",
    "DeepseekV32ForCausalLM": "DEEPSEEKV32",
    "GlmMoeDsaForCausalLM": "DEEPSEEKV32",
    "DeepseekV4ForCausalLM": "DEEPSEEKV4",
    "KimiK25ForConditionalGeneration": "KIMIK25",
    "NemotronForCausalLM": "NEMOTRONNAS",
    "DeciLMForCausalLM": "NEMOTRONNAS",
    "NemotronHForCausalLM": "NEMOTRONH",
    "MixtralForCausalLM": "MOE",
    "GptOssForCausalLM": "MOE",
    "Qwen2MoeForCausalLM": "MOE",
    "Qwen3MoeForCausalLM": "MOE",
    "MiniMaxM2ForCausalLM": "MOE",
    "MiMoV2FlashForCausalLM": "HYBRIDMOE",
    "Llama4ForConditionalGeneration": "HYBRIDMOE",
    "Qwen3_5ForConditionalGeneration": "QWEN35",
    "Qwen3_5MoeForConditionalGeneration": "QWEN35",
    "WanTransformer3DModel": "WAN_DIT",
    # Other 3D DiT video-gen backbones also route through the WAN_DIT family.
    # The analytical simulator in sdk/wan.py is architecturally a general
    # 3D-patch transformer with cross-attention; HunyuanVideo (MMDiT,
    # text+image jointly self-attended) and ConsisID (CogVideoX-based) are
    # close enough for roofline-level accuracy, with per-layer FLOPs dominated
    # by the same self-attn + cross-attn + FFN structure as Wan. Exact op
    # variants (MMDiT joint attention, temporal-adapter blocks) are a
    # follow-up calibration task, not required for the ground-truth coverage
    # this commit enables.
    "HunyuanVideoTransformer3DModel": "WAN_DIT",
    "ConsisIDTransformer3DModel": "WAN_DIT",
    # VL family: text backbone is a standard GQA dense LLM; vision tower is
    # handled out-of-band by sdk/vision.py. All route through LLAMA family
    # for the causal-LM generation side; the vision config is parsed into a
    # VisionTowerConfig by _parse_hf_config_json and carried in info["vision"].
    "Qwen3VLForConditionalGeneration": "LLAMA",
    "Qwen2_5_VLForConditionalGeneration": "LLAMA",
    "Qwen2VLForConditionalGeneration": "LLAMA",
    "MiniCPMV": "LLAMA",
    "InternVLChatModel": "LLAMA",
}

# Multimodal architectures whose LLM config lives under a nested key (e.g. "text_config").
# _parse_hf_config_json will flatten these before parsing.
MULTIMODAL_TEXT_CONFIG_KEY = {
    "KimiK25ForConditionalGeneration": "text_config",
    "Llama4ForConditionalGeneration": "text_config",
    "Qwen3_5ForConditionalGeneration": "text_config",
    "Qwen3_5MoeForConditionalGeneration": "text_config",
    "Qwen3VLForConditionalGeneration": "text_config",
    "Qwen2_5_VLForConditionalGeneration": "text_config",
    "Qwen2VLForConditionalGeneration": "text_config",
    # MiniCPM-V and InternVL do NOT use nested text_config — their config.json
    # is flat (the LLM fields are top-level). No entry here.
}

"""
All reduce strategy for trtllm custom allreduce
"""
AllReduceStrategy = {"NCCL", "ONESHOT", "TWOSHOT", "AUTO"}

"""
Columns for static inference summary dataframe
"""
ColumnsStatic = [
    "model",
    "isl",
    "osl",
    "prefix",
    "concurrency",
    "request_rate",
    "bs",
    "global_bs",
    "ttft",
    "tpot",
    "seq/s",
    "seq/s/gpu",
    "tokens/s",
    "tokens/s/gpu",
    "tokens/s/user",
    "request_latency",
    "context_latency",
    "generation_latency",
    "num_total_gpus",
    "tp",
    "pp",
    "dp",
    "moe_tp",
    "moe_ep",
    "parallel",
    "gemm",
    "kvcache",
    "fmha",
    "moe",
    "comm",
    "memory",
    "backend",
    "version",
    "system",
    "power_w",  # NEW: E2E weighted average power in watts
]

"""
Columns for Agg inference summary dataframe
"""
ColumnsAgg = [
    "model",
    "isl",
    "osl",
    "prefix",
    "concurrency",
    "request_rate",
    "bs",
    "global_bs",
    "ttft",
    "tpot",
    "request_latency",
    "seq/s",
    "seq/s/gpu",
    "tokens/s",
    "tokens/s/gpu",
    "tokens/s/user",
    "num_total_gpus",
    "tp",
    "pp",
    "dp",
    "moe_tp",
    "moe_ep",
    "parallel",
    "gemm",
    "kvcache",
    "fmha",
    "moe",
    "comm",
    "memory",
    "balance_score",
    "num_ctx_reqs",
    "num_gen_reqs",
    "num_tokens",
    "ctx_tokens",
    "gen_tokens",  # agg specific
    "backend",
    "version",
    "system",
    "power_w",  # NEW: E2E weighted average power in watts
]

"""
Columns for disaggregated inference summary dataframe
"""
ColumnsDisagg = [
    "model",
    "isl",
    "osl",
    "prefix",
    "concurrency",
    "request_rate",
    "(p)bs",
    "(p)global_bs",
    "(p)workers",
    "(d)bs",
    "(d)global_bs",
    "(d)workers",
    "ttft",
    "tpot",
    "request_latency",
    "seq/s",
    "seq/s/gpu",
    "tokens/s",
    "tokens/s/gpu",
    "tokens/s/user",
    "(p)seq/s/worker",
    "(d)seq/s/worker",
    "num_total_gpus",
    "(p)tp",
    "(p)pp",
    "(p)dp",
    "(p)moe_tp",
    "(p)moe_ep",
    "(p)parallel",
    "(p)gemm",
    "(p)kvcache",
    "(p)fmha",
    "(p)moe",
    "(p)comm",
    "(p)memory",
    "(p)backend",
    "(p)version",
    "(p)system",
    "(d)tp",
    "(d)pp",
    "(d)dp",
    "(d)moe_tp",
    "(d)moe_ep",
    "(d)parallel",
    "(d)gemm",
    "(d)kvcache",
    "(d)fmha",
    "(d)moe",
    "(d)comm",
    "(d)memory",
    "(d)backend",
    "(d)version",
    "(d)system",
    "power_w",  # NEW: E2E weighted average power in watts
]


class DatabaseMode(Enum):
    """
    Database mode.
    """

    SILICON = 0  # default mode using silicon data
    HYBRID = 1  # use silicon data when available, otherwise use SOL+empirical factor
    EMPIRICAL = 2  # SOL+empirical factor
    SOL = 3  # Provide SOL time only
    SOL_FULL = 4  # Provide SOL time and details


class BackendName(Enum):
    """
    Backend name for inference.
    """

    trtllm = "trtllm"
    sglang = "sglang"
    vllm = "vllm"


class PerfDataFilename(Enum):
    """
    Perf data filename for database to load.
    """

    gemm = "gemm_perf.txt"
    nccl = "nccl_perf.txt"
    generation_attention = "generation_attention_perf.txt"
    context_attention = "context_attention_perf.txt"
    context_mla = "context_mla_perf.txt"
    generation_mla = "generation_mla_perf.txt"
    mla_bmm = "mla_bmm_perf.txt"
    moe = "moe_perf.txt"
    custom_allreduce = "custom_allreduce_perf.txt"
    wideep_context_mla = "wideep_context_mla_perf.txt"
    wideep_generation_mla = "wideep_generation_mla_perf.txt"
    wideep_context_moe = "wideep_context_moe_perf.txt"
    wideep_generation_moe = "wideep_generation_moe_perf.txt"
    wideep_deepep_normal = "wideep_deepep_normal_perf.txt"
    wideep_deepep_ll = "wideep_deepep_ll_perf.txt"
    # TensorRT-LLM WideEP specific
    wideep_moe_compute = "wideep_moe_perf.txt"
    # TensorRT-LLM AlltoAll (covers WideEP NVLinkTwoSided + CutlassFusedMoE NVLinkOneSided)
    trtllm_alltoall = "trtllm_alltoall_perf.txt"
    compute_scale = "computescale_perf.txt"
    scale_matrix = "scale_matrix_perf.txt"
    mamba2 = "mamba2_perf.txt"
    gdn = "gdn_perf.txt"
    # Module-level attention profiling (complete self_attn forward)
    mla_context_module = "mla_context_module_perf.txt"
    mla_generation_module = "mla_generation_module_perf.txt"
    dsa_context_module = "dsa_context_module_perf.txt"
    dsa_generation_module = "dsa_generation_module_perf.txt"
    mhc_module = "mhc_module_perf.txt"
    deepseek_v4_context_module = "deepseek_v4_context_module_perf.txt"
    deepseek_v4_generation_module = "deepseek_v4_generation_module_perf.txt"
    # V4-Flash module-level data — one CSV per (attn_kind ∈ {csa, hca},
    # mode ∈ {context, generation}) = 4 files.  Each file contains all
    # (tp_size, gemm_type, b, s) rows for that kind+mode.  SWA layers are
    # folded into HCA at the model layer (see models.py:_attention_ops),
    # so no separate SWA collector / data is needed.
    dsv4_flash_csa_context_module = "dsv4_flash_csa_context_module_perf.txt"
    dsv4_flash_hca_context_module = "dsv4_flash_hca_context_module_perf.txt"
    dsv4_flash_csa_generation_module = "dsv4_flash_csa_generation_module_perf.txt"
    dsv4_flash_hca_generation_module = "dsv4_flash_hca_generation_module_perf.txt"
    # V4-Flash sparse-kernel data (kernel-level past_kv Δ correction).
    # Indexed by ``arch -> tp -> past_kv -> isl -> bs``.
    # topk_512 and csa_attn are modeled analytically — no CSV needed.
    dsv4_flash_paged_mqa_logits_module = "dsv4_flash_paged_mqa_logits_module_perf.txt"
    dsv4_flash_hca_attn_module = "dsv4_flash_hca_attn_module_perf.txt"


QuantMapping = namedtuple("QuantMapping", ["memory", "compute", "name"])


class GEMMQuantMode(Enum):
    """
    GEMM quant mode.
    """

    float16 = QuantMapping(2, 1, "float16")  # w16a16
    # Alias for DeepSeek-V4 code path that references common.GEMMQuantMode.bfloat16
    # (same QuantMapping ⇒ Enum alias of float16).
    bfloat16 = QuantMapping(2, 1, "float16")
    int8_wo = QuantMapping(1, 1, "int8_wo")  # w8a16
    int4_wo = QuantMapping(0.5, 1, "int4_wo")  # w4a16
    fp8 = QuantMapping(1, 2, "fp8")  # w8fp8
    fp8_static = QuantMapping(1, 2, "fp8_static")  # fp8 with static quantization (compute_scale/scale_matrix modeled)
    sq = QuantMapping(1, 2, "sq")  # w8int8
    fp8_block = QuantMapping(1, 2, "fp8_block")  # specific for trtllm torch ds fp8
    fp8_ootb = QuantMapping(
        1, 2, "fp8_ootb"
    )  # in future, should deprecate this mode as it's specific for trtllm trt backend
    nvfp4 = QuantMapping(9 / 16, 4, "nvfp4")  # nvfp4 on blackwell. 1 fp8 scale per 16 nvfp4 weights.


class MoEQuantMode(Enum):
    """
    MoE quant mode.
    """

    float16 = QuantMapping(2, 1, "float16")  # w16a16
    fp8 = QuantMapping(1, 2, "fp8")  # w8fp8
    int4_wo = QuantMapping(0.5, 1, "int4_wo")  # w4a16
    fp8_block = QuantMapping(1, 2, "fp8_block")  # specific for trtllm torch ds fp8
    w4afp8 = QuantMapping(0.5, 2, "w4afp8")  # specific for trtllm torch ds w4a8
    nvfp4 = QuantMapping(9 / 16, 4, "nvfp4")  # nvfp4 on blackwell. 1 fp8 scale per 16 nvfp4 weights.
    w4a16_mxfp4 = QuantMapping(0.5, 1, "w4a16_mxfp4")  # native data format for gpt oss
    w4a8_mxfp4_mxfp8 = QuantMapping(0.5, 2, "w4a8_mxfp4_mxfp8")
    # mxfp4 weights, mxfp8 activations (recommended for Blackwell)


class FMHAQuantMode(Enum):
    """
    FMHA quant mode.
    """

    float16 = QuantMapping(2, 1, "float16")
    fp8 = QuantMapping(1, 2, "fp8")
    fp8_block = QuantMapping(1, 2, "fp8_block")  # FIXME: specific for sglang wideep


class KVCacheQuantMode(Enum):
    """
    KVCache quant mode.
    """

    float16 = QuantMapping(2, 0, "float16")
    int8 = QuantMapping(1, 0, "int8")
    fp8 = QuantMapping(1, 0, "fp8")


class CommQuantMode(Enum):
    """
    Comm quant mode.
    """

    half = QuantMapping(2, 0, "half")
    int8 = QuantMapping(1, 0, "int8")
    fp8 = QuantMapping(1, 0, "fp8")
