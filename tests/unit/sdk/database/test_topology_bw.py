# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
Tests for PerfDatabase._topology_bw and the legacy _get_p2p_bandwidth alias.

Spec (see plan: SGLang sim + DeepEP):
  - intra_node_bw: per-GPU unidirectional aggregate egress within the
    high-speed interconnect domain (size = num_gpus_per_node).
  - inter_node_bw: per-GPU egress across high-speed domains.
  - nvswitch (crossbar): pair / alltoall / ring all return intra_node_bw.
  - fullmesh (K_N, per-link = intra_node_bw / (N-1)):
        pair      -> per_link
        alltoall  -> (num_gpus - 1) * per_link
        ring      -> min(num_gpus - 1, N - 1) * per_link
  - num_gpus > num_gpus_per_node: returns inter_node_bw (or inter_rack_bw if
    set and num_gpus > num_gpus_per_rack).
"""
import pytest


def _set_topo(db, *, topology, intra_bw, inter_bw, n_per_node, **extra):
    db.system_spec["node"]["interconnect_topology"] = topology
    db.system_spec["node"]["intra_node_bw"] = intra_bw
    db.system_spec["node"]["inter_node_bw"] = inter_bw
    db.system_spec["node"]["num_gpus_per_node"] = n_per_node
    for k, v in extra.items():
        db.system_spec["node"][k] = v


# ---------- nvswitch (crossbar) ----------

class TestNvswitch:
    def test_alltoall_returns_intra_bw(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        assert stub_perf_db._topology_bw(8, role="alltoall") == 900e9
        assert stub_perf_db._topology_bw(4, role="alltoall") == 900e9
        assert stub_perf_db._topology_bw(2, role="alltoall") == 900e9

    def test_ring_returns_intra_bw(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="nvswitch", intra_bw=450e9, inter_bw=50e9, n_per_node=8)
        assert stub_perf_db._topology_bw(8, role="ring") == 450e9
        assert stub_perf_db._topology_bw(4, role="ring") == 450e9

    def test_pair_returns_intra_bw(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="nvswitch", intra_bw=450e9, inter_bw=50e9, n_per_node=8)
        assert stub_perf_db._topology_bw(2, role="pair") == 450e9


# ---------- fullmesh ----------

class TestFullmesh:
    """MI355X / Ascend 950PR style direct-mesh."""

    def test_alltoall_mi355x_aggregate_at_tp_n(self, stub_perf_db):
        # MI355X: N=8, intra=537.5 GB/s -> per_link = 537.5/7 = 76.78... GB/s
        # TP=8 alltoall: (8-1) * per_link = 537.5 GB/s
        # TP=4 alltoall: (4-1) * per_link = 230.36 GB/s
        # TP=2 alltoall: (2-1) * per_link = 76.78 GB/s
        _set_topo(stub_perf_db, topology="fullmesh", intra_bw=537.5e9, inter_bw=50e9, n_per_node=8)
        per_link = 537.5e9 / 7
        assert stub_perf_db._topology_bw(8, role="alltoall") == pytest.approx(7 * per_link)
        assert stub_perf_db._topology_bw(4, role="alltoall") == pytest.approx(3 * per_link)
        assert stub_perf_db._topology_bw(2, role="alltoall") == pytest.approx(per_link)

    def test_alltoall_ascend_950pr_4card(self, stub_perf_db):
        # Ascend 950PR: N=4, intra=150 GB/s -> per_link = 50 GB/s
        # TP=4 alltoall: 3 * 50 = 150 GB/s
        # TP=2 alltoall: 1 * 50 = 50 GB/s
        _set_topo(stub_perf_db, topology="fullmesh", intra_bw=150e9, inter_bw=50e9, n_per_node=4)
        assert stub_perf_db._topology_bw(4, role="alltoall") == pytest.approx(150e9)
        assert stub_perf_db._topology_bw(2, role="alltoall") == pytest.approx(50e9)

    def test_ring_uses_edge_chromatic_bound(self, stub_perf_db):
        # MI355X: ring at TP=N uses (N-1) parallel rings.
        _set_topo(stub_perf_db, topology="fullmesh", intra_bw=537.5e9, inter_bw=50e9, n_per_node=8)
        per_link = 537.5e9 / 7
        # TP=8 even -> num_rings = min(7, 7) = 7
        assert stub_perf_db._topology_bw(8, role="ring") == pytest.approx(7 * per_link)
        # TP=4 even -> num_rings = min(3, 7) = 3
        assert stub_perf_db._topology_bw(4, role="ring") == pytest.approx(3 * per_link)
        # TP=2 -> 1 link
        assert stub_perf_db._topology_bw(2, role="ring") == pytest.approx(per_link)

    def test_pair_returns_per_link(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="fullmesh", intra_bw=150e9, inter_bw=50e9, n_per_node=4)
        assert stub_perf_db._topology_bw(4, role="pair") == pytest.approx(50e9)
        assert stub_perf_db._topology_bw(2, role="pair") == pytest.approx(50e9)


# ---------- legacy topology strings (backward compat) ----------

class TestLegacyTopologyStrings:
    def test_xgmi_fullmesh_string_treated_as_fullmesh(self, stub_perf_db):
        # legacy mi308x/mi355x yaml may still say xgmi_fullmesh in the wild
        _set_topo(stub_perf_db, topology="xgmi_fullmesh", intra_bw=448e9, inter_bw=50e9, n_per_node=8)
        per_link = 448e9 / 7
        assert stub_perf_db._topology_bw(4, role="alltoall") == pytest.approx(3 * per_link)

    def test_pcie_star_string_treated_as_nvswitch(self, stub_perf_db):
        # legacy yamls said pcie_star -> crossbar semantics
        _set_topo(stub_perf_db, topology="pcie_star", intra_bw=48e9, inter_bw=50e9, n_per_node=8)
        assert stub_perf_db._topology_bw(8, role="alltoall") == 48e9
        assert stub_perf_db._topology_bw(4, role="ring") == 48e9


# ---------- inter-domain (cross-node) ----------

class TestInterDomain:
    def test_cross_node_returns_inter_node_bw(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        assert stub_perf_db._topology_bw(16, role="alltoall") == 50e9
        assert stub_perf_db._topology_bw(16, role="ring") == 50e9

    def test_cross_node_fullmesh_also_uses_inter(self, stub_perf_db):
        # 950PR: domain=4, ep_size=8 spans 2 super-nodes -> inter
        _set_topo(stub_perf_db, topology="fullmesh", intra_bw=150e9, inter_bw=50e9, n_per_node=4)
        assert stub_perf_db._topology_bw(8, role="alltoall") == 50e9

    def test_cross_rack_uses_inter_rack_bw_when_set(self, stub_perf_db):
        _set_topo(
            stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8,
            num_gpus_per_rack=64, inter_rack_bw=10e9,
        )
        # 16 GPUs: > node, <= rack -> inter_node_bw
        assert stub_perf_db._topology_bw(16, role="alltoall") == 50e9
        # 128 GPUs: > rack -> inter_rack_bw
        assert stub_perf_db._topology_bw(128, role="alltoall") == 10e9

    def test_cross_rack_falls_back_to_inter_node_when_unset(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="nvswitch", intra_bw=900e9, inter_bw=50e9, n_per_node=8)
        # huge num_gpus, no inter_rack_bw set -> falls back to inter_node_bw
        assert stub_perf_db._topology_bw(1024, role="alltoall") == 50e9


# ---------- legacy alias _get_p2p_bandwidth ----------

class TestLegacyAlias:
    def test_alias_passes_through_to_topology_bw(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="fullmesh", intra_bw=150e9, inter_bw=50e9, n_per_node=4)
        assert stub_perf_db._get_p2p_bandwidth(4, collective="alltoall") == pytest.approx(150e9)
        assert stub_perf_db._get_p2p_bandwidth(4, collective="ring") == pytest.approx(150e9)
        assert stub_perf_db._get_p2p_bandwidth(2, collective="ring") == pytest.approx(50e9)

    def test_alias_default_collective_is_ring(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="fullmesh", intra_bw=150e9, inter_bw=50e9, n_per_node=4)
        assert stub_perf_db._get_p2p_bandwidth(4) == stub_perf_db._topology_bw(4, role="ring")


# ---------- edge cases ----------

class TestEdgeCases:
    def test_single_gpu_returns_intra(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="fullmesh", intra_bw=150e9, inter_bw=50e9, n_per_node=4)
        assert stub_perf_db._topology_bw(1, role="alltoall") == 150e9
        assert stub_perf_db._topology_bw(1, role="ring") == 150e9

    def test_unknown_topology_defaults_to_nvswitch(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="something_weird", intra_bw=100e9, inter_bw=50e9, n_per_node=8)
        assert stub_perf_db._topology_bw(4, role="alltoall") == 100e9
        assert stub_perf_db._topology_bw(4, role="ring") == 100e9

    def test_empty_topology_defaults_to_nvswitch(self, stub_perf_db):
        _set_topo(stub_perf_db, topology="", intra_bw=100e9, inter_bw=50e9, n_per_node=8)
        assert stub_perf_db._topology_bw(4, role="alltoall") == 100e9
