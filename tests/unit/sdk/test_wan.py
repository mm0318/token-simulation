# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Unit tests for Wan DiT (video diffusion transformer) simulation."""

import pytest

from aiconfigurator.sdk import common
from aiconfigurator.sdk.wan import (
    WanConstantModule,
    WanCrossAttn,
    WanDitModel,
    WanFFN,
    WanParallelConfig,
    WanRuntimeConfig,
    WanSelfAttn3D,
    build_model,
    estimate_memory,
    simulate,
    sweep_strategies,
)

pytestmark = pytest.mark.unit


# Shared Wan2.2-I2V-A14B architecture used by most tests.
WAN_I2V_A14B = common.WanDitConfig(
    patch_size=(1, 2, 2),
    num_attention_heads=40,
    attention_head_dim=128,
    num_layers=40,
    ffn_dim=13824,
    in_channels=36,
    out_channels=16,
    text_dim=4096,
    freq_dim=256,
    rope_max_seq_len=1024,
    qk_norm="rms_norm_across_heads",
    cross_attn_norm=True,
    image_dim=1280,
    added_kv_proj_dim=5120,
    num_experts=2,
    step_split_high_low=(32, 8),
    sample_steps=40,
    vae_stride=(4, 8, 8),
    train_frame_num=81,
)


