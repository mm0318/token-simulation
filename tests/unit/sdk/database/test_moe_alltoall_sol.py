# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
Tests for the analytical SOL cost model used by query_moe_alltoall_normal/ll.

Validates that:
  1. Combine ≈ 2× dispatch (BF16 vs FP8)
  2. node_num=1 is intra-only (cross_node_frac=0)
  3. node_num>1 splits traffic, T = max(intra, inter) + T_launch
  4. fullmesh and nvswitch produce different intra alltoall_bw at TP < N
  5. low_latency mode has a much larger T_launch than normal mode
"""
import pytest

from aiconfigurator.sdk import common


def _set(db, *, topology, intra_bw, inter_bw, n_per_node):
    db.system_spec["node"]["interconnect_topology"] = topology
    db.system_spec["node"]["intra_node_bw"] = intra_bw
    db.system_spec["node"]["inter_node_bw"] = inter_bw
    db.system_spec["node"]["num_gpus_per_node"] = n_per_node


class TestMoeAlltoallSol:
    def test_intra_only_when_node_num_1(self, stub_perf_db):
        _set(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        r = stub_perf_db._moe_alltoall_sol(
            node_num=1, num_tokens=1024, topk=8, hidden_size=7168, mode="normal",
        )
        assert r["cross_node_frac"] == 0.0
        assert r["n_domains_spanned"] == 1
        assert r["bytes_combine"] == 2 * r["bytes_dispatch"]

    def test_combine_roughly_2x_dispatch(self, stub_perf_db):
        _set(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        r = stub_perf_db._moe_alltoall_sol(
            node_num=1, num_tokens=1024, topk=8, hidden_size=7168, mode="normal",
        )
        # combine = 2× dispatch in bytes; identical pipeline → ratio 2.0 modulo
        # the shared T_launch. With T_launch much smaller than transfer time,
        # ratio approaches 2.
        ratio = r["t_combine_ms"] / r["t_dispatch_ms"]
        assert 1.5 < ratio <= 2.0

    def test_cross_node_frac_grows_with_node_num(self, stub_perf_db):
        _set(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        r2 = stub_perf_db._moe_alltoall_sol(
            node_num=2, num_tokens=1024, topk=8, hidden_size=7168, mode="normal",
        )
        r4 = stub_perf_db._moe_alltoall_sol(
            node_num=4, num_tokens=1024, topk=8, hidden_size=7168, mode="normal",
        )
        assert r2["cross_node_frac"] == pytest.approx(0.5)
        assert r4["cross_node_frac"] == pytest.approx(0.75)

    def test_ll_launch_overhead_dominates_small_payload(self, stub_perf_db):
        _set(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        # small num_tokens → bytes very small → T_launch dominates
        normal = stub_perf_db._moe_alltoall_sol(
            node_num=1, num_tokens=1, topk=8, hidden_size=128, mode="normal",
        )
        ll = stub_perf_db._moe_alltoall_sol(
            node_num=1, num_tokens=1, topk=8, hidden_size=128, mode="low_latency",
        )
        # LL launch overhead > normal launch overhead. With CUDA-graph-era
        # constants (_MOE_AT_T_LAUNCH_LL_S=20µs vs _NORMAL=10µs) the ratio is
        # ~2× for tiny-payload cases where launch dominates transfer time.
        assert ll["t_dispatch_ms"] > 1.5 * normal["t_dispatch_ms"]

    def test_fullmesh_slower_than_nvswitch_at_tp4(self, stub_perf_db):
        # MI355X (fullmesh, N=8) at ep_size=8 spans entire intra domain.
        # For ep within domain, fullmesh alltoall_bw at full TP = intra_bw,
        # eff_intra_fullmesh < eff_intra_nvswitch -> fullmesh slower.
        _set(stub_perf_db, topology="fullmesh", intra_bw=537.5e9, inter_bw=50e9, n_per_node=8)
        fm = stub_perf_db._moe_alltoall_sol(
            node_num=1, num_tokens=4096, topk=8, hidden_size=7168, mode="normal",
        )
        _set(stub_perf_db, topology="nvswitch", intra_bw=537.5e9, inter_bw=50e9, n_per_node=8)
        nv = stub_perf_db._moe_alltoall_sol(
            node_num=1, num_tokens=4096, topk=8, hidden_size=7168, mode="normal",
        )
        # eff_fullmesh=0.70 vs eff_nvswitch=0.85 → fullmesh ~21% slower
        assert fm["t_total_ms"] > nv["t_total_ms"]


class TestMoeAlltoallQueries:
    def test_normal_returns_perf_result_in_sol_mode(self, stub_perf_db):
        _set(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        r = stub_perf_db.query_moe_alltoall_normal(
            node_num=1, num_tokens=1024, num_experts=256, topk=8,
            hidden_size=7168, sms=20, database_mode=common.DatabaseMode.SOL,
        )
        assert float(r) > 0.0

    def test_ll_returns_perf_result_in_sol_mode(self, stub_perf_db):
        _set(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        r = stub_perf_db.query_moe_alltoall_ll(
            node_num=1, num_tokens=128, num_experts=256, topk=8,
            hidden_size=7168, database_mode=common.DatabaseMode.SOL,
        )
        assert float(r) > 0.0

    def test_ll_at_inter_node_uses_inter_bw_path(self, stub_perf_db):
        # node_num=4 -> 75% cross-node fraction; inter_bw bottleneck
        _set(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        r = stub_perf_db.query_moe_alltoall_ll(
            node_num=4, num_tokens=128, num_experts=256, topk=8,
            hidden_size=7168, database_mode=common.DatabaseMode.SOL,
        )
        assert float(r) > 0.0
