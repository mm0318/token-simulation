# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
"""
Performance trace hook for SDK introspection.

Provides a thread-local tracer that :class:`PerfDatabase` query methods can emit
derivation records into. When no tracer is active, ``get_active()`` returns
``None`` and all emit call sites short-circuit with zero overhead.

Intended consumers: ``tools/prefill_breakdown`` / ``tools/decode_breakdown``
reports that want to show the exact SDK-internal formula, inputs, intermediates
(sol_math / sol_mem / scale_factor) and final latency for every operation the
backend queried, so readers can follow how TPOT / TTFT were derived.

Usage:

    from aiconfigurator.sdk import perf_trace
    with perf_trace.trace() as tracer:
        summary = session.run_static(mode="static_gen", runtime_config=rc)
    for entry in tracer.entries:
        ...

Authoring note: when adding a new ``query_*`` method to ``PerfDatabase``, emit a
trace record at every return path via ``self._emit_trace(...)``. See
``skills/add-sdk-trace-hook/SKILL.md`` for the required fields.
"""

from __future__ import annotations

import threading
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any


@dataclass
class TraceEntry:
    """One operator's derivation record.

    Fields:
        op_name: caller-side operation name (e.g. ``"generation_qkv_gemm"``),
            set by :meth:`PerfTracer.set_current_op` before ``op.query()``.
        op_class: Python class name of the ``Operation`` subclass
            (e.g. ``"GEMM"``, ``"MoE"``, ``"CustomAllReduce"``).
        query_fn: name of the :class:`PerfDatabase` method invoked
            (e.g. ``"query_gemm"``).
        mode: database mode actually used (``"SILICON"`` / ``"HYBRID"``
            / ``"EMPIRICAL"`` / ``"SOL"``).
        inputs: named operator inputs. Keys are short names (``m``, ``n``,
            ``k``, ``quant``, ``tp_size``, ``num_tokens`` …).
        hw: relevant hardware constants pulled from ``system_spec`` for this op
            (``tc_flops``, ``mem_bw``, ``intra_node_bw`` …).
        formula: mapping from intermediate name to its formula as a string
            (e.g. ``{"sol_math": "2*m*n*k / tc_flops"}``). Kept as plain text so
            the report can render it verbatim.
        intermediates: numerical values of those intermediates evaluated with
            ``inputs`` / ``hw`` (units: ms for time, bytes for size, unitless
            for ratios).
        final_ms: the latency the query actually returned (what the backend
            sums into the per-op latency dict).
        silicon_hit: ``True`` if silicon-table lookup succeeded,
            ``False`` if it fell back, ``None`` when the mode never touches
            silicon data (SOL / EMPIRICAL).
        fallback: short description of the fallback path taken, if any
            (e.g. ``"silicon_miss -> empirical"``).
        notes: free-form extra info. Example: ``"early-return: tp_size == 1"``
            or ``"moe_backend=deepep_normal"``.
    """

    op_name: str | None
    op_class: str | None
    query_fn: str
    mode: str
    inputs: dict[str, Any] = field(default_factory=dict)
    hw: dict[str, Any] = field(default_factory=dict)
    formula: dict[str, str] = field(default_factory=dict)
    intermediates: dict[str, Any] = field(default_factory=dict)
    final_ms: float = 0.0
    silicon_hit: bool | None = None
    fallback: str | None = None
    notes: str | None = None
    # Operation-level multiplier (e.g. number of model layers sharing this
    # shape); set by the backend loop via
    # :meth:`PerfTracer.set_current_op`. The tracer's ``final_ms`` is the
    # per-kernel-call latency; to reconcile with SDK's
    # ``generation_latency_dict[op_name] / (osl-1)`` (= TPOT contribution),
    # aggregators multiply by ``op_scale``.
    op_scale: float = 1.0
    # When non-None, this entry was emitted inside an :class:`OverlapOp`
    # group. ``overlap_parent`` is the OverlapOp's own op_name; ``overlap_group``
    # is ``"a"`` or ``"b"``. Aggregators use the pair to fold group_a vs group_b
    # entries into a single ``max(group_a_total, group_b_total)`` contribution
    # — SDK TPOT already uses max, but naive Σ over trace entries double-counts
    # the parallel path.
    overlap_parent: str | None = None
    overlap_group: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "op_name": self.op_name,
            "op_class": self.op_class,
            "query_fn": self.query_fn,
            "mode": self.mode,
            "inputs": self.inputs,
            "hw": self.hw,
            "formula": self.formula,
            "intermediates": self.intermediates,
            "final_ms": self.final_ms,
            "silicon_hit": self.silicon_hit,
            "fallback": self.fallback,
            "notes": self.notes,
            "op_scale": self.op_scale,
            "overlap_parent": self.overlap_parent,
            "overlap_group": self.overlap_group,
        }