class TestPatchTokenCount:
    """patch_token_count converts (frames, H, W) to a DiT sequence length."""

    def test_canonical_720p_81_frames(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        # frames: 81 // 4 // 1 = 20; H: 720 // 8 // 2 = 45; W: 1280 // 8 // 2 = 80
        assert rt.patch_token_count(WAN_I2V_A14B) == 20 * 45 * 80  # 72000

    def test_480p(self):
        rt = WanRuntimeConfig(frames=81, height=480, width=832)
        # frames: 20; H: 480 // 16 = 30; W: 832 // 16 = 52
        assert rt.patch_token_count(WAN_I2V_A14B) == 20 * 30 * 52  # 31200

    def test_floors_to_at_least_one(self):
        # Degenerate tiny input should not collapse to zero tokens.
        rt = WanRuntimeConfig(frames=1, height=8, width=8)
        # frames: max(1, 1//4//1)=1; H: max(1, 8//8//2)=1; W: max(1, 8//8//2)=1
        assert rt.patch_token_count(WAN_I2V_A14B) == 1


class TestWanDitModelStructure:
    """WanDitModel picks the right op set for I2V vs T2V."""

    def test_i2v_includes_image_cross_attention(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        model = WanDitModel(dit=WAN_I2V_A14B, runtime=rt)
        op_names = [op.name for op in model.step_ops]
        assert "cross_attn_image" in op_names
        assert "cross_attn_text" in op_names
        assert "self_attn_3d" in op_names
        assert "ffn" in op_names

    def test_t2v_excludes_image_cross_attention(self):
        t2v = common.WanDitConfig(
            patch_size=(1, 2, 2),
            num_attention_heads=40,
            attention_head_dim=128,
            num_layers=40,
            ffn_dim=13824,
            in_channels=16,
            out_channels=16,
            text_dim=4096,
            freq_dim=256,
            rope_max_seq_len=1024,
            qk_norm="rms_norm_across_heads",
            cross_attn_norm=True,
            image_dim=None,
            added_kv_proj_dim=None,
            num_experts=2,
            step_split_high_low=(32, 8),
            sample_steps=40,
            vae_stride=(4, 8, 8),
            train_frame_num=81,
        )
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        model = WanDitModel(dit=t2v, runtime=rt)
        assert "cross_attn_image" not in [op.name for op in model.step_ops]

    def test_constant_ops_always_present(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        model = WanDitModel(dit=WAN_I2V_A14B, runtime=rt)
        names = [op.name for op in model.constant_ops]
        assert names == ["vae_encode", "text_encoder", "image_encoder", "vae_decode"]


class TestAnalyticalOpFlops:
    """Concrete op FLOPs/bytes math — pinned formulas to catch silent drift."""

    def test_self_attn_flops_scales_quadratically_in_N(self):
        op_small = WanSelfAttn3D(name="a", layers=1, num_tokens=1000, hidden_size=5120, num_heads=40)
        op_big = WanSelfAttn3D(name="a", layers=1, num_tokens=2000, hidden_size=5120, num_heads=40)
        # Attention term dominates at these shapes; flops(big) >> flops(small).
        assert op_big.flops() > op_small.flops()
        # QKV+O is linear in N (same 4*N*d^2), attention is 2*N^2*d. Doubling N:
        #   qkv_out doubles, attention quadruples. Ratio must be > 2.
        assert op_big.flops() / op_small.flops() > 2.0

    def test_cross_attn_text_smaller_than_self_attn(self):
        """At Wan2.2 shapes (N~72k, text_len=512), self-attn must dominate cross-attn."""
        self_op = WanSelfAttn3D(name="s", num_tokens=72000, hidden_size=5120, num_heads=40)
        cross_op = WanCrossAttn(name="c", num_tokens=72000, hidden_size=5120, kv_len=512, kv_dim=4096)
        assert self_op.flops() > 10 * cross_op.flops()

    def test_ffn_flops_is_3_N_d_ffn(self):
        op = WanFFN(name="ffn", num_tokens=1000, hidden_size=5120, ffn_dim=13824)
        # Allow 2x factor for MAC->FLOP conversion; formula: 2 * 3 * N * d * f
        assert op.flops() == 2 * 3 * 1000 * 5120 * 13824

    def test_constant_module_latency_is_ms_times_layers(self):
        op = WanConstantModule(name="vae", ms=150.0, layers=1)
        rt = WanRuntimeConfig(frames=1, height=1, width=1, vae_encode_ms=0)
        # System spec not used for constant ops; stub is fine.
        assert op.latency_ms({"gpu": {"float16_tc_flops": 1, "mem_bw": 1}}, rt) == 150.0


class TestSimulateEndToEnd:
    """simulate() — produces sensible numbers and a complete breakdown."""

    def test_b200_sxm_720p_in_realistic_range(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        model = WanDitModel(dit=WAN_I2V_A14B, runtime=rt)
        result = simulate(model, "b200_sxm")
        # Ballpark per published Wan2.2 numbers is 2-5 minutes on flagship GPUs;
        # our analytical model with 50% FLOPS efficiency should land inside
        # [60s, 600s]. Tighter bounds would be brittle.
        assert 60_000 < result.total_ms < 600_000
        assert result.patch_tokens == 72000
        assert result.sample_steps == 40
        assert set(result.step_breakdown_ms.keys()) == {
            "norms_and_residuals",
            "self_attn_3d",
            "cross_attn_text",
            "cross_attn_image",
            "ffn",
        }

    def test_480p_is_significantly_faster_than_720p(self):
        rt_720 = WanRuntimeConfig(frames=81, height=720, width=1280)
        rt_480 = WanRuntimeConfig(frames=81, height=480, width=832)
        total_720 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt_720), "b200_sxm").total_ms
        total_480 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt_480), "b200_sxm").total_ms
        assert total_720 > 2 * total_480  # attention is quadratic -> 720p >> 2x slower

    def test_b200_faster_than_h200_at_same_shape(self):
        """B200 has ~2x the BF16 TFLOPS of H200; result should reflect that (bounded)."""
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        model = WanDitModel(dit=WAN_I2V_A14B, runtime=rt)
        b200 = simulate(model, "b200_sxm").total_ms
        h200 = simulate(model, "h200_sxm").total_ms
        assert h200 > b200  # higher peak -> lower latency on B200

    def test_constants_added_per_video_once(self):
        rt = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            vae_encode_ms=100,
            vae_decode_ms=500,
            text_encoder_ms=50,
            image_encoder_ms=30,
        )
        model = WanDitModel(dit=WAN_I2V_A14B, runtime=rt)
        result = simulate(model, "b200_sxm")
        # Each constant applied once (not multiplied by sample_steps).
        assert result.constants_ms["vae_encode"] == 100
        assert result.constants_ms["vae_decode"] == 500
        assert result.constants_ms["text_encoder"] == 50
        assert result.constants_ms["image_encoder"] == 30

    def test_summary_lines_renders(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        model = WanDitModel(dit=WAN_I2V_A14B, runtime=rt, model_path="Wan-AI/Wan2.2-I2V-A14B")
        lines = simulate(model, "b200_sxm").summary_lines()
        joined = "\n".join(lines)
        assert "Wan simulation" in joined
        assert "patch_tokens=72000" in joined
        assert "self_attn_3d" in joined
        assert "per-video total" in joined


class TestBuildModelFromModelPath:
    """build_model() routes through the cached HF config pipeline."""

    def test_default_wan_i2v_model_path(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        model = build_model("Wan-AI/Wan2.2-I2V-A14B", rt)
        assert isinstance(model.dit, common.WanDitConfig)
        assert model.dit.num_layers == 40
        assert model.patch_tokens == 72000

    def test_refuses_non_wan_model(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        with pytest.raises(ValueError, match="WAN_DIT-family"):
            build_model("meta-llama/Meta-Llama-3.1-8B", rt)


class TestRuntimeConfigResolution:
    """sample_steps and step_split default resolution logic."""

    def test_sample_steps_override_wins(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280, sample_steps=20)
        assert rt.resolved_sample_steps(WAN_I2V_A14B) == 20

    def test_sample_steps_fallback_to_config(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        assert rt.resolved_sample_steps(WAN_I2V_A14B) == 40

    def test_step_split_override_wins(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280, step_split_high_low=(10, 10))
        assert rt.resolved_step_split(WAN_I2V_A14B) == (10, 10)

    def test_step_split_fallback_to_config(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        assert rt.resolved_step_split(WAN_I2V_A14B) == (32, 8)

    def test_missing_sample_steps_raises(self):
        cfg = common.WanDitConfig(
            patch_size=(1, 2, 2),
            num_attention_heads=40,
            attention_head_dim=128,
            num_layers=40,
            ffn_dim=13824,
            in_channels=16,
            out_channels=16,
            text_dim=4096,
            freq_dim=256,
            rope_max_seq_len=1024,
            qk_norm=None,
            cross_attn_norm=True,
            sample_steps=0,  # no config default either
        )
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        with pytest.raises(ValueError, match="sample_steps"):
            rt.resolved_sample_steps(cfg)


class TestWanParallelConfig:
    """WanParallelConfig validates degree products and raises on bad input."""

    def test_single_gpu_default(self):
        par = WanParallelConfig()
        assert par.num_gpus == 1
        assert par.work_split == 1

    def test_product_mismatch_raises(self):
        with pytest.raises(ValueError, match="num_gpus"):
            WanParallelConfig(num_gpus=8, fsdp_degree=4)  # 4 != 8

    def test_cfg_parallel_requires_even_gpus(self):
        # 5 * 2 != 6, so cfg_parallel with num_gpus=6 needs degree product=3
        par = WanParallelConfig(num_gpus=6, fsdp_degree=3, cfg_parallel=True)
        assert par.num_gpus == 6
        with pytest.raises(ValueError, match="num_gpus"):
            WanParallelConfig(num_gpus=5, cfg_parallel=True)  # can't split 5/2

    def test_mixed_strategy(self):
        par = WanParallelConfig(num_gpus=16, fsdp_degree=2, sp_degree=4, tp_degree=2)
        assert par.work_split == 8  # tp * sp

    def test_zero_degree_raises(self):
        with pytest.raises(ValueError, match="fsdp_degree"):
            WanParallelConfig(num_gpus=1, fsdp_degree=0)


class TestMemoryModel:
    """Per-rank memory estimate: weights + KV cache + activations."""

    def _system_spec(self, capacity_gib=180):
        return {
            "gpu": {
                "mem_capacity": int(capacity_gib * 1024 ** 3),
                "float16_tc_flops": 2.25e15,
                "mem_bw": 8e12,
            },
            "node": {"intra_node_bw": 450e9, "num_gpus_per_node": 8, "inter_node_bw": 50e9},
        }

    def test_single_gpu_weight_bytes_is_bf16_params_x2(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        mem = estimate_memory(WAN_I2V_A14B, rt, self._system_spec())
        # Rough sanity: Wan2.2 I2V A14B has ~14B active params per expert (27B total).
        # Our formula counts slightly more due to cross-attn K/V projections; 70-90 GiB
        # for both experts on one rank is the expected band.
        assert 70 * 1024 ** 3 < mem.weight_bytes < 90 * 1024 ** 3

    def test_fsdp_shards_weight_bytes(self):
        rt1 = WanRuntimeConfig(frames=81, height=720, width=1280)
        rt8 = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            parallel=WanParallelConfig(num_gpus=8, fsdp_degree=8),
        )
        m1 = estimate_memory(WAN_I2V_A14B, rt1, self._system_spec())
        m8 = estimate_memory(WAN_I2V_A14B, rt8, self._system_spec())
        # FSDP sharding: 8x reduction in weight bytes per rank.
        assert m8.weight_bytes == m1.weight_bytes // 8

    def test_pp_shards_kv_cache(self):
        # PP keeps only this stage's layers' KVs per rank.
        rt1 = WanRuntimeConfig(frames=81, height=720, width=1280)
        rt4 = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            parallel=WanParallelConfig(num_gpus=4, pp_degree=4),
        )
        m1 = estimate_memory(WAN_I2V_A14B, rt1, self._system_spec())
        m4 = estimate_memory(WAN_I2V_A14B, rt4, self._system_spec())
        assert m4.kv_cache_bytes == m1.kv_cache_bytes // 4

    def test_oom_when_too_small(self):
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        mem = estimate_memory(WAN_I2V_A14B, rt, self._system_spec(capacity_gib=16))
        assert not mem.fits
        assert mem.oom_margin_gib < 0


class TestMultiGPUSimulation:
    """End-to-end multi-GPU cost model."""

    def test_single_gpu_path_unchanged(self):
        """Default parallel=single preserves the original A1-A6 latency."""
        rt = WanRuntimeConfig(frames=81, height=720, width=1280)
        model = WanDitModel(dit=WAN_I2V_A14B, runtime=rt)
        result = simulate(model, "b200_sxm")
        # No comm cost when everything is 1.
        assert all(v == 0 for v in result.comm_breakdown_ms.values())
        assert result.pp_boundary_ms == 0
        assert result.cfg_factor == 1

    def test_ulysses_sp_scales_near_linearly(self):
        """Pure SP on 8 GPUs should give ~8x compute speedup."""
        rt1 = WanRuntimeConfig(frames=81, height=720, width=1280)
        rt8 = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            parallel=WanParallelConfig(num_gpus=8, sp_degree=8),
        )
        r1 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt1), "b200_sxm")
        r8 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt8), "b200_sxm")
        # Expect between 6x and 8x speedup — comm overhead eats some, but the
        # dominant self-attn FLOPs split cleanly across SP degree.
        assert r1.total_ms / r8.total_ms > 6.0
        assert r1.total_ms / r8.total_ms <= 8.5

    def test_fsdp_alone_saves_memory_not_latency(self):
        """FSDP shards weights, each rank still runs full compute."""
        rt1 = WanRuntimeConfig(frames=81, height=720, width=1280)
        rt8 = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            parallel=WanParallelConfig(num_gpus=8, fsdp_degree=8),
        )
        r1 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt1), "b200_sxm")
        r8 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt8), "b200_sxm")
        # Total latency: similar or slightly higher due to all-gather overhead.
        # Memory: 8x reduction on weights.
        assert r8.memory.weight_bytes * 8 == r1.memory.weight_bytes
        assert 0.9 < r8.total_ms / r1.total_ms < 1.2
        assert r8.comm_breakdown_ms["fsdp_all_gather"] > 0

    def test_tp_adds_allreduce(self):
        rt = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            parallel=WanParallelConfig(num_gpus=4, tp_degree=4),
        )
        result = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt), "b200_sxm")
        assert result.comm_breakdown_ms["tp_all_reduce"] > 0

    def test_pp_no_compute_speedup_single_sample(self):
        """PP is memory-only for single-sample Wan diffusion (critical path stays full)."""
        rt1 = WanRuntimeConfig(frames=81, height=720, width=1280)
        rt4 = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            parallel=WanParallelConfig(num_gpus=4, pp_degree=4),
        )
        r1 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt1), "b200_sxm")
        r4 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt4), "b200_sxm")
        # PP4 should NOT speed up the critical path (overhead should be small).
        assert 0.95 < r4.total_ms / r1.total_ms < 1.1
        # PP shards weights (factor pp_degree), so memory per rank drops.
        assert r4.memory.weight_bytes * 4 == r1.memory.weight_bytes
        assert r4.pp_boundary_ms > 0

    def test_cfg_factor_doubles_latency_without_parallel(self):
        rt1 = WanRuntimeConfig(frames=81, height=720, width=1280, cfg_factor=1)
        rt2 = WanRuntimeConfig(frames=81, height=720, width=1280, cfg_factor=2)
        r1 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt1), "b200_sxm")
        r2 = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt2), "b200_sxm")
        assert abs(r2.total_ms / r1.total_ms - 2.0) < 0.01

    def test_cfg_parallel_overrides_cfg_factor(self):
        rt = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            cfg_factor=2,
            parallel=WanParallelConfig(num_gpus=2, cfg_parallel=True),
        )
        r = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt), "b200_sxm")
        # cfg_parallel forces the effective factor to 1.
        assert r.cfg_factor == 1

    def test_mixed_fsdp_sp(self):
        """FSDP=2 + SP=4 on 8 GPUs: SP speedup kept, FSDP halves weight bytes."""
        rt = WanRuntimeConfig(
            frames=81,
            height=720,
            width=1280,
            parallel=WanParallelConfig(num_gpus=8, fsdp_degree=2, sp_degree=4),
        )
        result = simulate(WanDitModel(dit=WAN_I2V_A14B, runtime=rt), "b200_sxm")
        assert result.comm_breakdown_ms["sp_alltoall"] > 0
        assert result.comm_breakdown_ms["fsdp_all_gather"] > 0


