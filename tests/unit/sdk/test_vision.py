# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Unit tests for the vision-tower simulator (VL models)."""

import pytest

from aiconfigurator.sdk import common
from aiconfigurator.sdk.vision import (
    VisionMergerMLP,
    VisionParallelConfig,
    VisionRuntimeConfig,
    VisionTowerModel,
    ViTFFN,
    ViTSelfAttn,
    build_vision_model,
    estimate_vision_memory,
    simulate_vision,
)

pytestmark = pytest.mark.unit


# Reference: Qwen3-VL-2B-Thinking-FP8 vision_config.
QWEN3_VL_2B_VISION = common.VisionTowerConfig(
    hidden_size=1152,
    intermediate_size=4304,
    num_attention_heads=16,
    num_hidden_layers=24,
    patch_size=16,
    spatial_merge_size=2,
    temporal_patch_size=2,
    in_channels=3,
    out_hidden_size=2048,
    num_position_embeddings=2304,
    hidden_act="gelu_pytorch_tanh",
    deepstack_visual_indexes=(5, 11, 17),
)


class TestParallelConfig:
    def test_default_single_gpu(self):
        par = VisionParallelConfig()
        assert par.num_gpus == 1
        assert par.tp_degree == 1
        assert par.fsdp_degree == 1

    def test_product_mismatch_raises(self):
        with pytest.raises(ValueError, match="num_gpus"):
            VisionParallelConfig(num_gpus=8, tp_degree=4)  # 4 != 8

    def test_zero_degree_raises(self):
        with pytest.raises(ValueError, match="tp_degree"):
            VisionParallelConfig(num_gpus=1, tp_degree=0)

    def test_mixed_tp_fsdp(self):
        par = VisionParallelConfig(num_gpus=8, tp_degree=2, fsdp_degree=4)
        assert par.num_gpus == 8


class TestPatchTokenCount:
    def test_1024x1024(self):
        rt = VisionRuntimeConfig(image_size=(1024, 1024))
        # 1024/16 = 64 per side → 64*64 = 4096 raw patches
        assert rt.patch_token_count(QWEN3_VL_2B_VISION) == 4096

    def test_llm_tokens_after_spatial_merge(self):
        rt = VisionRuntimeConfig(image_size=(1024, 1024))
        # spatial_merge_size=2 → 4x reduction → 1024 LLM tokens
        assert rt.visual_tokens_for_llm(QWEN3_VL_2B_VISION) == 1024

    def test_multi_image_sums(self):
        rt = VisionRuntimeConfig(image_size=(512, 512), num_images=4)
        # (512/16)² = 1024 per image × 4 images = 4096 patches
        assert rt.patch_token_count(QWEN3_VL_2B_VISION) == 4096

    def test_batch_multiplies(self):
        rt = VisionRuntimeConfig(image_size=(512, 512), batch_size=8)
        assert rt.patch_token_count(QWEN3_VL_2B_VISION) == 1024 * 8


class TestOpFlops:
    def test_self_attn_scales_quadratically(self):
        small = ViTSelfAttn(name="s", num_tokens=500, hidden_size=1152, num_heads=16)
        big = ViTSelfAttn(name="s", num_tokens=1000, hidden_size=1152, num_heads=16)
        # attention term quadratic; qkv term linear → ratio > 2.
        assert big.flops() / small.flops() > 2.0

    def test_ffn_flops_formula(self):
        op = ViTFFN(name="f", num_tokens=1000, hidden_size=1152, intermediate_size=4304)
        # 2 × 2 × N × d × inter (up + down, each 2*N*d*inter)
        assert op.flops() == 2 * 2 * 1000 * 1152 * 4304

    def test_merger_out_token_count(self):
        op = VisionMergerMLP(
            name="m",
            num_tokens_in=4096,
            hidden_size=1152,
            out_hidden_size=2048,
            spatial_merge_size=2,
        )
        assert op.num_tokens_out == 4096 // 4


class TestVisionTowerModel:
    def test_builds_expected_ops(self):
        rt = VisionRuntimeConfig(image_size=(1024, 1024))
        model = VisionTowerModel(vision=QWEN3_VL_2B_VISION, runtime=rt)
        names = [op.name for op in model.step_ops]
        assert "patch_embed" in names
        assert "self_attn" in names
        assert "ffn" in names
        assert "merger" in names
        # DeepStack adds 3 extra mergers.
        assert sum(1 for n in names if "deepstack" in n) == 3

    def test_patch_and_llm_token_counts(self):
        rt = VisionRuntimeConfig(image_size=(1024, 1024))
        model = VisionTowerModel(vision=QWEN3_VL_2B_VISION, runtime=rt)
        assert model.patch_tokens == 4096
        assert model.llm_tokens == 1024


