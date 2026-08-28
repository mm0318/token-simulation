# Topology and Communication Modeling

This doc defines the SDK's topology / bandwidth / MoE alltoall cost model.
It is the single source of truth for what `intra_node_bw`, `inter_node_bw`,
`num_gpus_per_node`, and `interconnect_topology` mean in `systems/*.yaml`,
and how `_topology_bw` and `query_moe_alltoall_*` derive collective costs.

## YAML field semantics

| field | semantics |
|---|---|
| `num_gpus_per_node` | size of the **high-speed interconnect domain** (NOT physical server GPU count). Cross-domain comm uses `inter_node_bw`. |
| `intra_node_bw` (Bytes/s) | per-GPU **unidirectional aggregate egress** within the high-speed domain. For a switch this is the NVLink/PCIe port bandwidth; for fullmesh this is `(N-1) × per_link_bw`. |
| `inter_node_bw` (Bytes/s) | per-GPU unidirectional egress to peers outside the high-speed domain (RDMA across servers, or PCIe/UPI across switch domains within one server). |
| `interconnect_topology` | one of `nvswitch` or `fullmesh`. PCIe-switch systems use `nvswitch` (the switch is a crossbar for GPU-GPU peer writes). |

## Topology categories

| topology | definition | examples |
|---|---|---|
| `nvswitch` | crossbar; any pair gets full port BW | NVIDIA NVSwitch (H100/H200/B200), GB/Rubin NVL Fabric, **PCIe switch** (RTX Pro 5000/6000, L40S, B60) |
| `fullmesh` | direct point-to-point links: each GPU has `N-1` peer links | AMD XGMI (MI308x/MI355x), Huawei Ascend UB (950PR) |

Legacy strings (`xgmi_fullmesh`, `xgmi`, `pcie_star`) are still recognized for
backward compatibility and map onto the categories above.

## Per-collective bandwidth (`PerfDatabase._topology_bw`)

```
given: num_gpus, role ∈ {ring, alltoall, pair}
       N = num_gpus_per_node, intra_bw, inter_bw, topology

if num_gpus > N:
    return inter_bw            # cross-domain, role-independent

if topology == nvswitch:
    return intra_bw            # crossbar: pair = ring = alltoall = port BW

if topology == fullmesh:
    per_link = intra_bw / (N - 1)
    if role == "pair":
        return per_link                                 # any 2 GPUs, 1 link
    if role == "alltoall":
        return (num_gpus - 1) × per_link                # N-1 links per GPU in parallel
    if role == "ring":
        return min(num_gpus - 1, N - 1) × per_link      # χ'(K_n) parallel rings
```

### Worked examples

- **MI355X** (`fullmesh`, N=8, intra=537.5 GB/s, per_link=76.8 GB/s):
  - TP8 alltoall: 7 × 76.8 = 537.6 GB/s ✓ (matches AMD spec)
  - TP4 alltoall: 3 × 76.8 = 230.4 GB/s ✓
  - TP2 alltoall: 1 × 76.8 = 76.8 GB/s ✓

- **Ascend 950PR** (`fullmesh`, N=4, intra=150 GB/s, per_link=50 GB/s):
  - TP4 alltoall: 3 × 50 = 150 GB/s ✓ (matches Huawei spec "allreduce 理论 150 GB/s")
  - TP8 (cross-switch): inter_node_bw = 50 GB/s

- **B300 NVSwitch** (`nvswitch`, N=8, intra=900 GB/s):
  - Any TP: 900 GB/s

- **RTX Pro 5000** (`nvswitch`, N=8, intra=48 GB/s):
  - PCIe 5.0 P2P, 8-GPU server abstracted as one big PCIe switch.

## MoE alltoall (dispatch + combine) cost model

`query_moe_alltoall_normal` (prefill) and `query_moe_alltoall_ll` (decode).
Used by SGLang's DeepEP path on NVIDIA, and by analogous rccl/HCCL alltoall
paths on AMD/Ascend.

### Per-rank payload

```
bytes_dispatch = num_tokens × topk × hidden × 1     (FP8)
bytes_combine  = num_tokens × topk × hidden × 2     (BF16, accumulation accuracy)
                                                    → combine ≈ 2× dispatch latency
```

### Intra/Inter split

When the EP group spans `n_inter` high-speed domains:

```
n_inter        = max(node_num, 1)
ep_size        = n_inter × N
cross_node_frac= 0           if n_inter == 1
                 (n_inter-1)/n_inter   otherwise   (uniform routing approximation)
```

(DeepSeek-V3 group-limited gating caps cross-node fanout at 4 nodes per
token. The simulator currently models the worst-case uniform.)

### Time