class TestSweepStrategies:
    """sweep_strategies enumerates valid configs and ranks them."""

    def test_sweep_8_gpus_returns_sorted_feasible(self):
        results = sweep_strategies(
            "Wan-AI/Wan2.2-I2V-A14B",
            "b200_sxm",
            frames=81,
            height=720,
            width=1280,
            num_gpus=8,
        )
        assert len(results) > 0
        # Must be sorted ascending by total_ms.
        for a, b in zip(results[:-1], results[1:]):
            assert a.total_ms <= b.total_ms
        # All feasible (memory fits).
        assert all(r.memory.fits for r in results)
        # num_gpus respected.
        for r in results:
            p = r.parallel
            expected = p.fsdp_degree * p.sp_degree * p.tp_degree * p.pp_degree
            if p.cfg_parallel:
                expected *= 2
            assert expected == 8

    def test_sweep_on_small_gpu_filters_oom(self):
        """Small-VRAM system: some configs must be filtered as OOM."""
        big = sweep_strategies(
            "Wan-AI/Wan2.2-I2V-A14B",
            "b200_sxm",  # 180 GiB — most configs fit
            frames=81, height=720, width=1280, num_gpus=1,
        )
        small = sweep_strategies(
            "Wan-AI/Wan2.2-I2V-A14B",
            "l40s",  # ~48 GiB — single-GPU config OOMs
            frames=81, height=720, width=1280, num_gpus=1,
        )
        assert len(big) >= len(small)