class TestMemoryModel:
    def _system(self, cap_gib=180):
        return {
            "gpu": {
                "mem_capacity": int(cap_gib * 1024 ** 3),
                "float16_tc_flops": 2.25e15,
                "mem_bw": 8e12,
            },
            "node": {"intra_node_bw": 450e9, "num_gpus_per_node": 8, "inter_node_bw": 50e9},
        }

    def test_weight_bytes_reasonable(self):
        rt = VisionRuntimeConfig(image_size=(1024, 1024))
        mem = estimate_vision_memory(QWEN3_VL_2B_VISION, rt, self._system())
        # ~300-600M params × 2 bytes → 0.6-1.2 GiB
        assert 0.5 * 1024 ** 3 < mem.weight_bytes < 1.5 * 1024 ** 3

    def test_tp_shards_weights_and_activations(self):
        rt1 = VisionRuntimeConfig(image_size=(1024, 1024))
        rt8 = VisionRuntimeConfig(
            image_size=(1024, 1024),
            parallel=VisionParallelConfig(num_gpus=8, tp_degree=8),
        )
        m1 = estimate_vision_memory(QWEN3_VL_2B_VISION, rt1, self._system())
        m8 = estimate_vision_memory(QWEN3_VL_2B_VISION, rt8, self._system())
        assert m8.weight_bytes == m1.weight_bytes // 8

    def test_fsdp_shards_weights(self):
        rt = VisionRuntimeConfig(
            image_size=(1024, 1024),
            parallel=VisionParallelConfig(num_gpus=4, fsdp_degree=4),
        )
        m = estimate_vision_memory(QWEN3_VL_2B_VISION, rt, self._system())
        rt1 = VisionRuntimeConfig(image_size=(1024, 1024))
        m1 = estimate_vision_memory(QWEN3_VL_2B_VISION, rt1, self._system())
        assert m.weight_bytes == m1.weight_bytes // 4


class TestSimulateVision:
    def test_single_gpu_produces_sane_range(self):
        rt = VisionRuntimeConfig(image_size=(1024, 1024))
        model = VisionTowerModel(vision=QWEN3_VL_2B_VISION, runtime=rt)
        result = simulate_vision(model, "b200_sxm")
        # 2B ViT at 4096 tokens → few ms on B200.
        assert 0.5 < result.vision_ms < 50.0
        assert result.patch_tokens == 4096
        assert result.llm_tokens == 1024
        # No comm on single GPU.
        assert all(v == 0 for v in result.comm_breakdown_ms.values())

    def test_tp_adds_allreduce(self):
        rt = VisionRuntimeConfig(
            image_size=(1024, 1024),
            parallel=VisionParallelConfig(num_gpus=4, tp_degree=4),
        )
        model = VisionTowerModel(vision=QWEN3_VL_2B_VISION, runtime=rt)
        result = simulate_vision(model, "b200_sxm")
        assert result.comm_breakdown_ms["tp_all_reduce"] > 0
        assert result.comm_breakdown_ms["fsdp_all_gather"] == 0

    def test_fsdp_adds_allgather(self):
        rt = VisionRuntimeConfig(
            image_size=(1024, 1024),
            parallel=VisionParallelConfig(num_gpus=4, fsdp_degree=4),
        )
        model = VisionTowerModel(vision=QWEN3_VL_2B_VISION, runtime=rt)
        result = simulate_vision(model, "b200_sxm")
        assert result.comm_breakdown_ms["fsdp_all_gather"] > 0


class TestBuildVisionModel:
    def test_load_qwen3vl_cached(self):
        rt = VisionRuntimeConfig(image_size=(1024, 1024))
        model = build_vision_model("Qwen/Qwen3-VL-2B-Thinking-FP8", rt)
        assert isinstance(model.vision, common.VisionTowerConfig)
        assert model.vision.num_hidden_layers == 24
        assert model.vision.hidden_size == 1152
        assert model.vision.spatial_merge_size == 2
        assert model.vision.deepstack_visual_indexes == (5, 11, 17)
        assert model.patch_tokens == 4096
        assert model.llm_tokens == 1024

    def test_refuses_non_vl_model(self):
        rt = VisionRuntimeConfig(image_size=(1024, 1024))
        with pytest.raises(ValueError, match="vision_config"):
            build_vision_model("meta-llama/Meta-Llama-3.1-8B", rt)


class TestVLCompoundAPI:
    """simulate_vl_latency() combines vision + LLM and returns a VLEstimateResult."""

    def test_single_gpu_roundtrip(self):
        from aiconfigurator.cli.api import simulate_vl_latency

        result = simulate_vl_latency(
            model_path="Qwen/Qwen3-VL-2B-Thinking-FP8",
            system="b200_sxm",
            image_size=(1024, 1024),
            isl=1024,
            osl=128,
            batch_size=1,
            database_mode="EMPIRICAL",
        )
        assert result.visual_tokens_for_llm == 1024
        assert result.llm_effective_isl == 1024 + 1024
        assert result.vision_ms > 0
        assert result.llm_ttft_ms > 0
        assert result.total_ms == pytest.approx(
            result.vision_ms + result.llm_ttft_ms + 128 * result.llm_tpot_ms,
            rel=1e-6,
        )

    def test_multi_gpu_tp(self):
        from aiconfigurator.cli.api import simulate_vl_latency

        result = simulate_vl_latency(
            model_path="Qwen/Qwen3-VL-2B-Thinking-FP8",
            system="b200_sxm",
            image_size=(1024, 1024),
            isl=1024,
            osl=64,
            tp_size=8,
            vision_tp_degree=8,
            database_mode="EMPIRICAL",
        )
        assert result.llm_tp_size == 8
        assert result.vision_tp_degree == 8
        assert result.vision_comm_ms.get("tp_all_reduce", 0) > 0

    def test_vision_num_gpus_is_tp_times_fsdp(self):
        """simulate_vl_latency derives vision num_gpus from degree product."""
        from aiconfigurator.cli.api import simulate_vl_latency

        # tp=2, fsdp=4 → num_gpus=8 by construction.
        result = simulate_vl_latency(
            model_path="Qwen/Qwen3-VL-2B-Thinking-FP8",
            system="b200_sxm",
            image_size=(1024, 1024),
            vision_tp_degree=2,
            vision_fsdp_degree=4,
            isl=512,
            osl=32,
            database_mode="EMPIRICAL",
        )
        assert result.vision_tp_degree == 2
        assert result.vision_fsdp_degree == 4
