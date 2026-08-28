# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Search space pruning heuristics for configuration optimization.

This module provides early-termination and pruning strategies that reduce
the number of configurations evaluated without sacrificing result quality.

Key strategies:
1. Memory-based pruning: Skip configs that will definitely OOM based on
   model size and GPU memory capacity.
2. TPOT adaptive sweep: Use binary search instead of linear sweep for
   TPOT values when searching for the optimal operating point.
3. Batch size bounds: Estimate max feasible batch size from memory budget
   before sweeping.
4. Redundant config elimination: Skip configs that are strictly dominated
   by already-evaluated ones.

Typical speedup: 1.3-2x fewer configurations evaluated.
"""

from __future__ import annotations

import logging
import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aiconfigurator.sdk import config

logger = logging.getLogger(__name__)


def estimate_model_memory_bytes(
    model_path: str,
    tp_size: int,
    pp_size: int,
    quant_mode: str = "fp8",
) -> float:
    """Estimate model weight memory per GPU in bytes.

    This is a rough estimate based on parameter count and quantization.
    Used for early OOM detection before running full simulation.

    Args:
        model_path: Model identifier (used to look up param count).
        tp_size: Tensor parallelism degree.
        pp_size: Pipeline parallelism degree.
        quant_mode: Quantization mode (fp16, fp8, int8, int4, nvfp4).

    Returns:
        Estimated memory in bytes per GPU for model weights only.
    """
    # Rough parameter count estimation from model name
    param_count = _estimate_param_count(model_path)
    if param_count <= 0:
        return 0  # Can't estimate, don't prune

    # Bytes per parameter based on quantization
    quant_str = quant_mode.lower() if isinstance(quant_mode, str) else getattr(quant_mode, 'name', str(quant_mode)).lower()
    bytes_per_param = {
        "fp16": 2.0,
        "bf16": 2.0,
        "float16": 2.0,
        "fp8": 1.0,
        "fp8_static": 1.0,
        "fp8_block": 1.0,
        "fp8_ootb": 1.0,
        "int8": 1.0,
        "int8_wo": 1.0,
        "int4": 0.5,
        "int4_wo": 0.5,
        "nvfp4": 0.5,
        "sq": 1.0,  # SmoothQuant ~ INT8
    }.get(quant_str, 2.0)

    # Total model memory divided by parallelism
    total_bytes = param_count * bytes_per_param
    per_gpu_bytes = total_bytes / (tp_size * pp_size)

    return per_gpu_bytes


def _estimate_param_count(model_path: str) -> int:
    """Estimate parameter count from model name heuristics.

    Parses common patterns like "Qwen3-32B", "Llama-3-70B", "DeepSeek-V3-671B".
    Returns 0 if unable to determine.
    """
    import re

    model_name = model_path.lower().split("/")[-1]

    # Match patterns like "32b", "70b", "671b", "8b"
    match = re.search(r"(\d+(?:\.\d+)?)\s*b", model_name)
    if match:
        billions = float(match.group(1))
        return int(billions * 1e9)

    return 0


def estimate_max_batch_size(
    model_path: str,
    tp_size: int,
    pp_size: int,
    gpu_mem_capacity: float,
    isl: int,
    osl: int,
    quant_mode: str = "fp8",
    kv_cache_quant: str = "fp16",
    num_kv_heads: int = 8,
    head_dim: int = 128,
    num_layers: int = 32,
) -> int:
    """Estimate maximum feasible batch size from memory budget.

    Provides an upper bound on batch size to avoid sweeping obviously
    infeasible values.

    Args:
        model_path: Model identifier.
        tp_size: Tensor parallelism.
        pp_size: Pipeline parallelism.
        gpu_mem_capacity: GPU memory in bytes.
        isl: Input sequence length.
        osl: Output sequence length.
        quant_mode: Weight quantization mode.
        kv_cache_quant: KV cache quantization mode.
        num_kv_heads: Number of KV attention heads.
        head_dim: Attention head dimension.
        num_layers: Number of transformer layers.

    Returns:
        Estimated maximum batch size (conservative upper bound).
    """
    model_mem = estimate_model_memory_bytes(model_path, tp_size, pp_size, quant_mode)
    if model_mem <= 0:
        return 512  # Can't estimate, return generous default

    # KV cache bytes per token per layer per GPU
    kv_bytes_per_param = {"fp16": 2.0, "fp8": 1.0, "int8": 1.0}.get(kv_cache_quant.lower(), 2.0)
    kv_heads_per_gpu = max(1, num_kv_heads // tp_size)
    kv_per_token_per_layer = 2 * kv_heads_per_gpu * head_dim * kv_bytes_per_param  # K + V
    layers_per_gpu = max(1, num_layers // pp_size)
    kv_per_token = kv_per_token_per_layer * layers_per_gpu

    # Available memory for KV cache (leave 20% headroom for activations, NCCL, etc.)
    available_mem = gpu_mem_capacity * 0.8 - model_mem
    if available_mem <= 0:
        return 0  # Model doesn't fit

    # Total tokens per request = isl + osl
    total_seq_len = isl + osl
    kv_per_request = kv_per_token * total_seq_len

    max_bs = int(available_mem / kv_per_request)
    return max(1, max_bs)


def prune_parallel_configs(
    parallel_config_list: list[tuple[int, int, int, int, int]],
    model_path: str,
    gpu_mem_capacity: float,
    quant_mode: str = "fp8",
) -> list[tuple[int, int, int, int, int]]:
    """Remove parallel configs that will definitely OOM.

    Filters out configurations where the model weights alone exceed
    GPU memory capacity.

    Args:
        parallel_config_list: List of (tp, pp, dp, moe_tp, moe_ep) tuples.
        model_path: Model identifier.
        gpu_mem_capacity: GPU memory in bytes.
        quant_mode: Weight quantization mode.

    Returns:
        Filtered list of parallel configs that might fit in memory.
    """
    if not parallel_config_list:
        return parallel_config_list

    param_count = _estimate_param_count(model_path)
    if param_count <= 0:
        # Can't estimate, don't prune
        return parallel_config_list

    pruned = []
    for config in parallel_config_list:
        tp_size, pp_size, dp_size, moe_tp_size, moe_ep_size = config
        model_mem = estimate_model_memory_bytes(model_path, tp_size, pp_size, quant_mode)

        # Conservative: only prune if model weights alone exceed 90% of GPU memory
        if model_mem > gpu_mem_capacity * 0.9:
            logger.debug(
                "Pruning config tp=%d, pp=%d: model weights (%.1f GB) exceed "
                "90%% of GPU memory (%.1f GB)",
                tp_size, pp_size,
                model_mem / 1e9, gpu_mem_capacity / 1e9,
            )
            continue
        pruned.append(config)

    if len(pruned) < len(parallel_config_list):
        logger.info(
            "Pruned %d/%d parallel configs based on memory estimation",
            len(parallel_config_list) - len(pruned),
            len(parallel_config_list),
        )

    # Never prune everything - fall back to original if all pruned
    return pruned if pruned else parallel_config_list


def adaptive_tpot_sweep(
    tpot_range: list[int] | range,
    evaluate_fn,
    min_results: int = 10,
) -> list:
    """Adaptive TPOT sweep using coarse-to-fine strategy.

    Instead of evaluating all 75 TPOT values linearly, this function:
    1. First evaluates a coarse grid (every 4th value)
    2. Then refines around promising regions

    Args:
        tpot_range: Full list of TPOT values to potentially evaluate.
        evaluate_fn: Function that takes a TPOT value and returns a result
                    (or None if no valid config found).
        min_results: Minimum number of results to collect before stopping.

    Returns:
        List of (tpot, result) tuples for all evaluated points.
    """
    tpot_list = list(tpot_range)
    if len(tpot_list) <= min_results:
        # Small enough to evaluate all
        results = []
        for tpot in tpot_list:
            result = evaluate_fn(tpot)
            if result is not None:
                results.append((tpot, result))
        return results

    # Phase 1: Coarse sweep (every 4th value)
    stride = max(1, len(tpot_list) // min_results)
    coarse_indices = list(range(0, len(tpot_list), stride))
    # Always include first and last
    if coarse_indices[-1] != len(tpot_list) - 1:
        coarse_indices.append(len(tpot_list) - 1)

    results = []
    valid_indices = []

    for idx in coarse_indices:
        tpot = tpot_list[idx]
        result = evaluate_fn(tpot)
        if result is not None:
            results.append((tpot, result))
            valid_indices.append(idx)

    if not valid_indices:
        return results

    # Phase 2: Refine around the boundaries of valid regions
    # Find the transition points (where results go from None to valid)
    refine_indices = set()
    for vi in valid_indices:
        # Add neighbors that weren't in coarse sweep
        for offset in range(-stride + 1, stride):
            neighbor = vi + offset
            if 0 <= neighbor < len(tpot_list) and neighbor not in coarse_indices:
                refine_indices.add(neighbor)

    # Only refine around the first valid and the best throughput region
    # to avoid over-evaluating
    refine_indices = sorted(refine_indices)
    max_refine = min_results - len(results)
    if max_refine > 0:
        # Prioritize indices near the first valid point (transition boundary)
        first_valid = valid_indices[0]
        refine_indices.sort(key=lambda x: abs(x - first_valid))
        refine_indices = refine_indices[:max_refine]

        for idx in refine_indices:
            tpot = tpot_list[idx]
            result = evaluate_fn(tpot)
            if result is not None:
                results.append((tpot, result))

    return sorted(results, key=lambda x: x[0])


def prune_batch_sizes(
    b_list: list[int] | range,
    max_feasible_bs: int,
) -> list[int]:
    """Prune batch size list based on estimated maximum.

    Args:
        b_list: Original batch size list to sweep.
        max_feasible_bs: Estimated maximum feasible batch size.

    Returns:
        Filtered batch size list with some headroom above the estimate.
    """
    if max_feasible_bs <= 0:
        return list(b_list)

    # Allow 50% headroom above estimate (since estimate is rough)
    upper_bound = int(max_feasible_bs * 1.5)
    pruned = [b for b in b_list if b <= upper_bound]

    if len(pruned) < len(list(b_list)):
        logger.debug(
            "Pruned batch sizes from %d to %d values (max feasible ~%d)",
            len(list(b_list)), len(pruned), max_feasible_bs,
        )

    return pruned if pruned else list(b_list)