```
S_intra = bytes × (1 - cross_node_frac)
S_inter = bytes × cross_node_frac
T_intra = S_intra / (alltoall_bw_intra × eff_intra)
T_inter = S_inter / (inter_bw × eff_inter)
T       = max(T_intra, T_inter) + T_launch          (NVLink + RDMA overlap)
```

### Calibration constants (defined in `PerfDatabase`)

| constant | value | source |
|---|---|---|
| `_MOE_AT_EFF_INTRA_NVSWITCH` | 0.85 | DeepEP README H800: 153/160 GB/s on NVLink |
| `_MOE_AT_EFF_INTRA_FULLMESH` | 0.70 | MI355X NCCL alltoall ~67-71% of K_N theory |
| `_MOE_AT_EFF_INTER_NORMAL`   | 0.85 | DeepEP README RDMA on 32 GPUs |
| `_MOE_AT_EFF_INTER_LL`       | 0.55 | DeepEP LL pure-RDMA small-msg efficiency |
| `_MOE_AT_T_LAUNCH_NORMAL_S`  | 1e-5 (10 µs) | NVLink+RDMA fused launch |
| `_MOE_AT_T_LAUNCH_LL_S`      | 1e-4 (100 µs) | DeepEP LL table mid-range (EP=8 to 256) |

These can be tuned per-system if measurement data warrants it.

## Sim-only PerfDatabase

For systems without silicon kernel data (e.g. AMD/Ascend at the time of
this writing), `get_database(system, backend, "simulation")` returns a
`PerfDatabase` with empty silicon tables and `database_mode=HYBRID` by
default. SOL formulas (gemm, attention, MoE alltoall) fill in for missing
data; SILICON-only queries still raise.

`get_supported_databases(include_simulation=True)` (default) appends a
`"simulation"` version to every (system, backend) combination so that
webapp / CLI can offer it without manual data-dir scaffolding.

## How to actually exercise the MoE alltoall path

`query_moe_alltoall_normal/ll` fires when **both** of these hold:

1. `backend == "sglang"` (default in the breakdown CLIs). The trtllm
   path uses `query_trtllm_alltoall` for WideEP on SM100+ and falls back
   to `query_nccl` (`all_gather` / `reduce_scatter`) otherwise; vllm is
   similar.
2. `model_config.moe_backend == "deepep_moe"` — set by passing
   `--enable-wideep` to the breakdown CLIs. **This flag defaults OFF**,
   matching SGLang's own `--moe-a2a-backend=none` default.

### When to leave `--enable-wideep` OFF (the default)

This is the right choice when you want the report to mirror what SGLang
*actually runs* in the field:

- Single-node Qwen3 / Qwen3.5 / Qwen3-Next deployments. SGLang's
  community examples never use DeepEP for these; uniform top-k routing
  doesn't benefit from DeepEP's asymmetric NVLink+RDMA forwarding (which
  was designed for DeepSeek-V3's group-limited gating, `topk_per_node ≤
  4`). DeepEP's payload (`tokens × topk × hidden × bytes`) is in fact
  *larger* than NCCL `all_gather + reduce_scatter` over attention DP for
  these models, and DeepEP-normal disables CUDA graphs which hurts at
  small batch.
- Configurations where `ep_size != tp_size`. SGLang's DeepEP path
  requires `ep_size == tp_size`; if you turn the flag on under a
  different parallelism shape, SGLang silently promotes `ep_size` and
  the simulation no longer reflects the configuration you asked for.
- Single-server / intra-node small-EP work where the alltoall fits in
  one NVSwitch domain.

### When to turn `--enable-wideep` ON

- DeepSeek-V3 / V3.2 / R1 with EP ≥ 8 or cross-node EP. This is the
  scenario DeepEP was designed for and SGLang's official guides use.
- Studying *what would happen* if you switched to the DeepEP path on a
  given hardware — e.g. comparing DeepEP-normal vs NCCL all_gather on
  B300, or sizing inter-node RDMA when EP spans multiple super-pods.

### Verification snippets

```bash
# default (OFF) — matches SGLang's actual deployment of Qwen3.5
python -m tools.prefill_breakdown.analyze --system b300_sxm \
    --model Qwen/Qwen3.5-397B-A17B \
    --tp 1 --dp 4 --ep 4 --batch-size 1 --isl 4000
# MoE rows show: query_nccl all_gather + reduce_scatter on bw=900GB/s

# explicit ON — what would DeepEP cost here?
python -m tools.prefill_breakdown.analyze ... --enable-wideep
# MoE rows show: query_moe_alltoall_normal, "MoE-AllToAll tok=...·topk=...,
#                                            H=..., D+C=NB+MB, intra on bw=..."
```

The dispatch is decided in `MoEDispatch.query` in `sdk/operations.py`,
not per-model. So this works uniformly for `Qwen35Model`,
`DeepSeekModel`, `WideEPDeepSeekModel`, etc.