class PerfTracer:
    """Collects :class:`TraceEntry` records emitted during a simulation.

    The backend loop updates ``current_op_name`` / ``current_op_class`` before
    each ``op.query(database, ...)`` call, so records emitted inside the
    subsequent :class:`PerfDatabase` query are tagged with the caller's op
    identifier.
    """

    def __init__(self) -> None:
        self.entries: list[TraceEntry] = []
        self.current_op_name: str | None = None
        self.current_op_class: str | None = None
        self.current_op_scale: float = 1.0
        self.current_overlap_parent: str | None = None
        self.current_overlap_group: str | None = None

    def set_current_op(self, name: str | None, klass: str | None,
                       scale: float = 1.0,
                       *,
                       overlap_parent: str | None = None,
                       overlap_group: str | None = None) -> None:
        """Set the op identifier that subsequent :meth:`record` calls will carry.

        ``overlap_parent`` / ``overlap_group`` default to ``None``. Outer-op
        transitions in the backend loop therefore automatically clear any
        overlap tagging left over from an :class:`OverlapOp` body.
        """
        self.current_op_name = name
        self.current_op_class = klass
        self.current_op_scale = float(scale)
        self.current_overlap_parent = overlap_parent
        self.current_overlap_group = overlap_group

    def record(
        self,
        query_fn: str,
        mode: str,
        inputs: dict[str, Any],
        hw: dict[str, Any],
        formula: dict[str, str],
        intermediates: dict[str, Any],
        final_ms: float,
        *,
        silicon_hit: bool | None = None,
        fallback: str | None = None,
        notes: str | None = None,
    ) -> None:
        """Append one derivation record.

        Called by :meth:`PerfDatabase._emit_trace`. Inputs are stored verbatim
        (callers are expected to pass already-materialised scalar values, not
        enum objects — use ``enum.name`` first).
        """
        self.entries.append(
            TraceEntry(
                op_name=self.current_op_name,
                op_class=self.current_op_class,
                query_fn=query_fn,
                mode=mode,
                inputs=dict(inputs),
                hw=dict(hw),
                formula=dict(formula),
                intermediates=dict(intermediates),
                final_ms=float(final_ms),
                silicon_hit=silicon_hit,
                fallback=fallback,
                notes=notes,
                op_scale=self.current_op_scale,
                overlap_parent=self.current_overlap_parent,
                overlap_group=self.current_overlap_group,
            )
        )

    def __len__(self) -> int:
        return len(self.entries)

    def __iter__(self) -> Iterator[TraceEntry]:
        return iter(self.entries)


# ── Thread-local tracer stack ──────────────────────────────────────────
_tls = threading.local()


def _stack() -> list[PerfTracer]:
    stack = getattr(_tls, "stack", None)
    if stack is None:
        stack = []
        _tls.stack = stack
    return stack


def get_active() -> PerfTracer | None:
    """Return the innermost active tracer on this thread, or ``None``.

    Hot path inside :class:`PerfDatabase` queries. When ``None``, the emit site
    short-circuits and the simulation runs with zero overhead.
    """
    stack = _stack()
    return stack[-1] if stack else None


@contextmanager
def trace(
    tracer: PerfTracer | None = None,
    *,
    databases: Iterable[Any] | None = None,
) -> Iterator[PerfTracer]:
    """Activate a tracer for the duration of the ``with`` block.

    Supports nesting: the innermost tracer receives records emitted by queries
    called within its scope. Outer tracers do not see inner records.

    Args:
        tracer: optional pre-allocated tracer. If omitted, a fresh one is
            created and yielded. Callers can pass their own to accumulate
            across multiple runs.
        databases: optional iterable of :class:`PerfDatabase` instances whose
            ``functools.lru_cache``'d ``query_*`` methods should be cleared on
            entry. Without clearing, cached results skip the function body and
            no trace record is emitted. Pass every database involved in the
            simulation.
    """
    if tracer is None:
        tracer = PerfTracer()
    if databases is not None:
        for db in databases:
            clear = getattr(db, "clear_query_caches", None)
            if callable(clear):
                clear()
    stack = _stack()
    stack.append(tracer)
    try:
        yield tracer
    finally:
        stack.pop()