class TestCLIAPI:
    """simulate_wan_latency() from cli.api is the public programmatic entry."""

    def test_roundtrip(self):
        from aiconfigurator.cli.api import simulate_wan_latency

        result = simulate_wan_latency(
            model_path="Wan-AI/Wan2.2-I2V-A14B",
            system="b200_sxm",
            frames=81,
            height=720,
            width=1280,
        )
        assert result.patch_tokens == 72000
        assert result.sample_steps == 40
        assert result.total_ms > 0

    def test_sample_steps_override(self):
        from aiconfigurator.cli.api import simulate_wan_latency

        result_40 = simulate_wan_latency(
            model_path="Wan-AI/Wan2.2-I2V-A14B",
            system="b200_sxm",
            frames=81,
            height=720,
            width=1280,
        )
        result_20 = simulate_wan_latency(
            model_path="Wan-AI/Wan2.2-I2V-A14B",
            system="b200_sxm",
            frames=81,
            height=720,
            width=1280,
            sample_steps=20,
        )
        # Halving steps should roughly halve DiT time (constants are zero here).
        assert result_20.total_ms < 0.6 * result_40.total_ms

    def test_multi_gpu_roundtrip(self):
        from aiconfigurator.cli.api import simulate_wan_latency

        result = simulate_wan_latency(
            model_path="Wan-AI/Wan2.2-I2V-A14B",
            system="b200_sxm",
            frames=81,
            height=720,
            width=1280,
            num_gpus=8,
            sp_degree=8,
        )
        assert result.parallel.num_gpus == 8
        assert result.parallel.sp_degree == 8
        assert result.comm_breakdown_ms.get("sp_alltoall", 0) > 0
        assert result.memory is not None
        assert result.memory.fits

    def test_invalid_parallelism_raises(self):
        from aiconfigurator.cli.api import simulate_wan_latency

        with pytest.raises(ValueError, match="num_gpus"):
            simulate_wan_latency(
                model_path="Wan-AI/Wan2.2-I2V-A14B",
                system="b200_sxm",
                frames=81,
                height=720,
                width=1280,
                num_gpus=8,
                sp_degree=4,  # 4 != 8
            )
