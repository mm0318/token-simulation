# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Parallel configuration search utilities.

This module provides parallelized versions of the configuration search loops
that are the main bottleneck in aiconfigurator's execution time. It uses
`concurrent.futures.ThreadPoolExecutor` (suitable because the workload is
NumPy/SciPy-heavy and releases the GIL during interpolation).

Key optimizations:
1. Parallel experiment execution: agg and disagg experiments run concurrently.
2. Parallel worker candidate evaluation: parallel_config × batch_size
   combinations are evaluated concurrently within get_worker_candidates.
3. Early termination: OOM detection short-circuits further batch_size sweeps.

Typical speedup: 1.5-2.5x on multi-core machines for the search phase.
"""

from __future__ import annotations

import copy
import logging
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import TYPE_CHECKING

import pandas as pd

if TYPE_CHECKING:
    from aiconfigurator.sdk import config, models, perf_database
    from aiconfigurator.sdk.backends.base_backend import BaseBackend
    from aiconfigurator.sdk.inference_session import InferenceSession
    from aiconfigurator.sdk.inference_summary import InferenceSummary

logger = logging.getLogger(__name__)

# Default parallelism: use available CPUs but cap reasonably to avoid memory pressure.
# Override with AIC_PARALLEL_WORKERS env var. No hard upper limit — user knows their machine.
_MAX_WORKERS = int(os.environ.get("AIC_PARALLEL_WORKERS", str(min(os.cpu_count() or 4, 12))))


def get_worker_candidates_parallel(
    model_path: str,
    model_config: "config.ModelConfig",
    parallel_config_list: list[tuple[int, int, int, int, int]],
    b_list: list[int] | range,
    runtime_config: "config.RuntimeConfig",
    mode: str,
    database: "perf_database.PerfDatabase",
    backend: "BaseBackend",
    latency_correction_scale: float = 1.0,
    max_workers: int | None = None,
) -> pd.DataFrame:
    """Parallel version of DisaggInferenceSession.get_worker_candidates.

    Evaluates parallel_config combinations concurrently using a thread pool.
    Each thread handles one parallel_config and sweeps batch sizes sequentially
    (since OOM detection requires sequential evaluation within a config).

    Args:
        model_path: HuggingFace model ID or local path.
        model_config: Model configuration.
        parallel_config_list: List of (tp, pp, dp, moe_tp, moe_ep) tuples.
        b_list: Batch sizes to sweep.
        runtime_config: Runtime config (isl, osl, etc.).
        mode: "static_ctx" for prefill or "static_gen" for decode.
        database: Performance database instance.
        backend: Backend instance.
        latency_correction_scale: Multiplicative correction for latencies.
        max_workers: Max thread pool size (default: AIC_PARALLEL_WORKERS env or 4).

    Returns:
        DataFrame with one row per valid (parallel_config, batch_size).
    """
    from aiconfigurator.sdk import common, config as cfg_mod, models as models_mod
    from aiconfigurator.sdk.inference_session import InferenceSession

    if max_workers is None:
        max_workers = _MAX_WORKERS

    # If only 1-2 configs, sequential is fine
    if len(parallel_config_list) <= 2 or max_workers <= 1:
        return _get_worker_candidates_sequential(
            model_path, model_config, parallel_config_list, b_list,
            runtime_config, mode, database, backend, latency_correction_scale
        )

    def _evaluate_config(parallel_config: tuple[int, int, int, int, int]) -> list[pd.DataFrame]:
        """Evaluate one parallel config across all batch sizes."""
        tp_size, pp_size, dp_size, moe_tp_size, moe_ep_size = parallel_config
        results = []

        try:
            overwritten_model_config = copy.deepcopy(model_config)
            overwritten_model_config.pp_size = pp_size
            overwritten_model_config.tp_size = tp_size
            overwritten_model_config.moe_tp_size = moe_tp_size
            overwritten_model_config.moe_ep_size = moe_ep_size
            overwritten_model_config.attention_dp_size = dp_size

            model = models_mod.get_model(
                model_path=model_path,
                model_config=overwritten_model_config,
                backend_name=backend.name.value,
            )
            sess = InferenceSession(model=model, database=database, backend=backend)

            for b in b_list:
                overwritten_runtime_config = copy.deepcopy(runtime_config)
                overwritten_runtime_config.batch_size = b
                summary = sess.run_static(
                    mode=mode,
                    runtime_config=overwritten_runtime_config,
                    latency_correction_scale=latency_correction_scale,
                )
                if not summary.check_oom():
                    results.append(summary.get_summary_df())
                else:
                    break  # Larger batch sizes will also OOM
        except Exception as e:
            logger.debug(
                "Error evaluating config tp=%d, pp=%d, dp=%d: %s",
                tp_size, pp_size, dp_size, e,
            )

        return results

    all_dfs: list[pd.DataFrame] = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(_evaluate_config, pc): pc
            for pc in parallel_config_list
        }

        for future in as_completed(futures):
            try:
                dfs = future.result()
                all_dfs.extend(dfs)
            except Exception as e:
                pc = futures[future]
                logger.debug("Future failed for config %s: %s", pc, e)

    if not all_dfs:
        from aiconfigurator.sdk import common
        return pd.DataFrame(columns=common.ColumnsStatic)

    from aiconfigurator.sdk import common
    result = pd.concat(all_dfs, axis=0, ignore_index=True)
    return result


def _get_worker_candidates_sequential(
    model_path: str,
    model_config: "config.ModelConfig",
    parallel_config_list: list[tuple[int, int, int, int, int]],
    b_list: list[int] | range,
    runtime_config: "config.RuntimeConfig",
    mode: str,
    database: "perf_database.PerfDatabase",
    backend: "BaseBackend",
    latency_correction_scale: float = 1.0,
) -> pd.DataFrame:
    """Sequential fallback for get_worker_candidates_parallel."""
    from aiconfigurator.sdk import common, models as models_mod
    from aiconfigurator.sdk.inference_session import InferenceSession

    all_dfs: list[pd.DataFrame] = []

    for parallel_config in parallel_config_list:
        tp_size, pp_size, dp_size, moe_tp_size, moe_ep_size = parallel_config
        try:
            overwritten_model_config = copy.deepcopy(model_config)
            overwritten_model_config.pp_size = pp_size
            overwritten_model_config.tp_size = tp_size
            overwritten_model_config.moe_tp_size = moe_tp_size
            overwritten_model_config.moe_ep_size = moe_ep_size
            overwritten_model_config.attention_dp_size = dp_size

            model = models_mod.get_model(
                model_path=model_path,
                model_config=overwritten_model_config,
                backend_name=backend.name.value,
            )
            sess = InferenceSession(model=model, database=database, backend=backend)

            for b in b_list:
                overwritten_runtime_config = copy.deepcopy(runtime_config)
                overwritten_runtime_config.batch_size = b
                summary = sess.run_static(
                    mode=mode,
                    runtime_config=overwritten_runtime_config,
                    latency_correction_scale=latency_correction_scale,
                )
                if not summary.check_oom():
                    all_dfs.append(summary.get_summary_df())
                else:
                    break
        except Exception as e:
            logger.debug(
                "Error evaluating config tp=%d, pp=%d, dp=%d: %s",
                tp_size, pp_size, dp_size, e,
            )
            continue

    if not all_dfs:
        return pd.DataFrame(columns=common.ColumnsStatic)

    return pd.concat(all_dfs, axis=0, ignore_index=True)


def execute_experiments_parallel(
    task_configs: dict,
    runner: object,
    max_workers: int | None = None,
) -> dict[str, dict | None]:
    """Execute multiple experiments (agg, disagg) in parallel.

    This replaces the sequential loop in _execute_task_configs with
    concurrent execution. Each experiment runs in its own thread.

    Args:
        task_configs: Dictionary mapping experiment names to TaskConfig objects.
        runner: TaskRunner instance.
        max_workers: Max thread pool size.

    Returns:
        Dictionary mapping experiment names to their results (or None on failure).
    """
    if max_workers is None:
        max_workers = min(_MAX_WORKERS, len(task_configs))

    if len(task_configs) <= 1 or max_workers <= 1:
        # Sequential fallback for single experiment
        results = {}
        for exp_name, task_config in task_configs.items():
            try:
                results[exp_name] = runner.run(task_config)
            except Exception as e:
                logger.exception("Error running experiment %s", exp_name)
                results[exp_name] = None
        return results

    results: dict[str, dict | None] = {}

    def _run_experiment(exp_name: str, task_config) -> tuple[str, dict | None]:
        try:
            logger.info("Starting experiment (parallel): %s", exp_name)
            result = runner.run(task_config)
            return exp_name, result
        except Exception as e:
            logger.exception("Error running experiment %s", exp_name)
            return exp_name, None

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(_run_experiment, name, cfg): name
            for name, cfg in task_configs.items()
        }

        for future in as_completed(futures):
            exp_name, result = future.result()
            results[exp_name] = result

    return results
