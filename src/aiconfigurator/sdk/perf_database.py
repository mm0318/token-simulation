# SPDX-FileCopyrightText: Copyright (c) 2025-2026 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import csv
import copy
import functools
import importlib.resources as pkg_resources
import logging
import math
import os
from collections import UserDict, defaultdict
from collections.abc import Callable, Iterable
from typing import Optional

import numpy as np
import yaml
from scipy import interpolate

from aiconfigurator.sdk import common, perf_trace
from aiconfigurator.sdk.common import PerfDataFilename
from aiconfigurator.sdk.performance_result import PerformanceResult

databases_cache = defaultdict(lambda: defaultdict(lambda: defaultdict()))
logger = logging.getLogger(__name__)

_SYSTEMS_PATHS: list[str] = [os.fspath(pkg_resources.files("aiconfigurator") / "systems")]


def _normalize_systems_paths(raw_paths: str | Iterable[str] | None) -> list[str]:
    default_path = os.fspath(pkg_resources.files("aiconfigurator") / "systems")
    if raw_paths is None:
        return [default_path]
    if isinstance(raw_paths, str):
        entries = [part.strip() for part in raw_paths.split(",") if part.strip()]
    else:
        entries = [os.fspath(entry) for entry in raw_paths if entry is not None]
    if not entries:
        return [default_path]
    resolved: list[str] = []
    for entry in entries:
        if str(entry).lower() == "default":
            resolved.append(default_path)
        else:
            resolved.append(os.fspath(entry))
    return resolved


def set_systems_paths(raw_paths: str | Iterable[str] | None) -> None:
    """
    Override the system search paths for the current process.
    """
    global _SYSTEMS_PATHS
    resolved_paths = _normalize_systems_paths(raw_paths)
    invalid_paths = [path for path in resolved_paths if not os.path.isdir(path)]
    if invalid_paths:
        raise ValueError(
            "Invalid --systems-paths: each entry must be an existing directory. "
            f"Invalid entries: {', '.join(invalid_paths)}"
        )
    _SYSTEMS_PATHS = resolved_paths


def get_systems_paths() -> list[str]:
    return list(_SYSTEMS_PATHS)


def build_no_databases_message() -> str:
    """Build a concise error message for systems path/db validation failures."""
    resolved_paths = get_systems_paths()
    resolved_display = ", ".join(resolved_paths) if resolved_paths else "<none>"
    default_path = os.fspath(pkg_resources.files("aiconfigurator") / "systems")
    has_default = default_path in resolved_paths

    lines = [
        "No loadable performance databases found under --systems-paths.",
        f"Configured systems paths: {resolved_display}",
    ]
    if has_default:
        lines.append(
            "Built-in `default` systems path is already included, and no databases "
            "could be loaded from either default or extra paths."
        )
    else:
        lines.append("Tip: try adding `default` to --systems-paths and run again.")
    return "\n".join(lines)


class PerfDataNotAvailableError(RuntimeError):
    """Raised when required performance data is missing or unsupported for a requested mode."""


_supported_databases_cache: dict[tuple, dict] = {}


def get_supported_databases(
    systems_paths: str | list[str] | None = None,
    include_simulation: bool = True,
) -> dict[str, dict[str, list[str]]]:
    """
    Get all supported databases for all systems, backends and versions without loading them.

    When ``include_simulation`` is True (default), every (system, backend)
    combination known via the .yaml files gets a ``"simulation"`` version
    appended, even when no silicon data directory exists. Loading that version
    yields a sim-only PerfDatabase (HYBRID mode by default).
    """
    if systems_paths is None:
        resolved_paths = tuple(get_systems_paths())
    elif isinstance(systems_paths, str):
        resolved_paths = (systems_paths,)
    else:
        resolved_paths = tuple(systems_paths)

    cache_key = (resolved_paths, include_simulation)
    if cache_key in _supported_databases_cache:
        return _supported_databases_cache[cache_key]

    supported_sets: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))

    for systems_root in resolved_paths:
        try:
            entries = os.listdir(systems_root)
        except Exception as e:
            logger.warning("Could not list systems dir %s: %s", systems_root, e)
            continue
        for entry in entries:
            if not entry.endswith(".yaml"):
                continue
            system = entry[:-5]
            system_yaml_path = os.path.join(systems_root, entry)
            try:
                with open(system_yaml_path) as f:
                    system_spec = yaml.safe_load(f)

                data_dir = os.path.join(systems_root, system_spec.get("data_dir", ""))
                # Even if data_dir doesn't exist, include sim-only entries so
                # that webapp/CLI can offer the system at all.
                if include_simulation:
                    for backend in common.BackendName:
                        supported_sets[system][backend.value].add(SIMULATION_VERSION)

                if not os.path.isdir(data_dir):
                    continue

                for backend in common.BackendName:
                    backend_path = os.path.join(data_dir, backend.value)
                    if not os.path.isdir(backend_path):
                        continue

                    versions = [
                        v
                        for v in os.listdir(backend_path)
                        if not v.startswith(".")
                        and os.path.isdir(os.path.join(backend_path, v))
                        and not os.path.isfile(os.path.join(backend_path, v, "INCOMPLETE.txt"))
                    ]
                    if versions:
                        supported_sets[system][backend.value].update(versions)
            except Exception as e:
                logger.warning(f"Could not process system config {os.path.basename(system_yaml_path)}: {e}")

    supported_dict = defaultdict(lambda: defaultdict(list))
    for system, backend_versions in supported_sets.items():
        for backend, versions in backend_versions.items():
            supported_dict[system][backend] = sorted(versions)

    _supported_databases_cache[cache_key] = supported_dict
    return supported_dict


def get_latest_database_version(
    system: str,
    backend: str,
) -> str | None:
    """
    Get the latest database version for a given system and backend
    """
    import re

    supported_databases = get_supported_databases()
    try:
        database_versions = supported_databases[system][backend]
    except KeyError:
        logger.exception(f"database not found for {system=}, {backend=}")
        return None

    def parse_version(version_str):
        """Parse version string into comparable tuple"""
        # Handle different version formats
        version_str = version_str.lower()

        # Extract numeric version pattern (e.g., "1.2.3" from "v1.2.3rc4" or "1.2.3_suffix")
        version_match = re.search(r"(\d+)\.(\d+)\.(\d+)", version_str)
        if version_match:
            major, minor, patch = map(int, version_match.groups())
            version_parts = [major, minor, patch]

            # Handle release candidates (lower priority than stable releases)
            if "rc" in version_str:
                rc_match = re.search(r"rc(\d+)", version_str)
                if rc_match:
                    rc_num = int(rc_match.group(1))
                    version_parts.append(0)  # Stable release indicator
                    version_parts.append(rc_num)  # RC number
                else:
                    version_parts.append(0)  # Stable release indicator
                    version_parts.append(0)  # No RC number
            else:
                version_parts.append(1)  # Stable release (higher priority than RC)
                version_parts.append(0)  # No RC number

            return tuple(version_parts)

        # Try to extract version from other patterns (e.g., "v0.20_fix0719")
        version_match = re.search(r"v?(\d+)\.(\d+)", version_str)
        if version_match:
            major, minor = map(int, version_match.groups())
            version_parts = [major, minor, 0, 1, 0]  # Assume stable release
            return tuple(version_parts)

        # For completely non-standard versions, try to extract any numbers
        numbers = re.findall(r"\d+", version_str)
        if numbers:
            # Use first few numbers found, pad with zeros
            version_parts = [int(x) for x in numbers[:3]]
            while len(version_parts) < 3:
                version_parts.append(0)
            version_parts.extend([0, 0])  # Add RC indicators
            return tuple(version_parts)

        # If no numbers found, return a very low priority tuple
        return (0, 0, 0, -1, 0)

    # Convert version strings to comparable tuples
    versions_ids = []
    for version in database_versions:
        try:
            version_parts = parse_version(version)
            versions_ids.append((version_parts, version))
            logger.debug(f"Parsed version {version} as {version_parts}")
        except Exception as e:
            logger.warning(f"Failed to parse version {version}: {e}")
            continue

    if not versions_ids:
        logger.error(f"no valid versions parsed for {system=}, {backend=}")
        return None

    # Find the latest version by comparing version tuples.
    # The tuple format (major, minor, patch, is_stable, rc_num) ensures
    # correct sorting across stable and RC releases.
    latest_version = max(versions_ids, key=lambda x: x[0])

    logger.debug(f"Latest version for {system}/{backend}: {latest_version[1]} (parsed as {latest_version[0]})")
    return latest_version[1]


# Sentinel version string for "sim-only" databases: a PerfDatabase instance
# carrying just the system spec + topology, with all silicon-data tables empty.
# Caller queries fall through to the SOL/empirical formulas. Useful for systems
# where no kernel data has been collected (e.g. AMD/Ascend before silicon).
SIMULATION_VERSION = "simulation"


def get_database(
    system: str,
    backend: str,
    version: str,
    systems_paths: str | list[str] | None = None,
) -> PerfDatabase | None:
    """
    Get the database for a given system, backend and version.

    A version of ``"simulation"`` (or any version whose data dir is missing)
    yields a sim-only PerfDatabase (system spec only, no kernel tables). The
    database defaults to HYBRID mode so callers that want SOL/empirical numbers
    work transparently; SILICON-only queries on a sim-only DB will raise.

    Uses binary cache (perf_cache) to speed up repeated loads by 3-5x.

    Args:
        system (str): the system name
        backend (str): the backend name
        version (str): the version name (or ``SIMULATION_VERSION``)
        systems_paths (str | list[str] | None): the systems search paths

    Returns:
        PerfDatabase: the database for the given system, backend and version
    """
    if systems_paths is None:
        systems_paths = get_systems_paths()
    elif isinstance(systems_paths, str):
        systems_paths = [systems_paths]

    if version is None:
        logger.error(f"No database version available for {system=}, {backend=}")
        return None

    for systems_root in systems_paths:
        system_yaml_path = os.path.join(systems_root, f"{system}.yaml")
        if not os.path.isfile(system_yaml_path):
            continue
        cache_key = (systems_root, system)
        try:
            database = databases_cache[cache_key][backend][version]
            return database
        except KeyError:
            logger.info(f"Loading database for {system=}, {backend=}, {version=}")
            try:
                with open(system_yaml_path) as f:
                    system_spec = yaml.load(f, Loader=yaml.SafeLoader)
                data_dir = system_spec["data_dir"]
            except Exception:
                logger.warning(f"failed to read system spec at {system_yaml_path}, continuing searching")
                continue
            data_path = os.path.join(systems_root, data_dir, backend, version)
            sim_only = (version == SIMULATION_VERSION) or (not os.path.exists(data_path))
            try:
                import time as _time
                _t0 = _time.perf_counter()
                database = PerfDatabase(system, backend, version, systems_root)
                _elapsed = _time.perf_counter() - _t0
                logger.debug(f"PerfDatabase loaded in {_elapsed:.3f}s for {system}/{backend}/{version}")
                if sim_only:
                    # Sim-only DBs need HYBRID mode so SOL formulas fill in for
                    # the absent silicon tables.
                    database._default_database_mode = common.DatabaseMode.HYBRID
                databases_cache[cache_key][backend][version] = database
                return database
            except Exception as e:
                logger.warning(f"failed to load {system=}, {backend=}, {version=}: {e}, continuing searching")

    logger.error(f"failed to get {system=}, {backend=}, {version=}")
    return None


def get_all_databases(
    systems_paths: str | os.PathLike | Iterable[str] | None = None,
) -> dict[str, dict[str, dict[str, PerfDatabase]]]:
    """
    Get all the databases for all the systems, backends and versions
    """
    database_dict = defaultdict(lambda: defaultdict(lambda: defaultdict()))
    if systems_paths is None:
        systems_paths = get_systems_paths()
    elif isinstance(systems_paths, str):
        systems_paths = [systems_paths]

    seen_systems: dict[str, str] = {}
    for systems_root in systems_paths:
        try:
            entries = os.listdir(systems_root)
        except Exception as e:
            logger.warning("Could not list systems dir %s: %s", systems_root, e)
            continue
        for entry in entries:
            if not entry.endswith(".yaml"):
                continue
            system = entry[:-5]
            if system in seen_systems:
                logger.warning(
                    "System config '%s' already loaded from %s; also found in %s",
                    system,
                    seen_systems[system],
                    systems_root,
                )
            else:
                seen_systems[system] = systems_root
            system_yaml_path = os.path.join(systems_root, entry)
            try:
                with open(system_yaml_path) as f:
                    system_spec = yaml.load(f, Loader=yaml.SafeLoader)
                data_dir = os.path.join(systems_root, system_spec["data_dir"])
                if not os.path.exists(data_dir):
                    continue
                for backend in common.BackendName:
                    if not os.path.exists(os.path.join(data_dir, backend.value)):
                        continue
                    backend_path = os.path.join(data_dir, backend.value)
                    for version in os.listdir(backend_path):
                        if version.startswith("."):
                            continue
                        if os.path.isfile(os.path.join(backend_path, version, "INCOMPLETE.txt")):
                            continue
                        database = get_database(system, backend.value, version, systems_root)
                        if database is None:
                            continue
                        if version in database_dict[system][backend.value]:
                            existing = database_dict[system][backend.value][version]
                            existing_root = getattr(existing, "systems_root", None) or "unknown"
                            logger.warning(
                                "Database '%s/%s/%s' already loaded from %s; ignoring %s",
                                system,
                                backend.value,
                                version,
                                existing_root,
                                systems_root,
                            )
                            continue
                        database_dict[system][backend.value][version] = database
            except Exception as e:
                logger.warning(f"Could not process system config {os.path.basename(system_yaml_path)}: {e}")

    return database_dict


def _read_csv_rows_or_none(path: str, required_col: str) -> list[dict] | None:
    """Read a perf-data CSV and return its rows, or None if the file is absent
    or unusable (e.g. Git-LFS pointer stub that was never fetched, or a
    legacy-format file missing the column we need to key on).

    All load_*_data() helpers use the same pattern: open, DictReader, check
    the dtype column we rely on. If the column is missing the whole file is
    treated as absent so callers fall through to SOL / empirical.
    """
    if not os.path.exists(path):
        logger.debug(f"Perf data file {path} not found.")
        return None
    try:
        with open(path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
    except UnicodeDecodeError:
        logger.warning(f"Perf data file {path} is not valid UTF-8 (binary / LFS stub); treating as absent.")
        return None
    if not rows or required_col not in rows[0]:
        logger.warning(
            f"Perf data file {path} missing required column {required_col!r} "
            "(likely Git-LFS pointer not fetched); treating as absent."
        )
        return None
    return rows


# by default float16
def load_custom_allreduce_data(custom_allreduce_file):
    """
    Load the custom allreduce data with power support (backward compatible).

    Supports multiple data formats:
    - TRTLLM: kernel_source="TRTLLM", last column="implementation"
    - vLLM/SGLang: kernel_source="*_graph" or "*_eager", last column="backend"

    For vLLM/SGLang with both graph and eager modes, only graph mode data is kept
    (better performance for decode phase).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    rows = _read_csv_rows_or_none(custom_allreduce_file, "allreduce_dtype")
    if rows is None:
        return None
    custom_allreduce_data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))

    # Check if power columns exist (backward compatibility)
    has_power = "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {custom_allreduce_file} - power will default to 0.0")

    for row in rows:
        # Check kernel_source to filter graph vs eager mode (for vLLM/SGLang)
        kernel_source = row.get("kernel_source", "")
        backend = row.get("backend", "")

        # For vLLM/SGLang format: only keep graph mode data (skip eager mode)
        # kernel_source patterns: "vLLM_custom_graph", "SGLang_CustomAllReduce_graph", etc.
        # backend patterns: "vllm_graph", "sglang_graph", etc.
        # For b60 xpu, we force eager custom allreduce data for now
        if (kernel_source.endswith("_eager") or backend.endswith("_eager")) and "b60" not in custom_allreduce_file:
            continue  # Skip eager mode, use graph mode only

        dtype, tp_size, message_size, latency = (
            row["allreduce_dtype"],
            row["num_gpus"],
            row["message_size"],
            row["latency"],
        )
        allreduce_strategy = "AUTO"
        message_size = int(message_size)
        latency = float(latency)
        tp_size = int(tp_size)
        dtype = common.CommQuantMode.half  # TODO

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        try:
            # Check for conflict
            custom_allreduce_data[dtype][tp_size][allreduce_strategy][message_size]
            logger.debug(
                f"value conflict in custom allreduce data: {dtype} {tp_size} {allreduce_strategy} {message_size}"
            )
        except KeyError:
            # Store all three values
            custom_allreduce_data[dtype][tp_size][allreduce_strategy][message_size] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return custom_allreduce_data


def load_nccl_data(nccl_file):
    """
    Load the nccl data with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    rows = _read_csv_rows_or_none(nccl_file, "nccl_dtype")
    if rows is None:
        return None
    nccl_data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))

    # Check if power columns exist (backward compatibility)
    has_power = "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {nccl_file} - power will default to 0.0")

    for row in rows:
        dtype, num_gpus, message_size, op_name, latency = (
            row["nccl_dtype"],
            row["num_gpus"],
            row["message_size"],
            row["op_name"],
            row["latency"],
        )
        message_size = int(message_size)
        latency = float(latency)
        num_gpus = int(num_gpus)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        dtype = common.CommQuantMode[dtype]
        try:
            # Check for conflict
            nccl_data[dtype][op_name][num_gpus][message_size]
            logger.debug(f"value conflict in nccl data: {dtype} {op_name} {num_gpus} {message_size}")
        except KeyError:
            # Store all three values
            nccl_data[dtype][op_name][num_gpus][message_size] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return nccl_data


def load_gemm_data(gemm_file):
    """
    Load the gemm data with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with
              'latency', 'power', and 'energy' keys.
              For old database formats without power, defaults to power=0.0 and energy=0.0.
    """
    rows = _read_csv_rows_or_none(gemm_file, "gemm_dtype")
    if rows is None:
        return None
    gemm_data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))

    # Check if power columns exist (backward compatibility)
    has_power = "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {gemm_file} - power will default to 0.0")

    for row in rows:
        quant_mode, m, n, k, latency = (
            row["gemm_dtype"],
            row["m"],
            row["n"],
            row["k"],
            row["latency"],
        )
        m = int(m)
        n = int(n)
        k = int(k)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))
        # Note: power_limit is available in row.get("power_limit") if needed for validation

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds (W·ms)

        quant_mode = common.GEMMQuantMode[quant_mode]

        try:
            # Check for conflict
            gemm_data[quant_mode][m][n][k]
            logger.debug(f"value conflict in gemm data: {quant_mode} {m} {n} {k}")
        except KeyError:
            # Store all three values
            gemm_data[quant_mode][m][n][k] = {
                "latency": latency,
                "power": power,  # Keep for reference
                "energy": energy,  # NEW: precomputed energy
            }

    return gemm_data


def load_compute_scale_data(compute_scale_file):
    """
    Load the compute scale data with power support (backward compatible).

    Returns:
        dict: Nested dict structure {quant_mode: {m: {k: {latency, power, energy}}}}
              For old database formats without power, defaults to power=0.0 and energy=0.0.
    """
    if not os.path.exists(compute_scale_file):
        logger.debug(f"Compute scale data file {compute_scale_file} not found.")
        return None
    compute_scale_data = defaultdict(lambda: defaultdict(lambda: defaultdict()))

    with open(compute_scale_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {compute_scale_file} - power will default to 0.0")

    for row in rows:
        quant_mode, m, k, latency = (
            row["quant_dtype"],
            row["m"],
            row["k"],
            row["latency"],
        )
        m = int(m)
        k = int(k)
        latency = float(latency)

        # Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds (W·ms)

        quant_mode = common.GEMMQuantMode[quant_mode]

        try:
            # Check for conflict
            compute_scale_data[quant_mode][m][k]
            logger.debug(f"value conflict in compute_scale data: {quant_mode} {m} {k}")
        except KeyError:
            # Store all three values
            compute_scale_data[quant_mode][m][k] = {
                "latency": latency,
                "power": power,
                "energy": energy,
            }

    return compute_scale_data


def load_scale_matrix_data(scale_matrix_file):
    """
    Load the scale matrix data with power support (backward compatible).

    Returns:
        dict: Nested dict structure {quant_mode: {m: {k: {latency, power, energy}}}}
              For old database formats without power, defaults to power=0.0 and energy=0.0.
    """
    if not os.path.exists(scale_matrix_file):
        logger.debug(f"Scale matrix data file {scale_matrix_file} not found.")
        return None
    scale_matrix_data = defaultdict(lambda: defaultdict(lambda: defaultdict()))

    with open(scale_matrix_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {scale_matrix_file} - power will default to 0.0")

    for row in rows:
        quant_mode, m, k, latency = (
            row["quant_dtype"],
            row["m"],
            row["k"],
            row["latency"],
        )
        m = int(m)
        k = int(k)
        latency = float(latency)

        # Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds (W·ms)

        quant_mode = common.GEMMQuantMode[quant_mode]

        try:
            # Check for conflict
            scale_matrix_data[quant_mode][m][k]
            logger.debug(f"value conflict in scale_matrix data: {quant_mode} {m} {k}")
        except KeyError:
            # Store all three values
            scale_matrix_data[quant_mode][m][k] = {
                "latency": latency,
                "power": power,
                "energy": energy,
            }

    return scale_matrix_data


def load_moe_data(moe_file):
    """
    Load the moe data with power support (backward compatible).

    Returns:
        tuple: (moe_default_data, moe_low_latency_data) where leaf values are dicts
               with 'latency', 'power', and 'energy' keys. For old formats, power/energy default to 0.0.
    """
    if not os.path.exists(moe_file):
        logger.debug(f"MOE data file {moe_file} not found.")
        return None, None

    moe_default_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(
                lambda: defaultdict(
                    lambda: defaultdict(
                        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
                    )
                )
            )
        )
    )
    moe_low_latency_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(
                lambda: defaultdict(
                    lambda: defaultdict(
                        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
                    )
                )
            )
        )
    )

    with open(moe_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {moe_file} - power will default to 0.0")

    for row in rows:
        (
            quant_mode,
            num_tokens,
            hidden_size,
            inter_size,
            topk,
            num_experts,
            moe_tp_size,
            moe_ep_size,
            workload_distribution,
            latency,
        ) = (
            row["moe_dtype"],
            row["num_tokens"],
            row["hidden_size"],
            row["inter_size"],
            row["topk"],
            row["num_experts"],
            row["moe_tp_size"],
            row["moe_ep_size"],
            row["distribution"],
            row["latency"],
        )
        kernel_source = row["kernel_source"]  # moe_torch_flow, moe_torch_flow_min_latency, moe_torch_flow
        num_tokens = int(num_tokens)
        hidden_size = int(hidden_size)
        inter_size = int(inter_size)
        topk = int(topk)
        num_experts = int(num_experts)
        moe_tp_size = int(moe_tp_size)
        moe_ep_size = int(moe_ep_size)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        quant_mode = common.MoEQuantMode[quant_mode]

        moe_data = moe_low_latency_data if kernel_source == "moe_torch_flow_min_latency" else moe_default_data

        try:
            # Check for conflict
            moe_data[quant_mode][workload_distribution][topk][num_experts][hidden_size][inter_size][moe_tp_size][
                moe_ep_size
            ][num_tokens]
            logger.debug(
                f"value conflict in moe data: {workload_distribution} {quant_mode} {topk} "
                f"{num_experts} {hidden_size} {inter_size} {moe_tp_size} {moe_ep_size} "
                f"{num_tokens}"
            )
        except KeyError:
            # Store all three values
            moe_data[quant_mode][workload_distribution][topk][num_experts][hidden_size][inter_size][moe_tp_size][
                moe_ep_size
            ][num_tokens] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return moe_default_data, moe_low_latency_data


def load_context_attention_data(context_attention_file):
    """
    Load the context attention data with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(context_attention_file):
        logger.debug(f"Context attention data file {context_attention_file} not found.")
        return None
    context_attention_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(
                lambda: defaultdict(
                    lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
                )
            )
        )
    )
    with open(context_attention_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {context_attention_file} - power will default to 0.0")

    for row in rows:
        try:
            window_size = row["window_size"]
        except KeyError:  # catch potential error for backward comptability
            window_size = 0
        quant_mode, kv_cache_dtype, b, s, n, kv_n, head_size, latency = (
            row["attn_dtype"],
            row["kv_cache_dtype"],
            row["batch_size"],
            row["isl"],
            row["num_heads"],
            row["num_key_value_heads"],
            row["head_dim"],
            row["latency"],
        )
        b = int(b)
        s = int(s)
        n = int(n)
        kv_n = int(kv_n)
        head_size = int(head_size)
        window_size = int(window_size)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        # we only have kv_n==n(MHA) and kv_n==1,2,4,8(XQA), interp/extrap all other num_kv_heads.
        # Use kv_n = 0 to mean n_kv == n.
        kv_n = 0 if n == kv_n else kv_n

        quant_mode = common.FMHAQuantMode[quant_mode]
        kv_cache_dtype = common.KVCacheQuantMode[kv_cache_dtype]

        try:
            # Check for conflict
            context_attention_data[quant_mode][kv_cache_dtype][kv_n][head_size][window_size][n][s][b]
            logger.debug(
                f"value conflict in context attention data: {quant_mode} {kv_cache_dtype} "
                f"{head_size} {window_size} {kv_n} {n} {s}"
            )
        except KeyError:
            # Store all three values
            context_attention_data[quant_mode][kv_cache_dtype][kv_n][head_size][window_size][n][s][b] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return context_attention_data


def load_generation_attention_data(generation_attention_file):
    """
    Load the generation attention data with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(generation_attention_file):
        logger.debug(f"Generation attention data file {generation_attention_file} not found.")
        return None
    generation_attention_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict()))))
        )
    )
    with open(generation_attention_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {generation_attention_file} - power will default to 0.0")

    for row in rows:
        try:
            window_size = row["window_size"]
        except KeyError:
            window_size = 0
        quant_mode, kv_cache_dtype, b, s, n, kv_n, head_size, step, latency = (  # noqa: F841
            row["attn_dtype"],
            row["kv_cache_dtype"],
            row["batch_size"],
            row["isl"],
            row["num_heads"],
            row["num_key_value_heads"],
            row["head_dim"],
            row["step"],
            row["latency"],
        )
        b = int(b)
        s = int(s)
        n = int(n)
        kv_n = int(kv_n)
        head_size = int(head_size)
        window_size = int(window_size)
        step = int(step)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        # we only have kv_n==n(MHA) and kv_n==1,2,4,8(XQA), interp/extrap all other num_kv_heads.
        # Use kv_n = 0 to mean n_kv == n.
        kv_n = 0 if n == kv_n else kv_n
        s = s + step

        kv_cache_dtype = common.KVCacheQuantMode[kv_cache_dtype]

        try:
            # Check for conflict
            generation_attention_data[kv_cache_dtype][kv_n][head_size][window_size][n][b][s]
            logger.debug(
                f"value conflict in generation attention data: {kv_cache_dtype} {kv_n} "
                f"{head_size} {window_size} {n} {b}"
            )
        except KeyError:
            # Store all three values
            generation_attention_data[kv_cache_dtype][kv_n][head_size][window_size][n][b][s] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return generation_attention_data


def load_context_mla_data(context_mla_file):
    """
    Load the context mla data for trtllm with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(context_mla_file):
        logger.debug(f"Context mla data file {context_mla_file} not found.")
        return None
    context_mla_data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict()))))

    with open(context_mla_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {context_mla_file} - power will default to 0.0")

    for row in rows:
        (
            quant_mode,
            kv_cache_dtype,
            b,
            s,
            latency,
        ) = row["mla_dtype"], row["kv_cache_dtype"], row["batch_size"], row["isl"], row["latency"]

        if "num_heads" not in row:
            tp_size = int(row["tp_size"])
            num_heads = 128 // tp_size
        else:
            num_heads = int(row["num_heads"])

        b = int(b)
        s = int(s)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        quant_mode = common.FMHAQuantMode[quant_mode]
        kv_cache_dtype = common.KVCacheQuantMode[kv_cache_dtype]

        try:
            # Check for conflict
            context_mla_data[quant_mode][kv_cache_dtype][num_heads][s][b]
            logger.debug(f"value conflict in context mla data: {quant_mode} {kv_cache_dtype} {num_heads} {s} {b}")
        except KeyError:
            # Store all three values
            context_mla_data[quant_mode][kv_cache_dtype][num_heads][s][b] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return context_mla_data


def load_generation_mla_data(generation_mla_file):
    """
    Load the generation mla data for trtllm with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(generation_mla_file):
        logger.debug(f"Generation mla data file {generation_mla_file} not found.")
        return None
    generation_mla_data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
    with open(generation_mla_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {generation_mla_file} - power will default to 0.0")

    for row in rows:
        quant_mode, kv_cache_dtype, b, s, step, latency = (  # noqa: F841
            row["mla_dtype"],
            row["kv_cache_dtype"],
            row["batch_size"],
            row["isl"],
            row["step"],
            row["latency"],
        )

        if "num_heads" not in row:
            tp_size = int(row["tp_size"])
            num_heads = 128 // tp_size
        else:
            num_heads = int(row["num_heads"])

        b = int(b)
        s = int(s)
        step = int(step)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        s = s + step

        kv_cache_dtype = common.KVCacheQuantMode[kv_cache_dtype]

        try:
            # Check for conflict
            generation_mla_data[kv_cache_dtype][num_heads][b][s]
            logger.debug(f"value conflict in generation mla data: {kv_cache_dtype} {num_heads} {b} {s} ")
        except KeyError:
            # Store all three values
            generation_mla_data[kv_cache_dtype][num_heads][b][s] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return generation_mla_data


def load_mla_bmm_data(mla_bmm_file):
    """
    Load the mla bmm data for trtllm with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(mla_bmm_file):
        logger.debug(f"MLA BMM data file {mla_bmm_file} not found.")
        return None
    mla_bmm_data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))

    with open(mla_bmm_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {mla_bmm_file} - power will default to 0.0")

    for row in rows:
        quant_mode, num_tokens, num_heads, latency, op_name = (
            row["bmm_dtype"],
            row["num_tokens"],
            row["num_heads"],
            row["latency"],
            row["op_name"],
        )
        num_tokens = int(num_tokens)
        num_heads = int(num_heads)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        quant_mode = common.GEMMQuantMode[quant_mode]

        try:
            # Check for conflict
            mla_bmm_data[quant_mode][op_name][num_heads][num_tokens]
            logger.debug(f"value conflict in mla bmm data: {op_name} {quant_mode} {num_heads} {num_tokens} ")
        except KeyError:
            # Store all three values
            mla_bmm_data[quant_mode][op_name][num_heads][num_tokens] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return mla_bmm_data


def _normalize_dtype_key(raw: str) -> str:
    """Map collector dtype strings to enum member names (bfloat16 → float16)."""
    return "float16" if raw == "bfloat16" else raw


DSA_MODEL_DIMS: dict[str, dict] = {
    "DeepseekV32ForCausalLM": {
        "hidden_size": 7168,
        "q_lora_rank": 1536,
        "kv_lora_rank": 512,
        "qk_nope_head_dim": 128,
        "qk_rope_head_dim": 64,
        "v_head_dim": 128,
        "index_topk": 2048,
        "index_head_dim": 128,
        "index_n_heads": 64,
    },
    "GlmMoeDsaForCausalLM": {
        "hidden_size": 6144,
        "q_lora_rank": 2048,
        "kv_lora_rank": 512,
        "qk_nope_head_dim": 192,
        "qk_rope_head_dim": 64,
        "v_head_dim": 256,
        "index_topk": 2048,
        "index_head_dim": 128,
        "index_n_heads": 32,
    },
}

DEFAULT_DSA_ARCHITECTURE = "DeepseekV32ForCausalLM"


def load_context_dsa_module_data(dsa_file: str):
    """
    Load context DSA data.

    Dict structure:
        data[fmha_quant_mode][kv_cache_quant_mode][gemm_quant_mode][architecture][num_heads][s][b]

    Quant modes are the outermost keys so that ``_enum_key_names`` can
    directly extract supported FMHAQuantMode names (aligned with
    ``_context_attention_data``).  ``architecture`` (e.g.
    "DeepseekV32ForCausalLM", "GlmMoeDsaForCausalLM") selects the
    model-specific structural dimensions from ``DSA_MODEL_DIMS``.
    Legacy CSV rows without an ``architecture`` column default to
    "DeepseekV32ForCausalLM".
    """
    if not os.path.exists(dsa_file):
        logger.debug(f"DSA context data file {dsa_file} not found.")
        return None

    dsa_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict()))))
        )
    )

    with open(dsa_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    has_power = len(rows) > 0 and "power" in rows[0]

    for row in rows:
        num_heads = int(row["num_heads"])
        b = int(row["batch_size"])
        s = int(row["isl"])
        latency = float(row["latency"])
        power = float(row.get("power", 0.0)) if has_power else 0.0
        energy = power * latency

        arch = row.get("architecture", DEFAULT_DSA_ARCHITECTURE)
        gemm_mode = common.GEMMQuantMode[_normalize_dtype_key(row["gemm_type"])]
        fmha_mode = common.FMHAQuantMode[_normalize_dtype_key(row["mla_dtype"])]
        kv_dtype = common.KVCacheQuantMode[_normalize_dtype_key(row["kv_cache_dtype"])]

        dsa_data[fmha_mode][kv_dtype][gemm_mode][arch][num_heads][s][b] = {
            "latency": latency,
            "power": power,
            "energy": energy,
        }

    return dsa_data


def load_generation_dsa_module_data(dsa_file: str):
    """
    Load generation DSA data.

    Dict structure:
        data[kv_cache_quant_mode][gemm_quant_mode][architecture][num_heads][b][s]

    Quant modes are the outermost keys so that ``_enum_key_names`` can
    directly extract supported KVCacheQuantMode names (aligned with
    ``_generation_attention_data``).  ``architecture`` selects the
    model-specific structural dimensions from ``DSA_MODEL_DIMS``.
    Legacy CSV rows without an ``architecture`` column default to
    "DeepseekV32ForCausalLM".
    """
    if not os.path.exists(dsa_file):
        logger.debug(f"DSA generation data file {dsa_file} not found.")
        return None

    dsa_data = defaultdict(
        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict()))))
    )

    with open(dsa_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    has_power = len(rows) > 0 and "power" in rows[0]

    for row in rows:
        num_heads = int(row["num_heads"])
        b = int(row["batch_size"])
        s = int(row["isl"]) + int(row["step"])
        latency = float(row["latency"])
        power = float(row.get("power", 0.0)) if has_power else 0.0
        energy = power * latency

        arch = row.get("architecture", DEFAULT_DSA_ARCHITECTURE)
        gemm_mode = common.GEMMQuantMode[_normalize_dtype_key(row["gemm_type"])]
        kv_dtype = common.KVCacheQuantMode[_normalize_dtype_key(row["kv_cache_dtype"])]

        dsa_data[kv_dtype][gemm_mode][arch][num_heads][b][s] = {
            "latency": latency,
            "power": power,
            "energy": energy,
        }

    return dsa_data


def load_mhc_module_data(mhc_file: str):
    """Load DeepSeek-V4 mHC pre/post module-level performance data.

    CSV columns: framework, version, device, op_name, kernel_source, model,
    architecture, num_tokens, hc_mult, hidden_size, latency [, power]

    ``op_name`` is ``pre`` or ``post``, matching the ``op`` arg of
    ``query_mhc_module``.

    Dict structure (matches query_mhc_module silicon path):
        data[op][hc_mult][hidden_size][num_tokens]
    """
    if not os.path.exists(mhc_file):
        logger.debug(f"mHC module data file {mhc_file} not found.")
        return None

    mhc_data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))

    with open(mhc_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    has_power = len(rows) > 0 and "power" in rows[0]

    for row in rows:
        op = row["op_name"]
        hc_mult = int(row["hc_mult"])
        hidden_size = int(row["hidden_size"])
        num_tokens = int(row["num_tokens"])
        latency = float(row["latency"])
        power = float(row.get("power", 0.0)) if has_power else 0.0
        energy = power * latency

        mhc_data[op][hc_mult][hidden_size][num_tokens] = {
            "latency": latency,
            "power": power,
            "energy": energy,
        }

    return mhc_data


def load_context_deepseek_v4_attention_module_data(attn_file: str):
    """Legacy single-file loader (kept for backwards compat with the old
    combined ``deepseek_v4_context_module_perf.txt`` convention).  V4-Flash
    data is now split across ``dsv4_flash_{csa,hca}_context_*`` files —
    see ``load_context_dsv4_flash_kind_module_data``."""
    logger.debug(f"DeepSeek-V4 context attention module data file {attn_file} not loaded.")
    return None


def load_generation_deepseek_v4_attention_module_data(attn_file: str):
    """Legacy single-file loader; V4-Flash data is now split per attn_kind."""
    logger.debug(f"DeepSeek-V4 generation attention module data file {attn_file} not loaded.")
    return None


_DSV4_DTYPE_ALIASES = {
    # CSV columns use sglang naming; aic_dev enums use canonical short names.
    "fp8_e4m3": "fp8",
}


def _dsv4_normalize_dtype(name: str) -> str:
    return _DSV4_DTYPE_ALIASES.get(name, name)


# V4-Flash special-case for the data axis that distinguishes TP variants.
#
# The generic MLA convention in ``models.py:_make_*_attention_ops`` computes
# ``local_heads = self._num_heads // tp_size`` and passes it into the op as
# ``num_heads``.  That math reflects real head sharding for DSv2/DSv3 — but
# V4-Flash does NOT actually shard heads (sglang zero-pads Q to keep h_q=64;
# see ``deepseek_v4.py:847``).  The kernel sees the same h_q on every rank.
#
# Rather than touch that generic math, the V4 path special-cases here:
#   * The loader stores data keyed by ``tp_size`` (the column that actually
#     differentiates rows for V4-Flash; see ``load_*_dsv4_flash_*`` below).
#   * The query helper recovers ``tp_size`` from the incoming ``num_heads``
#     argument as ``DSV4_FLASH_NATIVE_HEADS // num_heads`` and uses that
#     for the data lookup.
#
# When sglang eventually adds real V4 head sharding, drop this special-case
# and the generic ``local_heads`` axis will work directly.
DSV4_FLASH_NATIVE_HEADS = 64


def _dsv4_flash_tp_from_num_heads(num_heads: int) -> int:
    """Recover ``tp_size`` from the model layer's ``local_heads`` value."""
    return max(1, DSV4_FLASH_NATIVE_HEADS // max(num_heads, 1))


def _dsv4_flash_robust_3d_lookup(self, dict_, x, y, z):
    """V4-Flash-only 3D lookup: try exact, then cubic, then linear.

    Generic ``_interp_3d`` raises ``QhullError`` when the point cloud has
    a degenerate axis (e.g. our V4-Flash sweep caps b=1 at s=8192, so the
    b axis is flat near that query point).  Cubic crashes instead of
    gracefully degrading.  This helper:

      1. Try an exact ``dict[x][y][z]`` lookup — handles the common case
         of querying at a measured bench point.
      2. Fall back to cubic 3D interp.
      3. Fall back to linear 3D interp (different qhull tolerances; less
         likely to fail on near-degenerate inputs).

    Caller swallows lower-level exceptions if all three paths fail.
    """
    # Use .get() chain instead of [] indexing: dict_ may be a (nested)
    # defaultdict, so [] reads would create spurious empty branches that
    # later poison _interp_3d's grid traversal.
    level1 = dict_.get(x) if isinstance(dict_, dict) else None
    level2 = level1.get(y) if isinstance(level1, dict) else None
    exact = level2.get(z) if isinstance(level2, dict) else None
    if isinstance(exact, dict) and "latency" in exact:
        return exact
    try:
        return self._interp_3d(x, y, z, dict_, "cubic")
    except Exception:
        return self._interp_3d(x, y, z, dict_, "linear")


def load_context_dsv4_flash_kind_module_data(file_path: str):
    """Load ONE V4-Flash context CSV (single attn_kind / compress_ratio).

    Returns an 8-level nested dict:
        data[fmha_quant][kv_quant][gemm_quant][arch][compress_ratio]
            [tp_size][s][b] = {"latency": ms, "power": W, "energy": J}

    ``tp_size`` is the data axis (V4-Flash doesn't shard heads — see top-of-
    file note + ``_dsv4_flash_tp_from_num_heads``).  Query side recovers
    tp_size from the ``num_heads`` argument the model layer passes.

    Multiple files (csa/hca/swa) merge cleanly because compress_ratio is
    the differentiating leaf dimension.
    """
    if not os.path.exists(file_path):
        logger.debug(f"DSV4-Flash module data file {file_path} not found.")
        return None

    # 8-level nesting: fmha → kv → gemm → arch → cr → local_heads → s → b
    def _make_nested(depth: int):
        if depth == 0:
            return defaultdict()
        return defaultdict(lambda d=depth: _make_nested(d - 1))

    data = _make_nested(7)

    with open(file_path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    has_power = bool(rows) and "power" in rows[0]

    for row in rows:
        if row.get("batch_size") in (None, "", "batch_size"):
            continue  # skip duplicate header rows from appended runs
        try:
            b = int(row["batch_size"])
            s = int(row["isl"])
            tp_size = int(row.get("tp_size", 1))
            cr = int(row["compress_ratio"])
            latency = float(row["latency"])
        except (TypeError, ValueError, KeyError):
            continue
        power = float(row.get("power", 0.0)) if has_power else 0.0

        arch = row.get("architecture", "DeepseekV4ForCausalLM")
        gemm_mode = common.GEMMQuantMode[row["gemm_type"]]
        fmha_mode = common.FMHAQuantMode[_dsv4_normalize_dtype(row["mla_dtype"])]
        kv_dtype = common.KVCacheQuantMode[_dsv4_normalize_dtype(row["kv_cache_dtype"])]

        # V4-Flash: TP doesn't shard heads (h_q=64 on every rank), so the
        # row-distinguishing axis is ``tp_size`` itself.  Query side recovers
        # this via ``_dsv4_flash_tp_from_num_heads``.  See top-of-file note.
        data[fmha_mode][kv_dtype][gemm_mode][arch][cr][tp_size][s][b] = {
            "latency": latency,
            "power": power,
            "energy": power * latency,
        }
    return data


def load_generation_dsv4_flash_kind_module_data(file_path: str):
    """Load ONE V4-Flash generation CSV.

    Generation lookup uses absolute KV length ``s_total = isl + step`` (decode
    is q_len=1 with past_kv = step).  Dict shape:
        data[kv_quant][gemm_quant][arch][compress_ratio]
            [local_heads][s_total][b]

    ``local_heads = NATIVE_HEADS // tp_size`` matches the post-TP head count
    the model layer passes as ``num_heads`` (see context loader docstring).
    """
    if not os.path.exists(file_path):
        logger.debug(f"DSV4-Flash module data file {file_path} not found.")
        return None

    # 7-level nesting: kv → gemm → arch → cr → local_heads → s_total → b
    def _make_nested(depth: int):
        if depth == 0:
            return defaultdict()
        return defaultdict(lambda d=depth: _make_nested(d - 1))

    data = _make_nested(6)

    with open(file_path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    has_power = bool(rows) and "power" in rows[0]

    for row in rows:
        if row.get("batch_size") in (None, "", "batch_size"):
            continue
        try:
            b = int(row["batch_size"])
            s_total = int(row["isl"]) + int(row["step"])
            tp_size = int(row.get("tp_size", 1))
            cr = int(row["compress_ratio"])
            latency = float(row["latency"])
        except (TypeError, ValueError, KeyError):
            continue
        power = float(row.get("power", 0.0)) if has_power else 0.0

        arch = row.get("architecture", "DeepseekV4ForCausalLM")
        gemm_mode = common.GEMMQuantMode[row["gemm_type"]]
        kv_dtype = common.KVCacheQuantMode[_dsv4_normalize_dtype(row["kv_cache_dtype"])]

        # V4-Flash: tp_size is the axis that differentiates rows.  See note
        # at the top of the file.  Generation convention puts ``b`` before
        # ``s_total`` (matches existing ``_interp_3d(num_heads, b, s, ...)``
        # call order in ``query_generation_*``).
        data[kv_dtype][gemm_mode][arch][cr][tp_size][b][s_total] = {
            "latency": latency,
            "power": power,
            "energy": power * latency,
        }
    return data


def _deep_merge_dsv4_dicts(dest, src):
    """In-place merge ``src`` nested dict into ``dest``.

    Used to combine the per-(attn_kind) CSVs into one nested dict.  At any
    level where both sides have a dict, recurse; otherwise overwrite.
    """
    if src is None:
        return dest
    for k, v in src.items():
        if k in dest and isinstance(dest[k], dict) and isinstance(v, dict):
            _deep_merge_dsv4_dicts(dest[k], v)
        else:
            dest[k] = v
    return dest


def load_dsv4_flash_sparse_kernel_data(file_path: str):
    """Load V4-Flash sparse-kernel CSV (paged_mqa_logits or hca_attn).

    Emitted by ``collector.sglang.deepseekv4_sparse_modules``.  Used for
    kernel-level past_kv Δ correction on top of the chunk-0 module baseline.

    Dict structure:
        data[arch][tp_size][past_kv][isl][bs] = {"latency": ms}
    """
    if not os.path.exists(file_path):
        logger.debug(f"DSV4-Flash sparse-kernel data file {file_path} not found.")
        return None

    data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict()))))

    with open(file_path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        # Skip duplicate header rows (file may be appended to across runs)
        if row.get("batch_size") in (None, "", "batch_size"):
            continue
        try:
            bs = int(row["batch_size"])
            isl = int(row["isl"])
            past_kv = int(row["step"])
            tp_size = int(row.get("tp_size", 1))
            latency = float(row["latency"])
        except (TypeError, ValueError):
            continue
        arch = row.get("architecture", "DeepseekV4ForCausalLM")
        data[arch][tp_size][past_kv][isl][bs] = {"latency": latency}

    return data


def load_context_mla_module_data(mla_module_file: str):
    """
    Load context MLA module-level performance data.

    CSV columns: framework, version, device, op_name, kernel_source, model,
    architecture, mla_dtype, kv_cache_dtype, gemm_type, num_heads,
    batch_size, isl, tp_size, step, latency [, power]

    Dict structure (matches context_mla_data nesting):
        data[fmha_quant_mode][kv_cache_quant_mode][gemm_quant_mode][num_heads][s][b]
    """
    if not os.path.exists(mla_module_file):
        logger.debug(f"MLA context module data file {mla_module_file} not found.")
        return None

    mla_data = defaultdict(
        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict()))))
    )

    with open(mla_module_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    has_power = len(rows) > 0 and "power" in rows[0]

    for row in rows:
        num_heads = int(row["num_heads"])
        b = int(row["batch_size"])
        s = int(row["isl"])
        latency = float(row["latency"])
        power = float(row.get("power", 0.0)) if has_power else 0.0
        energy = power * latency

        fmha_mode = common.FMHAQuantMode[row["mla_dtype"]]
        kv_dtype = common.KVCacheQuantMode[row["kv_cache_dtype"]]
        gemm_mode = common.GEMMQuantMode[row["gemm_type"]]

        mla_data[fmha_mode][kv_dtype][gemm_mode][num_heads][s][b] = {
            "latency": latency,
            "power": power,
            "energy": energy,
        }

    return mla_data


def load_generation_mla_module_data(mla_module_file: str):
    """
    Load generation MLA module-level performance data.

    CSV columns: framework, version, device, op_name, kernel_source, model,
    architecture, mla_dtype, kv_cache_dtype, gemm_type, num_heads,
    batch_size, isl, tp_size, step, latency [, power]

    Dict structure:
        data[fmha_quant_mode][kv_cache_quant_mode][gemm_quant_mode][num_heads][b][s]
    """
    if not os.path.exists(mla_module_file):
        logger.debug(f"MLA generation module data file {mla_module_file} not found.")
        return None

    mla_data = defaultdict(
        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict()))))
    )

    with open(mla_module_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    has_power = len(rows) > 0 and "power" in rows[0]

    for row in rows:
        num_heads = int(row["num_heads"])
        b = int(row["batch_size"])
        s = int(row["isl"]) + int(row["step"])
        latency = float(row["latency"])
        power = float(row.get("power", 0.0)) if has_power else 0.0
        energy = power * latency

        fmha_mode = common.FMHAQuantMode[row["mla_dtype"]]
        gemm_mode = common.GEMMQuantMode[row["gemm_type"]]
        kv_dtype = common.KVCacheQuantMode[row["kv_cache_dtype"]]

        mla_data[fmha_mode][kv_dtype][gemm_mode][num_heads][b][s] = {
            "latency": latency,
            "power": power,
            "energy": energy,
        }

    return mla_data


def load_mamba2_data(mamba2_file: str):
    """
    Load Mamba2 Conv1D + SSM kernel performance data from mamba2_perf.txt.

    CSV columns: framework, version, device, op_name, kernel_source, phase,
    batch_size, seq_len, num_tokens, d_model, d_state, d_conv, nheads, head_dim,
    n_groups, chunk_size, model_name, latency (optional: power).
    All rows must have the same columns (context and generation both include
    seq_len and num_tokens so columns align).

    Returns:
        dict: data[kernel_source][phase][model_key] where model_key is
              (d_model, d_state, d_conv, nheads, head_dim, n_groups, chunk_size).
              For phase "context" the leaf is [batch_size][seq_len] -> {latency, power, energy}.
              For phase "generation" the leaf is [batch_size] -> {latency, power, energy}.
              Returns None if file does not exist.
    """
    if not os.path.exists(mamba2_file):
        logger.debug(f"Mamba2 data file {mamba2_file} not found.")
        return None

    # data[kernel_source][phase][model_key] -> nested batch_size [seq_len] -> {latency, power, energy}
    data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(dict))))

    with open(mamba2_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {mamba2_file} - power will default to 0.0")

    for row in rows:
        kernel_source = row["kernel_source"]
        phase = row["phase"]
        batch_size = int(row["batch_size"])
        seq_len = int(row["seq_len"])
        d_model = int(row["d_model"])
        d_state = int(row["d_state"])
        d_conv = int(row["d_conv"])
        nheads = int(row["nheads"])
        head_dim = int(row["head_dim"])
        n_groups = int(row["n_groups"])
        chunk_size = int(row["chunk_size"])
        latency = float(row["latency"])
        power = float(row.get("power", 0.0))
        energy = power * latency

        model_key = (d_model, d_state, d_conv, nheads, head_dim, n_groups, chunk_size)
        entry = {"latency": latency, "power": power, "energy": energy}

        try:
            if phase == "context":
                data[kernel_source][phase][model_key][batch_size][seq_len]
                logger.debug(
                    f"value conflict in mamba2 data: {kernel_source} {phase} {model_key} {batch_size} {seq_len}"
                )
            else:
                data[kernel_source][phase][model_key][batch_size]
                logger.debug(f"value conflict in mamba2 data: {kernel_source} {phase} {model_key} {batch_size}")
        except KeyError:
            if phase == "context":
                data[kernel_source][phase][model_key][batch_size][seq_len] = entry
            else:
                data[kernel_source][phase][model_key][batch_size] = entry

    # Convert default dicts to regular dicts for predictable behavior; keep generation as 1D
    result = {}
    for ks, by_phase in data.items():
        result[ks] = {}
        for ph, by_key in by_phase.items():
            result[ks][ph] = dict(by_key)

    return result


def load_gdn_data(gdn_file: str):
    """
    Load GDN (Gated DeltaNet) kernel performance data from gdn_perf.txt.

    CSV columns: framework, version, device, op_name, kernel_source, phase,
    batch_size, seq_len, num_tokens, d_model, d_conv, num_k_heads, head_k_dim,
    num_v_heads, head_v_dim, model_name, latency (optional: power).
    All rows must have the same columns (context and generation both include
    seq_len and num_tokens so columns align).

    Returns:
        dict: data[kernel_source][phase][model_key] where model_key is
              (d_model, num_k_heads, head_k_dim, num_v_heads, head_v_dim, d_conv).
              For phase "context" the leaf is [batch_size][seq_len] -> {latency, power, energy}.
              For phase "generation" the leaf is [batch_size] -> {latency, power, energy}.
              Returns None if file does not exist.
    """
    if not os.path.exists(gdn_file):
        logger.debug(f"GDN data file {gdn_file} not found.")
        return None

    # data[kernel_source][phase][model_key] -> nested batch_size [seq_len] -> {latency, power, energy}
    data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(dict))))

    with open(gdn_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {gdn_file} - power will default to 0.0")

    for row in rows:
        kernel_source = row["kernel_source"]
        phase = row["phase"]
        batch_size = int(row["batch_size"])
        seq_len = int(row["seq_len"])
        d_model = int(row["d_model"])
        d_conv = int(row["d_conv"])
        num_k_heads = int(row["num_k_heads"])
        head_k_dim = int(row["head_k_dim"])
        num_v_heads = int(row["num_v_heads"])
        head_v_dim = int(row["head_v_dim"])
        latency = float(row["latency"])
        power = float(row.get("power", 0.0))
        energy = power * latency

        model_key = (d_model, num_k_heads, head_k_dim, num_v_heads, head_v_dim, d_conv)
        entry = {"latency": latency, "power": power, "energy": energy}

        by_model = data[kernel_source][phase][model_key]
        if phase == "context":
            if batch_size in by_model and seq_len in by_model[batch_size]:
                logger.debug(f"value conflict in gdn data: {kernel_source} {phase} {model_key} {batch_size} {seq_len}")
            else:
                by_model.setdefault(batch_size, {})[seq_len] = entry
        else:
            if batch_size in by_model:
                logger.debug(f"value conflict in gdn data: {kernel_source} {phase} {model_key} {batch_size}")
            else:
                by_model[batch_size] = entry

    # Convert defaultdicts to regular dicts for predictable behavior
    result = {}
    for ks, by_phase in data.items():
        result[ks] = {}
        for ph, by_key in by_phase.items():
            result[ks][ph] = dict(by_key)

    return result


def load_wideep_context_moe_data(wideep_context_moe_file):
    """
    Load the SGLang wideep context MoE data from wideep_context_moe_perf.txt
    with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(wideep_context_moe_file):
        logger.debug(f"Context MoE data file {wideep_context_moe_file} not found.")
        return None

    wideep_context_moe_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(
                lambda: defaultdict(
                    lambda: defaultdict(
                        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
                    )
                )
            )
        )
    )

    logger.debug(f"Loading SGLang wideep context MoE data from: {wideep_context_moe_file}")
    with open(wideep_context_moe_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

        # Check if power columns exist (backward compatibility)
        has_power = len(rows) > 0 and "power" in rows[0]
        if not has_power:
            logger.debug(f"Legacy database format detected in {wideep_context_moe_file} - power will default to 0.0")

        for row in rows:
            # Parse the CSV format with num_tokens instead of batch_size and input_len
            quant_mode = row["moe_dtype"]
            num_tokens = int(row["num_tokens"])
            hidden_size = int(row["hidden_size"])
            inter_size = int(row["inter_size"])
            topk = int(row["topk"])
            num_experts = int(row["num_experts"])
            moe_tp_size = int(row["moe_tp_size"])
            moe_ep_size = int(row["moe_ep_size"])
            distribution = row["distribution"]
            latency = float(row["latency"])
            quant_mode = common.MoEQuantMode[quant_mode]

            # NEW: Read power with backward compatibility
            power = float(row.get("power", 0.0))

            # NEW: Calculate energy from power and latency
            energy = power * latency  # watt-milliseconds

            # Store all three values
            wideep_context_moe_data[quant_mode][distribution][topk][num_experts][hidden_size][inter_size][moe_tp_size][
                moe_ep_size
            ][num_tokens] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }
            logger.debug(
                f"Loaded SGLang wideep context MoE data: {quant_mode}, {distribution}, {topk}, "
                f"{num_experts}, {hidden_size}, {inter_size}, {moe_tp_size}, "
                f"{moe_ep_size}, {num_tokens} -> {latency}"
            )

    return wideep_context_moe_data


def load_wideep_generation_moe_data(wideep_generation_moe_file):
    """
    Load the SGLang wideep generation MoE data from wideep_generation_moe_perf.txt
    with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(wideep_generation_moe_file):
        logger.debug(f"Generation MoE data file {wideep_generation_moe_file} not found.")
        return None

    wideep_generation_moe_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(
                lambda: defaultdict(
                    lambda: defaultdict(
                        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
                    )
                )
            )
        )
    )

    logger.debug(f"Loading SGLang wideep generation MoE data from: {wideep_generation_moe_file}")
    with open(wideep_generation_moe_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

        # Check if power columns exist (backward compatibility)
        has_power = len(rows) > 0 and "power" in rows[0]
        if not has_power:
            logger.debug(f"Legacy database format detected in {wideep_generation_moe_file} - power will default to 0.0")

        for row in rows:
            # Parse the CSV format with num_tokens instead of batch_size and input_len
            quant_mode = row["moe_dtype"]
            num_tokens = int(row["num_tokens"])
            hidden_size = int(row["hidden_size"])
            inter_size = int(row["inter_size"])
            topk = int(row["topk"])
            num_experts = int(row["num_experts"])
            moe_tp_size = int(row["moe_tp_size"])
            moe_ep_size = int(row["moe_ep_size"])
            distribution = row["distribution"]
            latency = float(row["latency"])
            quant_mode = common.MoEQuantMode[quant_mode]

            # NEW: Read power with backward compatibility
            power = float(row.get("power", 0.0))

            # NEW: Calculate energy from power and latency
            energy = power * latency  # watt-milliseconds

            # Store all three values
            wideep_generation_moe_data[quant_mode][distribution][topk][num_experts][hidden_size][inter_size][
                moe_tp_size
            ][moe_ep_size][num_tokens] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }
            logger.debug(
                f"Loaded SGLang wideep generation MoE data: {quant_mode}, {distribution}, {topk}, "
                f"{num_experts}, {hidden_size}, {inter_size}, {moe_tp_size}, "
                f"{moe_ep_size}, {num_tokens} -> {latency}"
            )

    return wideep_generation_moe_data


def load_wideep_context_mla_data(wideep_context_mla_file):
    """
    Load the SGLang wideep context mla data from wideep_context_mla_perf.txt
    with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(wideep_context_mla_file):
        logger.debug(f"SGLang wideep context mla data file {wideep_context_mla_file} not found.")
        return None
    wideep_context_mla_data = defaultdict(
        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict()))))
    )

    with open(wideep_context_mla_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {wideep_context_mla_file} - power will default to 0.0")

    for row in rows:
        (
            quant_mode,
            kv_cache_dtype,
            b,
            s,
            latency,
        ) = row["mla_dtype"], row["kv_cache_dtype"], row["batch_size"], row["isl"], row["latency"]

        kernel_source = row.get("kernel_source", "flashinfer")

        if "num_heads" not in row:
            tp_size = int(row["tp_size"])
            num_heads = 128 // tp_size
        else:
            num_heads = int(row["num_heads"])

        b = int(b)
        s = int(s)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        quant_mode = common.FMHAQuantMode[quant_mode]
        kv_cache_dtype = common.KVCacheQuantMode[kv_cache_dtype]

        try:
            # Check for conflict
            wideep_context_mla_data[kernel_source][quant_mode][kv_cache_dtype][num_heads][s][b]
            logger.debug(
                f"value conflict in context mla data: {kernel_source} {quant_mode} {kv_cache_dtype} {num_heads} {s} {b}"
            )
        except KeyError:
            # Store all three values
            wideep_context_mla_data[kernel_source][quant_mode][kv_cache_dtype][num_heads][s][b] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return wideep_context_mla_data


def load_wideep_generation_mla_data(wideep_generation_mla_file):
    """
    Load the SGLang wideep generation mla data from wideep_generation_mla_perf.txt
    with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(wideep_generation_mla_file):
        logger.debug(f"SGLang wideep generation mla data file {wideep_generation_mla_file} not found.")
        return None
    wideep_generation_mla_data = defaultdict(
        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
    )
    with open(wideep_generation_mla_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {wideep_generation_mla_file} - power will default to 0.0")

    for row in rows:
        kv_cache_dtype, b, s, step, latency = (
            row["kv_cache_dtype"],
            row["batch_size"],
            row["isl"],
            row["step"],
            row["latency"],
        )

        kernel_source = row.get("kernel_source", "flashinfer")

        if "num_heads" not in row:
            tp_size = int(row["tp_size"])
            num_heads = 128 // tp_size
        else:
            num_heads = int(row["num_heads"])

        b = int(b)
        s = int(s)
        step = int(step)
        latency = float(latency)

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * latency  # watt-milliseconds

        s = s + step

        kv_cache_dtype = common.KVCacheQuantMode[kv_cache_dtype]

        try:
            # Check for conflict
            wideep_generation_mla_data[kernel_source][kv_cache_dtype][num_heads][b][s]
            logger.debug(
                f"value conflict in generation mla data: {kernel_source} {kv_cache_dtype} {num_heads} {b} {s} "
            )
        except KeyError:
            # Store all three values
            wideep_generation_mla_data[kernel_source][kv_cache_dtype][num_heads][b][s] = {
                "latency": latency,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return wideep_generation_mla_data


def load_moe_alltoall_ll_data(wideep_deepep_ll_file):
    """
    Load the SGLang wideep deepep LL operation data from wideep_deepep_ll_perf.txt
    with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(wideep_deepep_ll_file):
        logger.debug(f"SGLang wideep deepep LL operation data file {wideep_deepep_ll_file} not found.")
        return None

    wideep_deepep_ll_data = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(dict))))

    with open(wideep_deepep_ll_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {wideep_deepep_ll_file} - power will default to 0.0")

    for row in rows:
        hidden_size = int(row["hidden_size"])
        node_num = int(row["node_num"])
        num_token = int(row["num_token"])
        num_topk = int(row["num_topk"])
        num_experts = int(row["num_experts"])
        combine_avg_t_us = float(row["combine_avg_t_us"])
        dispatch_avg_t_us = float(row["dispatch_avg_t_us"])
        lat = combine_avg_t_us + dispatch_avg_t_us

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * lat  # watt-milliseconds

        # Store the data with key structure: [hidden_size][num_topk][num_experts][num_token]
        # -> timing data
        if num_token in wideep_deepep_ll_data[node_num][hidden_size][num_topk][num_experts]:
            logger.debug(
                f"value conflict in SGLang wideep deepep LL operation data: "
                f"{hidden_size} {num_topk} {num_experts} {num_token}"
            )
        else:
            # Store all three values
            wideep_deepep_ll_data[node_num][hidden_size][num_topk][num_experts][num_token] = {
                "latency": lat,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return wideep_deepep_ll_data


def load_moe_alltoall_normal_data(wideep_deepep_normal_file):
    """
    Load the SGLang wideep deepep normal operation data from wideep_deepep_normal_perf.txt
    with power support (backward compatible).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
    """
    if not os.path.exists(wideep_deepep_normal_file):
        logger.debug(f"SGLang wideep deepep normal operation data file {wideep_deepep_normal_file} not found.")
        return None

    wideep_deepep_normal_data = defaultdict(
        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(dict))))
    )

    with open(wideep_deepep_normal_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Check if power columns exist (backward compatibility)
    has_power = len(rows) > 0 and "power" in rows[0]
    if not has_power:
        logger.debug(f"Legacy database format detected in {wideep_deepep_normal_file} - power will default to 0.0")

    for row in rows:
        num_token = int(row["num_token"])
        topk = int(row["num_topk"])
        node_num = int(row["node_num"])
        num_experts = int(row["num_experts"])
        hidden_size = int(row["hidden_size"])
        dispatch_sms = int(row["dispatch_sms"])
        dispatch_transmit_us = float(row["dispatch_transmit_us"])
        dispatch_notify_us = float(row["dispatch_notify_us"])
        combine_transmit_us = float(row["combine_transmit_us"])
        combine_notify_us = float(row["combine_notify_us"])
        lat = dispatch_transmit_us + dispatch_notify_us + combine_transmit_us + combine_notify_us

        # NEW: Read power with backward compatibility
        power = float(row.get("power", 0.0))

        # NEW: Calculate energy from power and latency
        energy = power * lat  # watt-milliseconds

        # Store the data with key structure:
        # [hidden_size][topk][num_experts][dispatch_sms][num_token] -> timing data
        if num_token in wideep_deepep_normal_data[node_num][hidden_size][topk][num_experts][dispatch_sms]:
            logger.debug(
                f"value conflict in deepep normal data: {hidden_size} {topk} {num_experts} {dispatch_sms} {num_token}"
            )
        else:
            # Store all three values
            wideep_deepep_normal_data[node_num][hidden_size][topk][num_experts][dispatch_sms][num_token] = {
                "latency": lat,
                "power": power,
                "energy": energy,  # NEW: precomputed energy
            }

    return wideep_deepep_normal_data


def load_wideep_moe_compute_data(wideep_moe_compute_file):
    """
    Load the TensorRT-LLM wideep MoE compute data from wideep_moe_compute_perf.txt.
    This data represents pure computation time (excluding All2All communication).

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
        Structure: [kernel_source][quant_mode][distribution][topk][num_experts][hidden_size][inter_size]
                   [num_slots][moe_tp_size][moe_ep_size][num_tokens] -> {latency, power, energy}

    Note:
        kernel_source identifies the MoE computation kernel:
        - "moe_torch_flow": Cutlass-based kernel (default for SM < 100)
        - "deepgemm": DeepGemm kernel (SM >= 100 with fp8_block)
        If data file does not have 'kernel_source' column, it defaults to "moe_torch_flow".
    """
    if not os.path.exists(wideep_moe_compute_file):
        logger.debug(f"TensorRT-LLM wideep MoE compute data file {wideep_moe_compute_file} not found.")
        return None

    wideep_moe_compute_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(
                lambda: defaultdict(
                    lambda: defaultdict(
                        lambda: defaultdict(
                            lambda: defaultdict(
                                lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
                            )
                        )
                    )
                )
            )
        )
    )

    logger.debug(f"Loading TensorRT-LLM wideep MoE compute data from: {wideep_moe_compute_file}")
    with open(wideep_moe_compute_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

        # Check if power columns exist (backward compatibility)
        has_power = len(rows) > 0 and "power" in rows[0]
        if not has_power:
            logger.debug(f"Legacy database format detected in {wideep_moe_compute_file} - power will default to 0.0")

        # Check if kernel_source column exists
        has_kernel_source = len(rows) > 0 and "kernel_source" in rows[0]
        if not has_kernel_source:
            logger.debug(
                f"kernel_source column not found in {wideep_moe_compute_file} - will default to 'moe_torch_flow'"
            )

        for row in rows:
            quant_mode = row["moe_dtype"]
            num_tokens = int(row["num_tokens"])
            hidden_size = int(row["hidden_size"])
            inter_size = int(row["inter_size"])
            topk = int(row["topk"])
            num_experts = int(row["num_experts"])
            num_slots = int(row["num_slots"])
            moe_tp_size = int(row["moe_tp_size"])
            moe_ep_size = int(row["moe_ep_size"])
            distribution = row["distribution"]
            latency = float(row["latency"])
            quant_mode = common.MoEQuantMode[quant_mode]

            # Get kernel_source from data or use default
            kernel_source = row.get("kernel_source", "moe_torch_flow")

            # Read power with backward compatibility
            power = float(row.get("power", 0.0))
            energy = power * latency  # watt-milliseconds

            # Store all three values with kernel_source dimension
            wideep_moe_compute_data[kernel_source][quant_mode][distribution][topk][num_experts][hidden_size][
                inter_size
            ][num_slots][moe_tp_size][moe_ep_size][num_tokens] = {
                "latency": latency,
                "power": power,
                "energy": energy,
            }
            # logger.debug(
            #     f"Loaded TensorRT-LLM wideep MoE compute data: kernel={kernel_source}, {quant_mode}, "
            #     f"{distribution}, {topk}, {num_experts}, {hidden_size}, {inter_size}, {num_slots}, "
            #     f"{moe_tp_size}, {moe_ep_size}, {num_tokens} -> {latency}"
            # )

    return wideep_moe_compute_data


def load_trtllm_alltoall_data(trtllm_alltoall_file):
    """
    Load TensorRT-LLM AlltoAll communication perf data from trtllm_alltoall_perf.txt.
    Covers both WideEP (NVLinkTwoSided) and CutlassFusedMoE (NVLinkOneSided) paths.

    Returns:
        dict: Nested dict structure where leaf values are dicts with 'latency' and 'power' keys.
        Structure: [kernel_source][op_name][quant_mode][num_nodes][hidden_size][topk][num_experts]
                   [moe_ep_size][num_tokens] -> {latency, power, energy}
        op_name can be: alltoall_prepare, alltoall_dispatch, alltoall_combine, alltoall_combine_low_precision

    Note:
        kernel_source identifies the All2All communication method:
        - "NVLinkTwoSided": NVLink Two-Sided via MNNVL (GB200, SM >= 100)
        - "NVLinkOneSided": NVLink One-Sided (CutlassFusedMoE on GB200)
        - "DeepEP": DeepEP normal mode (H100/H200, cross-node)
        - "DeepEPLowLatency": DeepEP low-latency mode (H100/H200, intra-node)
        - "NCCL": Standard NCCL communication (fallback)
        If data file does not have 'kernel_source' column, it defaults to "NVLinkTwoSided".

        If data file does not have 'num_nodes' column, it will be computed as moe_ep_size // 4.
        This assumes 4 GPUs per node (e.g., GB200 NVL4).
    """
    if not os.path.exists(trtllm_alltoall_file):
        logger.debug(f"TensorRT-LLM AlltoAll data file {trtllm_alltoall_file} not found.")
        return None

    trtllm_alltoall_data = defaultdict(
        lambda: defaultdict(
            lambda: defaultdict(
                lambda: defaultdict(
                    lambda: defaultdict(
                        lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict())))
                    )
                )
            )
        )
    )

    logger.debug(f"Loading TensorRT-LLM AlltoAll data from: {trtllm_alltoall_file}")
    with open(trtllm_alltoall_file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

        # Check if power columns exist (backward compatibility)
        has_power = len(rows) > 0 and "power" in rows[0]
        if not has_power:
            logger.debug(f"Legacy database format detected in {trtllm_alltoall_file} - power will default to 0.0")

        # Check if num_nodes column exists
        has_num_nodes = len(rows) > 0 and "num_nodes" in rows[0]
        if not has_num_nodes:
            logger.debug(f"num_nodes column not found in {trtllm_alltoall_file} - will be computed as moe_ep_size // 4")

        # Check if kernel_source column exists
        has_kernel_source = len(rows) > 0 and "kernel_source" in rows[0]
        if not has_kernel_source:
            logger.debug(f"kernel_source column not found in {trtllm_alltoall_file} - will default to 'NVLinkTwoSided'")

        for row in rows:
            op_name = row["op_name"]  # alltoall_prepare, alltoall_dispatch, alltoall_combine, etc.
            quant_mode = row["moe_dtype"]
            num_tokens = int(row["num_tokens"])
            hidden_size = int(row["hidden_size"])
            topk = int(row["topk"])
            num_experts = int(row["num_experts"])
            moe_ep_size = int(row["moe_ep_size"])
            latency = float(row["latency"])
            quant_mode = common.MoEQuantMode[quant_mode]

            # Get kernel_source from data or use default
            kernel_source = row.get("kernel_source", "NVLinkTwoSided")

            # Get num_nodes from data or compute from moe_ep_size
            if has_num_nodes:
                num_nodes = int(row["num_nodes"])
            else:
                # Default: assume 4 GPUs per node
                if moe_ep_size % 4 != 0:  # FIXME this is only for GB200 needs to be generalized for other systems
                    logger.warning(
                        f"moe_ep_size={moe_ep_size} is not divisible by 4, using moe_ep_size // 4 = {moe_ep_size // 4}"
                    )
                num_nodes = max(1, moe_ep_size // 4)

            # Read power with backward compatibility
            power = float(row.get("power", 0.0))
            energy = power * latency  # watt-milliseconds

            # Store all three values with kernel_source and num_nodes dimensions
            trtllm_alltoall_data[kernel_source][op_name][quant_mode][num_nodes][hidden_size][topk][num_experts][
                moe_ep_size
            ][num_tokens] = {
                "latency": latency,
                "power": power,
                "energy": energy,
            }
            # logger.debug(
            #     f"Loaded TensorRT-LLM wideep All2All data: kernel={kernel_source}, {op_name}, {quant_mode}, "
            #     f"num_nodes={num_nodes}, {hidden_size}, {topk}, {num_experts}, {moe_ep_size}, "
            #     f"{num_tokens} -> {latency}"
            # )

    return trtllm_alltoall_data


class LoadedOpData(UserDict):
    """
    A dictionary-like object which also keeps track of which file the data was loaded from.
    """

    def __init__(self, dict_data: Optional[dict], op_name_enum: PerfDataFilename, filepath: str):
        self.op_name_enum = op_name_enum
        self.filepath = filepath
        self.loaded = dict_data is not None

        super().__init__()
        if dict_data:
            super().update(dict_data)

    def raise_if_not_loaded(self):
        if self.loaded:
            return

        error_suffix = (
            "This combination of model, system, backend, and backend version is not supported by AIC in SILICON mode."
        )

        if not os.path.exists(self.filepath):
            raise PerfDataNotAvailableError(
                f"Error loading silicon data for op {self.op_name_enum}: "
                f"File does not exist at {self.filepath}. "
                f"{error_suffix}"
            )
        raise PerfDataNotAvailableError(
            f"Unknown error loading {self.op_name_enum} data from {self.filepath}. {error_suffix}"
        )

    def __getitem__(self, key):
        self.raise_if_not_loaded()
        return super().__getitem__(key)

    def __setitem__(self, key, value):
        self.raise_if_not_loaded()
        return super().__setitem__(key, value)

    def __contains__(self, key):
        self.raise_if_not_loaded()
        return super().__contains__(key)


class PerfDatabase:
    """
    The perf database for a given system, backend and version

    Attributes:
        system (str): the system name
        backend (str): the backend name
        version (str): the version name
        system_spec (dict): the system spec
        _default_database_mode (common.DatabaseMode): the default mode of the database
        _gemm_data (dict): the gemm data
        _context_attention_data (dict): the context attention data
        _generation_attention_data (dict): the generation attention data
        _custom_allreduce_data (dict): the custom allreduce data
        _moe_data (dict): the moe data
        _context_mla_data (dict): the context mla data
        _generation_mla_data (dict): the generation mla data
        _nccl_data (dict): the nccl data
        _mla_bmm_data (dict): the mla bmm data
        SGLang wideep:
        _wideep_context_moe_data (dict): the wideep context moe data
        _wideep_generation_moe_data (dict): the wideep generation moe data
        _wideep_context_mla_data (dict): the wideep context mla data
        _wideep_generation_mla_data (dict): the wideep generation mla data
        _moe_alltoall_normal_data (dict): the wideep deepep normal data
        _moe_alltoall_ll_data (dict): the wideep deepep ll data
        TensorRT-LLM wideep:
        _wideep_moe_compute_data (dict): the wideep moe compute data (pure computation, no all2all)
        _trtllm_alltoall_data (dict): the wideep all2all data (prepare, dispatch, combine)

    Methods:
        query_gemm: query the gemm data
        query_context_attention: query the context attention data
        query_generation_attention: query the generation attention data
        query_context_mla: query the context mla data
        query_generation_mla: query the generation mla data
        query_nccl: query the nccl data
        query_mla_bmm: query the mla bmm data
        query_mem_op: query the mem op data
        query_p2p: query the p2p data
        query_custom_allreduce: query the custom allreduce data
        query_moe: query the moe data
    """

    def __init__(self, system: str, backend: str, version: str, systems_root: str = "./systems") -> None:
        """
        Initialize the perf database
        """
        self.system = system
        self.backend = backend
        self.version = version
        self.systems_root = systems_root
        with open(os.path.join(systems_root, system + ".yaml")) as f:
            self.system_spec = yaml.load(f, Loader=yaml.SafeLoader)
        self._default_database_mode = common.DatabaseMode.SILICON  # default mode is SILICON

        # Cache for extracted metric data to avoid repeated extraction in _interp_3d
        self._extracted_metrics_cache = {}

        data_dir = os.path.join(systems_root, self.system_spec["data_dir"], backend, version)
        nccl_data_dir = os.path.join(
            systems_root,
            self.system_spec["data_dir"],
            "nccl",
            self.system_spec["misc"]["nccl_version"],
        )

        def _load_op_data(op_filename_enum: PerfDataFilename) -> LoadedOpData | tuple[LoadedOpData, ...]:
            func_map = {
                PerfDataFilename.gemm: load_gemm_data,
                PerfDataFilename.context_attention: load_context_attention_data,
                PerfDataFilename.generation_attention: load_generation_attention_data,
                PerfDataFilename.moe: load_moe_data,
                PerfDataFilename.custom_allreduce: load_custom_allreduce_data,
                PerfDataFilename.nccl: load_nccl_data,
                PerfDataFilename.context_mla: load_context_mla_data,
                PerfDataFilename.generation_mla: load_generation_mla_data,
                PerfDataFilename.mla_bmm: load_mla_bmm_data,
                PerfDataFilename.mamba2: load_mamba2_data,
                PerfDataFilename.gdn: load_gdn_data,
                PerfDataFilename.compute_scale: load_compute_scale_data,
                PerfDataFilename.scale_matrix: load_scale_matrix_data,
                PerfDataFilename.wideep_context_moe: load_wideep_context_moe_data,
                PerfDataFilename.wideep_generation_moe: load_wideep_generation_moe_data,
                PerfDataFilename.wideep_context_mla: load_wideep_context_mla_data,
                PerfDataFilename.wideep_generation_mla: load_wideep_generation_mla_data,
                PerfDataFilename.wideep_deepep_normal: load_moe_alltoall_normal_data,
                PerfDataFilename.wideep_deepep_ll: load_moe_alltoall_ll_data,
                PerfDataFilename.wideep_moe_compute: load_wideep_moe_compute_data,
                PerfDataFilename.trtllm_alltoall: load_trtllm_alltoall_data,
                PerfDataFilename.dsa_context_module: load_context_dsa_module_data,
                PerfDataFilename.dsa_generation_module: load_generation_dsa_module_data,
                PerfDataFilename.mhc_module: load_mhc_module_data,
                PerfDataFilename.deepseek_v4_context_module: load_context_deepseek_v4_attention_module_data,
                PerfDataFilename.deepseek_v4_generation_module: load_generation_deepseek_v4_attention_module_data,
                PerfDataFilename.dsv4_flash_csa_context_module: load_context_dsv4_flash_kind_module_data,
                PerfDataFilename.dsv4_flash_hca_context_module: load_context_dsv4_flash_kind_module_data,
                PerfDataFilename.dsv4_flash_csa_generation_module: load_generation_dsv4_flash_kind_module_data,
                PerfDataFilename.dsv4_flash_hca_generation_module: load_generation_dsv4_flash_kind_module_data,
                PerfDataFilename.dsv4_flash_paged_mqa_logits_module: load_dsv4_flash_sparse_kernel_data,
                PerfDataFilename.dsv4_flash_hca_attn_module: load_dsv4_flash_sparse_kernel_data,
            }
            perf_data_dir = data_dir
            if op_filename_enum == PerfDataFilename.nccl:
                perf_data_dir = nccl_data_dir

            data_filepath = os.path.join(perf_data_dir, op_filename_enum.value)
            try:
                data_dict: Optional[dict] = func_map[op_filename_enum](data_filepath)
            except KeyError as e:
                # Individual loaders key on their dtype column; a KeyError at
                # that level means the CSV was unusable (typical cause: the
                # file is a Git-LFS pointer stub that was never fetched). The
                # newer loaders already return None via
                # ``_read_csv_rows_or_none``; this catch covers the older ones
                # that still raise. Fall through to SOL/empirical.
                logger.warning(
                    "Perf data %s missing column %s; treating as absent "
                    "(likely Git-LFS pointer not fetched).",
                    data_filepath, e,
                )
                # load_moe_data returns a 2-tuple; others return a single dict.
                if op_filename_enum == PerfDataFilename.moe:
                    data_dict = (None, None)
                else:
                    data_dict = None

            def _wrap_data_dict(data_dict: Optional[dict]):
                return LoadedOpData(data_dict, op_filename_enum, data_filepath)

            # load_moe_data returns tuple of two Optional[dict]
            if isinstance(data_dict, tuple):
                return tuple(_wrap_data_dict(item) for item in data_dict)

            # Other ops just return Optional[dict]
            return _wrap_data_dict(data_dict)

        # Core ops
        self._gemm_data = _load_op_data(PerfDataFilename.gemm)
        self._context_attention_data = _load_op_data(PerfDataFilename.context_attention)
        self._generation_attention_data = _load_op_data(PerfDataFilename.generation_attention)
        self._moe_data, self._moe_low_latency_data = _load_op_data(PerfDataFilename.moe)

        # Comm ops
        self._custom_allreduce_data = _load_op_data(PerfDataFilename.custom_allreduce)
        self._nccl_data = _load_op_data(PerfDataFilename.nccl)

        # More model-specific ops
        self._context_mla_data = _load_op_data(PerfDataFilename.context_mla)
        self._generation_mla_data = _load_op_data(PerfDataFilename.generation_mla)
        self._mla_bmm_data = _load_op_data(PerfDataFilename.mla_bmm)
        self._mamba2_data = _load_op_data(PerfDataFilename.mamba2)
        self._gdn_data = _load_op_data(PerfDataFilename.gdn)
        self._compute_scale_data = _load_op_data(PerfDataFilename.compute_scale)
        self._scale_matrix_data = _load_op_data(PerfDataFilename.scale_matrix)
        self._context_dsa_module_data = _load_op_data(PerfDataFilename.dsa_context_module)
        self._generation_dsa_module_data = _load_op_data(PerfDataFilename.dsa_generation_module)
        self._mhc_module_data = _load_op_data(PerfDataFilename.mhc_module)

        # V4-Flash module-level data — collected as 3 split files per mode
        # (csa/hca/swa).  Each loader returns a nested dict scoped to one
        # compress_ratio; we merge into the SAME attribute the legacy single-
        # file loader fills, so downstream queries are unchanged.
        def _load_dsv4_flash_split(loaded_list):
            merged: dict = {}
            first_loaded = next((x for x in loaded_list if x is not None), None)
            if first_loaded is None:
                return None
            for loaded in loaded_list:
                if loaded is None or not loaded.loaded:
                    continue
                _deep_merge_dsv4_dicts(merged, loaded.data)
            if not merged:
                return None
            return LoadedOpData(merged, first_loaded.op_name_enum, first_loaded.filepath)

        ctx_split = [
            _load_op_data(PerfDataFilename.dsv4_flash_csa_context_module),
            _load_op_data(PerfDataFilename.dsv4_flash_hca_context_module),
        ]
        gen_split = [
            _load_op_data(PerfDataFilename.dsv4_flash_csa_generation_module),
            _load_op_data(PerfDataFilename.dsv4_flash_hca_generation_module),
        ]
        self._context_deepseek_v4_attention_module_data = _load_dsv4_flash_split(ctx_split) or _load_op_data(
            PerfDataFilename.deepseek_v4_context_module
        )
        self._raw_context_deepseek_v4_attention_module_data = copy.deepcopy(
            self._context_deepseek_v4_attention_module_data
        )
        self._generation_deepseek_v4_attention_module_data = _load_dsv4_flash_split(gen_split) or _load_op_data(
            PerfDataFilename.deepseek_v4_generation_module
        )

        # V4-Flash sparse-kernel data (kernel-level past_kv Δ correction).
        # Dict keyed by ``arch -> tp -> past_kv -> isl -> bs``.
        self._dsv4_flash_sparse_kernel_data = {
            "paged_mqa_logits": _load_op_data(PerfDataFilename.dsv4_flash_paged_mqa_logits_module),
            "hca_attn": _load_op_data(PerfDataFilename.dsv4_flash_hca_attn_module),
        }

        # sglang wideep path
        if backend == "sglang":
            self._wideep_context_moe_data = _load_op_data(PerfDataFilename.wideep_context_moe)
            self._wideep_generation_moe_data = _load_op_data(PerfDataFilename.wideep_generation_moe)
            self._wideep_context_mla_data = _load_op_data(PerfDataFilename.wideep_context_mla)
            self._wideep_generation_mla_data = _load_op_data(PerfDataFilename.wideep_generation_mla)
            self._moe_alltoall_normal_data = _load_op_data(PerfDataFilename.wideep_deepep_normal)
            self._moe_alltoall_ll_data = _load_op_data(PerfDataFilename.wideep_deepep_ll)

        # DSA module-level attention data (DeepSeek Sparse Attention)
        # Uses same dict structure as MLA so interpolation/query can be reused
        self._context_dsa_module_data = _load_op_data(PerfDataFilename.dsa_context_module)
        self._generation_dsa_module_data = _load_op_data(PerfDataFilename.dsa_generation_module)

        # TensorRT-LLM wideep path
        if backend == "trtllm":
            self._wideep_moe_compute_data = _load_op_data(PerfDataFilename.wideep_moe_compute)
            self._trtllm_alltoall_data = _load_op_data(PerfDataFilename.trtllm_alltoall)

        self._silicon_prepared = False
        self._update_support_matrix()

    def _prepare_silicon_data(self) -> None:
        """Lazily run extrapolation grids and SOL correction.

        Only needed when a query actually hits the silicon table (SILICON or
        HYBRID mode).  Skipped entirely for SOL / EMPIRICAL-only workloads.
        """
        if self._silicon_prepared:
            return
        self._silicon_prepared = True

        # pre-correction
        self._correct_data()

        # regular context attention
        if self._context_attention_data:
            for quant_mode in self._context_attention_data:
                for kv_cache_dtype in self._context_attention_data[quant_mode]:
                    for num_kv_heads in self._context_attention_data[quant_mode][kv_cache_dtype]:
                        for head_size in self._context_attention_data[quant_mode][kv_cache_dtype][num_kv_heads]:
                            for window_size in self._context_attention_data[quant_mode][kv_cache_dtype][num_kv_heads][
                                head_size
                            ]:
                                data_dict = self._context_attention_data[quant_mode][kv_cache_dtype][num_kv_heads][
                                    head_size
                                ][window_size]
                                min_x = min(data_dict.keys())
                                target_x_list = [
                                    1,
                                    2,
                                    3,
                                    4,
                                    5,
                                    6,
                                    8,
                                    9,
                                    10,
                                    12,
                                    14,
                                    16,
                                    18,
                                    20,
                                    24,
                                    28,
                                    32,
                                    36,
                                    40,
                                    48,
                                    56,
                                    72,
                                    96,
                                    128,
                                ]  # n
                                # currently, support max seq to 1M. Because all the system is linear for
                                # now. it will be difficult to do square interpolation. Use more points
                                # to do the approximation.
                                # Note: start from 1 to make sure any small ISL can be interpolated,
                                # even if the ISL is smaller than what exists in the collected data.
                                target_y_list = (
                                    [1, 16, 32, 64, 128, 256, 512, 1024, 2048]
                                    + [4096 + i * 2048 for i in range(14)]
                                    + [32768 + 16384 * i for i in range(6)]
                                    + [131072 + 32768 * i for i in range(12)]
                                    + [524288 + 65536 * i for i in range(9)]
                                )  # s
                                target_z_list = [
                                    1,
                                    2,
                                    4,
                                    8,
                                    16,
                                    32,
                                    64,
                                    128,
                                    256,
                                    512,
                                    384,
                                    1024,
                                    2048,
                                ]  # b

                                filtered_x_list = []
                                for i in target_x_list:
                                    if i >= min_x:
                                        filtered_x_list.append(i)
                                self._extrapolate_data_grid(
                                    data_dict=data_dict,  # nsb
                                    target_x_list=filtered_x_list,
                                    target_y_list=target_y_list,
                                    target_z_list=target_z_list,
                                    sqrt_y_value=True,
                                )

        # regular generation attention
        if self._generation_attention_data:
            for kv_cache_dtype in self._generation_attention_data:
                for num_kv_heads in self._generation_attention_data[kv_cache_dtype]:
                    for head_size in self._generation_attention_data[kv_cache_dtype][num_kv_heads]:
                        for window_size in self._generation_attention_data[kv_cache_dtype][num_kv_heads][head_size]:
                            target_x_list = [
                                1,
                                2,
                                3,
                                4,
                                5,
                                6,
                                8,
                                9,
                                10,
                                12,
                                14,
                                16,
                                18,
                                20,
                                24,
                                28,
                                32,
                                36,
                                40,
                                48,
                                56,
                                72,
                                96,
                                128,
                            ]  # n
                            target_y_list = [
                                1,
                                2,
                                4,
                                8,
                                16,
                                32,
                                64,
                                128,
                                256,
                                384,
                                512,
                                1024,
                                2048,
                                8192,
                            ]  # b
                            target_z_list = [
                                1,
                                2,
                                4,
                                8,
                                16,
                                32,
                                64,
                                128,
                                256,
                                512,
                                1024,
                                2048,
                                4096,
                                8192,
                                16384,
                                32768,
                                65536,
                                131072,
                                262144,
                                2097152 * 8,
                            ]  # s
                            data_dict = self._generation_attention_data[kv_cache_dtype][num_kv_heads][head_size][
                                window_size
                            ]
                            min_x = min(data_dict.keys())
                            filtered_x_list = []
                            for i in target_x_list:
                                if i >= min_x:
                                    filtered_x_list.append(i)

                            self._extrapolate_data_grid(
                                data_dict=data_dict,  # nbs
                                target_x_list=filtered_x_list,
                                target_y_list=target_y_list,
                                target_z_list=target_z_list,
                            )

        # regular gemm
        if self._gemm_data:
            for quant_mode, data_dict in self._gemm_data.items():
                target_x_list = [
                    1,
                    2,
                    4,
                    8,
                    16,
                    32,
                    48,
                    64,
                    80,
                    96,
                    128,
                    160,
                    192,
                    224,
                    256,
                    320,
                    384,
                    448,
                    512,
                    640,
                    768,
                    896,
                    1024,
                    2048,
                    4096,
                    8192,
                    16384,
                    32768,
                    131072,
                    524288,
                    1048576,
                    2097152 * 8,
                ]  # num_tokens
                target_y_list = [
                    32,
                    64,
                    128,
                    256,
                    512,
                    768,
                    1024,
                    1536,
                    2048,
                    2560,
                    3072,
                    3584,
                    4096,
                    5120,
                    6144,
                    7168,
                    8192,
                    10240,
                    12288,
                    14336,
                    16384,
                    20480,
                    24576,
                    28672,
                    32768,
                    40960,
                    49152,
                    57344,
                    65536,
                    131072,
                    262144,
                ]  # to fit vocab gemm
                target_z_list = target_y_list
                self._extrapolate_data_grid(
                    data_dict=data_dict,
                    target_x_list=target_x_list,
                    target_y_list=target_y_list,
                    target_z_list=target_z_list,
                )

        # mla
        # wideep context mla
        if getattr(self, "_wideep_context_mla_data", None):
            for kernel_source in self._wideep_context_mla_data:
                for quant_mode in self._wideep_context_mla_data[kernel_source]:
                    for kv_cache_dtype in self._wideep_context_mla_data[kernel_source][quant_mode]:
                        num_heads_list = list(
                            self._wideep_context_mla_data[kernel_source][quant_mode][kv_cache_dtype].keys()
                        )
                        data_dict = self._wideep_context_mla_data[kernel_source][quant_mode][kv_cache_dtype]
                        target_x_list = num_heads_list  # to reuse x dim
                        # currently, support max seq to 1M.
                        # Because all the system is linear for now.
                        # it will be difficult to do square interpolation.
                        # Use more points to do the approximation
                        target_y_list = (
                            [16, 32, 64, 128, 256, 512, 1024, 2048]
                            + [4096 + i * 2048 for i in range(14)]
                            + [32768 + 16384 * i for i in range(6)]
                            + [131072 + 32768 * i for i in range(12)]
                            + [524288 + 65536 * i for i in range(9)]
                        )  # s
                        target_z_list = [
                            1,
                            2,
                            4,
                            8,
                            16,
                            32,
                            64,
                            128,
                            256,
                            384,
                            512,
                            1024,
                            2048,
                        ]  # b

                        self._extrapolate_data_grid(
                            data_dict=data_dict,  # tpsize,sb
                            target_x_list=target_x_list,
                            target_y_list=target_y_list,
                            target_z_list=target_z_list,
                            sqrt_y_value=True,
                        )

        # regular context mla
        if self._context_mla_data:
            for quant_mode in self._context_mla_data:
                for kv_cache_dtype in self._context_mla_data[quant_mode]:
                    num_heads_list = list(self._context_mla_data[quant_mode][kv_cache_dtype].keys())
                    data_dict = self._context_mla_data[quant_mode][kv_cache_dtype]
                    target_x_list = num_heads_list  # to reuse x dim
                    # currently, support max seq to 1M. Because all the system is linear for now.
                    # it will be difficult to do square interpolation.
                    # Use more points to do the approximation
                    target_y_list = (
                        [1, 16, 32, 64, 128, 256, 512, 1024, 2048]
                        + [4096 + i * 2048 for i in range(14)]
                        + [32768 + 16384 * i for i in range(6)]
                        + [131072 + 32768 * i for i in range(12)]
                        + [524288 + 65536 * i for i in range(9)]
                    )  # s
                    target_z_list = [1, 2, 4, 8, 16, 32, 64, 128, 256, 384, 512, 1024, 2048]  # b

                    self._extrapolate_data_grid(
                        data_dict=data_dict,  # tpsize,sb
                        target_x_list=target_x_list,
                        target_y_list=target_y_list,
                        target_z_list=target_z_list,
                        sqrt_y_value=True,
                    )
        # wideep generation mla
        if getattr(self, "_wideep_generation_mla_data", None):
            for kernel_source in self._wideep_generation_mla_data:
                for kv_cache_dtype in self._wideep_generation_mla_data[kernel_source]:
                    tp_list = list(self._wideep_generation_mla_data[kernel_source][kv_cache_dtype].keys())
                    data_dict = self._wideep_generation_mla_data[kernel_source][kv_cache_dtype]
                    target_x_list = tp_list  # n
                    target_y_list = [
                        1,
                        2,
                        4,
                        8,
                        16,
                        32,
                        64,
                        128,
                        256,
                        384,
                        512,
                        1024,
                        2048,
                        8192,
                    ]  # b
                    target_z_list = [
                        1,
                        2,
                        4,
                        8,
                        16,
                        32,
                        64,
                        128,
                        256,
                        512,
                        1024,
                        2048,
                        4096,
                        8192,
                        16384,
                        32768,
                        65536,
                        131072,
                        262144,
                        2097152 * 8,
                    ]  # s

                    self._extrapolate_data_grid(
                        data_dict=data_dict,  # tpsize, bs
                        target_x_list=target_x_list,
                        target_y_list=target_y_list,
                        target_z_list=target_z_list,
                    )

        # regular generation mla
        if self._generation_mla_data:
            for kv_cache_dtype in self._generation_mla_data:
                tp_list = list(self._generation_mla_data[kv_cache_dtype].keys())
                data_dict = self._generation_mla_data[kv_cache_dtype]
                target_x_list = tp_list  # n
                target_y_list = [1, 2, 4, 8, 16, 32, 64, 128, 256, 384, 512, 1024, 2048, 8192]  # b
                target_z_list = [
                    1,
                    2,
                    4,
                    8,
                    16,
                    32,
                    64,
                    128,
                    256,
                    512,
                    1024,
                    2048,
                    4096,
                    8192,
                    16384,
                    32768,
                    65536,
                    131072,
                    262144,
                    2097152 * 8,
                ]  # s

                self._extrapolate_data_grid(
                    data_dict=data_dict,  # tpsize, bs
                    target_x_list=target_x_list,
                    target_y_list=target_y_list,
                    target_z_list=target_z_list,
                )

        # DSA (DeepSeek Sparse Attention) data interpolation
        # Dict structure: data[fmha_mode][kv_dtype][gemm_mode][arch][num_heads][s][b]
        if getattr(self, "_context_dsa_module_data", None) is not None:
            for fmha_mode in self._context_dsa_module_data:
                for kv_cache_dtype in self._context_dsa_module_data[fmha_mode]:
                    for gemm_mode in self._context_dsa_module_data[fmha_mode][kv_cache_dtype]:
                        for arch in self._context_dsa_module_data[fmha_mode][kv_cache_dtype][gemm_mode]:
                            data_dict = self._context_dsa_module_data[fmha_mode][kv_cache_dtype][gemm_mode][arch]
                            num_heads_list = list(data_dict.keys())
                            target_x_list = num_heads_list
                            target_y_list = (
                                [1, 16, 32, 64, 128, 256, 512, 1024, 2048]
                                + [4096 + i * 2048 for i in range(14)]
                                + [32768 + 16384 * i for i in range(6)]
                                + [131072 + 32768 * i for i in range(12)]
                                + [524288 + 65536 * i for i in range(9)]
                            )
                            target_z_list = [1, 2, 4, 8, 16, 32, 64, 128, 256, 384, 512, 1024, 2048]

                            self._extrapolate_data_grid(
                                data_dict=data_dict,
                                target_x_list=target_x_list,
                                target_y_list=target_y_list,
                                target_z_list=target_z_list,
                            )

        # Dict structure: data[kv_dtype][gemm_mode][arch][num_heads][b][s]
        if getattr(self, "_generation_dsa_module_data", None) is not None:
            for kv_cache_dtype in self._generation_dsa_module_data:
                for gemm_mode in self._generation_dsa_module_data[kv_cache_dtype]:
                    for arch in self._generation_dsa_module_data[kv_cache_dtype][gemm_mode]:
                        data_dict = self._generation_dsa_module_data[kv_cache_dtype][gemm_mode][arch]
                        tp_list = list(data_dict.keys())
                        target_x_list = tp_list
                        target_y_list = [1, 2, 4, 8, 16, 32, 64, 128, 256, 384, 512, 1024, 2048, 8192]
                        target_z_list = [
                            1,
                            2,
                            4,
                            8,
                            16,
                            32,
                            64,
                            128,
                            256,
                            512,
                            1024,
                            2048,
                            4096,
                            8192,
                            16384,
                            32768,
                            65536,
                            131072,
                            262144,
                            2097152 * 8,
                        ]

                        self._extrapolate_data_grid(
                            data_dict=data_dict,
                            target_x_list=target_x_list,
                            target_y_list=target_y_list,
                            target_z_list=target_z_list,
                        )

        # post-correction
        self._correct_data()

    def _update_support_matrix(self):
        """
        Update the support matrix
        """

        def _enum_key_names(data: dict | None) -> list[str]:
            """
            Safely extract Enum key names from a mapping.

            Many perf tables are optional and loaders return None when data files
            are missing. Treat missing/empty tables as supporting no modes.
            """
            if not data:
                return []
            names: list[str] = []
            for key in data:
                names.append(key.name if hasattr(key, "name") else str(key))
            return names

        # For sglang backend, context_mla_data and generation_mla_data have kernel_source as first
        # level
        # We need to collect quant_modes from the nested structure
        if self.backend == "sglang":
            wideep_context_mla_modes = set()
            for kernel_source in self._wideep_context_mla_data or {}:
                for quant_mode in (self._wideep_context_mla_data or {})[kernel_source]:
                    wideep_context_mla_modes.add(quant_mode.name)

            wideep_generation_mla_modes = set()
            for kernel_source in self._wideep_generation_mla_data or {}:
                for kv_cache_dtype in (self._wideep_generation_mla_data or {})[kernel_source]:
                    wideep_generation_mla_modes.add(kv_cache_dtype.name)

            self.supported_quant_mode = {
                "gemm": _enum_key_names(getattr(self, "_gemm_data", None)),
                "context_attention": _enum_key_names(getattr(self, "_context_attention_data", None)),
                "generation_attention": _enum_key_names(getattr(self, "_generation_attention_data", None)),
                "context_mla": _enum_key_names(getattr(self, "_context_mla_data", None)),
                "generation_mla": _enum_key_names(getattr(self, "_generation_mla_data", None)),
                "dsa_context_module": _enum_key_names(getattr(self, "_context_dsa_module_data", None)),
                "dsa_generation_module": _enum_key_names(getattr(self, "_generation_dsa_module_data", None)),
                "deepseek_v4_context_module": _enum_key_names(
                    getattr(self, "_context_deepseek_v4_attention_module_data", None)
                ),
                "deepseek_v4_generation_module": _enum_key_names(
                    getattr(self, "_generation_deepseek_v4_attention_module_data", None)
                ),
                "mla_bmm": _enum_key_names(getattr(self, "_mla_bmm_data", None)),
                "nccl": _enum_key_names(getattr(self, "_nccl_data", None)),
                "moe": _enum_key_names(getattr(self, "_moe_data", None)),
                "wideep_context_moe": _enum_key_names(getattr(self, "_wideep_context_moe_data", None)),
                "wideep_generation_moe": _enum_key_names(getattr(self, "_wideep_generation_moe_data", None)),
                "wideep_context_mla": list(wideep_context_mla_modes),
                "wideep_generation_mla": list(wideep_generation_mla_modes),
            }
        elif self.backend == "trtllm":
            self.supported_quant_mode = {
                "gemm": _enum_key_names(getattr(self, "_gemm_data", None)),
                "context_attention": _enum_key_names(getattr(self, "_context_attention_data", None)),
                "generation_attention": _enum_key_names(getattr(self, "_generation_attention_data", None)),
                "context_mla": _enum_key_names(getattr(self, "_context_mla_data", None)),
                "generation_mla": _enum_key_names(getattr(self, "_generation_mla_data", None)),
                "dsa_context_module": _enum_key_names(getattr(self, "_context_dsa_module_data", None)),
                "dsa_generation_module": _enum_key_names(getattr(self, "_generation_dsa_module_data", None)),
                "deepseek_v4_context_module": _enum_key_names(
                    getattr(self, "_context_deepseek_v4_attention_module_data", None)
                ),
                "deepseek_v4_generation_module": _enum_key_names(
                    getattr(self, "_generation_deepseek_v4_attention_module_data", None)
                ),
                "mla_bmm": _enum_key_names(getattr(self, "_mla_bmm_data", None)),
                "nccl": _enum_key_names(getattr(self, "_nccl_data", None)),
                "moe": _enum_key_names(getattr(self, "_moe_data", None)),
            }
            # `fp8_static` is a behavioral mode that reuses `fp8` GEMM perf tables.
            gemm_modes = self.supported_quant_mode.get("gemm", []) or []
            if common.GEMMQuantMode.fp8.name in gemm_modes and common.GEMMQuantMode.fp8_static.name not in gemm_modes:
                gemm_modes.append(common.GEMMQuantMode.fp8_static.name)
        elif self.backend == "vllm":
            self.supported_quant_mode = {
                "gemm": _enum_key_names(getattr(self, "_gemm_data", None)),
                "context_attention": _enum_key_names(getattr(self, "_context_attention_data", None)),
                "generation_attention": _enum_key_names(getattr(self, "_generation_attention_data", None)),
                "context_mla": [],
                "generation_mla": [],
                "dsa_context_module": _enum_key_names(getattr(self, "_context_dsa_module_data", None)),
                "dsa_generation_module": _enum_key_names(getattr(self, "_generation_dsa_module_data", None)),
                "deepseek_v4_context_module": _enum_key_names(
                    getattr(self, "_context_deepseek_v4_attention_module_data", None)
                ),
                "deepseek_v4_generation_module": _enum_key_names(
                    getattr(self, "_generation_deepseek_v4_attention_module_data", None)
                ),
                "mla_bmm": _enum_key_names(getattr(self, "_mla_bmm_data", None)),
                "moe": _enum_key_names(getattr(self, "_moe_data", None)),
                "nccl": _enum_key_names(getattr(self, "_nccl_data", None)),
            }

    def is_inter_node(self, num_gpus: int) -> bool:
        """
        Check if the number of GPUs is an inter node
        """
        return num_gpus > self.system_spec["node"]["num_gpus_per_node"]

    def _select_alltoall_kernel(
        self,
        quant_mode: common.MoEQuantMode,
        moe_ep_size: int,
        topk: int,
        moe_backend: Optional[str] = None,
    ) -> str:
        """
        Automatically select All2All communication method based on GPU architecture,
        MoE backend type, and configuration.

        Aligned with TensorRT-LLM's per-backend select_alltoall_method_type:

        CutlassFusedMoE / TRTLLMGenFusedMoE (fused_moe_cutlass.py / fused_moe_trtllm_gen.py):
          - Requires supports_mnnvl() (approximated as SM >= 100)
          - Returns NVLinkOneSided
          - Does NOT support DeepEP / DeepEPLowLatency

        WideEPMoE (fused_moe_wide_ep.py):
          - If supports_mnnvl() -> NVLinkTwoSided
          - Else if DeepEP feasible -> DeepEP (inter-node) or DeepEPLowLatency (intra-node)
          - Does NOT support NVLinkOneSided

        DeepGemmFusedMoE / CuteDslFusedMoE:
          - Always NotEnabled

        Args:
            quant_mode: MoE quantization mode
            moe_ep_size: MoE expert parallelism size
            topk: Number of experts activated per token
            moe_backend: MoE backend identifier. "wideep" for WideEP path,
                        "CUTLASS"/"TRTLLM"/None for CutlassFusedMoE/TRTLLMGen,
                        "DEEPGEMM"/"CUTE_DSL" for backends without AlltoAll.

        Returns:
            str: The selected kernel_source name, or "NotEnabled" if AlltoAll is not used.
        """
        if moe_backend is not None and moe_backend.upper() in {"DEEPGEMM", "CUTE_DSL"}:
            return "NotEnabled"

        sm_version = self.system_spec["gpu"]["sm_version"]
        num_gpus_per_node = self.system_spec["node"]["num_gpus_per_node"]
        is_inter_node = moe_ep_size > num_gpus_per_node
        is_wideep = moe_backend is not None and moe_backend.upper() == "WIDEEP"

        supports_mnnvl = sm_version >= 100

        if is_wideep:
            if supports_mnnvl:
                preferred = "NVLinkTwoSided"
            else:
                deepep_feasible = moe_ep_size > 1 and topk <= 8
                if deepep_feasible and is_inter_node:
                    preferred = "DeepEP"
                elif deepep_feasible:
                    preferred = "DeepEPLowLatency"
                else:
                    preferred = "NotEnabled"
        else:
            if supports_mnnvl:
                preferred = "NVLinkOneSided"
            else:
                preferred = "NotEnabled"

        if preferred == "NotEnabled":
            return preferred

        if self._trtllm_alltoall_data:
            available_kernels = list(self._trtllm_alltoall_data.keys())
            if preferred in available_kernels:
                return preferred
            else:
                logger.warning(
                    f"Preferred All2All kernel '{preferred}' not in available kernels {available_kernels}. "
                    f"Returning preferred anyway; downstream will fall back to HYBRID estimation."
                )

        return preferred

    def _select_moe_kernel(
        self,
        quant_mode: common.MoEQuantMode,
    ) -> str:
        """
        Automatically select MoE computation kernel based on GPU architecture and quantization mode.

        Selection logic (based on TensorRT-LLM's MoEOpSelector.select_op):
        1. SM >= 100 (Blackwell) with fp8_block -> deepgemm (DeepGemm kernel)
        2. Otherwise -> moe_torch_flow (Cutlass kernel)

        Args:
            quant_mode: MoE quantization mode

        Returns:
            str: The selected kernel_source name
        """
        sm_version = self.system_spec["gpu"]["sm_version"]
        is_blackwell = sm_version >= 100

        # Convert quant_mode to string for comparison if needed
        quant_mode_str = quant_mode.name if hasattr(quant_mode, "name") else str(quant_mode)
        is_fp8_block = "fp8_block" in quant_mode_str

        # Preferred kernel based on hardware and quant mode
        if is_blackwell and is_fp8_block:
            # Blackwell + FP8 block scales -> DeepGemm kernel
            preferred = "deepgemm"
        else:
            # Default: Cutlass kernel
            preferred = "moe_torch_flow"

        # Check if preferred kernel is available in data, otherwise fallback
        if self._wideep_moe_compute_data:
            available_kernels = list(self._wideep_moe_compute_data.keys())
            if preferred in available_kernels:
                return preferred
            elif available_kernels:
                # Fallback to any available kernel
                fallback = available_kernels[0]
                logger.debug(f"Preferred MoE kernel '{preferred}' not available, falling back to '{fallback}'")
                return fallback

        return preferred

    def _get_value(self, data_value, metric: str = "latency"):
        """
        Extract a metric from a data value (handles both dict and float formats).

        Args:
            data_value: Either a dict {"latency": float, "power": float} or a float (legacy)
            metric: Which metric to extract ("latency" or "power")

        Returns:
            float: The requested metric value
        """
        if isinstance(data_value, dict):
            return data_value.get(metric, 0.0)
        else:
            # Legacy format: raw float is latency, power is 0
            return data_value if metric == "latency" else 0.0

    def _extract_metric_data_3d(self, data: dict, metric: str) -> dict:
        """
        Extract a specific metric from 3D dict-based data structure.

        Converts {k1: {k2: {k3: {"latency": l, "power": p}}}}
        to      {k1: {k2: {k3: l}}} or {k1: {k2: {k3: p}}}

        Args:
            data: Nested 3-level dict where leaf values are dicts or floats
            metric: Which metric to extract ("latency" or "power")

        Returns:
            dict: Same structure but with scalar leaf values
        """
        result = {}
        for k1, v1 in data.items():
            result[k1] = {}
            for k2, v2 in v1.items():
                result[k1][k2] = {}
                for k3, v3 in v2.items():
                    result[k1][k2][k3] = self._get_value(v3, metric)
        return result

    def _extract_latency_and_energy_2d(self, data: dict) -> tuple[dict, dict]:
        """
        Extract both latency and energy from 2D dict-based data structure in a single pass.

        Args:
            data: Nested 2-level dict where leaf values are dicts {"latency": l, "power": p, "energy": e}

        Returns:
            tuple: (latency_data, energy_data) - two dicts with same structure but scalar values
        """
        latency_result = {}
        energy_result = {}

        for k1, v1 in data.items():
            latency_result[k1] = {}
            energy_result[k1] = {}

            for k2, v2 in v1.items():
                latency_result[k1][k2] = self._get_value(v2, "latency")
                energy_result[k1][k2] = self._get_value(v2, "energy")

        return latency_result, energy_result

    def _extract_latency_and_energy_3d(self, data: dict) -> tuple[dict, dict]:
        """
        Extract both latency and energy from 3D dict-based data structure in a single pass.

        This is more efficient than calling _extract_metric_data_3d twice.

        Args:
            data: Nested 3-level dict where leaf values are dicts {"latency": l, "power": p, "energy": e}

        Returns:
            tuple: (latency_data, energy_data) - two dicts with same structure but scalar values
        """
        latency_result = {}
        energy_result = {}

        for k1, v1 in data.items():
            latency_result[k1] = {}
            energy_result[k1] = {}

            for k2, v2 in v1.items():
                latency_result[k1][k2] = {}
                energy_result[k1][k2] = {}

                for k3, v3 in v2.items():
                    latency_result[k1][k2][k3] = self._get_value(v3, "latency")
                    energy_result[k1][k2][k3] = self._get_value(v3, "energy")

        return latency_result, energy_result

    def _extrapolate_data_grid(
        self,
        data_dict: dict[int, dict[int, dict[int, float]]],
        target_x_list: list[int],
        target_y_list: list[int],
        target_z_list: list[int],
        sqrt_y_value: bool = False,
    ) -> None:
        """
        Extrapolate the data grid, we extrapolate the data grid at the initialization stage.
        Future query will based on interpolation.
        """
        x_list = sorted(data_dict.keys())
        for x in x_list:
            # z_direction
            for y in sorted(data_dict[x].keys()):
                z_dict = data_dict[x][y]
                if len(z_dict) <= 1:
                    logger.warning(
                        f"only one data point for a given xy, might trigger error. "
                        f"Please revisit data collection. {x=}, {y=}, {z_dict=}"
                    )
                    continue
                for z in target_z_list:
                    if z not in z_dict:
                        z_left, z_right = self._nearest_1d_point_helper(z, list(z_dict.keys()), False)
                        # Check if both left and right boundaries exist
                        if z_left not in z_dict or z_right not in z_dict:
                            logger.warning(
                                f"Skipping interpolation for z={z} as boundaries z_left={z_left} "
                                f"or z_right={z_right} do not exist in z_dict for x={x}, y={y}"
                            )
                            continue
                        value = self._interp_1d(
                            [z_left, z_right],
                            [data_dict[x][y][z_left], data_dict[x][y][z_right]],
                            z,
                        )
                        z_dict[z] = value

            # y_direction
            for y in target_y_list:
                if y not in data_dict[x]:
                    y_keys = list(data_dict[x].keys())
                    if len(y_keys) < 2:
                        logger.warning(
                            f"Skipping y-direction interpolation for x={x}: "
                            f"only {len(y_keys)} y-value(s), need at least 2"
                        )
                        break
                    y_left, y_right = self._nearest_1d_point_helper(y, y_keys, False)
                    # Check if both left and right boundaries exist
                    if y_left not in data_dict[x] or y_right not in data_dict[x]:
                        logger.warning(
                            f"Skipping interpolation for y={y} as boundaries y_left={y_left} "
                            f"or y_right={y_right} do not exist in data_dict[{x}]"
                        )
                        continue

                    z_list = sorted(data_dict[x][y_left].keys())
                    for z in z_list:
                        # Check if z exists in both y_left and y_right
                        if z not in data_dict[x][y_left] or z not in data_dict[x][y_right]:
                            logger.warning(
                                f"Skipping interpolation for z={z} as it does not exist in both "
                                f"y_left={y_left} and y_right={y_right}"
                            )
                            continue

                        y_left_value = data_dict[x][y_left][z]
                        y_right_value = data_dict[x][y_right][z]
                        assert y_right_value is not None, "y_right_value cannot be None"
                        if sqrt_y_value:
                            if isinstance(y_left_value, dict):
                                # Handle dict format: apply sqrt to both latency and power
                                y_left_value = {
                                    "latency": math.sqrt(y_left_value["latency"]),
                                    "power": math.sqrt(y_left_value["power"]) if y_left_value["power"] > 0 else 0.0,
                                }
                                y_right_value = {
                                    "latency": math.sqrt(y_right_value["latency"]),
                                    "power": math.sqrt(y_right_value["power"]) if y_right_value["power"] > 0 else 0.0,
                                }
                            else:
                                # Handle legacy float format
                                y_left_value = math.sqrt(y_left_value)
                                y_right_value = math.sqrt(y_right_value)
                        value = self._interp_1d([y_left, y_right], [y_left_value, y_right_value], y)
                        if sqrt_y_value:
                            if isinstance(value, dict):
                                # Square both latency and power
                                value = {
                                    "latency": value["latency"] * value["latency"],
                                    "power": value["power"] * value["power"],
                                }
                            else:
                                value = value * value

                        if y not in data_dict[x]:
                            data_dict[x][y] = {z: value}
                        else:
                            data_dict[x][y][z] = value

        x_keys = list(data_dict.keys())
        for x in target_x_list:
            if x not in data_dict:
                if len(x_keys) < 2:
                    logger.warning(
                        f"Skipping x-direction interpolation: only {len(x_keys)} x-value(s), need at least 2"
                    )
                    break
                x_left, x_right = self._nearest_1d_point_helper(x, x_keys, False)
                # Check if both left and right boundaries exist
                if x_left not in data_dict or x_right not in data_dict:
                    logger.warning(
                        f"Skipping interpolation for x={x} as boundaries x_left={x_left} "
                        f"or x_right={x_right} do not exist in data_dict"
                    )
                    continue

                for y in sorted(data_dict[x_left].keys()):
                    # Check if y exists in both x_left and x_right
                    if y not in data_dict[x_left] or y not in data_dict[x_right]:
                        logger.warning(
                            f"Skipping interpolation for y={y} as it does not exist in both "
                            f"x_left={x_left} and x_right={x_right}"
                        )
                        continue

                    for z in sorted(data_dict[x_left][y].keys()):
                        # Check if z exists in both x_left and x_right for the given y
                        if z not in data_dict[x_left][y] or z not in data_dict[x_right][y]:
                            logger.warning(
                                f"Skipping interpolation for z={z} as it does not exist in both "
                                f"x_left={x_left} and x_right={x_right} for y={y}"
                            )
                            continue

                        x_left_value = data_dict[x_left][y][z]
                        x_right_value = data_dict[x_right][y][z]
                        assert x_right_value is not None, "x_right_value cannot be None"
                        value = self._interp_1d([x_left, x_right], [x_left_value, x_right_value], x)
                        if x not in data_dict:
                            data_dict[x] = {y: {z: value}}
                        elif y not in data_dict[x]:
                            data_dict[x][y] = {z: value}
                        else:
                            data_dict[x][y][z] = value

    def _nearest_1d_point_helper(self, x: int, values: list[int], inner_only: bool = True) -> tuple[int, int]:
        """
        Find the nearest 1d point
        """
        assert values is not None and len(values) >= 1, "values is None or empty"
        if len(values) == 1:
            if inner_only and x != values[0]:
                raise ValueError(f"x is not equal to the only value in the list. {x=}, {values=}")
            return values[0], values[0]

        sorted_values = sorted(values)

        if x < sorted_values[0]:
            if inner_only:
                raise ValueError(f"x is less than the smallest value in the list. {x=}, {sorted_values=}")
            else:
                return sorted_values[0], sorted_values[1]
        elif x > sorted_values[-1]:
            if inner_only:
                raise ValueError(f"x is greater than the largest value in the list. {x=}, {sorted_values=}")
            else:
                return sorted_values[-2], sorted_values[-1]

        for i, value in enumerate(sorted_values):
            if x >= value and i != len(sorted_values) - 1:
                continue
            else:
                end = value
                start = sorted_values[i - 1]
                break
        if start is None or end is None:
            raise ValueError(f"start or end is None. {x=}, {sorted_values=}, start={start=}, end={end=}")
        return start, end

    def _validate(self, value: float) -> float:
        """
        Validate the value
        """
        if value < 0.0:
            logger.debug(f"Negative value detected {value}, pass")
        return value

    def _interp_3d_linear(self, x: int, y: int, z: int, data: dict) -> float:
        """
        Interpolate the 3d data using linear interpolation
        """
        points_list = []
        values_list = []
        x_left, x_right = self._nearest_1d_point_helper(x, list(data.keys()))
        for i in [x_left, x_right]:
            y_left, y_right = self._nearest_1d_point_helper(y, list(data[i].keys()))
            for j in [y_left, y_right]:
                z_left, z_right = self._nearest_1d_point_helper(z, list(data[i][j].keys()))
                points_list.append([i, j, z_left])
                points_list.append([i, j, z_right])
                values_list.append(data[i][j][z_left])
                values_list.append(data[i][j][z_right])

        return self._validate(
            interpolate.griddata(np.array(points_list), np.array(values_list), (x, y, z), method="linear")
        )

    def _interp_2d_linear(self, x: int, y: int, data: dict) -> dict:
        """
        Interpolate the 2D data using linear interpolation.

        Returns:
            dict: {"latency": float, "power": float, "energy": float} - interpolated values for all metrics
        """
        # Check if data uses new dict format by sampling a leaf value
        sample_value = self._get_sample_leaf_value(data)

        if isinstance(sample_value, dict):
            # New format: interpolate latency and energy separately
            data_id = id(data)
            if data_id not in self._extracted_metrics_cache:
                self._extracted_metrics_cache[data_id] = self._extract_latency_and_energy_2d(data)

            latency_data, energy_data = self._extracted_metrics_cache[data_id]

            # Interpolate latency
            points_list = []
            latency_values = []
            x_left, x_right = self._nearest_1d_point_helper(x, list(latency_data.keys()))
            for i in [x_left, x_right]:
                y_left, y_right = self._nearest_1d_point_helper(y, list(latency_data[i].keys()))
                for j in [y_left, y_right]:
                    points_list.append([i, j])
                    latency_values.append(latency_data[i][j])

            latency = self._validate(
                interpolate.griddata(np.array(points_list), np.array(latency_values), (x, y), method="linear")
            )

            # Interpolate energy using same points
            energy_values = []
            for i in [x_left, x_right]:
                y_left, y_right = self._nearest_1d_point_helper(y, list(energy_data[i].keys()))
                for j in [y_left, y_right]:
                    energy_values.append(energy_data[i][j])

            energy = self._validate(
                interpolate.griddata(np.array(points_list), np.array(energy_values), (x, y), method="linear")
            )

            return {"latency": latency, "power": 0.0, "energy": energy}
        else:
            # Legacy format: data values are floats
            points_list = []
            values_list = []
            x_left, x_right = self._nearest_1d_point_helper(x, list(data.keys()))
            for i in [x_left, x_right]:
                y_left, y_right = self._nearest_1d_point_helper(y, list(data[i].keys()))
                for j in [y_left, y_right]:
                    points_list.append([i, j])
                    values_list.append(data[i][j])

            latency = self._validate(
                interpolate.griddata(np.array(points_list), np.array(values_list), (x, y), method="linear")
            )

            return {"latency": latency, "power": 0.0, "energy": 0.0}

    def _interp_3d(self, x: int, y: int, z: int, data: dict, method: str) -> dict:
        """
        Interpolate the 3d data using the given method.

        Returns:
            dict: {"latency": float, "power": float, "energy": float} - interpolated values for all metrics
            Note: power is always 0.0 as it's not currently used by callers (only latency and energy are used)
        """
        # Check if data uses new dict format by sampling a leaf value
        sample_value = self._get_sample_leaf_value(data)

        if isinstance(sample_value, dict):
            # New format: interpolate latency and energy only (power is not used by callers)
            # Use cache to avoid repeated extraction of the same data dictionary
            data_id = id(data)
            if data_id not in self._extracted_metrics_cache:
                # Extract both metrics in a single pass for maximum efficiency
                self._extracted_metrics_cache[data_id] = self._extract_latency_and_energy_3d(data)

            latency_data, energy_data = self._extracted_metrics_cache[data_id]

            if method == "linear":
                latency = self._interp_3d_linear(x, y, z, latency_data)
                energy = self._interp_3d_linear(x, y, z, energy_data)
            else:
                latency = self._interp_2d_1d(x, y, z, latency_data, method)
                energy = self._interp_2d_1d(x, y, z, energy_data, method)

            return {"latency": latency, "power": 0.0, "energy": energy}
        else:
            # Legacy format: data values are floats
            if method == "linear":
                latency = self._interp_3d_linear(x, y, z, data)
            else:
                latency = self._interp_2d_1d(x, y, z, data, method)

            return {"latency": latency, "power": 0.0, "energy": 0.0}

    def _interp_context_topk_piecewise_from_raw(
        self,
        num_heads: int,
        full_s: int,
        b: int,
        raw_dict: dict | None,
        boundary_seq_len: int | None,
    ) -> dict | None:
        """
        Interpolate raw context module data without crossing a top-k regime boundary.

        DSA and DeepSeek-V4 CSA use different kernel paths before and after the
        top-k selected cache saturates. A smooth interpolation across that
        boundary can underestimate points just above it. This helper only
        applies when the exact raw (num_heads, batch) curve has at least two
        same-regime anchors.
        """
        if boundary_seq_len is None or raw_dict is None or num_heads not in raw_dict:
            return None

        exact_head_data = raw_dict[num_heads]
        curve = {
            seq_len: batch_dict[b]
            for seq_len, batch_dict in exact_head_data.items()
            if isinstance(batch_dict, dict) and b in batch_dict
        }
        if full_s in curve:
            value = curve[full_s]
            if isinstance(value, dict):
                return {
                    "latency": self._get_value(value, "latency"),
                    "power": self._get_value(value, "power"),
                    "energy": self._get_value(value, "energy"),
                }
            return {"latency": float(value), "power": 0.0, "energy": 0.0}

        if full_s <= boundary_seq_len:
            same_regime_keys = sorted(seq_len for seq_len in curve if seq_len <= boundary_seq_len)
        else:
            same_regime_keys = sorted(seq_len for seq_len in curve if seq_len > boundary_seq_len)

        if len(same_regime_keys) < 2:
            return None

        if full_s < same_regime_keys[0]:
            if full_s <= boundary_seq_len:
                return None
            left, right = same_regime_keys[0], same_regime_keys[1]
        elif full_s > same_regime_keys[-1]:
            return None
        else:
            left, right = self._nearest_1d_point_helper(full_s, same_regime_keys)
        left_value = curve[left]
        right_value = curve[right]

        def _interp_metric(metric: str) -> float:
            left_metric = self._get_value(left_value, metric)
            right_metric = self._get_value(right_value, metric)
            return self._interp_1d([left, right], [left_metric, right_metric], full_s)

        return {
            "latency": _interp_metric("latency"),
            "power": _interp_metric("power"),
            "energy": _interp_metric("energy"),
        }

    def _interp_dsa_context_topk_piecewise_from_raw(
        self,
        num_heads: int,
        full_s: int,
        b: int,
        dsa_dict: dict | None,
        index_topk: int | None,
    ) -> dict | None:
        """
        Interpolate raw DSA context data without crossing the index_topk regime boundary.

        DSA context uses a different kernel path when kv_len crosses index_topk:
        <= topk can skip indexer logits/topk, while > topk enables that path.
        """
        return self._interp_context_topk_piecewise_from_raw(num_heads, full_s, b, dsa_dict, index_topk)

    def _get_sample_leaf_value(self, data: dict):
        """Get a sample leaf value from nested dict to determine format."""
        current = data
        max_depth = 20  # Safety limit to prevent infinite loops
        depth = 0
        visited = set()  # Track visited dict ids to detect cycles

        while isinstance(current, dict) and current and depth < max_depth:
            dict_id = id(current)
            if dict_id in visited:
                # Circular reference detected
                logger.warning("Circular reference detected in _get_sample_leaf_value")
                break
            visited.add(dict_id)

            # Check if this is a leaf dict with latency/power keys
            if "latency" in current or "power" in current:
                return current

            try:
                key = next(iter(current))
                current = current[key]
                depth += 1
            except (StopIteration, KeyError, TypeError):
                # Handle edge cases: empty dict, missing key, or non-dict value
                break

        if depth >= max_depth:
            logger.warning(f"Maximum depth ({max_depth}) exceeded in _get_sample_leaf_value")

        return current

    def _topology_bw(self, num_gpus: int, role: str = "ring") -> float:
        """
        Per-GPU effective bandwidth for a collective, given topology and group size.

        Bandwidth field semantics (yaml):
          intra_node_bw: per-GPU unidirectional aggregate egress within the
                         high-speed interconnect domain (size = num_gpus_per_node).
            - nvswitch: NVLink port BW per GPU (NVLink/PCIe-switch crossbar).
            - fullmesh: (N-1) * per_link_bw, where N = num_gpus_per_node.
          inter_node_bw: per-GPU unidirectional egress across high-speed domains
                         (RDMA across servers, or PCIe/UPI across switch domains
                         within one server).

        Returns Bytes/s.

        For num_gpus > num_gpus_per_node (cross-domain), inter_node_bw applies
        regardless of role.

        For num_gpus <= num_gpus_per_node:
          nvswitch / pcie (crossbar; both semantically equivalent here):
            ring / alltoall / pair  → intra_node_bw
          fullmesh (K_N, per-link = intra_node_bw / (N-1)):
            pair       → per_link
            alltoall   → (num_gpus - 1) * per_link        # all peer links in parallel
            ring       → min(num_gpus - 1, N - 1) * per_link  # χ'(K_n) parallel rings

        Note: the ``pcie`` topology value is distinct from ``nvswitch`` only
        when picking the empirical efficiency in :meth:`_nccl_empirical_scale`;
        physically both behave as a crossbar here.

        Args:
            num_gpus: number of GPUs participating in the collective
            role: "ring" (allreduce/allgather/reduce_scatter), "alltoall", or "pair"
        """
        node_spec = self.system_spec["node"]
        N = node_spec["num_gpus_per_node"]
        num_gpus_per_rack = node_spec.get("num_gpus_per_rack", float("inf"))

        if num_gpus > N:
            if num_gpus <= num_gpus_per_rack:
                return node_spec["inter_node_bw"]
            return node_spec.get("inter_rack_bw", node_spec["inter_node_bw"])

        intra_bw = node_spec["intra_node_bw"]
        topo = str(node_spec.get("interconnect_topology", "")).lower()
        # Backward-compat: legacy "xgmi_fullmesh" maps to fullmesh; "pcie" /
        # "pcie_star" / "pcie_switch" all map to the crossbar branch together
        # with "nvswitch" (PCIe switch is a crossbar for GPU-GPU peer writes
        # within the switch domain).
        if "fullmesh" in topo or "xgmi" in topo:
            topo_kind = "fullmesh"
        else:
            topo_kind = "nvswitch"

        if num_gpus <= 1:
            return intra_bw

        if topo_kind == "nvswitch":
            return intra_bw

        # fullmesh
        per_link = intra_bw / max(N - 1, 1)
        if role == "pair":
            return per_link
        if role == "alltoall":
            return (num_gpus - 1) * per_link
        # ring: edge-chromatic of K_n bounded by N-1 physical links per GPU
        return min(num_gpus - 1, N - 1) * per_link

    # Backward-compat alias for callers that still use the old name.
    def _get_p2p_bandwidth(self, num_gpus: int, collective: str = "ring") -> float:
        return self._topology_bw(num_gpus, role=collective)

    # Fixed per-kernel launch overhead added on top of EMPIRICAL / HYBRID-miss
    # predictions for kernels whose SOL+empirical time alone is ≤
    # :attr:`_LAUNCH_OVERHEAD_APPLY_BELOW_MS`. Models CUDA-graph-captured
    # decode-kernel launch cost (SGLang / TRT-LLM typical ~5 µs after graph
    # capture). SILICON-hit path already reflects real launch time — the
    # overhead is NOT added there.
    #
    # Why conditional on size: BS=1 decode step issues ~500 kernels of <50 µs
    # each → ~2.5 ms of launch cost that SOL formulae never capture (all
    # empirical scales are ratios of SOL, not additive constants). Mid-BS
    # kernels (BS ≥ 64) run hundreds of µs each → launch is already amortised
    # in the measured "empirical scale" of 0.4-0.8; adding a flat 5 µs there
    # would double-count.
    #
    # Source for the 5 µs figure: SGLang CUDA-graph launch overhead per kernel
    # is quoted at 3-7 µs in public benchmarks (LMSYS 2025 large-scale-EP
    # blog; DeepEP README CUDA-graph notes). 5 µs is the middle. Tune the
    # constant with end-to-end ratio regression, not by tweaking a single case.
    _KERNEL_LAUNCH_OVERHEAD_S: float = 5e-6
    _LAUNCH_OVERHEAD_APPLY_BELOW_MS: float = 0.050  # 50 µs

    def _launch_overhead_ms(self, current_final_ms: float) -> float:
        """Return launch-overhead ms to add to *current_final_ms*, or 0.0.

        Applies ``_KERNEL_LAUNCH_OVERHEAD_S`` only when the formula-predicted
        kernel time is small enough that launch matters; otherwise returns
        0.0 so mid / large-BS empirical predictions are untouched.
        """
        if current_final_ms <= 0.0:
            return 0.0
        if current_final_ms >= self._LAUNCH_OVERHEAD_APPLY_BELOW_MS:
            return 0.0
        return self._KERNEL_LAUNCH_OVERHEAD_S * 1000.0

    # (topology, operation) → empirical efficiency used to derive EMPIRICAL /
    # HYBRID-miss latency from the SOL latency as ``sol_time / scale``. Values
    # are reverse-engineered from ``data/validation_bandwidth.md`` (20 measured
    # bus_bw points across nvswitch/fullmesh/pcie). A single flat 0.8 (legacy)
    # fits NVSwitch AR well but is optimistic on PCIe AT/RS (measured ~0.5)
    # and on fullmesh AR/AT (measured ~0.75). See
    # :func:`_nccl_empirical_scale`.
    _NCCL_EMPIRICAL_EFF: dict[tuple[str, str], float] = {
        ("nvswitch", "all_reduce"):     0.80,
        ("nvswitch", "alltoall"):       0.70,
        ("nvswitch", "all_gather"):     0.75,
        ("nvswitch", "reduce_scatter"): 0.75,
        ("fullmesh", "all_reduce"):     0.75,
        ("fullmesh", "alltoall"):       0.75,
        ("fullmesh", "all_gather"):     0.85,
        ("fullmesh", "reduce_scatter"): 0.80,
        ("pcie",     "all_reduce"):     0.80,
        ("pcie",     "alltoall"):       0.55,
        ("pcie",     "all_gather"):     0.60,
        ("pcie",     "reduce_scatter"): 0.45,
    }
    # Fallback when the (topo, op) pair isn't in the table (e.g. a new
    # operation or a new topology). Preserves the legacy 0.8 behavior.
    _NCCL_EMPIRICAL_EFF_DEFAULT: float = 0.8

    def _nccl_topo_kind(self) -> str:
        """Classify the system's interconnect for NCCL empirical scaling.

        Distinct from ``_topology_bw``'s physics classifier, which only needs
        two buckets (crossbar vs fullmesh). Empirical efficiency differs
        meaningfully between NVSwitch/NVLink-switch and PCIe switch even
        though both are crossbars.
        """
        topo = str(self.system_spec["node"].get("interconnect_topology", "")).lower()
        if "fullmesh" in topo or "xgmi" in topo:
            return "fullmesh"
        if "pcie" in topo:
            return "pcie"
        return "nvswitch"

    def _nccl_empirical_scale(self, operation: str) -> float:
        """Return the empirical efficiency (``sol_time / scale``) for a
        given NCCL collective on this system's interconnect.

        Looks up ``_NCCL_EMPIRICAL_EFF[(topo, operation)]``; falls back to
        ``_NCCL_EMPIRICAL_EFF_DEFAULT`` when the pair isn't registered.
        """
        topo = self._nccl_topo_kind()
        return self._NCCL_EMPIRICAL_EFF.get(
            (topo, operation), self._NCCL_EMPIRICAL_EFF_DEFAULT,
        )

    def _bilinear_interpolation(self, x_list: list[int], y_list: list[int], x: int, y: int, data: dict) -> float:
        """
        Interpolate the 2d data using bilinear interpolation
        """
        x1, x2 = x_list
        # assure xy has a rectengle grid
        y1, y2 = y_list
        # Calculate the weights for the corners
        Q11, Q12, Q21, Q22 = data[x1][y1], data[x1][y2], data[x2][y1], data[x2][y2]  # noqa: N806

        f_x1_y1 = Q11 * (x2 - x) * (y2 - y)
        f_x1_y2 = Q12 * (x2 - x) * (y - y1)
        f_x2_y1 = Q21 * (x - x1) * (y2 - y)
        f_x2_y2 = Q22 * (x - x1) * (y - y1)
        # Calculate the total weight
        total_weight = (x2 - x1) * (y2 - y1)
        # Calculate the interpolated value
        interpolated_value = (f_x1_y1 + f_x1_y2 + f_x2_y1 + f_x2_y2) / total_weight
        return interpolated_value

    def _interp_2d_1d(self, x: int, y: int, z: int, data: dict, method="bilinear") -> float:
        """
        Interpolate the 3d data using the given method, 2d after 1d.
        """
        x_values = []
        x_left, x_right = self._nearest_1d_point_helper(x, list(data.keys()))

        for i in [x_left, x_right]:
            points_list = []
            values_list = []
            y_left, y_right = self._nearest_1d_point_helper(y, list(data[i].keys()))
            for j in [y_left, y_right]:
                z_left, z_right = self._nearest_1d_point_helper(z, list(data[i][j].keys()))
                points_list.append([j, z_left])
                points_list.append([j, z_right])
                values_list.append(data[i][j][z_left])
                values_list.append(data[i][j][z_right])
            if method == "cubic":
                x_values.append(
                    self._validate(
                        interpolate.griddata(np.array(points_list), np.array(values_list), (y, z), method="cubic")
                    )
                )
            elif method == "bilinear":
                x_values.append(
                    self._validate(self._bilinear_interpolation([y_left, y_right], [z_left, z_right], y, z, data[i]))
                )
            else:
                raise NotImplementedError

        return self._validate(self._interp_1d([x_left, x_right], x_values, x))

    def _interp_1d(self, x: list[int], y: list, value: int):
        """
        Interpolate the 1d data using linear interpolation.
        Handles both float and dict values.

        Args:
            x: list of x coordinates
            y: list of y values (can be floats or dicts)
            value: target x value

        Returns:
            float or dict: Interpolated result (dict if input was dict, float otherwise)
        """
        x0, x1 = x
        y0, y1 = y

        # Check if values are dicts (new format) or floats (legacy)
        if isinstance(y0, dict) and isinstance(y1, dict):
            # New format: interpolate latency and power separately
            lat0, lat1 = y0["latency"], y1["latency"]
            pow0, pow1 = y0["power"], y1["power"]

            # Apply interpolation logic for latency
            if (x0 - x1) * (lat0 - lat1) < 0 and (value - x0) * (value - x1) > 0:
                lat1 = lat0
            if lat0 == lat1:
                lat_result = lat0
            else:
                lat_result = lat0 + (lat1 - lat0) / (x1 - x0) * (value - x0)

            # Apply interpolation logic for power
            if (x0 - x1) * (pow0 - pow1) < 0 and (value - x0) * (value - x1) > 0:
                pow1 = pow0
            if pow0 == pow1:
                pow_result = pow0
            else:
                pow_result = pow0 + (pow1 - pow0) / (x1 - x0) * (value - x0)

            return {"latency": lat_result, "power": pow_result}
        else:
            # Legacy format: y values are floats
            if (x0 - x1) * (y0 - y1) < 0 and (value - x0) * (value - x1) > 0:
                y1 = y0
            if y0 == y1:
                return y0
            return y0 + (y1 - y0) / (x1 - x0) * (value - x0)

    def set_default_database_mode(self, mode: common.DatabaseMode) -> None:
        """
        Set the default database mode
        """
        if mode != self._default_database_mode:
            # Clear cached query methods since default database mode affects the results
            for attr_name in dir(self):
                attr = getattr(self, attr_name)
                if hasattr(attr, "cache_clear") and callable(attr):
                    attr.cache_clear()
            self._default_database_mode = mode

    def get_default_database_mode(self) -> common.DatabaseMode:
        """
        Get the default database mode
        """
        return self._default_database_mode

    def clear_query_caches(self) -> None:
        """Clear every ``@functools.lru_cache``-d ``query_*`` method.

        Call this before activating a :func:`perf_trace.trace` context, otherwise
        cached results skip the function body and no trace is emitted. Passing a
        database to :func:`perf_trace.trace` via ``databases=[db]`` does this
        automatically.
        """
        for attr_name in dir(self):
            if not attr_name.startswith("query_"):
                continue
            attr = getattr(self, attr_name)
            cache_clear = getattr(attr, "cache_clear", None)
            if callable(cache_clear):
                cache_clear()

    def _dispatch_with_trace(
        self,
        *,
        query_fn: str,
        database_mode: common.DatabaseMode,
        get_sol: "Callable[[], tuple[float, float, float]]",
        get_empirical: "Callable[[], float] | None",
        get_silicon: "Callable[[], PerformanceResult] | None",
        trace_inputs: dict,
        trace_hw: dict,
        trace_formula: dict,
        extra_intermediates: dict | None = None,
        empirical_scale: float = 0.8,
        error_msg: str = "",
        notes: str | None = None,
    ) -> "PerformanceResult | tuple[float, float, float]":
        """Uniform mode dispatch with trace emission.

        Given the three closure building blocks (``get_sol``, ``get_empirical``,
        ``get_silicon``), run the standard SOL / EMPIRICAL / SILICON / HYBRID
        branching exactly as the legacy query paths did, and emit one trace
        record with sol/empirical/silicon intermediates.

        Callers that never hit a silicon table (e.g. comm queries) pass
        ``get_silicon=None``; SILICON and HYBRID are then treated as SOL
        (with :func:`logger.debug` equivalence preserved).

        SOL_FULL returns the raw tuple and emits no trace (diagnostic path).

        Small-kernel launch overhead: when we fall back to the SOL/empirical
        formula path (EMPIRICAL mode, or HYBRID with silicon miss), a fixed
        :attr:`_KERNEL_LAUNCH_OVERHEAD_S` (5 µs) is added to kernel whose
        formula-predicted latency is below
        :attr:`_LAUNCH_OVERHEAD_APPLY_BELOW_MS` (50 µs). This models
        CUDA-graph-captured kernel launch cost that the SOL formula alone
        doesn't account for. Silicon-hit results already reflect real launch
        cost and are left untouched; SOL / SOL_FULL paths are also left
        untouched (diagnostic — users want the pure formula).
        """
        if database_mode == common.DatabaseMode.SOL_FULL:
            return get_sol()

        sol_time, sol_math, sol_mem = get_sol()
        silicon_hit: bool | None = None
        fallback: str | None = None
        scale_factor = 1.0
        launch_overhead_ms = 0.0

        if database_mode == common.DatabaseMode.SOL:
            final_ms = sol_time
            result = PerformanceResult(final_ms, energy=0.0)
        elif database_mode == common.DatabaseMode.EMPIRICAL:
            if get_empirical is not None:
                final_ms = get_empirical()
                scale_factor = sol_time / final_ms if final_ms > 0 else 1.0
            else:
                scale_factor = empirical_scale
                final_ms = sol_time / scale_factor
            launch_overhead_ms = self._launch_overhead_ms(final_ms)
            final_ms += launch_overhead_ms
            result = PerformanceResult(final_ms, energy=0.0)
        else:
            # SILICON or HYBRID.
            self._prepare_silicon_data()
            if get_silicon is None:
                # Comm-like queries that never have a silicon table; stay on SOL.
                final_ms = sol_time
                result = PerformanceResult(final_ms, energy=0.0)
            else:
                try:
                    result = get_silicon()
                    silicon_hit = True
                    final_ms = float(result)
                except Exception as e:
                    if database_mode == common.DatabaseMode.HYBRID:
                        silicon_hit = False
                        if get_empirical is not None:
                            final_ms = get_empirical()
                            scale_factor = sol_time / final_ms if final_ms > 0 else 1.0
                        else:
                            scale_factor = empirical_scale
                            final_ms = sol_time / scale_factor
                        launch_overhead_ms = self._launch_overhead_ms(final_ms)
                        final_ms += launch_overhead_ms
                        fallback = f"silicon_miss->empirical (scale={scale_factor:g})"
                        result = PerformanceResult(final_ms, energy=0.0)
                        debug_msg = (error_msg + ". Will try empirical mode.") if error_msg else "silicon miss, using empirical."
                        logger.debug(debug_msg)
                    else:
                        # SILICON mode — reraise, preserving hint.
                        exception_msg = (
                            (error_msg + ". " if error_msg else "") + "Consider using HYBRID mode."
                        )
                        logger.exception(exception_msg)
                        if e.args:
                            e.args = (str(e.args[0]) + " " + exception_msg,) + e.args[1:]
                        else:
                            e.args = (exception_msg,)
                        raise

        intermediates = {
            "sol_math_ms": sol_math,
            "sol_mem_ms": sol_mem,
            "sol_time_ms": sol_time,
            "bound": "compute" if sol_math >= sol_mem else ("memory" if sol_mem > 0 else "comm"),
            "scale_factor": scale_factor,
        }
        if launch_overhead_ms > 0:
            # Only populated when the empirical-with-overhead path ran; silicon-hit
            # and SOL paths leave this out. Helps breakdown readers tell where the
            # launch-overhead component of TPOT/TTFT came from.
            intermediates["launch_overhead_ms"] = launch_overhead_ms
        if extra_intermediates:
            intermediates.update(extra_intermediates)

        self._emit_trace(
            query_fn=query_fn,
            mode=database_mode,
            inputs=trace_inputs,
            hw=trace_hw,
            formula=trace_formula,
            intermediates=intermediates,
            final_ms=final_ms,
            silicon_hit=silicon_hit,
            fallback=fallback,
            notes=notes,
        )
        return result

    def _emit_trace(
        self,
        query_fn: str,
        mode: "common.DatabaseMode | str",
        inputs: dict,
        hw: dict,
        formula: dict,
        intermediates: dict,
        final_ms: float,
        *,
        silicon_hit: bool | None = None,
        fallback: str | None = None,
        notes: str | None = None,
    ) -> None:
        """Emit one derivation record to the active tracer (no-op if disabled).

        Every ``query_*`` method must call this immediately before its final
        ``return``. When :func:`perf_trace.get_active` returns ``None`` (the
        CLI's normal path), this is a cheap attribute access and an early exit.

        See ``skills/add-sdk-trace-hook/SKILL.md`` for the required field
        conventions. Keep ``formula`` text in sync with the actual
        ``get_sol`` / ``get_empirical`` implementation in this function.
        """
        tr = perf_trace.get_active()
        if tr is None:
            return
        tr.record(
            query_fn=query_fn,
            mode=mode.name if hasattr(mode, "name") else str(mode),
            inputs=inputs,
            hw=hw,
            formula=formula,
            intermediates=intermediates,
            final_ms=float(final_ms),
            silicon_hit=silicon_hit,
            fallback=fallback,
            notes=notes,
        )

    def _query_silicon_or_hybrid(
        self,
        get_silicon: Callable[[], PerformanceResult],
        get_empirical: Callable[[], float],
        database_mode: common.DatabaseMode,
        error_msg: str,
    ) -> PerformanceResult:
        """
        Helper method to query database (SILICON mode) with optional fallback to empirical mode.

        Args:
            get_silicon: Callable that performs the database query and returns PerformanceResult
            get_empirical: Callable that returns empirical latency (float) - should be a lambda or function
                          that captures the necessary arguments
            database_mode: Database mode (SILICON or HYBRID) - HYBRID mode will fall back to empirical on exception
            error_msg: Error message for logging when query fails

        Returns:
            PerformanceResult from database query or empirical fallback (if database_mode is HYBRID)
        """
        if not error_msg.endswith("."):
            error_msg += "."

        try:
            return get_silicon()

        except Exception as e:
            if database_mode == common.DatabaseMode.HYBRID:
                debug_msg = error_msg + " Will try empirical mode."
                logger.debug(debug_msg)
                return PerformanceResult(get_empirical(), energy=0.0)

            exception_msg = error_msg + " Consider using HYBRID mode."
            logger.exception(exception_msg)
            # Modify the original exception message
            if e.args:
                e.args = (str(e.args[0]) + " " + exception_msg,) + e.args[1:]
            else:
                e.args = (exception_msg,)
            raise

    def _get_quant_tc_flops(self, quant_mode) -> float:
        """Resolve actual tensor-core FLOPS for a given quant mode.

        Maps the quant mode's compute factor (1/2/4) to the corresponding
        ``*_tc_flops`` entry in the system GPU spec.  Falls back to
        ``float16_tc_flops * compute_factor`` when the spec entry is missing.
        """
        compute_to_flops_key = {1: "float16_tc_flops", 2: "fp8_tc_flops", 4: "fp4_tc_flops"}
        gpu = self.system_spec["gpu"]
        key = compute_to_flops_key.get(quant_mode.value.compute)
        if key is not None and key in gpu:
            return gpu[key]
        return gpu["float16_tc_flops"] * quant_mode.value.compute

    def _tc_flops_trace_fields(self, *quant_modes) -> dict:
        """Build a trace ``hw`` dict exposing all precisions' native tc_flops
        from the YAML plus the resolved ``tc_flops_{quant}`` for each quant
        mode this op actually uses.

        Never derives higher precisions from lower ones via multiplication;
        always reads the YAML fields directly. Users can then verify the
        numbers against the system spec.
        """
        gpu = self.system_spec["gpu"]
        fields: dict = {}
        for k in ("float16_tc_flops", "fp8_tc_flops", "fp4_tc_flops",
                  "int8_tc_flops"):
            if k in gpu:
                fields[k] = gpu[k]
        for q in quant_modes:
            if q is None:
                continue
            fields[f"tc_flops_{q.name}"] = self._get_quant_tc_flops(q)
        return fields

    @staticmethod
    def _normalize_gemm_quant_mode_for_table(quant_mode: common.GEMMQuantMode) -> common.GEMMQuantMode:
        """
        Normalize GEMM quant modes for perf table lookup.

        `fp8_static` is a behavioral mode that reuses `fp8` perf tables.
        """
        if quant_mode == common.GEMMQuantMode.fp8_static:
            return common.GEMMQuantMode.fp8
        return quant_mode

    @functools.lru_cache(maxsize=32768)
    def query_gemm(
        self,
        m: int,
        n: int,
        k: int,
        quant_mode: common.GEMMQuantMode,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query GEMM operation latency and energy.

        Args:
            m: Number of rows in output matrix
            n: Number of columns in output matrix
            k: Inner dimension
            quant_mode: Quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
                              Power can be computed as energy/latency (W).

        Example:
            >>> result = db.query_gemm(4096, 4096, 4096, GEMMQuantMode.nvfp4)
            >>> latency_ms = float(result)  # Use as float
            >>> energy_wms = result.energy
            >>> power_w = result.power  # or result.energy / float(result)
        """

        def get_sol(m: int, n: int, k: int, quant_mode: common.GEMMQuantMode) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            tc_flops = self._get_quant_tc_flops(quant_mode)
            sol_math = 2 * m * n * k / tc_flops * 1000
            sol_mem = quant_mode.value.memory * (m * n + m * k + n * k) / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(m: int, n: int, k: int, quant_mode: common.GEMMQuantMode) -> float:
            """
            Get the empirical time
            """
            sol_time = get_sol(m, n, k, quant_mode)[0]
            scale_factor = 0.8
            return sol_time / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        table_quant_mode = self._normalize_gemm_quant_mode_for_table(quant_mode)

        def _get_silicon():
            def _to_performance_result(result):
                """Normalize GEMM table entries into a PerformanceResult."""
                if isinstance(result, dict):
                    return PerformanceResult(result["latency"], energy=result.get("energy", 0.0))
                return PerformanceResult(result, energy=0.0)

            self._gemm_data.raise_if_not_loaded()
            if table_quant_mode not in self._gemm_data:
                supported = sorted([k.name for k in self._gemm_data])
                raise PerfDataNotAvailableError(
                    "GEMM perf data not available for requested quant mode. "
                    f"system='{self.system}', backend='{self.backend}', version='{self.version}', "
                    f"quant_mode='{quant_mode.name}'. "
                    f"Supported gemm modes: {supported}"
                )

            gemm_data = self._gemm_data[table_quant_mode]

            if m in gemm_data and n in gemm_data[m] and k in gemm_data[m][n]:
                result = gemm_data[m][n][k]
                return _to_performance_result(result)

            m_values = sorted(m_key for m_key in gemm_data if n in gemm_data[m_key] and k in gemm_data[m_key][n])
            if len(m_values) >= 2:
                m_left, m_right = self._nearest_1d_point_helper(m, m_values, inner_only=False)
                result = self._interp_1d([m_left, m_right], [gemm_data[m_left][n][k], gemm_data[m_right][n][k]], m)
                return _to_performance_result(result)

            result = self._interp_3d(m, n, k, gemm_data, "cubic")
            return _to_performance_result(result)

        return self._dispatch_with_trace(
            query_fn="query_gemm",
            database_mode=database_mode,
            get_sol=lambda: get_sol(m, n, k, quant_mode),
            get_empirical=lambda: get_empirical(m, n, k, quant_mode),
            get_silicon=_get_silicon,
            trace_inputs={
                "m": m,
                "n": n,
                "k": k,
                "quant_mode": quant_mode.name,
                "quant_memory_bytes_per_elem": quant_mode.value.memory,
                "quant_compute_factor": quant_mode.value.compute,
            },
            trace_hw={
                **self._tc_flops_trace_fields(quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "ops":         "2 * m * n * k   (one MAC = 2 FLOPs)",
                "bytes":       "quant.memory * (m*n + m*k + n*k)   (A + B + C)",
                "sol_math_ms": f"ops / tc_flops_{quant_mode.name} * 1000",
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms": "sol_time_ms / scale_factor  (scale=0.8)",
                "silicon_ms":   "table_lookup(m, n, k, quant_mode)  with 1D/3D interpolation",
            },
            extra_intermediates={
                "ops":   2 * m * n * k,
                "bytes": quant_mode.value.memory * (m * n + m * k + n * k),
            },
            error_msg=f"Failed to query gemm data for m={m}, n={n}, k={k}, quant_mode={quant_mode}",
        )

    @functools.lru_cache(maxsize=32768)
    def query_compute_scale(
        self,
        m: int,
        k: int,
        quant_mode: common.GEMMQuantMode,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query compute scale latency (dynamic quantization - static quantization).

        Args:
            m: Number of rows in input matrix
            k: Number of columns in input matrix
            quant_mode: Quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(m: int, k: int) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            sol_mem = 2 * m * k / self.system_spec["gpu"]["mem_bw"] * 1000.0
            sol_time = sol_mem
            return sol_time, 0, sol_mem

        def get_empirical(m: int, k: int) -> float:
            """
            Get the empirical time
            """
            sol_time = get_sol(m, k)[0]
            scale_factor = 0.8
            return sol_time / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        table_quant_mode = self._normalize_gemm_quant_mode_for_table(quant_mode)

        def _get_silicon():
            self._compute_scale_data.raise_if_not_loaded()
            if table_quant_mode not in self._compute_scale_data:
                supported = sorted([k.name for k in self._compute_scale_data])
                raise PerfDataNotAvailableError(
                    "Compute scale perf data not available for requested quant mode. "
                    f"system='{self.system}', backend='{self.backend}', version='{self.version}', "
                    f"quant_mode='{quant_mode.name}'. "
                    f"Supported modes: {supported}"
                )
            table = self._compute_scale_data[table_quant_mode]
            m_i = int(m)
            k_i = int(k)

            m_keys = sorted(table.keys())
            m_i = max(m_keys[0], min(m_i, m_keys[-1]))

            k_min = None
            k_max = None
            for row in table.values():
                if not row:
                    continue
                row_min = min(row.keys())
                row_max = max(row.keys())
                k_min = row_min if k_min is None else min(k_min, row_min)
                k_max = row_max if k_max is None else max(k_max, row_max)

            if k_min is not None and k_max is not None:
                k_i = max(k_min, min(k_i, k_max))

            result = self._interp_2d_linear(m_i, k_i, table)
            return PerformanceResult(result["latency"], energy=result.get("energy", 0.0))

        return self._dispatch_with_trace(
            query_fn="query_compute_scale",
            database_mode=database_mode,
            get_sol=lambda: get_sol(m, k),
            get_empirical=lambda: get_empirical(m, k),
            get_silicon=_get_silicon,
            trace_inputs={"m": m, "k": k, "quant_mode": quant_mode.name},
            trace_hw={"mem_bw": self.system_spec["gpu"]["mem_bw"]},
            trace_formula={
                "sol_mem_ms":  "2 * m * k / mem_bw * 1000  (read input+scale)",
                "sol_time_ms": "sol_mem_ms  (memory-only op, no math)",
                "empirical_ms": "sol_time_ms / 0.8",
                "silicon_ms":   "table_lookup(m, k, quant_mode)  with 2D linear interp",
            },
            error_msg=f"Failed to query compute_scale data for m={m}, k={k}, quant_mode={quant_mode}",
        )

    @functools.lru_cache(maxsize=32768)
    def query_scale_matrix(
        self,
        m: int,
        k: int,
        quant_mode: common.GEMMQuantMode,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query scale matrix (static quantization) latency.

        Args:
            m: Number of rows in input matrix
            k: Number of columns in input matrix
            quant_mode: Quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(m: int, k: int) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            sol_mem = 3 * m * k / self.system_spec["gpu"]["mem_bw"] * 1000.0
            sol_time = sol_mem
            return sol_time, 0, sol_mem

        def get_empirical(m: int, k: int) -> float:
            """
            Get the empirical time
            """
            sol_time = get_sol(m, k)[0]
            scale_factor = 0.8
            return sol_time / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        table_quant_mode = self._normalize_gemm_quant_mode_for_table(quant_mode)

        def _get_silicon():
            self._scale_matrix_data.raise_if_not_loaded()
            if table_quant_mode not in self._scale_matrix_data:
                supported = sorted([k.name for k in self._scale_matrix_data])
                raise PerfDataNotAvailableError(
                    "Scale matrix perf data not available for requested quant mode. "
                    f"system='{self.system}', backend='{self.backend}', version='{self.version}', "
                    f"quant_mode='{quant_mode.name}'. "
                    f"Supported modes: {supported}"
                )
            table = self._scale_matrix_data[table_quant_mode]
            m_i = int(m)
            k_i = int(k)

            m_keys = sorted(table.keys())
            m_i = max(m_keys[0], min(m_i, m_keys[-1]))

            k_min = None
            k_max = None
            for row in table.values():
                if not row:
                    continue
                row_min = min(row.keys())
                row_max = max(row.keys())
                k_min = row_min if k_min is None else min(k_min, row_min)
                k_max = row_max if k_max is None else max(k_max, row_max)

            if k_min is not None and k_max is not None:
                k_i = max(k_min, min(k_i, k_max))

            result = self._interp_2d_linear(m_i, k_i, table)
            return PerformanceResult(result["latency"], energy=result.get("energy", 0.0))

        return self._dispatch_with_trace(
            query_fn="query_scale_matrix",
            database_mode=database_mode,
            get_sol=lambda: get_sol(m, k),
            get_empirical=lambda: get_empirical(m, k),
            get_silicon=_get_silicon,
            trace_inputs={"m": m, "k": k, "quant_mode": quant_mode.name},
            trace_hw={"mem_bw": self.system_spec["gpu"]["mem_bw"]},
            trace_formula={
                "sol_mem_ms":  "3 * m * k / mem_bw * 1000  (write fp8 + scale + quantized)",
                "sol_time_ms": "sol_mem_ms  (memory-only op, no math)",
                "empirical_ms": "sol_time_ms / 0.8",
                "silicon_ms":   "table_lookup(m, k, quant_mode)  with 2D linear interp",
            },
            error_msg=f"Failed to query scale_matrix data for m={m}, k={k}, quant_mode={quant_mode}",
        )

    @functools.lru_cache(maxsize=32768)
    def query_context_attention(
        self,
        b: int,
        s: int,  # s is the seq len to be computed, full_s = s + prefix
        prefix: int,
        n: int,
        n_kv: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        fmha_quant_mode: common.FMHAQuantMode,
        database_mode: Optional[common.DatabaseMode] = None,
        window_size: int = 0,
        head_size: int = 128,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query context (prefill) attention latency and energy.

        Args:
            b: Batch size
            s: Sequence length to be computed
            prefix: Prefix cache length
            n: Number of attention heads
            n_kv: Number of KV heads (for GQA)
            kvcache_quant_mode: KV cache quantization mode
            fmha_quant_mode: Attention computation quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)
            window_size: Sliding window size (0 for no window)
            head_size: Dimension per head

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(
            b: int,
            s: int,
            prefix: int,
            n: int,
            n_kv: int,
            h: int,
            w: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            full_s = s + prefix
            if w > 0 and full_s > w:
                # Sliding window attention
                # Each position attends to at most w previous positions
                ops = 2 * b * (full_s - prefix) * w * n * h * 2
            else:
                # Normal no sliding window
                ops = (
                    2 * b * (full_s * full_s - prefix * prefix) * n * h * 2 / 2
                )  # 2 for fma, 2 for q*k^t+*v, /2 for causality.
            mem_bytes = (
                2
                * b
                * (
                    n * (full_s - prefix) * h  # Q read, assuming 16 bits
                    + n * (full_s - prefix) * h  # Output write, assuming 16 bits
                )
                + kvcache_quant_mode.value.memory * b * (2 * n_kv * full_s * h)  # K,V read
            )  # TODO fp8 io
            sol_math = ops / self._get_quant_tc_flops(fmha_quant_mode) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(
            b: int,
            s: int,
            prefix: int,
            n: int,
            n_kv: int,
            head_size: int,
            window_size: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> float:
            """
            Get the empirical time
            """
            latency = get_sol(b, s, prefix, n, n_kv, head_size, window_size, kvcache_quant_mode, fmha_quant_mode)[0]
            scale_factor = 0.6
            return latency / scale_factor

        # query logic starts
        assert n_kv <= n, "n_kv must be less than or equal to n"

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            self._context_attention_data.raise_if_not_loaded()
            full_s = s + prefix
            prefix_correction = (full_s * full_s - prefix * prefix) / (full_s * full_s)
            # In self._context_attention_data, we use n_kv = 0 to mean n_kv == n.
            n_kv_lookup = 0 if n == n_kv else n_kv
            attention_dict = self._context_attention_data[fmha_quant_mode][kvcache_quant_mode][n_kv_lookup][
                head_size
            ][window_size]
            result = self._interp_3d(n, full_s, b, attention_dict, "cubic")
            latency = result["latency"] * prefix_correction
            energy = result.get("energy", 0.0) * prefix_correction
            return PerformanceResult(latency, energy=energy)

        # Pre-compute ops / bytes for the report's substituted derivation.
        _full_s = s + prefix
        if window_size > 0 and _full_s > window_size:
            _ops_flops = 2 * b * (_full_s - prefix) * window_size * n * head_size * 2
        else:
            _ops_flops = 2 * b * (_full_s * _full_s - prefix * prefix) * n * head_size * 2 // 2
        _bytes_total = (2 * b * (n * (_full_s - prefix) * head_size * 2)
                        + kvcache_quant_mode.value.memory * b * 2 * n_kv * _full_s * head_size)
        return self._dispatch_with_trace(
            query_fn="query_context_attention",
            database_mode=database_mode,
            get_sol=lambda: get_sol(b, s, prefix, n, n_kv, head_size, window_size, kvcache_quant_mode, fmha_quant_mode),
            get_empirical=lambda: get_empirical(b, s, prefix, n, n_kv, head_size, window_size, kvcache_quant_mode, fmha_quant_mode),
            get_silicon=_get_silicon,
            trace_inputs={
                "b": b, "s": s, "prefix": prefix, "n": n, "n_kv": n_kv,
                "head_size": head_size, "window_size": window_size,
                "kvcache_quant": kvcache_quant_mode.name,
                "kvcache_memory_bytes_per_elem": kvcache_quant_mode.value.memory,
                "fmha_quant": fmha_quant_mode.name,
                "full_s": _full_s,
            },
            trace_hw={
                **self._tc_flops_trace_fields(fmha_quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            extra_intermediates={"ops": _ops_flops, "bytes": _bytes_total},
            trace_formula={
                "ops":     "2*b*(full_s^2 - prefix^2)*n*h   (causal mask halved; sliding window uses 2*b*s*w*n*h)",
                "bytes":   "2*b*(2*n*s*h)  (Q read + O write, 16-bit)  +  kvcache.mem*b*(2*n_kv*full_s*h)  (KV read)",
                "sol_math_ms": f"ops / tc_flops_{fmha_quant_mode.name} * 1000",
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms": "sol_time_ms / 0.6",
                "silicon_ms":   "table_lookup(n, full_s, b) * prefix_correction  (3D cubic interp)",
            },
            empirical_scale=0.6,
            error_msg=(
                f"Failed to query context attention data for b={b}, s={s}, prefix={prefix}, "
                f"n={n}, n_kv={n_kv}, head_size={head_size}, window_size={window_size}, "
                f"kvcache_quant_mode={kvcache_quant_mode}, fmha_quant_mode={fmha_quant_mode}"
            ),
        )

    @functools.lru_cache(maxsize=32768)
    def query_generation_attention(
        self,
        b: int,
        s: int,
        n: int,
        n_kv: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        database_mode: Optional[common.DatabaseMode] = None,
        window_size: int = 0,
        head_size: int = 128,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query generation (decode) attention latency and energy.

        Args:
            b: Batch size
            s: KV cache length
            n: Number of attention heads
            n_kv: Number of KV heads (for GQA)
            kvcache_quant_mode: KV cache quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)
            window_size: Sliding window size (0 for no window)
            head_size: Dimension per head

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(
            b: int,
            s: int,
            n: int,
            n_kv: int,
            h: int,
            w: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
        ) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            if kvcache_quant_mode == common.KVCacheQuantMode.fp8:
                quant_mode_gen = common.FMHAQuantMode.fp8
            else:
                quant_mode_gen = common.FMHAQuantMode.float16
            if w > 0:
                kv_len = min(s - 1, w)
            else:
                kv_len = s - 1
            # only consider fp16 mmha
            ops = 2 * b * n * h * 2 * (kv_len)  # 2 for fma, 2 for q*k^t+*v
            # kvcache load bytes will depend on kvcache quant. while input q and output might be in
            # fp16.
            mem_bytes = b * (
                n * h * 2  # Query read, assuming 16bits
                + 2 * n_kv * (kv_len) * h * kvcache_quant_mode.value.memory  # K, V cache read
                + n * h * 2  # Output write, assuming 16bits
            )

            sol_math = ops / self._get_quant_tc_flops(quant_mode_gen) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(
            b: int,
            s: int,
            n: int,
            n_kv: int,
            h: int,
            w: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
        ) -> float:
            """
            Get the hybrid time
            """
            latency = get_sol(b, s, n, n_kv, h, w, kvcache_quant_mode)[0]
            scale_factor = 0.8
            return latency / scale_factor

        # query logic starts
        assert n_kv <= n, "n_kv must be less than or equal to n"

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            self._generation_attention_data.raise_if_not_loaded()
            # In self._generation_attention_data, we use n_kv = 0 to mean n_kv == n.
            n_kv_lookup = n_kv if n_kv != n else 0

            attention_dict = self._generation_attention_data[kvcache_quant_mode][n_kv_lookup][head_size][
                window_size
            ]
            # Decode batches often contain a mix of sequence lengths around the nominal KV length `s`.
            # Using a single point (n,b,s) can be noisy/inaccurate, so average a small neighborhood.
            s_min = max(1, int(s * 0.9))
            s_max = max(s_min, int(s * 1.1))
            sample_cnt = 5
            s_samples = [s_min + (s_max - s_min) * i // (sample_cnt - 1) for i in range(sample_cnt)]

            latency_sum = 0.0
            energy_sum = 0.0
            for s_i in s_samples:
                r = self._interp_3d(n, b, s_i, attention_dict, "bilinear")
                latency_sum += float(r["latency"])
                energy_sum += float(r.get("energy", 0.0))

            latency = latency_sum / sample_cnt
            energy = energy_sum / sample_cnt
            return PerformanceResult(latency, energy=energy)

        kv_len = min(s - 1, window_size) if window_size > 0 else s - 1
        # Pre-compute ops / bytes so the report can show a substituted derivation
        # without having to re-evaluate the SDK formula.
        _ops_flops = 2 * b * n * head_size * 2 * kv_len
        _bytes_total = b * (n * head_size * 2
                            + 2 * n_kv * kv_len * head_size * kvcache_quant_mode.value.memory
                            + n * head_size * 2)
        return self._dispatch_with_trace(
            query_fn="query_generation_attention",
            database_mode=database_mode,
            get_sol=lambda: get_sol(b, s, n, n_kv, head_size, window_size, kvcache_quant_mode),
            get_empirical=lambda: get_empirical(b, s, n, n_kv, head_size, window_size, kvcache_quant_mode),
            get_silicon=_get_silicon,
            trace_inputs={
                "b": b, "s": s, "n": n, "n_kv": n_kv, "head_size": head_size,
                "window_size": window_size, "kv_len": kv_len,
                "kvcache_quant": kvcache_quant_mode.name,
                "kvcache_memory_bytes_per_elem": kvcache_quant_mode.value.memory,
            },
            extra_intermediates={"ops": _ops_flops, "bytes": _bytes_total},
            trace_hw={
                **self._tc_flops_trace_fields(
                    common.FMHAQuantMode.fp8 if kvcache_quant_mode == common.KVCacheQuantMode.fp8
                    else common.FMHAQuantMode.float16
                ),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "ops":   "2*b*n*h*2*kv_len   (one query token attends to kv_len KV positions; 2 for Q·K + *V)",
                "bytes": "b*(n*h*2 + 2*n_kv*kv_len*h*kvcache.mem + n*h*2)  (Q 16b + KV cache + O 16b)",
                "sol_math_ms": (f"ops / tc_flops_fp8 * 1000   (FMHA uses FP8 path because kvcache=fp8)"
                                if kvcache_quant_mode == common.KVCacheQuantMode.fp8
                                else "ops / tc_flops_float16 * 1000"),
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)  (decode is usually mem-bound)",
                "empirical_ms": "sol_time_ms / 0.8",
                "silicon_ms":   "mean_i( table_lookup(n, b, s_i) )  over 5 neighbouring s values",
            },
            error_msg=(
                f"Failed to query generation attention data for b={b}, s={s}, n={n}, n_kv={n_kv}, "
                f"head_size={head_size}, window_size={window_size}, kvcache_quant_mode={kvcache_quant_mode}"
            ),
        )

    @functools.lru_cache(maxsize=32768)
    def query_context_mla(
        self,
        b: int,
        s: int,
        prefix: int,
        num_heads: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        fmha_quant_mode: common.FMHAQuantMode,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query context MLA (Multi-head Latent Attention) latency and energy.

        Args:
            b: Batch size
            s: Sequence length to be computed
            prefix: Prefix cache length
            num_heads: Number of attention heads
            kvcache_quant_mode: KV cache quantization mode
            fmha_quant_mode: Attention computation quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(
            b: int,
            s: int,
            prefix: int,
            num_heads: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            full_s = s + prefix
            ops = (
                b * num_heads * 2 / 2 * (192 + 128) * (full_s * full_s - prefix * prefix)
            )  # 2 for fma, 2 for causality. num_heads, for local heads
            # s * 192 for q read, full_s * 192 for k read, full_s * 128 for v read, s * 192 for write.
            mem_bytes = (
                b * num_heads * (kvcache_quant_mode.value.memory * full_s * (192 + 128) + 2 * s * (192 + 128))
            )  # 2 for qk, TODO
            sol_math = ops / self._get_quant_tc_flops(fmha_quant_mode) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(
            b: int,
            s: int,
            prefix: int,
            num_heads: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> float:
            """
            Get the hybrid time
            """
            latency = get_sol(b, s, prefix, num_heads, kvcache_quant_mode, fmha_quant_mode)[0]
            scale_factor = 0.6
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            self._context_mla_data.raise_if_not_loaded()
            full_s = s + prefix
            prefix_correction = (full_s * full_s - prefix * prefix) / (full_s * full_s)
            mla_dict = self._context_mla_data[fmha_quant_mode][kvcache_quant_mode]
            result = self._interp_3d(num_heads, full_s, b, mla_dict, "cubic")
            latency = result["latency"] * prefix_correction
            energy = result.get("energy", 0.0) * prefix_correction
            return PerformanceResult(latency, energy=energy)

        return self._dispatch_with_trace(
            query_fn="query_context_mla",
            database_mode=database_mode,
            get_sol=lambda: get_sol(b, s, prefix, num_heads, kvcache_quant_mode, fmha_quant_mode),
            get_empirical=lambda: get_empirical(b, s, prefix, num_heads, kvcache_quant_mode, fmha_quant_mode),
            get_silicon=_get_silicon,
            trace_inputs={
                "b": b, "s": s, "prefix": prefix, "num_heads": num_heads,
                "full_s": s + prefix,
                "kvcache_quant": kvcache_quant_mode.name,
                "fmha_quant": fmha_quant_mode.name,
            },
            trace_hw={
                **self._tc_flops_trace_fields(fmha_quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "ops":   "b*num_heads * (192+128) * (full_s^2 - prefix^2)  (MLA head_dim=192 Q/K, 128 V; /2 causal baked in)",
                "bytes": "b*num_heads * ( kvcache.mem*full_s*(192+128)  +  2*s*(192+128) )   (KV read + Q 16b + O 16b)",
                "sol_math_ms": f"ops / tc_flops_{fmha_quant_mode.name} * 1000",
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms": "sol_time_ms / 0.6",
                "silicon_ms":   "table_lookup(num_heads, full_s, b) * prefix_correction",
            },
            empirical_scale=0.6,
            error_msg=(
                f"Failed to query context mla data for b={b}, s={s}, prefix={prefix}, num_heads={num_heads}, "
                f"kvcache_quant_mode={kvcache_quant_mode}, fmha_quant_mode={fmha_quant_mode}"
            ),
        )

    @functools.lru_cache(maxsize=32768)
    def query_generation_mla(
        self,
        b: int,
        s: int,
        num_heads: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query generation MLA (Multi-head Latent Attention) latency and energy.

        Args:
            b: Batch size
            s: KV cache length
            num_heads: Number of attention heads
            kvcache_quant_mode: KV cache quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(
            b: int, s: int, num_heads: int, kvcache_quant_mode: common.KVCacheQuantMode
        ) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            if kvcache_quant_mode == common.KVCacheQuantMode.fp8:
                quant_mode_gen = common.FMHAQuantMode.fp8
            else:
                quant_mode_gen = common.FMHAQuantMode.float16
            # only consider fp16 mmha
            ops = 2 * b * num_heads * 1088 * s  # 2 for fma
            # kvcache load bytes will depend on kvcache quant.
            # while input q and output might be in fp16.
            mem_bytes = b * (num_heads * 1088 * 2 + (s - 1) * 576 * kvcache_quant_mode.value.memory)
            # fp16 io + fp16/fp8 kv cache, TODO fp8 io
            sol_math = ops / self._get_quant_tc_flops(quant_mode_gen) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(
            b: int,
            s: int,
            num_heads: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
        ) -> float:
            """
            Get the hybrid time
            """
            latency = get_sol(b, s, num_heads, kvcache_quant_mode)[0]
            scale_factor = 0.8
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            self._generation_mla_data.raise_if_not_loaded()
            mla_dict = self._generation_mla_data[kvcache_quant_mode]
            result = self._interp_3d(num_heads, b, s, mla_dict, "bilinear")
            latency = result["latency"]
            energy = result.get("energy", 0.0)
            return PerformanceResult(latency, energy=energy)

        return self._dispatch_with_trace(
            query_fn="query_generation_mla",
            database_mode=database_mode,
            get_sol=lambda: get_sol(b, s, num_heads, kvcache_quant_mode),
            get_empirical=lambda: get_empirical(b, s, num_heads, kvcache_quant_mode),
            get_silicon=_get_silicon,
            trace_inputs={
                "b": b, "s": s, "num_heads": num_heads,
                "kvcache_quant": kvcache_quant_mode.name,
            },
            trace_hw={
                **self._tc_flops_trace_fields(
                    common.FMHAQuantMode.fp8 if kvcache_quant_mode == common.KVCacheQuantMode.fp8
                    else common.FMHAQuantMode.float16
                ),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "ops":   "2 * b * num_heads * 1088 * s   (1088 = absorbed latent dim, 2 for Q·K + *V, fma)",
                "bytes": "b * (num_heads*1088*2  +  (s-1)*576*kvcache.mem)   (Q 16b + compressed KV cache)",
                "sol_math_ms": (f"ops / tc_flops_fp8 * 1000   (FMHA uses FP8 path because kvcache=fp8)"
                                if kvcache_quant_mode == common.KVCacheQuantMode.fp8
                                else "ops / tc_flops_float16 * 1000"),
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)  (MLA decode is mem-bound by KV read)",
                "empirical_ms": "sol_time_ms / 0.8",
                "silicon_ms":   "table_lookup(num_heads, b, s)  (3D bilinear)",
            },
            error_msg=f"Failed to query generation mla data for b={b}, s={s}, num_heads={num_heads}, kvcache_quant_mode={kvcache_quant_mode}",
        )

    @functools.lru_cache(maxsize=32768)
    def query_wideep_generation_mla(
        self,
        b: int,
        s: int,
        tp_size: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        fmha_quant_mode: common.FMHAQuantMode,
        attention_backend: str | None = None,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query the generation mla data for SGLang backend with SOL calculation
        """

        def get_sol(
            b: int,
            s: int,
            tp_size: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> tuple[float, float, float]:
            hidden_size = 7168
            q_lora_rank = 1536
            kv_lora_rank = 512
            qk_rope_head_dim = 64
            qk_nope_head_dim = 128
            v_head_dim = 128
            num_head = 128 // tp_size

            # NOTE: qkv_a projection is now modeled as a standalone GEMM op
            # (generation_qkv_a_proj_gemm) outside of the MLA attention forward path,
            # matching sglang >=0.5.6 where qkv_a_proj was moved out of attention.

            # q_b projection
            q_b_flop = 2 * q_lora_rank * num_head * (qk_rope_head_dim + qk_nope_head_dim) * b
            q_b_mem = (
                b * q_lora_rank
                + q_lora_rank * num_head * (qk_rope_head_dim + qk_nope_head_dim)
                + 2 * b * num_head * (qk_rope_head_dim + qk_nope_head_dim)
            )

            # q_w_kc (attention computation)
            q_w_kc_flop = 2 * num_head * qk_nope_head_dim * kv_lora_rank * b
            q_w_kc_mem = (
                b * num_head * qk_nope_head_dim
                + num_head * kv_lora_rank * qk_nope_head_dim
                + 2 * b * num_head * kv_lora_rank
            )

            attn_flop = 2 * b * s * num_head * (qk_rope_head_dim + kv_lora_rank * 2)
            attn_mem = (
                b * num_head * (kv_lora_rank + qk_rope_head_dim)
                + b * s * (qk_rope_head_dim + kv_lora_rank)
                + b * num_head * kv_lora_rank
            )

            # s_w_vc (attention output projection)
            s_w_vc_flop = 2 * b * num_head * kv_lora_rank * v_head_dim
            s_w_vc_mem = (
                b * num_head * kv_lora_rank + num_head * v_head_dim * kv_lora_rank + 2 * b * num_head * v_head_dim
            )

            # attention output projection
            attn_out_flop = 2 * num_head * v_head_dim * hidden_size * b
            attn_out_mem = b * num_head * v_head_dim + num_head * v_head_dim * hidden_size + 2 * b * hidden_size

            ops = q_b_flop + q_w_kc_flop + s_w_vc_flop + attn_out_flop
            mem_bytes = (q_b_mem + q_w_kc_mem + attn_mem * 2 + s_w_vc_mem + attn_out_mem) * fmha_quant_mode.value.memory
            sol_math = ops / self._get_quant_tc_flops(fmha_quant_mode) * 1000
            sol_math += attn_flop / (self.system_spec["gpu"]["float16_tc_flops"]) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)

            return sol_time, sol_math, sol_mem

        def get_empirical(
            b: int,
            s: int,
            tp_size: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> float:
            """
            Get the hybrid time
            """
            latency = get_sol(b, s, tp_size, kvcache_quant_mode, fmha_quant_mode)[0]
            scale_factor = 0.7
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            self._wideep_generation_mla_data.raise_if_not_loaded()
            attn_backend = attention_backend or "flashinfer"
            if attn_backend == "flashinfer":
                attn_data = self._wideep_generation_mla_data["flashinfer"]
            elif attn_backend == "fa3":
                attn_data = self._wideep_generation_mla_data["fa3"]
            else:
                raise ValueError(f"Unsupported attention backend: {attn_backend}")
            # Convert tp_size to num_heads (assuming 128 total heads for DeepSeek)
            num_heads = 128 // tp_size
            mla_dict = attn_data[kvcache_quant_mode]
            result = self._interp_3d(num_heads, b, s, mla_dict, "bilinear")
            latency = result["latency"]
            energy = result.get("energy", 0.0)
            return PerformanceResult(latency, energy=energy)

        return self._dispatch_with_trace(
            query_fn="query_wideep_generation_mla",
            database_mode=database_mode,
            get_sol=lambda: get_sol(b, s, tp_size, kvcache_quant_mode, fmha_quant_mode),
            get_empirical=lambda: get_empirical(b, s, tp_size, kvcache_quant_mode, fmha_quant_mode),
            get_silicon=_get_silicon,
            trace_inputs={
                "b": b, "s": s, "tp_size": tp_size,
                "num_head_per_tp": 128 // tp_size,
                "attention_backend": attention_backend or "flashinfer",
                "kvcache_quant": kvcache_quant_mode.name,
                "fmha_quant": fmha_quant_mode.name,
            },
            trace_hw={
                **self._tc_flops_trace_fields(fmha_quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "components": "q_b_proj + q_w_kc + attn + s_w_vc + attn_out (SGLang wideep MLA decode path, DeepSeek dims: hidden=7168, q_lora=1536, kv_lora=512, rope=64, nope=128, v=128, 128 heads/TP)",
                "ops":   "sum of GEMM flops + attn_flop (attn_flop costed at float16_tc_flops regardless of fmha_quant since flash-attn core is BF16 in practice)",
                "bytes": "sum of component mem * fmha_quant.memory",
                "sol_math_ms": f"ops / tc_flops_{fmha_quant_mode.name} * 1000 + attn_flop / float16_tc_flops * 1000",
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms": "sol_time_ms / 0.7",
                "silicon_ms":   "table_lookup(num_heads_per_tp, b, s)  indexed by attn_backend + kvcache_quant",
            },
            empirical_scale=0.7,
            error_msg=(
                f"Failed to query wideep generation mla data for b={b}, s={s}, tp_size={tp_size}, "
                f"kvcache_quant_mode={kvcache_quant_mode}, fmha_quant_mode={fmha_quant_mode}"
            ),
        )

    @functools.lru_cache(maxsize=32768)
    def query_wideep_context_mla(
        self,
        b: int,
        s: int,
        prefix: int,
        tp_size: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        fmha_quant_mode: common.FMHAQuantMode,
        attention_backend: str | None = None,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        def get_sol(
            b: int,
            s: int,
            prefix: int,
            tp_size: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> tuple[float, float, float]:
            hidden_size = 7168
            q_lora_rank = 1536
            kv_lora_rank = 512
            qk_rope_head_dim = 64
            qk_nope_head_dim = 128
            v_head_dim = 128
            num_head = 128 // tp_size

            # NOTE: qkv_a projection is now modeled as a standalone GEMM op in the pipeline
            # (context_qkv_a_proj_gemm), so it is excluded from this SOL calculation.

            # q_b projection
            q_b_flop = 2 * q_lora_rank * num_head * (qk_rope_head_dim + qk_nope_head_dim) * b * s
            q_b_mem = (
                b * q_lora_rank * s
                + q_lora_rank * num_head * (qk_rope_head_dim + qk_nope_head_dim)
                + 2 * b * num_head * (qk_rope_head_dim + qk_nope_head_dim) * s
            )

            # kv_b projection
            kv_b_flop = 2 * kv_lora_rank * num_head * (qk_nope_head_dim + v_head_dim) * b * s
            kv_b_mem = (
                b * s * kv_lora_rank
                + num_head * (qk_nope_head_dim + v_head_dim) * kv_lora_rank
                + 2 * b * num_head * (qk_nope_head_dim + v_head_dim) * s
            )

            # attention computation (prefill mode)
            full_s = s + prefix
            attn_flop = (
                2 * num_head * (qk_nope_head_dim * 2 + qk_rope_head_dim) * b * (full_s * full_s - prefix * prefix) // 2
            )
            attn_mem = (
                b * s * num_head * (qk_nope_head_dim + qk_rope_head_dim)  # q read
                + b * full_s * num_head * (qk_nope_head_dim + qk_rope_head_dim)  # k read
                + b * full_s * num_head * qk_nope_head_dim  # v read
                + b * s * num_head * qk_nope_head_dim  # write
            )

            # attention output projection
            attn_out_flop = 2 * num_head * v_head_dim * hidden_size * b * s
            attn_out_mem = b * num_head * v_head_dim * s + num_head * v_head_dim * hidden_size + 2 * b * hidden_size * s

            ops = q_b_flop + kv_b_flop + attn_out_flop
            mem_bytes = (q_b_mem + kv_b_mem + attn_mem * 2 + attn_out_mem) * fmha_quant_mode.value.memory
            sol_math = ops / self._get_quant_tc_flops(fmha_quant_mode) * 1000
            sol_math += attn_flop / (self.system_spec["gpu"]["float16_tc_flops"]) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(
            b: int,
            s: int,
            prefix: int,
            tp_size: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> float:
            """
            Get the hybrid time
            """
            latency = get_sol(b, s, prefix, tp_size, kvcache_quant_mode, fmha_quant_mode)[0]
            scale_factor = 0.6
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            self._wideep_context_mla_data.raise_if_not_loaded()
            attn_backend = attention_backend or "flashinfer"
            if attn_backend == "flashinfer":
                attn_data = self._wideep_context_mla_data["flashinfer"]
            elif attn_backend == "fa3":
                attn_data = self._wideep_context_mla_data["fa3"]
            else:
                raise ValueError(f"Unsupported attention backend: {attn_backend}")

            # Convert tp_size to num_heads (assuming 128 total heads for DeepSeek)
            num_heads = 128 // tp_size
            mla_dict = attn_data[fmha_quant_mode][kvcache_quant_mode]
            full_s = s + prefix
            prefix_correction = (full_s * full_s - prefix * prefix) / (full_s * full_s)
            result = self._interp_3d(num_heads, full_s, b, mla_dict, "cubic")
            latency = result["latency"] * prefix_correction
            energy = result.get("energy", 0.0) * prefix_correction
            return PerformanceResult(latency, energy=energy)

        return self._dispatch_with_trace(
            query_fn="query_wideep_context_mla",
            database_mode=database_mode,
            get_sol=lambda: get_sol(b, s, prefix, tp_size, kvcache_quant_mode, fmha_quant_mode),
            get_empirical=lambda: get_empirical(b, s, prefix, tp_size, kvcache_quant_mode, fmha_quant_mode),
            get_silicon=_get_silicon,
            trace_inputs={
                "b": b, "s": s, "prefix": prefix, "tp_size": tp_size,
                "full_s": s + prefix,
                "num_head_per_tp": 128 // tp_size,
                "attention_backend": attention_backend or "flashinfer",
                "kvcache_quant": kvcache_quant_mode.name,
                "fmha_quant": fmha_quant_mode.name,
            },
            trace_hw={
                **self._tc_flops_trace_fields(fmha_quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "components": "q_b_proj + kv_b_proj + attn + attn_out (SGLang wideep MLA prefill, DeepSeek dims)",
                "ops":   "sum GEMM flops + attn_flop = num_head * (nope*2+rope) * b * (full_s^2 - prefix^2)  (causal /2 baked in)",
                "bytes": "(q_b_mem + kv_b_mem + attn_mem*2 + attn_out_mem) * fmha_quant.memory",
                "sol_math_ms": f"GEMM_ops / tc_flops_{fmha_quant_mode.name} * 1000 + attn_flop / float16_tc_flops * 1000",
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms": "sol_time_ms / 0.6",
                "silicon_ms":   "table_lookup(num_heads_per_tp, full_s, b) * prefix_correction",
            },
            empirical_scale=0.6,
            error_msg=(
                f"Failed to query wideep context mla data for b={b}, s={s}, prefix={prefix}, tp_size={tp_size}, "
                f"kvcache_quant_mode={kvcache_quant_mode}, fmha_quant_mode={fmha_quant_mode}"
            ),
        )

    # to simplify, we no longer support allreduce_strategy
    @functools.lru_cache(maxsize=32768)
    def query_custom_allreduce(
        self,
        quant_mode: common.CommQuantMode,
        tp_size: int,
        size: int,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query custom AllReduce operation latency and energy.

        Args:
            quant_mode: Communication quantization mode
            tp_size: Tensor parallelism size
            size: Number of elements to reduce
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(quant_mode: common.CommQuantMode, tp_size: int, size: int) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            if tp_size == 1:
                return 0, 0, 0
            # count, not size in bytes
            p2p_bw = self._get_p2p_bandwidth(tp_size)

            # assume all are ring allreduce, ignore constant latency
            # (~1us for hopper, ~2us for two-die blackwell)
            # assume float16
            sol_time = 2 * size * 2 / tp_size * (tp_size - 1) / p2p_bw
            return sol_time * 1000, 0, 0

        def get_empirical(quant_mode: common.CommQuantMode, tp_size: int, size: int) -> float:
            """
            Get the empirical time
            """
            latency = get_sol(quant_mode, tp_size, size)[0]
            scale_factor = 0.8
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            if tp_size == 1:
                return PerformanceResult(0.0, energy=0.0)
            if self.system_spec["node"]["num_gpus_per_node"] == 72 and tp_size > 4:
                # on GB200, we only have custom all reduce for up to tp4.
                return self.query_nccl(quant_mode, tp_size, "all_reduce", size)

            self._custom_allreduce_data.raise_if_not_loaded()

            comm_dict = self._custom_allreduce_data[quant_mode][
                min(tp_size, self.system_spec["node"]["num_gpus_per_node"])
            ]["AUTO"]  # use AUTO for allreduce strategy
            size_left, size_right = self._nearest_1d_point_helper(size, list(comm_dict.keys()), inner_only=False)
            result = self._interp_1d([size_left, size_right], [comm_dict[size_left], comm_dict[size_right]], size)

            # Extract latency and energy
            if isinstance(result, dict):
                lat = result["latency"]
                energy = result.get("energy", 0.0)
            else:
                lat = result
                energy = 0.0

            if tp_size > self.system_spec["node"]["num_gpus_per_node"]:
                base_bw = self._get_p2p_bandwidth(self.system_spec["node"]["num_gpus_per_node"])
                target_bw = self._get_p2p_bandwidth(tp_size)
                scale_factor = (
                    (tp_size - 1)
                    / tp_size
                    * self.system_spec["node"]["num_gpus_per_node"]
                    / (self.system_spec["node"]["num_gpus_per_node"] - 1)
                    * base_bw
                    / target_bw
                )
                lat = lat * scale_factor
                energy = energy * scale_factor

            return PerformanceResult(lat, energy=energy)

        p2p_bw = self._get_p2p_bandwidth(tp_size) if tp_size > 1 else 0.0
        # sol formula: 2 * size * 2 * (tp-1) / tp / p2p_bw * 1000 (2×ring passes, 2 bytes/elem fp16)
        data_bytes_value = 2 * 2 * int(size) if tp_size > 1 else 0
        return self._dispatch_with_trace(
            query_fn="query_custom_allreduce",
            database_mode=database_mode,
            get_sol=lambda: get_sol(quant_mode, tp_size, size),
            get_empirical=lambda: get_empirical(quant_mode, tp_size, size),
            get_silicon=_get_silicon,
            trace_inputs={
                "comm_quant": quant_mode.name,
                "tp_size": tp_size,
                "size_elems": size,
            },
            trace_hw={
                "p2p_bw_Bps": p2p_bw,
                "num_gpus_per_node": self.system_spec["node"]["num_gpus_per_node"],
            },
            trace_formula={
                "data_bytes": "2 * 2 * size_elems   (ring all_reduce: 2 passes × fp16=2B/elem; SDK hardcodes half dtype)",
                "sol_time_ms": "data_bytes * (tp_size-1) / tp_size / p2p_bw_Bps * 1000   (tp_size==1 → 0)",
                "empirical_ms": "sol_time_ms / 0.8",
                "silicon_ms":   "table_lookup(size)  with 1D interp; scaled down when tp exceeds node bounds",
            },
            extra_intermediates={"data_bytes": data_bytes_value},
            notes="tp_size==1 no-op" if tp_size == 1 else None,
            error_msg=f"Failed to query custom allreduce data for quant_mode={quant_mode}, tp_size={tp_size}, size={size}",
        )

    @functools.lru_cache(maxsize=32768)
    def query_nccl(
        self,
        dtype: common.CommQuantMode,
        num_gpus: int,
        operation: str,
        message_size: int,  # element number
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query NCCL collective communication latency and energy.

        Args:
            dtype: Communication quantization mode
            num_gpus: Number of GPUs in collective
            operation: NCCL operation type ("all_reduce", "all_gather", etc.)
            message_size: Number of elements to communicate
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
                              Power can be computed as energy/latency (W).

        Example:
            >>> result = db.query_nccl(CommQuantMode.half, 8, "all_reduce", 16384)
            >>> latency_ms = float(result)
            >>> energy_wms = result.energy
            >>> power_w = result.power
        """

        def get_sol(
            dtype: common.CommQuantMode, num_gpus: int, operation: str, message_size: int
        ) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            message_size: element number
            """
            sol_time = 0.0
            # Use topology-aware bandwidth: alltoall uses all links in parallel,
            # ring-based collectives (allreduce/allgather/reduce_scatter) are
            # limited by per-link BW on fullmesh topologies.
            coll_type = "alltoall" if operation == "alltoall" else "ring"
            p2p_bw = self._get_p2p_bandwidth(num_gpus, collective=coll_type)

            if operation == "all_gather" or operation == "alltoall" or operation == "reduce_scatter":
                sol_time = dtype.value.memory * message_size * (num_gpus - 1) / num_gpus / p2p_bw * 1000
            elif operation == "all_reduce":
                sol_time = 2 * dtype.value.memory * message_size * (num_gpus - 1) / num_gpus / p2p_bw * 1000
            return sol_time, 0, sol_time

        def get_empirical(dtype: common.CommQuantMode, num_gpus: int, operation: str, message_size: int) -> float:
            """
            Get the empirical time.

            Empirical efficiency is bucketed by ``(topology, operation)`` because
            measured vs SOL ratios diverge across interconnect types — e.g.,
            PCIe-switch alltoall runs at ~55% SOL while NVSwitch alltoall runs
            at ~70%. A single flat 0.8 over-predicts BW for PCIe AT/RS (~2×)
            and under-predicts for NVSwitch AR at high card counts. Table +
            fallback live in :meth:`_nccl_empirical_scale`.
            """
            latency = get_sol(dtype, num_gpus, operation, message_size)[0]
            scale_factor = self._nccl_empirical_scale(operation)
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            if num_gpus == 1:
                return PerformanceResult(0.0, energy=0.0)

            self._nccl_data.raise_if_not_loaded()

            max_num_gpus = max(self._nccl_data[dtype][operation].keys())
            nccl_dict = self._nccl_data[dtype][operation][min(num_gpus, max_num_gpus)]
            size_left, size_right = self._nearest_1d_point_helper(
                message_size,
                list(nccl_dict.keys()),
                inner_only=False,
            )
            result = self._interp_1d(
                [size_left, size_right],
                [nccl_dict[size_left], nccl_dict[size_right]],
                message_size,
            )

            # Extract latency and energy from result
            if isinstance(result, dict):
                lat = result["latency"]
                energy = result.get("energy", 0.0)
            else:
                lat = result
                energy = 0.0

            if num_gpus > max_num_gpus:  # need to do some correction
                logger.debug(f"nccl num_gpus {num_gpus} > max_num_gpus {max_num_gpus}, need to do some correction")
                # Scale factor based on bandwidth ratio between measured and target GPU counts
                max_num_gpus_bw = self._get_p2p_bandwidth(max_num_gpus)
                num_gpus_bw = self._get_p2p_bandwidth(num_gpus)
                scale_factor = max_num_gpus_bw / num_gpus_bw
                # Apply the same scaling formula to both latency and energy
                scaling_formula = (num_gpus - 1) / num_gpus * max_num_gpus / (max_num_gpus - 1) * scale_factor
                lat = lat * scaling_formula
                energy = energy * scaling_formula

            return PerformanceResult(lat, energy=energy)

        coll_type = "alltoall" if operation == "alltoall" else "ring"
        p2p_bw = self._get_p2p_bandwidth(num_gpus, collective=coll_type) if num_gpus > 1 else 0.0
        # Data bytes per the collective's formula (matches get_sol).
        _mult = 2 if operation == "all_reduce" else 1
        data_bytes_value = _mult * dtype.value.memory * int(message_size)
        nccl_topo = self._nccl_topo_kind()
        nccl_scale = self._nccl_empirical_scale(operation)
        empirical_formula = f"sol_time_ms / {nccl_scale:g}  (topo={nccl_topo}, op={operation})"
        return self._dispatch_with_trace(
            query_fn="query_nccl",
            database_mode=database_mode,
            get_sol=lambda: get_sol(dtype, num_gpus, operation, message_size),
            get_empirical=lambda: get_empirical(dtype, num_gpus, operation, message_size),
            get_silicon=_get_silicon,
            trace_inputs={
                "dtype": dtype.name,
                "dtype_memory_bytes_per_elem": dtype.value.memory,
                "num_gpus": num_gpus,
                "operation": operation,
                "message_size_elems": message_size,
                "coll_type": coll_type,
            },
            trace_hw={
                "p2p_bw_Bps": p2p_bw,
                "num_gpus_per_node": self.system_spec["node"]["num_gpus_per_node"],
                "nccl_topo_kind": nccl_topo,
                "nccl_empirical_scale": nccl_scale,
            },
            extra_intermediates={"data_bytes": data_bytes_value},
            trace_formula=(
                {
                    "data_bytes": "2 * dtype.memory * message_size_elems  (ring all_reduce: every byte makes 2 passes, so it's 2× the half-traffic)",
                    "sol_time_ms": "data_bytes * (num_gpus-1)/num_gpus / p2p_bw_Bps * 1000",
                    "empirical_ms": empirical_formula,
                    "silicon_ms": "table_lookup(size); scaled when num_gpus > max in table",
                } if operation == "all_reduce" else {
                    "data_bytes": "dtype.memory * message_size_elems",
                    "sol_time_ms": (f"data_bytes * (num_gpus-1)/num_gpus / p2p_bw_Bps * 1000   "
                                    f"(operation={operation!r}, 每个 GPU 只发一次)"),
                    "empirical_ms": empirical_formula,
                    "silicon_ms": "table_lookup(size); scaled when num_gpus > max in table",
                }
            ),
            notes="num_gpus==1 no-op" if num_gpus == 1 else None,
            error_msg=f"Failed to query nccl data for dtype={dtype}, num_gpus={num_gpus}, operation={operation}, message_size={message_size}",
        )

    @functools.lru_cache(maxsize=32768)
    def query_moe(
        self,
        num_tokens: int,
        hidden_size: int,
        inter_size: int,
        topk: int,
        num_experts: int,
        moe_tp_size: int,
        moe_ep_size: int,
        quant_mode: common.MoEQuantMode,
        workload_distribution: str,
        is_context: bool = True,
        moe_backend: str | None = None,
        database_mode: common.DatabaseMode | None = None,
        is_gated: bool = True,
        enable_eplb: bool = False,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query MoE (Mixture of Experts) layer latency and energy.

        Args:
            num_tokens: Number of tokens
            hidden_size: Hidden dimension size
            inter_size: Intermediate size
            topk: Number of experts activated per token
            num_experts: Total number of experts
            moe_tp_size: MoE tensor parallelism size
            moe_ep_size: MoE expert parallelism size
            quant_mode: MoE quantization mode
            workload_distribution: Workload distribution pattern
            is_context: Whether this is context (prefill) phase
            moe_backend: MoE backend type (for SGLang)
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)
            is_gated: Whether MoE uses gated activation (SwiGLU=True, Relu2=False).
                      Low-latency kernel only available for gated MoE.
            enable_eplb: Expert Parallel Load Balancing. When enabled, applies
                        num_tokens correction (0.8x) during prefill phase only.

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        num_gemms = 3 if is_gated else 2  # gated (SwiGLU): 3 GEMMs; non-gated (Relu2): 2 GEMMs

        def get_sol(
            num_tokens: int,
            hidden_size: int,
            inter_size: int,
            topk: int,
            num_experts: int,
            moe_tp_size: int,
            moe_ep_size: int,
            quant_mode: common.MoEQuantMode,
            workload_distribution: str,
        ) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            # we ignore router part. only consider mlp
            # tp already impacted inter_size.
            # only consider even workload.
            total_tokens = num_tokens * topk
            ops = total_tokens * hidden_size * inter_size * num_gemms * 2 // moe_ep_size // moe_tp_size
            mem_bytes = quant_mode.value.memory * (
                total_tokens // moe_ep_size * hidden_size * 2  # input+output
                + total_tokens // moe_ep_size * inter_size * num_gemms // moe_tp_size  # intermediate
                + hidden_size
                * inter_size
                * num_gemms
                // moe_tp_size
                * min(num_experts // moe_ep_size, total_tokens // moe_ep_size)
            )
            sol_math = ops / self._get_quant_tc_flops(quant_mode) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(
            num_tokens: int,
            hidden_size: int,
            inter_size: int,
            topk: int,
            num_experts: int,
            moe_tp_size: int,
            moe_ep_size: int,
            quant_mode: common.MoEQuantMode,
            workload_distribution: str,
        ) -> float:
            """
            Get the hybrid time
            """
            latency = get_sol(
                num_tokens,
                hidden_size,
                inter_size,
                topk,
                num_experts,
                moe_tp_size,
                moe_ep_size,
                quant_mode,
                workload_distribution,
            )[0]
            scale_factor = 0.8
            return latency / scale_factor

        def _estimate_overflow_with_last_token_util(
            query_tokens: int,
            moe_dict: dict,
            hidden_size: int,
            inter_size: int,
            topk: int,
            num_experts: int,
            moe_tp_size: int,
            moe_ep_size: int,
            quant_mode: common.MoEQuantMode,
            workload_distribution: str,
        ) -> PerformanceResult:
            """Estimate overflow latency using utilization at the largest collected token.
            Call only when query_tokens > max(moe_dict.keys()).
            """
            token_points = sorted(moe_dict.keys())
            last_token = token_points[-1]
            last_point = moe_dict[last_token]
            if isinstance(last_point, dict):
                last_latency = float(last_point["latency"])
                last_power = float(last_point.get("power", 0.0))
                last_energy = float(last_point.get("energy", 0.0))
            else:
                last_latency = float(last_point)
                last_power = 0.0
                last_energy = 0.0

            sol_last = get_sol(
                last_token,
                hidden_size,
                inter_size,
                topk,
                num_experts,
                moe_tp_size,
                moe_ep_size,
                quant_mode,
                workload_distribution,
            )[0]
            sol_query = get_sol(
                query_tokens,
                hidden_size,
                inter_size,
                topk,
                num_experts,
                moe_tp_size,
                moe_ep_size,
                quant_mode,
                workload_distribution,
            )[0]

            util = min(1.0, sol_last / last_latency)  # clamp MFU ≤ 1.0
            util = max(util, 1e-8)  # guard against near-zero sol_last
            est_latency = sol_query / util

            est_energy = 0.0
            if last_power > 0:
                est_energy = last_power * est_latency
            elif last_energy > 0:
                est_energy = last_energy * (est_latency / last_latency)

            return PerformanceResult(est_latency, energy=est_energy)

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            if self.backend == common.BackendName.sglang.value:
                # deepep_moe is for sglang wideep only
                # Apply num_tokens correction when eplb is enabled (only during prefill)
                num_tokens_corrected = int(num_tokens * 0.8) if enable_eplb and is_context else num_tokens
                if moe_backend == "deepep_moe":
                    if is_context:
                        moe_data = self._wideep_context_moe_data
                    else:
                        moe_data = self._wideep_generation_moe_data
                else:
                    moe_data = self._moe_data

                moe_data.raise_if_not_loaded()

                used_workload_distribution = (
                    workload_distribution if workload_distribution in moe_data[quant_mode] else "uniform"
                )
                moe_dict = moe_data[quant_mode][used_workload_distribution][topk][num_experts][hidden_size][
                    inter_size
                ][moe_tp_size][moe_ep_size]
                token_points = sorted(moe_dict.keys())
                if num_tokens_corrected > token_points[-1]:
                    return _estimate_overflow_with_last_token_util(
                        num_tokens_corrected, moe_dict, hidden_size, inter_size, topk,
                        num_experts, moe_tp_size, moe_ep_size, quant_mode, workload_distribution,
                    )
                num_left, num_right = self._nearest_1d_point_helper(
                    num_tokens_corrected, list(moe_dict.keys()), inner_only=False,
                )
                result = self._interp_1d(
                    [num_left, num_right], [moe_dict[num_left], moe_dict[num_right]], num_tokens_corrected,
                )
                if isinstance(result, dict):
                    lat = result["latency"]
                    energy = result.get("energy", 0.0)
                else:
                    lat = result
                    energy = 0.0
                return PerformanceResult(lat, energy=energy)
            elif self.backend == common.BackendName.trtllm.value:
                if self._moe_data is None and self._moe_low_latency_data is None:
                    raise PerfDataNotAvailableError(
                        f"MoE perf table is missing for system='{self.system}', "
                        f"backend='{self.backend}', version='{self.version}'. "
                        "Please use HYBRID or EMPIRICAL database mode, or provide the data file."
                    )
                # aligned with trtllm, kernel source selection.
                # Low-latency kernel only available for gated MoE (SwiGLU), not for Relu2
                if (
                    num_tokens <= 128
                    and self._moe_low_latency_data
                    and quant_mode == common.MoEQuantMode.nvfp4
                    and is_gated
                ):
                    try:
                        used_workload_distribution = (
                            workload_distribution
                            if workload_distribution in self._moe_low_latency_data[quant_mode]
                            else "uniform"
                        )
                        moe_dict = self._moe_low_latency_data[quant_mode][used_workload_distribution][topk][
                            num_experts
                        ][hidden_size][inter_size][moe_tp_size][moe_ep_size]
                        logger.debug(
                            f"trying to find low latency data for moe {quant_mode} "
                            f"{workload_distribution} {topk} {num_experts} {hidden_size} "
                            f"{inter_size} {moe_tp_size} {moe_ep_size} but failed."
                        )
                    except:
                        used_workload_distribution = (
                            workload_distribution
                            if workload_distribution in self._moe_data[quant_mode]
                            else "uniform"
                        )
                        moe_dict = self._moe_data[quant_mode][used_workload_distribution][topk][num_experts][
                            hidden_size
                        ][inter_size][moe_tp_size][moe_ep_size]
                else:
                    used_workload_distribution = (
                        workload_distribution if workload_distribution in self._moe_data[quant_mode] else "uniform"
                    )
                    moe_dict = self._moe_data[quant_mode][used_workload_distribution][topk][num_experts][
                        hidden_size
                    ][inter_size][moe_tp_size][moe_ep_size]
                token_points = sorted(moe_dict.keys())
                if num_tokens > token_points[-1]:
                    return _estimate_overflow_with_last_token_util(
                        num_tokens, moe_dict, hidden_size, inter_size, topk,
                        num_experts, moe_tp_size, moe_ep_size, quant_mode, workload_distribution,
                    )
                num_left, num_right = self._nearest_1d_point_helper(
                    num_tokens, list(moe_dict.keys()), inner_only=False,
                )
                result = self._interp_1d(
                    [num_left, num_right], [moe_dict[num_left], moe_dict[num_right]], num_tokens,
                )
                if isinstance(result, dict):
                    lat = result["latency"]
                    energy = result.get("energy", 0.0)
                else:
                    lat = result
                    energy = 0.0
                return PerformanceResult(lat, energy=energy)
            elif self.backend == common.BackendName.vllm.value:
                self._moe_data.raise_if_not_loaded()
                used_workload_distribution = (
                    workload_distribution if workload_distribution in self._moe_data[quant_mode] else "uniform"
                )
                moe_dict = self._moe_data[quant_mode][used_workload_distribution][topk][num_experts][hidden_size][
                    inter_size
                ][moe_tp_size][moe_ep_size]
                token_points = sorted(moe_dict.keys())
                if num_tokens > token_points[-1]:
                    return _estimate_overflow_with_last_token_util(
                        num_tokens, moe_dict, hidden_size, inter_size, topk,
                        num_experts, moe_tp_size, moe_ep_size, quant_mode, workload_distribution,
                    )
                num_left, num_right = self._nearest_1d_point_helper(
                    num_tokens, list(moe_dict.keys()), inner_only=False
                )
                result = self._interp_1d(
                    [num_left, num_right], [moe_dict[num_left], moe_dict[num_right]], num_tokens
                )
                if isinstance(result, dict):
                    latency = result["latency"]
                    energy = result.get("energy", 0.0)
                else:
                    latency = result
                    energy = 0.0
                return PerformanceResult(latency, energy=energy)
            else:
                raise NotImplementedError(f"backend {self.backend} not supported for moe")

        experts_per_gpu = num_experts // max(moe_ep_size, 1)
        tokens_per_gpu = (num_tokens * topk) // max(moe_ep_size, 1)
        # Pre-compute ops / bytes for the substituted derivation in the report.
        _total_tokens = num_tokens * topk
        _ops_flops = _total_tokens * hidden_size * inter_size * num_gemms * 2 // max(moe_ep_size, 1) // max(moe_tp_size, 1)
        _bytes_total = quant_mode.value.memory * (
            _total_tokens // max(moe_ep_size, 1) * hidden_size * 2
            + _total_tokens // max(moe_ep_size, 1) * inter_size * num_gemms // max(moe_tp_size, 1)
            + hidden_size * inter_size * num_gemms // max(moe_tp_size, 1)
              * min(num_experts // max(moe_ep_size, 1), _total_tokens // max(moe_ep_size, 1))
        )
        return self._dispatch_with_trace(
            query_fn="query_moe",
            database_mode=database_mode,
            get_sol=lambda: get_sol(num_tokens, hidden_size, inter_size, topk, num_experts,
                                    moe_tp_size, moe_ep_size, quant_mode, workload_distribution),
            get_empirical=lambda: get_empirical(num_tokens, hidden_size, inter_size, topk, num_experts,
                                                moe_tp_size, moe_ep_size, quant_mode, workload_distribution),
            get_silicon=_get_silicon,
            trace_inputs={
                "num_tokens": num_tokens,
                "hidden_size": hidden_size,
                "inter_size": inter_size,
                "topk": topk,
                "num_experts": num_experts,
                "moe_tp_size": moe_tp_size,
                "moe_ep_size": moe_ep_size,
                "quant": quant_mode.name,
                "quant_memory_bytes_per_elem": quant_mode.value.memory,
                "moe_backend": moe_backend or "default",
                "is_context": is_context,
                "is_gated": is_gated,
                "workload_distribution": workload_distribution,
                "num_gemms": num_gemms,
                "experts_per_gpu": experts_per_gpu,
                "tokens_per_gpu": tokens_per_gpu,
            },
            trace_hw={
                **self._tc_flops_trace_fields(quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "ops":   "num_tokens*topk * hidden * inter * num_gemms * 2 / moe_ep / moe_tp   (gated=3 GEMMs, non-gated=2)",
                "bytes": ("quant.mem * ( tokens_per_gpu*hidden*2  +  tokens_per_gpu*inter*num_gemms/moe_tp  "
                          "+  hidden*inter*num_gemms/moe_tp * min(experts_per_gpu, tokens_per_gpu) )"),
                "sol_math_ms": f"ops / tc_flops_{quant_mode.name} * 1000",
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms": "sol_time_ms / 0.8  (MoE kernels at 80% of SOL)",
                "silicon_ms":   "table_lookup(num_tokens) per backend  (overflow uses last-token utilisation extrapolation)",
            },
            extra_intermediates={"ops": _ops_flops, "bytes": _bytes_total,
                                 "total_tokens": _total_tokens},
            empirical_scale=0.8,
            error_msg=(
                f"Failed to query moe data for num_tokens={num_tokens}, hidden_size={hidden_size}, "
                f"inter_size={inter_size}, topk={topk}, num_experts={num_experts}, "
                f"moe_tp_size={moe_tp_size}, moe_ep_size={moe_ep_size}, "
                f"quant_mode={quant_mode}, workload_distribution={workload_distribution}"
            ),
        )

    @functools.lru_cache(maxsize=32768)
    def query_mla_bmm(
        self,
        num_tokens: int,
        num_heads: int,
        quant_mode: common.GEMMQuantMode,
        if_pre: bool = True,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query MLA batch matrix multiply latency and energy.

        Args:
            num_tokens: Number of tokens
            num_heads: Number of attention heads
            quant_mode: Quantization mode
            if_pre: Whether this is pre or post operation
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(
            num_tokens: int, num_heads: int, quant_mode: common.GEMMQuantMode, if_pre: bool
        ) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            ops = 2 * num_tokens * num_heads * 128 * 512  # 2 for fma
            mem_bytes = num_heads * (num_tokens * 640 + 128 * 512) * quant_mode.value.memory
            sol_math = ops / self._get_quant_tc_flops(quant_mode) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(
            num_tokens: int,
            num_heads: int,
            quant_mode: common.GEMMQuantMode,
            if_pre: bool,
        ) -> float:
            """
            Get the hybrid time
            """
            latency = get_sol(num_tokens, num_heads, quant_mode, if_pre)[0]
            scale_factor = 0.8
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            self._mla_bmm_data.raise_if_not_loaded()
            quant_mode_lookup = quant_mode if quant_mode in self._mla_bmm_data else common.GEMMQuantMode.float16
            mla_bmm_dict = self._mla_bmm_data[quant_mode_lookup]["mla_gen_pre" if if_pre else "mla_gen_post"][
                num_heads
            ]
            num_left, num_right = self._nearest_1d_point_helper(
                num_tokens, list(mla_bmm_dict.keys()), inner_only=False,
            )
            result = self._interp_1d(
                [num_left, num_right], [mla_bmm_dict[num_left], mla_bmm_dict[num_right]], num_tokens,
            )
            if isinstance(result, dict):
                lat = result["latency"]
                energy = result.get("energy", 0.0)
            else:
                lat = result
                energy = 0.0
            return PerformanceResult(lat, energy=energy)

        return self._dispatch_with_trace(
            query_fn="query_mla_bmm",
            database_mode=database_mode,
            get_sol=lambda: get_sol(num_tokens, num_heads, quant_mode, if_pre),
            get_empirical=lambda: get_empirical(num_tokens, num_heads, quant_mode, if_pre),
            get_silicon=_get_silicon,
            trace_inputs={
                "num_tokens": num_tokens,
                "num_heads": num_heads,
                "quant_mode": quant_mode.name,
                "if_pre": if_pre,
            },
            trace_hw={
                **self._tc_flops_trace_fields(quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "ops":   "2 * num_tokens * num_heads * 128 * 512   (BMM dims for MLA kvlora_rank=512, head_dim=128)",
                "bytes": "num_heads * (num_tokens*640 + 128*512) * quant.memory",
                "sol_math_ms": f"ops / tc_flops_{quant_mode.name} * 1000",
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms": "sol_time_ms / 0.8",
                "silicon_ms":   "table_lookup(num_tokens) indexed by (quant, pre/post, num_heads)",
            },
            error_msg=f"Failed to query mla bmm data for num_tokens={num_tokens}, num_heads={num_heads}, quant_mode={quant_mode}, if_pre={if_pre}",
        )

    @functools.lru_cache(maxsize=32768)
    def query_mem_op(
        self, mem_bytes: int, database_mode: common.DatabaseMode | None = None
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query memory operation latency and energy.

        Args:
            mem_bytes: Number of bytes to transfer
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(mem_bytes: int) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            sol_time = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            return sol_time, 0, sol_time

        def get_empirical(mem_bytes: int) -> float:
            """
            Get the empirical time
            """
            return (
                mem_bytes
                / (self.system_spec["gpu"]["mem_bw"] * self.system_spec["gpu"]["mem_bw_empirical_scaling_factor"])
                + self.system_spec["gpu"]["mem_empirical_constant_latency"]
            ) * 1000

        if database_mode is None:
            database_mode = self._default_database_mode

        # SOL_FULL returns raw tuple (SDK-internal diagnostic)
        if database_mode == common.DatabaseMode.SOL_FULL:
            return get_sol(mem_bytes)

        sol_time, _, sol_mem = get_sol(mem_bytes)
        mem_bw = self.system_spec["gpu"]["mem_bw"]
        mem_bw_scale = self.system_spec["gpu"]["mem_bw_empirical_scaling_factor"]
        mem_const_lat = self.system_spec["gpu"]["mem_empirical_constant_latency"]

        if database_mode == common.DatabaseMode.SOL:
            final_ms = sol_time
            scale_factor = 1.0
        else:
            # EMPIRICAL / HYBRID / SILICON all use empirical formula (bw_scaling + constant latency)
            final_ms = get_empirical(mem_bytes)
            scale_factor = sol_time / final_ms if final_ms > 0 else 1.0

        self._emit_trace(
            query_fn="query_mem_op",
            mode=database_mode,
            inputs={"mem_bytes": mem_bytes},
            hw={
                "mem_bw": mem_bw,
                "mem_bw_empirical_scaling_factor": mem_bw_scale,
                "mem_empirical_constant_latency_s": mem_const_lat,
            },
            formula={
                "sol_time_ms": "mem_bytes / mem_bw * 1000",
                "empirical_ms": "(mem_bytes / (mem_bw * mem_bw_empirical_scaling_factor) + mem_empirical_constant_latency) * 1000",
                "note": "HYBRID and SILICON modes fall back to empirical since there's no silicon table for raw mem-op",
            },
            intermediates={
                "sol_math_ms": 0.0,
                "sol_mem_ms": sol_mem,
                "sol_time_ms": sol_time,
                "bound": "memory",
                "scale_factor": scale_factor,
            },
            final_ms=final_ms,
        )
        return PerformanceResult(final_ms, energy=0.0)

    def query_mamba2(
        self,
        phase: str,
        kernel_source: str,
        batch_size: int,
        seq_len: int | None,
        d_model: int,
        d_state: int,
        d_conv: int,
        nheads: int,
        head_dim: int,
        n_groups: int,
        chunk_size: int,
    ) -> PerformanceResult:
        """
        Query Mamba2 kernel (Conv1D or SSM) latency and energy.

        Args:
            phase: "context" or "generation"
            kernel_source: "causal_conv1d_fn", "mamba_chunk_scan_combined",
                           "causal_conv1d_update", or "selective_state_update"
            batch_size: batch size
            seq_len: sequence length (context only; use 0 or any for generation)
            d_model, d_state, d_conv, nheads, head_dim, n_groups, chunk_size: model config

        Returns:
            PerformanceResult with latency (ms) and energy (W·ms).
            Uses SOL-based fallback when mamba2_perf data is not loaded.
        """
        mamba2_data: dict = getattr(self, "_mamba2_data", {})

        def get_sol() -> tuple[float, float, float]:
            d_inner = nheads * head_dim
            conv_dim = d_inner + 2 * n_groups * d_state
            x = (batch_size * seq_len) if phase == "context" and seq_len else batch_size
            if kernel_source in ("causal_conv1d_fn", "causal_conv1d_update"):
                conv_read_bytes = x * conv_dim * (d_conv + 1) * 2
                conv_write_bytes = x * conv_dim * 2
                total_bytes = conv_read_bytes + conv_write_bytes
            else:
                ssm_read_bytes = x * (d_inner + n_groups * d_state * 2 + nheads) * 2
                ssm_write_bytes = x * d_inner * 2
                total_bytes = ssm_read_bytes + ssm_write_bytes
            sol_mem = total_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            return sol_mem, 0, sol_mem

        sol_time, _, sol_mem = get_sol()
        silicon_hit: bool | None = None
        fallback: str | None = None

        def _finalize(final_ms: float, energy: float = 0.0):
            self._emit_trace(
                query_fn="query_mamba2",
                mode=self._default_database_mode,
                inputs={
                    "phase": phase, "kernel_source": kernel_source,
                    "batch_size": batch_size, "seq_len": seq_len,
                    "d_model": d_model, "d_state": d_state, "d_conv": d_conv,
                    "nheads": nheads, "head_dim": head_dim,
                    "n_groups": n_groups, "chunk_size": chunk_size,
                },
                hw={"mem_bw": self.system_spec["gpu"]["mem_bw"]},
                formula={
                    "sol_mem_ms_conv1d":  "(x*conv_dim*(d_conv+1)*2 + x*conv_dim*2) / mem_bw * 1000   (conv1d kernels)",
                    "sol_mem_ms_ssm":     "(x*(d_inner + 2*n_groups*d_state + nheads)*2 + x*d_inner*2) / mem_bw * 1000   (SSM kernels)",
                    "sol_time_ms":        "sol_mem_ms  (mem-only kernel)",
                    "silicon_ms":         "table_lookup(batch, seq_len or batch) with 2D linear / 1D interp",
                    "note":               "mamba2 has no empirical scale; SOL is used as fallback on any table miss",
                },
                intermediates={
                    "sol_math_ms": 0.0, "sol_mem_ms": sol_mem, "sol_time_ms": sol_time,
                    "bound": "memory", "scale_factor": sol_time / final_ms if final_ms > 0 else 1.0,
                },
                final_ms=final_ms,
                silicon_hit=silicon_hit,
                fallback=fallback,
            )
            return PerformanceResult(final_ms, energy=energy)

        if not mamba2_data:
            silicon_hit = False
            fallback = "no mamba2_data -> SOL"
            return _finalize(sol_time)

        model_key = (d_model, d_state, d_conv, nheads, head_dim, n_groups, chunk_size)
        try:
            by_phase = mamba2_data[kernel_source]
        except KeyError:
            silicon_hit = False
            fallback = f"kernel_source={kernel_source!r} missing -> SOL"
            return _finalize(sol_time)
        try:
            by_key = by_phase[phase]
        except KeyError:
            silicon_hit = False
            fallback = f"phase={phase!r} missing -> SOL"
            return _finalize(sol_time)
        if model_key not in by_key:
            keys_with_d_model = [k for k in by_key if k[0] == d_model]
            if keys_with_d_model:
                model_key = keys_with_d_model[0]
            else:
                silicon_hit = False
                fallback = "model_key (d_model match) not found -> SOL"
                return _finalize(sol_time)

        table = by_key[model_key]

        if phase == "context":
            if seq_len is None or seq_len <= 0:
                silicon_hit = False
                fallback = "context phase needs seq_len>0 -> SOL"
                return _finalize(sol_time)
            try:
                result = self._interp_2d_linear(batch_size, seq_len, table)
            except (KeyError, ValueError):
                silicon_hit = False
                fallback = "2D interp failed -> SOL"
                return _finalize(sol_time)
            lat = result["latency"]
            energy = result.get("energy", result.get("power", 0.0) * lat)
            silicon_hit = True
            return _finalize(lat, energy)
        else:
            try:
                batch_left, batch_right = self._nearest_1d_point_helper(
                    batch_size, list(table.keys()), inner_only=False
                )
            except (KeyError, ValueError):
                silicon_hit = False
                fallback = "no batch points -> SOL"
                return _finalize(sol_time)

            def _mamba2_gen_entry(val):
                if isinstance(val, dict) and "latency" in val:
                    return val
                if isinstance(val, dict) and val:
                    inner = next(iter(val.values()))
                    if isinstance(inner, dict) and "latency" in inner:
                        return inner
                return None

            y_left = _mamba2_gen_entry(table[batch_left])
            y_right = _mamba2_gen_entry(table[batch_right])
            if y_left is None or y_right is None:
                silicon_hit = False
                fallback = "entry missing latency field -> SOL"
                return _finalize(sol_time)
            result = self._interp_1d(
                [batch_left, batch_right], [y_left, y_right], batch_size,
            )
            if isinstance(result, dict):
                lat = result["latency"]
                energy = result.get("energy", result.get("power", 0.0) * lat)
            else:
                lat = result
                energy = 0.0
            silicon_hit = True
            return _finalize(lat, energy)

    def query_gdn(
        self,
        phase: str,
        kernel_source: str,
        batch_size: int,
        seq_len: int | None,
        d_model: int,
        num_k_heads: int,
        head_k_dim: int,
        num_v_heads: int,
        head_v_dim: int,
        d_conv: int,
    ) -> PerformanceResult:
        """
        Query Gated DeltaNet (GDN) kernel latency and energy for Qwen3.5 linear_attention layers.

        Args:
            phase: "context" or "generation"
            kernel_source: "causal_conv1d_fn", "chunk_gated_delta_rule" (context),
                           "causal_conv1d_update", "fused_sigmoid_gating_delta_rule_update" (generation)
            batch_size: batch size
            seq_len: sequence length (context only; unused for generation)
            d_model, num_k_heads, head_k_dim, num_v_heads, head_v_dim, d_conv: GDN layer config

        Returns:
            PerformanceResult with latency (ms) and energy (W·ms).
            Uses SOL-based fallback when gdn_perf data is not loaded.
        """
        gdn_data: dict = getattr(self, "_gdn_data", {})

        def get_sol() -> tuple[float, float, float]:
            x = (batch_size * seq_len) if phase == "context" and seq_len else batch_size
            if kernel_source in ("causal_conv1d_fn", "causal_conv1d_update"):
                conv_channels = num_k_heads * head_k_dim + num_v_heads * head_v_dim
                read_bytes = x * conv_channels * (d_conv + 1) * 2
                write_bytes = x * conv_channels * 2
            elif kernel_source == "chunk_gated_delta_rule":
                # GDN chunked scan (context phase).
                # State shape: [num_v_heads, head_k_dim, head_v_dim], stored as FP16 in global memory.
                # Intermediate h_chunks [B, NT, H, K, V] are written by chunk_delta_h and read by
                # chunk_o via global memory (separate kernel launches). Allocated via k.new_empty()
                # (no dtype override), so matches input dtype: FP16/BF16 → 2 bytes.
                chunk_size = 64  # flash-linear-attention default for chunk_gated_delta_rule
                state_size = num_v_heads * head_k_dim * head_v_dim
                num_chunks = (seq_len // chunk_size) if seq_len else 0
                h_chunks_bytes = num_chunks * state_size * 2 * batch_size
                read_bytes = (
                    x * (num_k_heads * head_k_dim + num_v_heads * head_v_dim) * 2
                    + state_size * 2 * batch_size
                    + h_chunks_bytes  # chunk_o reads h_chunks from global memory
                )
                write_bytes = (
                    x * num_v_heads * head_v_dim * 2
                    + state_size * 2 * batch_size
                    + h_chunks_bytes  # chunk_delta_h writes h_chunks to global memory
                )
            elif kernel_source == "fused_sigmoid_gating_delta_rule_update":
                # GDN single-step decode. State stored as FP16 in global memory.
                state_size = num_v_heads * head_k_dim * head_v_dim
                read_bytes = x * (num_k_heads * head_k_dim + num_v_heads * head_v_dim) * 2 + state_size * 2 * batch_size
                write_bytes = x * num_v_heads * head_v_dim * 2 + state_size * 2 * batch_size
            else:
                read_bytes = x * d_model * 2
                write_bytes = x * d_model * 2
            sol_mem = (read_bytes + write_bytes) / self.system_spec["gpu"]["mem_bw"] * 1000
            return sol_mem, 0, sol_mem

        sol_time, _, sol_mem = get_sol()
        silicon_hit: bool | None = None
        fallback: str | None = None

        def _finalize(final_ms: float, energy: float = 0.0):
            self._emit_trace(
                query_fn="query_gdn",
                mode=self._default_database_mode,
                inputs={
                    "phase": phase, "kernel_source": kernel_source,
                    "batch_size": batch_size, "seq_len": seq_len,
                    "d_model": d_model,
                    "num_k_heads": num_k_heads, "head_k_dim": head_k_dim,
                    "num_v_heads": num_v_heads, "head_v_dim": head_v_dim,
                    "d_conv": d_conv,
                },
                hw={"mem_bw": self.system_spec["gpu"]["mem_bw"]},
                formula={
                    "sol_mem_ms_conv1d":           "(x*conv_chn*(d_conv+1)*2 + x*conv_chn*2) / mem_bw * 1000",
                    "sol_mem_ms_chunk_delta":      "context: state + 2*h_chunks reads/writes, chunk_size=64 hardcoded",
                    "sol_mem_ms_fused_sigmoid":    "generation: (x*(n_k_heads*head_k_dim + n_v_heads*head_v_dim)*2 + state*2) / mem_bw * 1000",
                    "sol_time_ms":                 "sol_mem_ms  (mem-only kernel)",
                    "silicon_ms":                  "table_lookup(batch, seq_len or batch)  2D linear / 1D interp",
                    "note":                        "GDN has no empirical scale; SOL is used as fallback on any table miss",
                },
                intermediates={
                    "sol_math_ms": 0.0, "sol_mem_ms": sol_mem, "sol_time_ms": sol_time,
                    "bound": "memory", "scale_factor": sol_time / final_ms if final_ms > 0 else 1.0,
                },
                final_ms=final_ms,
                silicon_hit=silicon_hit,
                fallback=fallback,
            )
            return PerformanceResult(final_ms, energy=energy)

        if not gdn_data:
            silicon_hit = False
            fallback = "no gdn_data -> SOL"
            return _finalize(sol_time)

        model_key = (d_model, num_k_heads, head_k_dim, num_v_heads, head_v_dim, d_conv)
        try:
            by_phase = gdn_data[kernel_source]
        except KeyError:
            silicon_hit = False
            fallback = f"kernel_source={kernel_source!r} missing -> SOL"
            return _finalize(sol_time)
        try:
            by_key = by_phase[phase]
        except KeyError:
            silicon_hit = False
            fallback = f"phase={phase!r} missing -> SOL"
            return _finalize(sol_time)
        if model_key not in by_key:
            keys_same_d_model = [k for k in by_key if k[0] == d_model]
            if keys_same_d_model:
                model_key = min(keys_same_d_model, key=lambda k: abs(k[3] - num_v_heads))
            else:
                silicon_hit = False
                fallback = "model_key (d_model match) not found -> SOL"
                return _finalize(sol_time)

        table = by_key[model_key]

        if phase == "context":
            if seq_len is None or seq_len <= 0:
                silicon_hit = False
                fallback = "context phase needs seq_len>0 -> SOL"
                return _finalize(sol_time)
            try:
                result = self._interp_2d_linear(batch_size, seq_len, table)
            except (KeyError, ValueError):
                silicon_hit = False
                fallback = "2D interp failed -> SOL"
                return _finalize(sol_time)
            lat = result["latency"]
            energy = result.get("energy", result.get("power", 0.0) * lat)
            silicon_hit = True
            return _finalize(lat, energy)
        else:
            try:
                batch_left, batch_right = self._nearest_1d_point_helper(
                    batch_size, list(table.keys()), inner_only=False
                )
            except (KeyError, ValueError):
                silicon_hit = False
                fallback = "no batch points -> SOL"
                return _finalize(sol_time)

            def _gdn_gen_entry(val):
                if isinstance(val, dict) and "latency" in val:
                    return val
                if isinstance(val, dict) and val:
                    inner = next(iter(val.values()))
                    if isinstance(inner, dict) and "latency" in inner:
                        return inner
                return None

            y_left = _gdn_gen_entry(table[batch_left])
            y_right = _gdn_gen_entry(table[batch_right])
            if y_left is None or y_right is None:
                silicon_hit = False
                fallback = "entry missing latency field -> SOL"
                return _finalize(sol_time)
            result = self._interp_1d(
                [batch_left, batch_right], [y_left, y_right], batch_size,
            )
            if isinstance(result, dict):
                lat = result["latency"]
                energy = result.get("energy", result.get("power", 0.0) * lat)
            else:
                lat = result
                energy = 0.0
            silicon_hit = True
            return _finalize(lat, energy)

    @functools.lru_cache(maxsize=32768)
    def query_p2p(
        self, message_bytes: int, database_mode: common.DatabaseMode | None = None
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query P2P (point-to-point) communication latency and energy.

        Args:
            message_bytes: Number of bytes to transfer
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)

        Returns:
            PerformanceResult: Acts as float (latency in ms).
                              Energy accessible via .energy attribute (W·ms).
        """

        def get_sol(message_bytes: int) -> tuple[float, float, float]:
            """
            Get the sol time, sol math and sol mem
            """
            # TODO, use intra_node_bw if num_gpus < num_gpus_per_node
            sol_time = message_bytes / self.system_spec["node"]["inter_node_bw"] * 1000
            return sol_time, 0, sol_time

        def get_empirical(message_bytes: int) -> float:
            """
            Get the empirical time
            """
            return (
                message_bytes / self.system_spec["node"]["inter_node_bw"] + self.system_spec["node"]["p2p_latency"]
            ) * 1000

        if database_mode is None:
            database_mode = self._default_database_mode

        if database_mode == common.DatabaseMode.SOL_FULL:
            return get_sol(message_bytes)

        sol_time, _, sol_mem = get_sol(message_bytes)
        if database_mode == common.DatabaseMode.SOL:
            final_ms = sol_time
            scale_factor = 1.0
        else:
            # EMPIRICAL / HYBRID / SILICON all use empirical (bw + constant latency)
            final_ms = get_empirical(message_bytes)
            scale_factor = sol_time / final_ms if final_ms > 0 else 1.0

        self._emit_trace(
            query_fn="query_p2p",
            mode=database_mode,
            inputs={"message_bytes": message_bytes},
            hw={
                "inter_node_bw": self.system_spec["node"]["inter_node_bw"],
                "p2p_latency_s": self.system_spec["node"]["p2p_latency"],
            },
            formula={
                "sol_time_ms":  "message_bytes / inter_node_bw * 1000",
                "empirical_ms": "(message_bytes / inter_node_bw + p2p_latency) * 1000",
                "note":         "HYBRID and SILICON both fall through to empirical (no p2p silicon table)",
            },
            intermediates={
                "sol_math_ms": 0.0, "sol_mem_ms": sol_mem, "sol_time_ms": sol_time,
                "bound": "comm", "scale_factor": scale_factor,
            },
            final_ms=final_ms,
        )
        return PerformanceResult(final_ms, energy=0.0)

    # Calibration constants for the analytical MoE alltoall (dispatch + combine)
    # cost model. They model SGLang's DeepEP kernels on NVIDIA, and analogous
    # rccl/HCCL-based MoE alltoall on AMD/Ascend. See docs/topology_and_comm.md.
    _MOE_AT_EFF_INTRA_NVSWITCH = 0.85   # H800 DeepEP normal: 153/160 GB/s
    _MOE_AT_EFF_INTRA_FULLMESH = 0.70   # MI355X NCCL alltoall: ~67-71% of K_N theory
    _MOE_AT_EFF_INTER_NORMAL = 0.85     # NVLink-forwarded RDMA path
    _MOE_AT_EFF_INTER_LL = 0.55         # pure RDMA, small messages, IBGDA
    _MOE_AT_T_LAUNCH_NORMAL_S = 1e-5    # ~10 µs per kernel launch
    _MOE_AT_T_LAUNCH_LL_S = 2e-5        # ~20 µs per call. DeepEP LL has
                                        # CUDA-graph capture on modern
                                        # NVL72 deployments, which collapses
                                        # launch overhead to ~5-20 µs/call.
                                        # Raw ~100 µs (DeepEP README table) is
                                        # pre-CUDA-graph; validated against
                                        # SemiAnalysis GB200/GB300 DP32EP32
                                        # decode measurements (2026-04).

    def _moe_alltoall_sol(
        self,
        *,
        node_num: int,
        num_tokens: int,
        topk: int,
        hidden_size: int,
        mode: str,  # "normal" or "low_latency"
    ) -> dict:
        """
        Analytical SOL cost for one MoE layer's dispatch + combine alltoall.

        Per-rank payload (caller passes already-divided num_tokens):
          dispatch: num_tokens × topk × hidden × 1 B  (FP8)
          combine:  num_tokens × topk × hidden × 2 B  (BF16, accumulation precision)

        Intra/inter split:
          When the EP group spans n_inter > 1 high-speed domains, traffic to
          peers in remote domains uses inter_rack_bw (real RDMA); the rest
          uses the topology-aware alltoall_bw within the local domain. We
          approximate the cross-domain fraction as (n_inter - 1) / n_inter
          (uniform routing).

          For NVL72-class systems (GB200/GB300/Vera Rubin) the intra-domain
          is the full rack (num_gpus_per_rack), NOT the physical tray
          (num_gpus_per_node=4). NVLink Fabric connects all 72 GPUs at
          NVSwitch speed (inter_node_bw == intra_node_bw in yaml for these
          systems). Treating a 32-GPU EP on NVL72 as "8 trays × 4 GPUs
          cross-tray" would spuriously charge inter-domain RDMA efficiency
          (eff_inter_ll=0.55) for what is actually a single NVSwitch
          crossbar. We detect this by using num_gpus_per_rack when set.

          For DeepSeek-V3 group-limited gating the cross-node fanout per token
          is capped at min(topk_cross_node, topk); we don't model that detail
          here (worst-case uniform), keeping the formula backend-agnostic.

        Returns a dict with the dispatch/combine ms timings and intermediates
        for tracing.
        """
        node = self.system_spec.get("node", {})
        intra_bw = float(node.get("intra_node_bw", 1.0))
        inter_bw = float(node.get("inter_node_bw", intra_bw))
        inter_rack_bw = float(node.get("inter_rack_bw", inter_bw))
        n_per_node = int(node.get("num_gpus_per_node", 8))
        n_per_rack = int(node.get("num_gpus_per_rack", n_per_node))
        # "Domain" = the high-speed NVLink/NVSwitch/XGMI/UB region. On NVL72
        # rack this is 72 GPUs (inter_node_bw == intra_node_bw reflects NVL
        # Fabric). On a regular HGX node this is num_gpus_per_node.
        domain_size = max(n_per_node, n_per_rack)
        topo = str(node.get("interconnect_topology", "")).lower()
        if "fullmesh" in topo or "xgmi" in topo:
            topo_kind = "fullmesh"
            eff_intra = self._MOE_AT_EFF_INTRA_FULLMESH
        else:
            topo_kind = "nvswitch"
            eff_intra = self._MOE_AT_EFF_INTRA_NVSWITCH

        # Caller passes node_num as "how many physical nodes the EP spans"
        # in the old 2-tier model (node_num = ep_size / num_gpus_per_node).
        # Re-interpret in the 3-tier model: count the number of RACKS
        # (high-speed domains) spanned. EP within a single rack -> no
        # cross-domain inter-rack traffic.
        ep_size = max(int(node_num), 1) * n_per_node
        n_domains_spanned = max(1, (ep_size + domain_size - 1) // domain_size)
        # alltoall_bw for the domain-level portion (still NVSwitch speed on
        # NVL72). _topology_bw already returns inter_node_bw (NVL Fabric)
        # for num_gpus > num_gpus_per_node on NVL72 yamls.
        domain_participants = min(ep_size, domain_size)
        alltoall_bw_intra = self._topology_bw(domain_participants, role="alltoall")

        if n_domains_spanned <= 1:
            cross_node_frac = 0.0
        else:
            cross_node_frac = (n_domains_spanned - 1) / n_domains_spanned

        if mode == "low_latency":
            eff_inter = self._MOE_AT_EFF_INTER_LL
            t_launch_s = self._MOE_AT_T_LAUNCH_LL_S
        else:
            eff_inter = self._MOE_AT_EFF_INTER_NORMAL
            t_launch_s = self._MOE_AT_T_LAUNCH_NORMAL_S

        # Per-rank payload for dispatch (FP8 = 1 B)
        bytes_dispatch = num_tokens * topk * hidden_size * 1
        bytes_combine = num_tokens * topk * hidden_size * 2

        s_intra_d = bytes_dispatch * (1.0 - cross_node_frac)
        s_inter_d = bytes_dispatch * cross_node_frac
        s_intra_c = bytes_combine * (1.0 - cross_node_frac)
        s_inter_c = bytes_combine * cross_node_frac

        # bytes / (Bytes/s × eff) → seconds.
        # Cross-domain bytes use inter_rack_bw (real RDMA on NVL72-class
        # systems; on 8-GPU nodes inter_rack_bw falls back to inter_node_bw).
        t_intra_d_s = s_intra_d / (alltoall_bw_intra * eff_intra) if alltoall_bw_intra > 0 else 0.0
        t_inter_d_s = s_inter_d / (inter_rack_bw * eff_inter) if inter_rack_bw > 0 else 0.0
        t_intra_c_s = s_intra_c / (alltoall_bw_intra * eff_intra) if alltoall_bw_intra > 0 else 0.0
        t_inter_c_s = s_inter_c / (inter_rack_bw * eff_inter) if inter_rack_bw > 0 else 0.0

        # NVLink and RDMA can overlap in DeepEP normal mode -> max().
        # For LL, latency-dominated: same model still applies (one path
        # dominates), but T_launch is much larger.
        t_dispatch_s = max(t_intra_d_s, t_inter_d_s) + t_launch_s
        t_combine_s = max(t_intra_c_s, t_inter_c_s) + t_launch_s

        return {
            "topo_kind": topo_kind,
            "eff_intra": eff_intra,
            "eff_inter": eff_inter,
            "alltoall_bw_intra": alltoall_bw_intra,
            "inter_bw": inter_bw,
            "inter_rack_bw": inter_rack_bw,
            "ep_size": ep_size,
            "n_domains_spanned": n_domains_spanned,
            "domain_size": domain_size,
            "n_per_node": n_per_node,
            "n_per_rack": n_per_rack,
            "cross_node_frac": cross_node_frac,
            "bytes_dispatch": bytes_dispatch,
            "bytes_combine": bytes_combine,
            "t_dispatch_ms": t_dispatch_s * 1000.0,
            "t_combine_ms": t_combine_s * 1000.0,
            "t_total_ms": (t_dispatch_s + t_combine_s) * 1000.0,
            "t_launch_ms": t_launch_s * 1000.0,
        }

    def query_moe_alltoall_ll(
        self,
        node_num: int,
        num_tokens: int,
        num_experts: int,
        topk: int,
        hidden_size: int,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query the MoE alltoall (dispatch + combine) cost in LowLatency mode.

        Used by the decode path of SGLang's DeepEP and equivalent rccl/HCCL
        small-batch alltoall. Latency-dominated by per-launch RDMA setup
        (T_launch_ll ~ 100 µs).

        Per-rank payload: tokens × topk × hidden × (1 B dispatch + 2 B combine).
        Intra/inter split is computed from node_num and num_gpus_per_node.
        """

        def get_sol() -> tuple[float, float, float]:
            r = self._moe_alltoall_sol(
                node_num=node_num, num_tokens=num_tokens, topk=topk,
                hidden_size=hidden_size, mode="low_latency",
            )
            t_ms = r["t_total_ms"]
            return (t_ms, t_ms, 0.0)

        def get_empirical() -> float:
            return get_sol()[0] / 0.5  # empirical fudge for kernel launch overhead

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            data = self._moe_alltoall_ll_data[node_num][hidden_size][topk][num_experts]
            if not data:
                raise KeyError("empty data")
            num_left, num_right = self._nearest_1d_point_helper(num_tokens, list(data.keys()), inner_only=False)
            result = self._interp_1d([num_left, num_right], [data[num_left], data[num_right]], num_tokens)
            lat = result["latency"] if isinstance(result, dict) else result
            energy = result.get("energy", 0.0) if isinstance(result, dict) else 0.0
            return PerformanceResult(lat / 1000.0, energy=energy / 1000.0)

        sol_breakdown = self._moe_alltoall_sol(
            node_num=node_num, num_tokens=num_tokens, topk=topk,
            hidden_size=hidden_size, mode="low_latency",
        )
        return self._dispatch_with_trace(
            query_fn="query_moe_alltoall_ll",
            database_mode=database_mode,
            get_sol=get_sol,
            get_empirical=get_empirical,
            get_silicon=_get_silicon,
            trace_inputs={
                "node_num": node_num, "num_tokens": num_tokens,
                "num_experts": num_experts, "topk": topk,
                "hidden_size": hidden_size,
                "bytes_dispatch": sol_breakdown["bytes_dispatch"],
                "bytes_combine": sol_breakdown["bytes_combine"],
            },
            trace_hw={
                "interconnect_topology": self.system_spec.get("node", {}).get("interconnect_topology", ""),
                "alltoall_bw_intra_Bps": sol_breakdown["alltoall_bw_intra"],
                "inter_bw_Bps": sol_breakdown["inter_bw"],
                "inter_rack_bw_Bps": sol_breakdown["inter_rack_bw"],
                "eff_intra": sol_breakdown["eff_intra"],
                "eff_inter_ll": sol_breakdown["eff_inter"],
                "n_per_node": sol_breakdown["n_per_node"],
                "n_per_rack": sol_breakdown["n_per_rack"],
                "domain_size": sol_breakdown["domain_size"],
                "n_domains_spanned": sol_breakdown["n_domains_spanned"],
                "cross_node_frac": sol_breakdown["cross_node_frac"],
            },
            trace_formula={
                "bytes_dispatch": "num_tokens * topk * hidden * 1B (FP8)",
                "bytes_combine":  "num_tokens * topk * hidden * 2B (BF16)",
                "t_dispatch_ms":  "max(s_intra/(intra_bw*eff_intra), s_inter/(inter_bw*eff_inter_ll)) + T_launch_ll",
                "t_combine_ms":   "same formula, BF16 doubles bytes (~2× dispatch)",
                "sol_time_ms":    "t_dispatch_ms + t_combine_ms",
                "empirical_ms":   "sol_time_ms / 0.5",
                "silicon_ms":     "table_lookup(num_tokens) / 1000  (perf table µs → ms)",
            },
            empirical_scale=0.5,
            error_msg=f"MoE alltoall LL perf data not found (node_num={node_num}, hidden={hidden_size}, topk={topk}, experts={num_experts})",
        )

    @functools.lru_cache(maxsize=32768)
    def query_moe_alltoall_normal(
        self,
        node_num: int,
        num_tokens: int,
        num_experts: int,
        topk: int,
        hidden_size: int,
        sms: int,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query the MoE alltoall (dispatch + combine) cost in Normal mode.

        Used by the prefill path of SGLang's DeepEP (NVLink+RDMA forwarded
        alltoall) and equivalent rccl/HCCL alltoall on AMD/Ascend. BW-bound
        at large num_tokens; T_launch_normal ~ 10 µs.

        Per-rank payload: tokens × topk × hidden × (1 B dispatch + 2 B combine).
        """

        def get_sol() -> tuple[float, float, float]:
            r = self._moe_alltoall_sol(
                node_num=node_num, num_tokens=num_tokens, topk=topk,
                hidden_size=hidden_size, mode="normal",
            )
            t_ms = r["t_total_ms"]
            return (t_ms, t_ms, 0.0)

        def get_empirical() -> float:
            return get_sol()[0] / 0.5

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            if node_num == 1 and sms == 20:
                data = self._moe_alltoall_normal_data[node_num][hidden_size][topk][num_experts][sms]
                num_left, num_right = self._nearest_1d_point_helper(num_tokens, list(data.keys()), inner_only=False)
                result = self._interp_1d([num_left, num_right], [data[num_left], data[num_right]], num_tokens)
                lat = result["latency"] if isinstance(result, dict) else result
                energy = result.get("energy", 0.0) if isinstance(result, dict) else 0.0
            else:
                data = self._moe_alltoall_normal_data[node_num][hidden_size][topk][num_experts]
                if not data:
                    raise KeyError("empty data")
                result = self._interp_2d_linear(sms, num_tokens, data)
                lat = result["latency"] if isinstance(result, dict) else result
                energy = result.get("energy", 0.0) if isinstance(result, dict) else 0.0
            return PerformanceResult(lat / 1000.0, energy=energy / 1000.0)

        sol_breakdown = self._moe_alltoall_sol(
            node_num=node_num, num_tokens=num_tokens, topk=topk,
            hidden_size=hidden_size, mode="normal",
        )
        return self._dispatch_with_trace(
            query_fn="query_moe_alltoall_normal",
            database_mode=database_mode,
            get_sol=get_sol,
            get_empirical=get_empirical,
            get_silicon=_get_silicon,
            trace_inputs={
                "node_num": node_num, "num_tokens": num_tokens,
                "num_experts": num_experts, "topk": topk,
                "hidden_size": hidden_size, "sms": sms,
                "bytes_dispatch": sol_breakdown["bytes_dispatch"],
                "bytes_combine": sol_breakdown["bytes_combine"],
            },
            trace_hw={
                "interconnect_topology": self.system_spec.get("node", {}).get("interconnect_topology", ""),
                "alltoall_bw_intra_Bps": sol_breakdown["alltoall_bw_intra"],
                "inter_bw_Bps": sol_breakdown["inter_bw"],
                "inter_rack_bw_Bps": sol_breakdown["inter_rack_bw"],
                "eff_intra": sol_breakdown["eff_intra"],
                "eff_inter_normal": sol_breakdown["eff_inter"],
                "n_per_node": sol_breakdown["n_per_node"],
                "n_per_rack": sol_breakdown["n_per_rack"],
                "domain_size": sol_breakdown["domain_size"],
                "n_domains_spanned": sol_breakdown["n_domains_spanned"],
                "cross_node_frac": sol_breakdown["cross_node_frac"],
            },
            trace_formula={
                "bytes_dispatch": "num_tokens * topk * hidden * 1B (FP8)",
                "bytes_combine":  "num_tokens * topk * hidden * 2B (BF16)",
                "t_dispatch_ms":  "max(s_intra/(intra_bw*eff_intra), s_inter/(inter_bw*eff_inter_normal)) + T_launch_normal",
                "t_combine_ms":   "same formula, BF16 doubles bytes (~2× dispatch)",
                "sol_time_ms":    "t_dispatch_ms + t_combine_ms",
                "empirical_ms":   "sol_time_ms / 0.5",
                "silicon_ms":     "table_lookup(sms, num_tokens) / 1000",
            },
            empirical_scale=0.5,
            error_msg=f"MoE alltoall Normal perf data not found (node_num={node_num}, hidden={hidden_size}, topk={topk}, experts={num_experts})",
        )

    def _correct_data(self) -> None:
        """
        Correct the data based on sol time reference.
        """
        # regular gemm
        if self._gemm_data:
            for quant_mode in self._gemm_data:
                for m in self._gemm_data[quant_mode]:
                    for n in self._gemm_data[quant_mode][m]:
                        for k in self._gemm_data[quant_mode][m][n]:
                            sol = self.query_gemm(m, n, k, quant_mode, database_mode=common.DatabaseMode.SOL)
                            data = self._gemm_data[quant_mode][m][n][k]
                            current_latency = data["latency"] if isinstance(data, dict) else data
                            if sol > current_latency:
                                logger.debug(
                                    f"gemm quant {quant_mode} m{m} n{n} k{k}: sol {sol} > perf_db {current_latency}"
                                )
                                if isinstance(data, dict):
                                    # Update only latency, keep power unchanged
                                    # Convert PerformanceResult to float
                                    self._gemm_data[quant_mode][m][n][k]["latency"] = float(max(sol, current_latency))
                                else:
                                    # Legacy format (float)
                                    self._gemm_data[quant_mode][m][n][k] = float(max(sol, current_latency))

        # regular generation attention
        if self._generation_attention_data:
            for quant_mode in self._generation_attention_data:
                for n_kv in self._generation_attention_data[quant_mode]:
                    for head_size in self._generation_attention_data[quant_mode][n_kv]:
                        for window_size in self._generation_attention_data[quant_mode][n_kv][head_size]:
                            for n in self._generation_attention_data[quant_mode][n_kv][head_size][window_size]:
                                for b in self._generation_attention_data[quant_mode][n_kv][head_size][window_size][n]:
                                    for s in self._generation_attention_data[quant_mode][n_kv][head_size][window_size][
                                        n
                                    ][b]:
                                        if n_kv == 0:
                                            n_kv_local = n
                                        else:
                                            n_kv_local = n_kv
                                        sol = self.query_generation_attention(
                                            b,
                                            s,
                                            n,
                                            n_kv_local,
                                            quant_mode,
                                            database_mode=common.DatabaseMode.SOL,
                                            window_size=window_size,
                                            head_size=head_size,
                                        )
                                        data = self._generation_attention_data[quant_mode][n_kv][head_size][
                                            window_size
                                        ][n][b][s]
                                        current_latency = data["latency"] if isinstance(data, dict) else data
                                        if sol > current_latency:
                                            logger.debug(
                                                f"generation attention quant {quant_mode} n{n} "
                                                f"n_kv{n_kv_local} b{b} s{s}: sol {sol} > "
                                                f"perf_db {current_latency}"
                                            )
                                            if isinstance(data, dict):
                                                # Update only latency, keep power unchanged
                                                # Convert PerformanceResult to float
                                                self._generation_attention_data[quant_mode][n_kv][head_size][
                                                    window_size
                                                ][n][b][s]["latency"] = float(sol)
                                            else:
                                                # Legacy format (float)
                                                self._generation_attention_data[quant_mode][n_kv][head_size][
                                                    window_size
                                                ][n][b][s] = float(sol)

    @functools.lru_cache(maxsize=32768)
    def query_wideep_moe_compute(
        self,
        num_tokens: int,
        hidden_size: int,
        inter_size: int,
        topk: int,
        num_experts: int,
        num_slots: int,
        moe_tp_size: int,
        moe_ep_size: int,
        quant_mode: common.MoEQuantMode,
        workload_distribution: str,
        database_mode: common.DatabaseMode | None = None,
        is_gated: bool = True,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query WideEP MoE compute latency (pure computation, excluding All2All communication).

        This is for TensorRT-LLM WideEP scenarios with three EPLB modes:
        - EPLB off: workload_distribution without "_eplb" suffix, num_slots = num_experts
        - EPLB on: workload_distribution with "_eplb" suffix, num_slots = num_experts
        - EPLB redundant: workload_distribution with "_eplb" suffix, num_slots > num_experts

        The MoE computation kernel is automatically selected based on GPU architecture and quantization mode:
        - SM >= 100 (Blackwell) with fp8_block -> DeepGemm kernel
        - Otherwise -> Cutlass kernel (wideep_compute_cutlass)

        Args:
            num_tokens: Number of tokens
            hidden_size: Hidden dimension size
            inter_size: Intermediate size (FFN)
            topk: Number of experts activated per token
            num_experts: Total number of experts
            num_slots: Number of expert slots (= num_experts for EPLB off/on, > num_experts for EPLB redundant)
            moe_tp_size: MoE tensor parallelism size
            moe_ep_size: MoE expert parallelism size
            quant_mode: MoE quantization mode
            workload_distribution: Workload distribution pattern (e.g., "power_law_1.01" or "power_law_1.01_eplb")
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)
            is_gated: Whether MoE uses gated activation (SwiGLU=True, Relu2=False).
                      Affects the number of GEMMs in SOL computation (3 for gated, 2 for non-gated).

        Returns:
            PerformanceResult: Latency in ms, energy accessible via .energy attribute.
            For SOL_FULL mode: tuple of (sol_time, sol_math, sol_mem).
        """

        num_gemms = 3 if is_gated else 2

        def get_sol(
            num_tokens: int,
            hidden_size: int,
            inter_size: int,
            topk: int,
            num_experts: int,
            num_slots: int,
            moe_tp_size: int,
            moe_ep_size: int,
            quant_mode: common.MoEQuantMode,
            workload_distribution: str,
        ) -> tuple[float, float, float]:
            """
            Get the SOL (Speed of Light) time using Roofline model.

            Uses num_slots instead of num_experts for weight memory calculation,
            since WideEP EPLB redundant mode may replicate experts across slots.
            """
            total_tokens = num_tokens * topk
            ops = total_tokens * hidden_size * inter_size * num_gemms * 2 // moe_ep_size // moe_tp_size
            mem_bytes = quant_mode.value.memory * (
                total_tokens // moe_ep_size * hidden_size * 2  # input+output
                + total_tokens // moe_ep_size * inter_size * num_gemms // moe_tp_size  # intermediate activations
                + hidden_size
                * inter_size
                * num_gemms
                // moe_tp_size
                * min(num_slots // moe_ep_size, total_tokens // moe_ep_size)  # weights (use num_slots)
            )
            sol_math = ops / self._get_quant_tc_flops(quant_mode) * 1000
            sol_mem = mem_bytes / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical_from_sol(
            num_tokens: int,
            hidden_size: int,
            inter_size: int,
            topk: int,
            num_experts: int,
            num_slots: int,
            moe_tp_size: int,
            moe_ep_size: int,
            quant_mode: common.MoEQuantMode,
            workload_distribution: str,
        ) -> float:
            """Get the empirical estimation: SOL / scale_factor."""
            latency = get_sol(
                num_tokens,
                hidden_size,
                inter_size,
                topk,
                num_experts,
                num_slots,
                moe_tp_size,
                moe_ep_size,
                quant_mode,
                workload_distribution,
            )[0]
            scale_factor = 0.8
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        # Automatically select MoE kernel based on GPU architecture and quant mode
        kernel_source = self._select_moe_kernel(quant_mode)
        logger.debug(f"query_wideep_moe_compute: auto-selected kernel_source='{kernel_source}'")

        def _get_silicon():
            self._wideep_moe_compute_data.raise_if_not_loaded()
            # Find the best matching distribution
            kernel_data = self._wideep_moe_compute_data[kernel_source]
            available_distributions = list(kernel_data[quant_mode].keys())
            if workload_distribution in available_distributions:
                used_distribution = workload_distribution
            else:
                # Fallback: try to find a similar distribution or use the first available
                used_distribution = available_distributions[0] if available_distributions else None
                if used_distribution is None:
                    raise KeyError(f"No distribution available for kernel={kernel_source}, quant_mode={quant_mode}")
                logger.debug(f"Distribution '{workload_distribution}' not found, using '{used_distribution}' instead")

            moe_dict = kernel_data[quant_mode][used_distribution][topk][num_experts][hidden_size][inter_size][
                num_slots
            ][moe_tp_size][moe_ep_size]

            num_left, num_right = self._nearest_1d_point_helper(
                num_tokens, list(moe_dict.keys()), inner_only=False,
            )
            result = self._interp_1d(
                [num_left, num_right], [moe_dict[num_left], moe_dict[num_right]], num_tokens,
            )

            if isinstance(result, dict):
                lat = result["latency"]
                energy = result.get("energy", 0.0)
            else:
                lat = result
                energy = 0.0

            return PerformanceResult(lat, energy=energy)

        def _get_empirical_from_math() -> float:
            # Simple empirical fallback based on compute-only SOL
            total_tokens = num_tokens * topk
            ops = total_tokens * hidden_size * inter_size * 3 * 2 // moe_ep_size // moe_tp_size
            sol_math = ops / self._get_quant_tc_flops(quant_mode) * 1000
            return sol_math / 0.8  # Empirical scale factor

        return self._dispatch_with_trace(
            query_fn="query_wideep_moe_compute",
            database_mode=database_mode,
            get_sol=lambda: get_sol(num_tokens, hidden_size, inter_size, topk, num_experts,
                                    num_slots, moe_tp_size, moe_ep_size, quant_mode, workload_distribution),
            get_empirical=_get_empirical_from_math,
            get_silicon=_get_silicon,
            trace_inputs={
                "num_tokens": num_tokens, "hidden_size": hidden_size, "inter_size": inter_size,
                "topk": topk, "num_experts": num_experts, "num_slots": num_slots,
                "moe_tp_size": moe_tp_size, "moe_ep_size": moe_ep_size,
                "quant": quant_mode.name, "workload_distribution": workload_distribution,
                "is_gated": is_gated, "num_gemms": num_gemms,
                "kernel_source": kernel_source,
            },
            trace_hw={
                **self._tc_flops_trace_fields(quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "ops":   "num_tokens*topk * hidden * inter * num_gemms * 2 / moe_ep / moe_tp",
                "bytes": ("quant.mem * ( tokens/ep*hidden*2  +  tokens/ep*inter*num_gemms/moe_tp  "
                          "+  hidden*inter*num_gemms/moe_tp * min(num_slots/ep, tokens/ep) )   (num_slots for EPLB)"),
                "sol_math_ms": f"ops / tc_flops_{quant_mode.name} * 1000",
                "sol_mem_ms":  "bytes / mem_bw * 1000",
                "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms": "sol_math_ms / 0.8  (approximation: compute-only SOL / 0.8)",
                "silicon_ms":   "table_lookup(num_tokens) indexed by (kernel_source, quant, workload_dist, topk, experts, hidden, inter, slots, moe_tp, moe_ep)",
            },
            empirical_scale=0.8,
            error_msg=(
                f"Failed to query wideep moe compute data (kernel={kernel_source}) for "
                f"num_tokens={num_tokens}, hidden_size={hidden_size}, inter_size={inter_size}, "
                f"topk={topk}, num_experts={num_experts}, num_slots={num_slots}, "
                f"moe_tp_size={moe_tp_size}, moe_ep_size={moe_ep_size}, "
                f"quant_mode={quant_mode}, workload_distribution={workload_distribution}"
            ),
        )

    @staticmethod
    def _normalize_alltoall_moe_quant_mode_for_table(
        quant_mode: common.MoEQuantMode,
    ) -> common.MoEQuantMode:
        """
        Normalize MoE quant modes for TRT-LLM alltoall perf table lookup.

        `fp8_block` is a behavioral mode that reuses the `fp8` alltoall tables.
        """
        if quant_mode == common.MoEQuantMode.fp8_block:
            return common.MoEQuantMode.fp8
        return quant_mode

    @functools.lru_cache(maxsize=32768)
    def query_trtllm_alltoall(
        self,
        op_name: str,
        num_tokens: int,
        hidden_size: int,
        topk: int,
        num_experts: int,
        moe_ep_size: int,
        quant_mode: common.MoEQuantMode,
        node_num: int | None = None,
        database_mode: common.DatabaseMode | None = None,
        moe_backend: str | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query TRT-LLM All2All communication latency.

        Covers both WideEP (NVLinkTwoSided) and CutlassFusedMoE (NVLinkOneSided) paths.
        The All2All communication method is automatically selected based on GPU architecture
        and MoE backend type via _select_alltoall_kernel.

        Args:
            op_name: Operation name, one of:
                - "alltoall_prepare": Prepare phase
                - "alltoall_dispatch": Token dispatch phase
                - "alltoall_combine": Result combine phase
                - "alltoall_combine_low_precision": Low precision combine
            num_tokens: Number of tokens
            hidden_size: Hidden dimension size
            topk: Number of experts activated per token
            num_experts: Total number of experts
            moe_ep_size: MoE expert parallelism size
            quant_mode: MoE quantization mode
            moe_backend: MoE backend identifier for kernel selection.
                "wideep" -> NVLinkTwoSided;
                "CUTLASS"/"TRTLLM"/None -> NVLinkOneSided;
                "DEEPGEMM"/"CUTE_DSL" -> NotEnabled.
            node_num: Number of nodes. If None, computed as moe_ep_size // 4
            database_mode: Database mode

        Returns:
            PerformanceResult: Latency in ms, energy accessible via .energy attribute.

        Raises:
            ValueError: If op_name is not valid
            PerfDataNotAvailableError: If alltoall perf data is unavailable for this version
        """

        def get_sol(
            num_tokens: int,
            hidden_size: int,
            topk: int,
            num_experts: int,
            moe_ep_size: int,
            quant_mode: common.MoEQuantMode,
            node_num: int,
        ) -> tuple[float, float, float]:
            """
            Get the SOL time for All2All communication.

            All2All transfers token data between GPUs:
            - prepare: lightweight metadata exchange (topk * 4 bytes per token)
            - dispatch: each token sent once per unique remote rank (deduplication).
              remote_ranks = min(topk, num_experts, ep_size - 1), bytes use quant_mode precision.
            - combine: standard returns results in bfloat16 (2 B/elem);
              low-precision variant returns results in fp4 (0.5 B/elem).
              remote_ranks = min(topk, num_experts, ep_size - 1).
            """
            is_inter_node = node_num > 1

            if is_inter_node:
                bw = self.system_spec["node"]["inter_node_bw"]
            else:
                bw = self.system_spec["node"]["intra_node_bw"]

            remote_ranks = min(topk, num_experts, moe_ep_size - 1)

            if op_name == "alltoall_prepare":
                data_bytes = num_tokens * topk * 4  # token routing indices, ~4 bytes per entry
            elif "combine" in op_name:
                bytes_per_element = 0.5 if "low_precision" in op_name else 2
                data_bytes = num_tokens * remote_ranks * hidden_size * bytes_per_element
            else:
                # dispatch: per-rank deduplication, use quant_mode precision
                data_bytes = num_tokens * remote_ranks * hidden_size * quant_mode.value.memory

            sol_comm = data_bytes / bw * 1000  # ms
            sol_time = sol_comm
            return sol_time, sol_comm, 0.0

        def get_empirical_from_sol(
            num_tokens: int,
            hidden_size: int,
            topk: int,
            num_experts: int,
            moe_ep_size: int,
            quant_mode: common.MoEQuantMode,
            node_num: int,
        ) -> float:
            """Get the empirical estimation: SOL / scale_factor."""
            latency = get_sol(
                num_tokens,
                hidden_size,
                topk,
                num_experts,
                moe_ep_size,
                quant_mode,
                node_num,
            )[0]
            scale_factor = 0.5
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        table_quant_mode = self._normalize_alltoall_moe_quant_mode_for_table(quant_mode)

        # Compute node_num if not provided
        if node_num is None:
            if moe_ep_size < 4:
                node_num = 1
            else:
                node_num = moe_ep_size // 4
            logger.debug(f"query_trtllm_alltoall: node_num not specified, using {node_num} (moe_ep_size={moe_ep_size})")

        valid_op_names = ["alltoall_prepare", "alltoall_dispatch", "alltoall_combine", "alltoall_combine_low_precision"]
        if op_name not in valid_op_names:
            raise ValueError(f"Invalid op_name '{op_name}'. Must be one of {valid_op_names}")

        kernel_source = self._select_alltoall_kernel(quant_mode, moe_ep_size, topk, moe_backend=moe_backend)
        logger.debug(
            f"query_trtllm_alltoall: auto-selected kernel_source='{kernel_source}' (moe_backend={moe_backend})"
        )

        if kernel_source == "NotEnabled":
            if database_mode == common.DatabaseMode.SOL_FULL:
                return (0.0, 0.0, 0.0)
            self._emit_trace(
                query_fn="query_trtllm_alltoall",
                mode=database_mode,
                inputs={
                    "op_name": op_name, "num_tokens": num_tokens, "hidden_size": hidden_size,
                    "topk": topk, "num_experts": num_experts, "moe_ep_size": moe_ep_size,
                    "node_num": node_num, "quant": quant_mode.name,
                    "moe_backend": moe_backend, "kernel_source": kernel_source,
                },
                hw={},
                formula={"note": "kernel_source=NotEnabled -> 0 latency (backend does not use trtllm alltoall)"},
                intermediates={
                    "sol_math_ms": 0.0, "sol_mem_ms": 0.0, "sol_time_ms": 0.0,
                    "bound": "overhead", "scale_factor": 1.0,
                },
                final_ms=0.0,
                notes="kernel_source=NotEnabled early-return",
            )
            return PerformanceResult(0.0, energy=0.0)

        def _get_silicon():
            if not getattr(self, "_trtllm_alltoall_data", None):
                raise PerfDataNotAvailableError(
                    f"TRT-LLM alltoall perf data not available for version '{self.version}'. "
                    "Use HYBRID or EMPIRICAL database mode."
                )
            self._trtllm_alltoall_data.raise_if_not_loaded()
            kernel_data = self._trtllm_alltoall_data[kernel_source]
            alltoall_dict = kernel_data[op_name][table_quant_mode][node_num][hidden_size][topk][num_experts][
                moe_ep_size
            ]

            num_left, num_right = self._nearest_1d_point_helper(
                num_tokens, list(alltoall_dict.keys()), inner_only=False,
            )
            result = self._interp_1d(
                [num_left, num_right], [alltoall_dict[num_left], alltoall_dict[num_right]], num_tokens,
            )

            if isinstance(result, dict):
                lat = result["latency"]
                energy = result.get("energy", 0.0)
            else:
                lat = result
                energy = 0.0

            return PerformanceResult(lat, energy=energy)

        is_inter_node = node_num > 1
        bw = self.system_spec["node"]["inter_node_bw"] if is_inter_node else self.system_spec["node"]["intra_node_bw"]
        remote_ranks = min(topk, num_experts, moe_ep_size - 1)
        return self._dispatch_with_trace(
            query_fn="query_trtllm_alltoall",
            database_mode=database_mode,
            get_sol=lambda: get_sol(num_tokens, hidden_size, topk, num_experts,
                                    moe_ep_size, quant_mode, node_num),
            get_empirical=lambda: get_empirical_from_sol(num_tokens, hidden_size, topk, num_experts,
                                                        moe_ep_size, quant_mode, node_num),
            get_silicon=_get_silicon,
            trace_inputs={
                "op_name": op_name, "num_tokens": num_tokens, "hidden_size": hidden_size,
                "topk": topk, "num_experts": num_experts, "moe_ep_size": moe_ep_size,
                "node_num": node_num, "quant": quant_mode.name,
                "moe_backend": moe_backend, "kernel_source": kernel_source,
                "remote_ranks": remote_ranks, "is_inter_node": is_inter_node,
            },
            trace_hw={"bw_Bps": bw},
            trace_formula={
                "remote_ranks": "min(topk, num_experts, moe_ep_size - 1)",
                "data_bytes": (
                    "prepare: num_tokens*topk*4; "
                    "combine: num_tokens*remote_ranks*hidden*(0.5 if low_precision else 2); "
                    "dispatch: num_tokens*remote_ranks*hidden*quant.memory"
                ),
                "sol_time_ms": "data_bytes / bw * 1000  (bw=inter_node_bw if node_num>1 else intra_node_bw)",
                "empirical_ms": "sol_time_ms / 0.5",
                "silicon_ms":   "table_lookup(num_tokens) indexed by (kernel_source, op_name, quant, node_num, hidden, topk, experts, moe_ep)",
            },
            empirical_scale=0.5,
            error_msg=(
                f"Failed to query trtllm alltoall data for {op_name} (kernel={kernel_source}), "
                f"moe_backend={moe_backend}, node_num={node_num}, num_tokens={num_tokens}, "
                f"hidden_size={hidden_size}, topk={topk}, num_experts={num_experts}, "
                f"moe_ep_size={moe_ep_size}, quant_mode={quant_mode}"
            ),
        )

    # ═══════════════════════════════════════════════════════════════════
    # DSA (DeepSeek Sparse Attention) Queries
    # ═══════════════════════════════════════════════════════════════════

    @functools.lru_cache(maxsize=32768)
    def query_context_dsa_module(
        self,
        b: int,
        s: int,
        num_heads: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        fmha_quant_mode: common.FMHAQuantMode,
        gemm_quant_mode: common.GEMMQuantMode = common.GEMMQuantMode.float16,
        database_mode: common.DatabaseMode | None = None,
        *,
        prefix: int = 0,
        architecture: str = DEFAULT_DSA_ARCHITECTURE,
        index_n_heads: int | None = None,
        index_head_dim: int | None = None,
        index_topk: int | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query context DSA module-level latency and energy.

        DSA module includes: kv_a_proj + norms + q_b_proj + indexer (wq_b + weights_proj +
        FP8 MQA logits + TopK) + sparse MLA (BMM pre + sparse attention + BMM post) + o_proj.

        Args:
            b: Batch size
            s: Number of query tokens in this prefill step
            num_heads: Number of attention heads (local, after TP split)
            kvcache_quant_mode: KV cache quantization mode
            fmha_quant_mode: FMHA quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)
            prefix: Prefix length in KV cache
            architecture: HF architecture string (e.g. "DeepseekV32ForCausalLM")
            index_n_heads: Number of heads in the indexer (default from DSA_MODEL_DIMS)
            index_head_dim: Head dim in the indexer (default from DSA_MODEL_DIMS)
            index_topk: Top-k selected by the indexer (default from DSA_MODEL_DIMS)

        Returns:
            PerformanceResult or (sol_time, sol_math, sol_mem) for SOL_FULL
        """
        dims = DSA_MODEL_DIMS.get(architecture, DSA_MODEL_DIMS[DEFAULT_DSA_ARCHITECTURE])
        hidden_size = dims["hidden_size"]
        q_lora = dims["q_lora_rank"]
        kv_lora = dims["kv_lora_rank"]
        qk_nope = dims["qk_nope_head_dim"]
        qk_rope = dims["qk_rope_head_dim"]
        v_dim = dims["v_head_dim"]
        if index_n_heads is None:
            index_n_heads = dims["index_n_heads"]
        if index_head_dim is None:
            index_head_dim = dims["index_head_dim"]
        if index_topk is None:
            index_topk = dims["index_topk"]
        qk_head_dim = qk_nope + qk_rope
        attn_head_dim = kv_lora + qk_rope

        def get_sol(
            b: int,
            s: int,
            prefix: int,
            num_heads: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> tuple[float, float, float]:
            """
            SOL estimate for the full DSA context attention block.

            Ops are split into two groups with different throughput/memory:
              - GEMM group (linear projections + absorption BMMs): gemm_quant_mode
              - Attention group (indexer logits + sparse MLA): fmha_quant_mode
            """
            full_s = s + prefix
            tokens = b * s

            # ── Compute (FLOPs) ─────────────────────────────────────────
            proj_out = q_lora + kv_lora + qk_rope + index_head_dim

            # GEMM group — throughput governed by gemm_quant_mode
            # 1. kv_a_proj: [tokens, hidden_size] x [hidden_size, q_lora+kv_lora+qk_rope+index_head_dim]
            # 2. q_b_proj: [tokens, q_lora] x [q_lora, num_heads * qk_head_dim]
            # 3. Indexer wq_b: [tokens, q_lora] x [q_lora, index_n_heads * index_head_dim]
            # 4. Indexer weights_proj: [tokens, hidden_size] x [hidden_size, index_n_heads]
            # 5. o_proj: [tokens, num_heads*v_dim] x [num_heads*v_dim, hidden_size]
            # 6. BMM pre (q_nope absorption): num_heads x [tokens, qk_nope] x [kv_lora, qk_nope]
            # 7. BMM post (V projection): num_heads x [tokens, kv_lora] x [v_dim, kv_lora]
            gemm_group_ops = (
                2 * tokens * hidden_size * proj_out
                + 2 * tokens * q_lora * (num_heads * qk_head_dim)
                + 2 * tokens * q_lora * (index_n_heads * index_head_dim)
                + 2 * tokens * hidden_size * index_n_heads
                + 2 * tokens * (num_heads * v_dim) * hidden_size
                + 2 * num_heads * tokens * qk_nope * kv_lora
                + 2 * num_heads * tokens * kv_lora * v_dim
            )

            # Indexer logits group — always FP8 (hardcoded in both vLLM and TRT-LLM)
            # 8. Indexer FP8 MQA logits: Q[tokens, index_n_heads, head_dim] x K[full_s, head_dim]
            #    TRT-LLM skips logits+topk when kv_len <= topk (skip_indexer optimization).
            #    wq_b and weights_proj GEMMs still run regardless.
            if full_s <= index_topk:
                indexer_logits_ops = 0
            else:
                indexer_logits_ops = 2 * tokens * index_n_heads * index_head_dim * full_s

            # Sparse MLA attention group — throughput governed by fmha_quant_mode
            # 9. Sparse MLA attention: only selected top-k over full KV cache.
            #    QK^T uses attn_head_dim (kv_lora+qk_rope=576), V aggregation uses kv_lora (512).
            effective_kv = min(full_s, index_topk)
            # Exact KV pair count: sum_{i=0..s-1} min(prefix+i+1, topk)
            if full_s <= index_topk:
                # All queries in causal ramp (indexer skipped, full causal attention)
                total_kv_pairs = b * (full_s * (full_s + 1) - prefix * (prefix + 1)) // 2
            elif prefix >= index_topk:
                # All queries saturated at topk
                total_kv_pairs = tokens * index_topk
            else:
                # Mixed: first (topk-prefix) queries ramp, rest saturated
                ramp_pairs = b * (index_topk * (index_topk + 1) - prefix * (prefix + 1)) // 2
                sat_pairs = b * (full_s - index_topk) * index_topk
                total_kv_pairs = ramp_pairs + sat_pairs
            sparse_attn_ops = 2 * num_heads * (attn_head_dim + kv_lora) * total_kv_pairs

            # ── Memory (bytes) ──────────────────────────────────────────
            # GEMM weights — size governed by gemm_quant_mode.memory
            gemm_weight_bytes = (
                hidden_size * proj_out  # kv_a_proj
                + q_lora * num_heads * qk_head_dim  # q_b_proj
                + q_lora * index_n_heads * index_head_dim  # wq_b
                + hidden_size * index_n_heads  # weights_proj
                + num_heads * v_dim * hidden_size  # o_proj
            ) * gemm_quant_mode.value.memory

            # KV cache reads for sparse attention
            kv_cache_bytes = b * num_heads * effective_kv * attn_head_dim * kvcache_quant_mode.value.memory
            # Indexer K cache read (MQA: 1 shared K head, FP8 with per-128 scales).
            # Per-token bytes: head_dim (FP8) + ceil(head_dim/128)*4 (scales).
            indexer_entry_bytes = common.indexer_cache_entry_bytes(index_head_dim)
            indexer_cache_bytes = 0 if full_s <= index_topk else b * full_s * indexer_entry_bytes
            # Q activations read + write
            q_io_bytes = tokens * num_heads * qk_head_dim * fmha_quant_mode.value.memory * 2

            total_mem = gemm_weight_bytes + kv_cache_bytes + indexer_cache_bytes + q_io_bytes

            # ── SOL ─────────────────────────────────────────────────────
            gemm_flops = self._get_quant_tc_flops(gemm_quant_mode)
            indexer_fp8_flops = self._get_quant_tc_flops(common.FMHAQuantMode.fp8)
            attn_flops = self._get_quant_tc_flops(fmha_quant_mode)

            sol_math = (
                gemm_group_ops / gemm_flops + indexer_logits_ops / indexer_fp8_flops + sparse_attn_ops / attn_flops
            ) * 1000
            sol_mem = total_mem / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(
            b: int,
            s: int,
            prefix: int,
            num_heads: int,
            kvcache_quant_mode: common.KVCacheQuantMode,
            fmha_quant_mode: common.FMHAQuantMode,
        ) -> float:
            latency = get_sol(b, s, prefix, num_heads, kvcache_quant_mode, fmha_quant_mode)[0]
            scale_factor = 0.5
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            dsa_module_data = getattr(self, "_context_dsa_module_data", None)
            if dsa_module_data is None:
                raise PerfDataNotAvailableError(
                    f"Context DSA module perf data not loaded for system='{self.system}', "
                    f"backend='{self.backend}', version='{self.version}'."
                )
            dsa_dict = dsa_module_data[fmha_quant_mode][kvcache_quant_mode][gemm_quant_mode][architecture]
            full_s = s + prefix
            result = self._interp_3d(num_heads, full_s, b, dsa_dict, "cubic")
            latency = result["latency"]
            energy = result.get("energy", 0.0)
            if prefix > 0:
                base_sol = get_sol(b, full_s, 0, num_heads, kvcache_quant_mode, fmha_quant_mode)[0]
                target_sol = get_sol(b, s, prefix, num_heads, kvcache_quant_mode, fmha_quant_mode)[0]
                correction = 1.0 if base_sol <= 0 else target_sol / base_sol
                latency *= correction
                energy *= correction
            return PerformanceResult(latency, energy=energy)

        return self._dispatch_with_trace(
            query_fn="query_context_dsa_module",
            database_mode=database_mode,
            get_sol=lambda: get_sol(b, s, prefix, num_heads, kvcache_quant_mode, fmha_quant_mode),
            get_empirical=lambda: get_empirical(b, s, prefix, num_heads, kvcache_quant_mode, fmha_quant_mode),
            get_silicon=_get_silicon,
            trace_inputs={
                "b": b, "s": s, "prefix": prefix, "num_heads": num_heads,
                "full_s": s + prefix,
                "architecture": architecture,
                "hidden_size": hidden_size, "q_lora": q_lora, "kv_lora": kv_lora,
                "qk_nope": qk_nope, "qk_rope": qk_rope, "v_dim": v_dim,
                "index_n_heads": index_n_heads, "index_head_dim": index_head_dim, "index_topk": index_topk,
                "qk_head_dim": qk_head_dim, "attn_head_dim": attn_head_dim,
                "gemm_quant": gemm_quant_mode.name,
                "kvcache_quant": kvcache_quant_mode.name,
                "fmha_quant": fmha_quant_mode.name,
            },
            trace_hw={
                "gemm_tc_flops": self._get_quant_tc_flops(gemm_quant_mode),
                "indexer_fp8_tc_flops": self._get_quant_tc_flops(common.FMHAQuantMode.fp8),
                "attn_tc_flops": self._get_quant_tc_flops(fmha_quant_mode),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "components": "kv_a_proj + q_b_proj + wq_b + weights_proj + o_proj + BMM pre/post + indexer_logits + sparse_MLA",
                "gemm_group_ops":   "sum of (2 * tokens * in * out) over 7 GEMMs (DeepSeek DSA prefill path)",
                "indexer_logits_ops": "0 if full_s<=index_topk else 2 * tokens * index_n_heads * index_head_dim * full_s",
                "total_kv_pairs":   "sum_{i}(min(prefix+i+1, index_topk))  (causal ramp / saturated / mixed)",
                "sparse_attn_ops":  "2 * num_heads * (attn_head_dim + kv_lora) * total_kv_pairs",
                "bytes":            "gemm_weights*gemm.mem + b*num_heads*min(full_s,topk)*attn_head_dim*kvcache.mem + indexer_K_cache + Q_io",
                "sol_math_ms":      "(gemm_ops/gemm_flops + indexer_ops/fp8_flops + sparse_ops/attn_flops) * 1000",
                "sol_mem_ms":       "total_mem / mem_bw * 1000",
                "sol_time_ms":      "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms":     "sol_time_ms / 0.5",
                "silicon_ms":       "table_lookup(num_heads, full_s, b) * (target_sol/base_sol)  when prefix>0",
            },
            empirical_scale=0.5,
            error_msg=(
                f"Failed to query context DSA module for b={b}, s={s}, prefix={prefix}, "
                f"num_heads={num_heads}, index_n_heads={index_n_heads}, "
                f"index_head_dim={index_head_dim}, index_topk={index_topk}, "
                f"kvcache_quant_mode={kvcache_quant_mode}, fmha_quant_mode={fmha_quant_mode}"
            ),
        )

    @functools.lru_cache(maxsize=32768)
    def query_generation_dsa_module(
        self,
        b: int,
        s: int,
        num_heads: int,
        kv_cache_dtype: common.KVCacheQuantMode,
        gemm_quant_mode: common.GEMMQuantMode = common.GEMMQuantMode.float16,
        database_mode: common.DatabaseMode | None = None,
        *,
        architecture: str = DEFAULT_DSA_ARCHITECTURE,
        index_n_heads: int | None = None,
        index_head_dim: int | None = None,
        index_topk: int | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """
        Query generation DSA module-level latency and energy.

        Args:
            b: Batch size (each generating 1 token)
            s: KV cache length
            num_heads: Number of attention heads (local, after TP split)
            kv_cache_dtype: KV cache quantization mode
            database_mode: Database mode (SILICON, EMPIRICAL, SOL, HYBRID)
            index_n_heads: Number of heads in the indexer
            index_head_dim: Head dim in the indexer
            index_topk: Top-k selected by the indexer
        """
        dims = DSA_MODEL_DIMS.get(architecture, DSA_MODEL_DIMS[DEFAULT_DSA_ARCHITECTURE])
        hidden_size = dims["hidden_size"]
        q_lora = dims["q_lora_rank"]
        kv_lora = dims["kv_lora_rank"]
        qk_nope = dims["qk_nope_head_dim"]
        qk_rope = dims["qk_rope_head_dim"]
        v_dim = dims["v_head_dim"]
        if index_n_heads is None:
            index_n_heads = dims["index_n_heads"]
        if index_head_dim is None:
            index_head_dim = dims["index_head_dim"]
        if index_topk is None:
            index_topk = dims["index_topk"]
        qk_head_dim = qk_nope + qk_rope
        attn_head_dim = kv_lora + qk_rope

        def get_sol(
            b: int, s: int, num_heads: int, kv_cache_dtype: common.KVCacheQuantMode
        ) -> tuple[float, float, float]:
            """SOL estimate for generation DSA module (1 token per request).

            Ops split into GEMM group (gemm_quant_mode) and attention group
            (fmha derived from kv_cache_dtype).
            """
            fmha_mode = common.FMHAQuantMode.float16

            tokens = b
            proj_out = q_lora + kv_lora + qk_rope + index_head_dim
            effective_kv = min(s, index_topk)

            # ── GEMM group — throughput governed by gemm_quant_mode ─────
            # 1. kv_a_proj: [tokens, hidden_size] x [hidden_size, q_lora+kv_lora+qk_rope+index_head_dim]
            # 2. q_b_proj: [tokens, q_lora] x [q_lora, num_heads * qk_head_dim]
            # 3. Indexer wq_b: [tokens, q_lora] x [q_lora, index_n_heads * index_head_dim]
            # 4. Indexer weights_proj: [tokens, hidden_size] x [hidden_size, index_n_heads]
            # 5. o_proj: [tokens, num_heads*v_dim] x [num_heads*v_dim, hidden_size]
            # 6. BMM pre (q_nope absorption) + BMM post (V projection)
            gemm_group_ops = (
                2 * tokens * hidden_size * proj_out
                + 2 * tokens * q_lora * num_heads * qk_head_dim
                + 2 * tokens * q_lora * index_n_heads * index_head_dim
                + 2 * tokens * hidden_size * index_n_heads
                + 2 * tokens * num_heads * v_dim * hidden_size
                + 2 * num_heads * tokens * qk_nope * kv_lora
                + 2 * num_heads * tokens * kv_lora * v_dim
            )

            # Indexer logits — always FP8 (hardcoded in both vLLM and TRT-LLM)
            # 7. Indexer: paged FP8 MQA logits over full KV cache
            indexer_logits_ops = 2 * tokens * index_n_heads * index_head_dim * s

            # Sparse MLA attention — throughput governed by fmha_mode
            # 8. Sparse attention: only top-k tokens
            #    QK^T uses attn_head_dim (kv_lora+qk_rope=576), V aggregation uses kv_lora (512)
            sparse_attn_ops = 2 * tokens * num_heads * (attn_head_dim + kv_lora) * effective_kv

            # ── Memory (bytes) ──────────────────────────────────────────
            # GEMM weights (read once) — size governed by gemm_quant_mode.memory
            gemm_weight_bytes = (
                hidden_size * proj_out  # kv_a_proj
                + q_lora * num_heads * qk_head_dim  # q_b_proj
                + q_lora * index_n_heads * index_head_dim  # wq_b
                + hidden_size * index_n_heads  # weights_proj
                + num_heads * v_dim * hidden_size  # o_proj
            ) * gemm_quant_mode.value.memory
            # Indexer K cache read: full s (paged, MQA 1 head, FP8 with per-128 scales)
            indexer_entry_bytes = common.indexer_cache_entry_bytes(index_head_dim)
            indexer_cache_bytes = b * s * indexer_entry_bytes
            # MLA KV cache read: only top-k tokens
            kv_cache_bytes = b * effective_kv * attn_head_dim * kv_cache_dtype.value.memory
            total_mem = gemm_weight_bytes + indexer_cache_bytes + kv_cache_bytes

            # ── SOL ─────────────────────────────────────────────────────
            gemm_flops = self._get_quant_tc_flops(gemm_quant_mode)
            indexer_fp8_flops = self._get_quant_tc_flops(common.FMHAQuantMode.fp8)
            attn_flops = self._get_quant_tc_flops(fmha_mode)

            sol_math = (
                gemm_group_ops / gemm_flops + indexer_logits_ops / indexer_fp8_flops + sparse_attn_ops / attn_flops
            ) * 1000
            sol_mem = total_mem / self.system_spec["gpu"]["mem_bw"] * 1000
            sol_time = max(sol_math, sol_mem)
            return sol_time, sol_math, sol_mem

        def get_empirical(b: int, s: int, num_heads: int, kv_cache_dtype: common.KVCacheQuantMode) -> float:
            latency = get_sol(b, s, num_heads, kv_cache_dtype)[0]
            scale_factor = 0.5
            return latency / scale_factor

        if database_mode is None:
            database_mode = self._default_database_mode

        def _get_silicon():
            dsa_module_data = getattr(self, "_generation_dsa_module_data", None)
            if dsa_module_data is None:
                raise PerfDataNotAvailableError(
                    f"Generation DSA module perf data not loaded for system='{self.system}', "
                    f"backend='{self.backend}', version='{self.version}'."
                )
            dsa_dict = dsa_module_data[kv_cache_dtype][gemm_quant_mode][architecture]
            result = self._interp_3d(num_heads, b, s, dsa_dict, "cubic")
            latency = result["latency"]
            energy = result.get("energy", 0.0)
            return PerformanceResult(latency, energy=energy)

        return self._dispatch_with_trace(
            query_fn="query_generation_dsa_module",
            database_mode=database_mode,
            get_sol=lambda: get_sol(b, s, num_heads, kv_cache_dtype),
            get_empirical=lambda: get_empirical(b, s, num_heads, kv_cache_dtype),
            get_silicon=_get_silicon,
            trace_inputs={
                "b": b, "s": s, "num_heads": num_heads,
                "architecture": architecture,
                "hidden_size": hidden_size, "q_lora": q_lora, "kv_lora": kv_lora,
                "qk_nope": qk_nope, "qk_rope": qk_rope, "v_dim": v_dim,
                "index_n_heads": index_n_heads, "index_head_dim": index_head_dim, "index_topk": index_topk,
                "gemm_quant": gemm_quant_mode.name,
                "kv_cache_dtype": kv_cache_dtype.name,
            },
            trace_hw={
                "gemm_tc_flops": self._get_quant_tc_flops(gemm_quant_mode),
                "indexer_fp8_tc_flops": self._get_quant_tc_flops(common.FMHAQuantMode.fp8),
                "attn_tc_flops": self._get_quant_tc_flops(common.FMHAQuantMode.float16),
                "mem_bw": self.system_spec["gpu"]["mem_bw"],
            },
            trace_formula={
                "components":       "GEMM projections + indexer (full s MQA) + sparse MLA over top-k tokens (DSA decode path)",
                "gemm_group_ops":   "sum of (2 * b * in * out) over 7 GEMMs (DSA decode: tokens=b)",
                "indexer_logits_ops": "2 * b * index_n_heads * index_head_dim * s   (full KV scan)",
                "sparse_attn_ops":  "2 * b * num_heads * (attn_head_dim + kv_lora) * min(s, index_topk)",
                "bytes":            "gemm_weights + indexer_K_cache (full s) + MLA_KV (top-k only)",
                "sol_math_ms":      "(gemm_ops/gemm_flops + indexer_ops/fp8_flops + sparse_ops/fp16_flops) * 1000",
                "sol_mem_ms":       "total_mem / mem_bw * 1000",
                "sol_time_ms":      "max(sol_math_ms, sol_mem_ms)",
                "empirical_ms":     "sol_time_ms / 0.5",
                "silicon_ms":       "table_lookup(num_heads, b, s)  (3D cubic)",
            },
            empirical_scale=0.5,
            error_msg=(
                f"Failed to query generation DSA module for b={b}, s={s}, num_heads={num_heads}, "
                f"index_n_heads={index_n_heads}, index_head_dim={index_head_dim}, "
                f"index_topk={index_topk}, kv_cache_dtype={kv_cache_dtype}"
            ),
        )

    @staticmethod
    def _causal_limited_pairs(batch_size: int, query_len: int, prefix: int, limit: int) -> int:
        """Return sum over queries of min(prefix + query_index + 1, limit), times batch."""
        if limit <= 0 or query_len <= 0:
            return 0
        full_s = prefix + query_len
        if prefix >= limit:
            return batch_size * query_len * limit
        if full_s <= limit:
            return batch_size * (full_s * (full_s + 1) - prefix * (prefix + 1)) // 2
        ramp = batch_size * (limit * (limit + 1) - prefix * (prefix + 1)) // 2
        saturated = batch_size * (full_s - limit) * limit
        return ramp + saturated

    @staticmethod
    def _sum_floor_upto(n: int, divisor: int) -> int:
        """Return sum_{i=0..n} floor(i / divisor)."""
        if n < 0:
            return 0
        q, r = divmod(n, divisor)
        return divisor * q * (q - 1) // 2 + q * (r + 1)

    @classmethod
    def _compressed_context_pairs(cls, batch_size: int, query_len: int, prefix: int, ratio: int, limit: int) -> int:
        if ratio <= 0 or query_len <= 0 or limit <= 0:
            return 0
        start = prefix + 1
        end = prefix + query_len
        saturation_start = limit * ratio
        if end < saturation_start:
            total = cls._sum_floor_upto(end, ratio) - cls._sum_floor_upto(start - 1, ratio)
        elif start >= saturation_start:
            total = query_len * limit
        else:
            ramp = cls._sum_floor_upto(saturation_start - 1, ratio) - cls._sum_floor_upto(start - 1, ratio)
            total = ramp + (end - saturation_start + 1) * limit
        return batch_size * total

    @functools.lru_cache(maxsize=32768)
    def query_mhc_module(
        self,
        num_tokens: int,
        hidden_size: int,
        hc_mult: int,
        sinkhorn_iters: int,
        op: str,
        quant_mode: common.GEMMQuantMode = common.GEMMQuantMode.bfloat16,
        database_mode: common.DatabaseMode | None = None,
    ) -> PerformanceResult | tuple[float, float, float]:
        """Query DeepSeek-V4 mHC pre/post latency.

        The SOL estimate models the combined attention-site and FFN-site mHC work
        inside one decoder layer, matching the collector's module boundary.
        """
        sites = 2
        hc_dim = hc_mult * hidden_size
        mix_hc = (2 + hc_mult) * hc_mult

        def get_sol() -> tuple[float, float, float]:
            pre_ops = sites * (
                2 * num_tokens * hc_dim * mix_hc
                + num_tokens * hc_dim * 3
                + num_tokens * (hc_mult * hc_mult + 2 * hc_mult) * sinkhorn_iters
                + 2 * num_tokens * hc_mult * hidden_size
            )
            post_ops = sites * (
                2 * num_tokens * hc_mult * hc_mult * hidden_size + 2 * num_tokens * hc_mult * hidden_size
            )
            if op == "pre":
                ops = pre_ops
            elif op == "post":
                ops = post_ops
            elif op == "both":
                ops = pre_ops + post_ops
            else:
                raise ValueError(f"Unsupported DeepSeek-V4 mHC op: {op}")

            param_bytes = sites * (mix_hc * hc_dim + mix_hc + 3) * quant_mode.value.memory
            activation_bytes = sites * num_tokens * hc_dim * quant_mode.value.memory * (3 if op == "both" else 2)
            if op in {"pre", "both"}:
                activation_bytes += sites * num_tokens * (2 * hc_mult + hc_mult * hc_mult) * 4
            sol_math = ops / self._get_quant_tc_flops(quant_mode) * 1000
            sol_mem = (param_bytes + activation_bytes) / self.system_spec["gpu"]["mem_bw"] * 1000
            return max(sol_math, sol_mem), sol_math, sol_mem

        def get_empirical() -> float:
            return get_sol()[0] / 0.55

        if database_mode is None:
            database_mode = self._default_database_mode
        if database_mode == common.DatabaseMode.SOL:
            return PerformanceResult(get_sol()[0], energy=0.0)
        if database_mode == common.DatabaseMode.SOL_FULL:
            return get_sol()
        if database_mode == common.DatabaseMode.EMPIRICAL:
            return PerformanceResult(get_empirical(), energy=0.0)

        def get_silicon():
            mhc_data = getattr(self, "_mhc_module_data", None)
            if not mhc_data:
                raise PerfDataNotAvailableError(
                    f"DeepSeek-V4 mHC module data not loaded for system='{self.system}', "
                    f"backend='{self.backend}', version='{self.version}'."
                )

            def _lookup_single(op_name: str) -> PerformanceResult:
                # Validate bucket presence before chained indexing; mhc_data is
                # a nested defaultdict, so `mhc_data[op][hc_mult][hidden_size]`
                # would silently materialize empty dicts and then fall through
                # to _nearest_1d_point_helper with an empty key list, surfacing
                # as an opaque AssertionError instead of a structured
                # PerfDataNotAvailableError.
                if (
                    op_name not in mhc_data
                    or hc_mult not in mhc_data[op_name]
                    or hidden_size not in mhc_data[op_name][hc_mult]
                    or not mhc_data[op_name][hc_mult][hidden_size]
                ):
                    raise PerfDataNotAvailableError(
                        f"No mHC silicon data for op='{op_name}', hc_mult={hc_mult}, hidden_size={hidden_size}."
                    )
                mhc_dict = mhc_data[op_name][hc_mult][hidden_size]
                left, right = self._nearest_1d_point_helper(num_tokens, list(mhc_dict.keys()), inner_only=False)
                result = self._interp_1d([left, right], [mhc_dict[left], mhc_dict[right]], num_tokens)
                latency = result["latency"] if isinstance(result, dict) else result
                energy = result.get("energy", 0.0) if isinstance(result, dict) else 0.0
                return PerformanceResult(latency, energy=energy)

            # Silicon tables only store "pre" and "post" rows. For op=="both"
            # (still a supported input in operations.DeepSeekV4MHCModule),
            # aggregate the two silicon look-ups so callers don't need to know
            # about the storage layout.
            if op == "both":
                pre_result = _lookup_single("pre")
                post_result = _lookup_single("post")
                return PerformanceResult(
                    float(pre_result) + float(post_result),
                    energy=pre_result.energy + post_result.energy,
                )

            return _lookup_single(op)

        return self._query_silicon_or_hybrid(
            get_silicon=get_silicon,
            get_empirical=get_empirical,
            database_mode=database_mode,
            error_msg=(
                f"Failed to query DeepSeek-V4 mHC module for {num_tokens=}, {hidden_size=}, "
                f"{hc_mult=}, {sinkhorn_iters=}, {op=}"
            ),
        )

    def _lookup_dsv4_flash_sparse_kernel(
        self,
        kernel: str,
        bs: int,
        isl: int,
        past_kv: int,
        tp_size: int,
        architecture: str = "DeepseekV4ForCausalLM",
    ) -> Optional[float]:
        """Look up a sparse-kernel latency at (kernel, bs, isl, past_kv, tp).

        Strategy:
          1. Exact (bs, isl, past_kv, tp) hit  → return latency
          2. (bs, isl) miss but past_kv hit    → 2D interp on (isl, bs)
          3. past_kv miss                       → linear interp along past_kv,
             with (isl, bs) interpolated at each bracketing past_kv
        Returns None if the kernel CSV is not loaded.
        """
        all_data = getattr(self, "_dsv4_flash_sparse_kernel_data", None)
        if all_data is None or kernel not in all_data:
            return None
        loaded = all_data[kernel]
        if loaded is None or loaded.data is None:
            return None
        per_arch = loaded.data
        if architecture not in per_arch:
            return None
        per_tp = per_arch[architecture]
        if tp_size in per_tp:
            per_tp_dict = per_tp[tp_size]
        elif 1 in per_tp:
            # paged_mqa_logits is collected at tp=1 only — kernel work itself
            # is TP-independent so we fall back when caller asks for tp>1.
            per_tp_dict = per_tp[1]
        else:
            return None
        if not per_tp_dict:
            return None

        def _at_past(past_val):
            if past_val not in per_tp_dict:
                return None
            isl_dict = per_tp_dict[past_val]
            if isl in isl_dict and bs in isl_dict[isl]:
                return isl_dict[isl][bs]["latency"]
            try:
                return self._interp_2d_linear(isl, bs, isl_dict)["latency"]
            except Exception:
                return None

        direct = _at_past(past_kv)
        if direct is not None:
            return direct

        past_keys = sorted(per_tp_dict.keys())
        if not past_keys:
            return None
        if past_kv <= past_keys[0]:
            return _at_past(past_keys[0])
        if past_kv >= past_keys[-1]:
            return _at_past(past_keys[-1])
        for i in range(len(past_keys) - 1):
            lo, hi = past_keys[i], past_keys[i + 1]
            if lo <= past_kv <= hi:
                lat_lo = _at_past(lo)
                lat_hi = _at_past(hi)
                if lat_lo is None or lat_hi is None:
                    return None
                t = (past_kv - lo) / max(1, hi - lo)
                return lat_lo + t * (lat_hi - lat_lo)
        return None

    def _deepseek_v4_attention_sol(
        self,
        *,
        is_context: bool,
        b: int,
        s: int,
        prefix: int,
        num_heads: int,
        hidden_size: int,
        q_lora_rank: int,
        o_lora_rank: int,
        head_dim: int,
        rope_head_dim: int,
        index_n_heads: int,
        index_head_dim: int,
        index_topk: int,
        window_size: int,
        compress_ratio: int,
        o_groups: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        fmha_quant_mode: common.FMHAQuantMode,
        gemm_quant_mode: common.GEMMQuantMode,
    ) -> tuple[float, float, float]:
        tokens = b * s if is_context else b
        kv_len = prefix + s if is_context else max(0, s - 1)
        local_groups = max(1, o_groups)

        gemm_projection_ops = (
            2 * tokens * hidden_size * q_lora_rank
            + 2 * tokens * q_lora_rank * num_heads * head_dim
            + 2 * tokens * hidden_size * head_dim
            + 2 * tokens * local_groups * o_lora_rank * hidden_size
        )
        output_absorption_ops = 2 * tokens * num_heads * head_dim * o_lora_rank

        compressor_mult = 2 if compress_ratio == 4 else 1
        compressor_ops = 0.0
        if compress_ratio:
            compressor_ops = 4 * tokens * hidden_size * compressor_mult * head_dim
            compressor_ops += 2 * tokens * compressor_mult * head_dim
            if compress_ratio == 4:
                indexer_compressor_mult = 2
                compressor_ops += 4 * tokens * hidden_size * indexer_compressor_mult * index_head_dim
                compressor_ops += 2 * tokens * indexer_compressor_mult * index_head_dim

        if is_context:
            window_pairs = self._causal_limited_pairs(b, s, prefix, window_size)
            if compress_ratio:
                compressed_limit = index_topk if compress_ratio == 4 else max(0, kv_len // compress_ratio)
                compressed_pairs = self._compressed_context_pairs(b, s, prefix, compress_ratio, compressed_limit)
            else:
                compressed_pairs = 0
        else:
            window_pairs = b * min(kv_len, window_size)
            if compress_ratio:
                compressed_limit = index_topk if compress_ratio == 4 else max(0, kv_len // compress_ratio)
                compressed_pairs = b * min(kv_len // compress_ratio, compressed_limit)
            else:
                compressed_pairs = 0

        attention_pairs = window_pairs + compressed_pairs
        attention_ops = 4 * num_heads * head_dim * attention_pairs

        indexer_ops = 0.0
        indexer_bfloat16_ops = 0.0
        indexer_cache_bytes = 0.0
        if compress_ratio == 4:
            compressed_len = kv_len // compress_ratio
            if is_context:
                indexer_query_tokens = b * s
            else:
                indexer_query_tokens = b
            indexer_pairs = indexer_query_tokens * compressed_len
            indexer_ops = (
                2 * indexer_query_tokens * q_lora_rank * index_n_heads * index_head_dim
                + 2 * indexer_pairs * index_n_heads * index_head_dim
            )
            indexer_bfloat16_ops = 2 * indexer_query_tokens * hidden_size * index_n_heads
            indexer_cache_bytes = b * compressed_len * common.deepseek_v4_indexer_cache_entry_bytes(index_head_dim)

        gemm_weight_bytes = (
            hidden_size * q_lora_rank
            + q_lora_rank * num_heads * head_dim
            + hidden_size * head_dim
            + local_groups * o_lora_rank * hidden_size
        ) * gemm_quant_mode.value.memory
        bfloat16_weight_bytes = num_heads * head_dim * o_lora_rank * common.GEMMQuantMode.bfloat16.value.memory
        if compress_ratio:
            gemm_weight_bytes += 2 * hidden_size * compressor_mult * head_dim * gemm_quant_mode.value.memory
        if compress_ratio == 4:
            gemm_weight_bytes += q_lora_rank * index_n_heads * index_head_dim * gemm_quant_mode.value.memory
            bfloat16_weight_bytes += hidden_size * index_n_heads * common.GEMMQuantMode.bfloat16.value.memory

        activation_bytes = (
            tokens
            * (hidden_size + q_lora_rank + num_heads * head_dim + head_dim + local_groups * o_lora_rank)
            * gemm_quant_mode.value.memory
        )
        kv_cache_bytes = attention_pairs * num_heads * head_dim * kvcache_quant_mode.value.memory
        rope_bytes = tokens * num_heads * rope_head_dim * fmha_quant_mode.value.memory

        sol_math = (
            (gemm_projection_ops + compressor_ops) / self._get_quant_tc_flops(gemm_quant_mode)
            + (output_absorption_ops + indexer_bfloat16_ops) / self._get_quant_tc_flops(common.GEMMQuantMode.bfloat16)
            + indexer_ops / self._get_quant_tc_flops(common.GEMMQuantMode.fp8)
            + attention_ops / self._get_quant_tc_flops(fmha_quant_mode)
        ) * 1000
        sol_mem = (
            (
                gemm_weight_bytes
                + bfloat16_weight_bytes
                + activation_bytes
                + kv_cache_bytes
                + indexer_cache_bytes
                + rope_bytes
            )
            / self.system_spec["gpu"]["mem_bw"]
            * 1000
        )
        return max(sol_math, sol_mem), sol_math, sol_mem

    @functools.lru_cache(maxsize=32768)
    def query_context_deepseek_v4_attention_module(
        self,
        b: int,
        s: int,
        num_heads: int,
        hidden_size: int,
        q_lora_rank: int,
        o_lora_rank: int,
        head_dim: int,
        rope_head_dim: int,
        index_n_heads: int,
        index_head_dim: int,
        index_topk: int,
        window_size: int,
        compress_ratio: int,
        o_groups: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        fmha_quant_mode: common.FMHAQuantMode,
        gemm_quant_mode: common.GEMMQuantMode = common.GEMMQuantMode.bfloat16,
        database_mode: common.DatabaseMode | None = None,
        *,
        prefix: int = 0,
        architecture: str = "DeepseekV4ForCausalLM",
    ) -> PerformanceResult | tuple[float, float, float]:
        def get_sol() -> tuple[float, float, float]:
            return self._deepseek_v4_attention_sol(
                is_context=True,
                b=b,
                s=s,
                prefix=prefix,
                num_heads=num_heads,
                hidden_size=hidden_size,
                q_lora_rank=q_lora_rank,
                o_lora_rank=o_lora_rank,
                head_dim=head_dim,
                rope_head_dim=rope_head_dim,
                index_n_heads=index_n_heads,
                index_head_dim=index_head_dim,
                index_topk=index_topk,
                window_size=window_size,
                compress_ratio=compress_ratio,
                o_groups=o_groups,
                kvcache_quant_mode=kvcache_quant_mode,
                fmha_quant_mode=fmha_quant_mode,
                gemm_quant_mode=gemm_quant_mode,
            )

        def get_empirical() -> float:
            return get_sol()[0] / 0.55

        if database_mode is None:
            database_mode = self._default_database_mode
        if database_mode == common.DatabaseMode.SOL:
            return PerformanceResult(get_sol()[0], energy=0.0)
        if database_mode == common.DatabaseMode.SOL_FULL:
            return get_sol()
        if database_mode == common.DatabaseMode.EMPIRICAL:
            return PerformanceResult(get_empirical(), energy=0.0)

        def get_silicon():
            data = getattr(self, "_context_deepseek_v4_attention_module_data", None)
            if not data:
                raise PerfDataNotAvailableError(
                    f"DeepSeek-V4 context attention module data not loaded for system='{self.system}', "
                    f"backend='{self.backend}', version='{self.version}'."
                )
            deepseek_v4_dict = data[fmha_quant_mode][kvcache_quant_mode][gemm_quant_mode][architecture][compress_ratio]
            # V4-Flash special-case: data is keyed by ``tp_size`` (sglang
            # never splits attention heads, so the "post-TP local_heads"
            # value the model layer passes here is just a label — recover
            # the actual tp_size for the lookup).  Other architectures are
            # unaffected; this branch only fires for DeepseekV4ForCausalLM.
            head_axis = (
                _dsv4_flash_tp_from_num_heads(num_heads) if architecture == "DeepseekV4ForCausalLM" else num_heads
            )

            # Pick correction strategy up-front because it changes the lookup
            # point: kernel-Δ uses chunk-0 baseline at (b, s); SOL ratio uses
            # chunk-1 baseline at (b, s+prefix).
            kernel = {4: "paged_mqa_logits", 128: "hca_attn"}.get(compress_ratio) if prefix > 0 else None
            t_with = t_without = None
            if kernel is not None:
                # Use the recovered tp_size for sparse-kernel lookup.
                # paged_mqa_logits is collected only at tp=1 (kernel is replicated)
                # — ``_lookup_dsv4_flash_sparse_kernel`` falls back to tp=1 when
                # the requested tp isn't present, so passing ``head_axis`` works
                # for both kernels.
                t_with = self._lookup_dsv4_flash_sparse_kernel(
                    kernel=kernel,
                    bs=b,
                    isl=s,
                    past_kv=prefix,
                    tp_size=head_axis,
                    architecture=architecture,
                )
                t_without = self._lookup_dsv4_flash_sparse_kernel(
                    kernel=kernel,
                    bs=b,
                    isl=s,
                    past_kv=0,
                    tp_size=head_axis,
                    architecture=architecture,
                )
            use_kernel_delta = t_with is not None and t_without is not None
            lookup_s = s if use_kernel_delta else s + prefix

            result = None
            if compress_ratio == 4:
                raw_data = getattr(self, "_raw_context_deepseek_v4_attention_module_data", None)
                raw_dict = None
                if raw_data is not None and getattr(raw_data, "loaded", True):
                    try:
                        raw_dict = raw_data[fmha_quant_mode][kvcache_quant_mode][gemm_quant_mode][architecture][
                            compress_ratio
                        ]
                    except KeyError:
                        raw_dict = None
                result = self._interp_context_topk_piecewise_from_raw(
                    head_axis, lookup_s, b, raw_dict, index_topk * compress_ratio
                )
            if result is None:
                # V4-Flash uses a robust lookup (exact → cubic → linear) to
                # avoid qhull crashes on the caps-driven flat b axis.  Generic
                # ``_interp_3d`` is left untouched for other architectures.
                result = (
                    _dsv4_flash_robust_3d_lookup(self, deepseek_v4_dict, head_axis, lookup_s, b)
                    if architecture == "DeepseekV4ForCausalLM"
                    else self._interp_3d(head_axis, lookup_s, b, deepseek_v4_dict, "cubic")
                )
            latency = result["latency"]
            energy = result.get("energy", 0.0)

            if prefix > 0:
                if use_kernel_delta:
                    # Kernel-Δ correction (preferred when sparse data loaded).
                    # CSA: paged_mqa_logits bench Δ + topk_512 IO formula Δ.
                    # HCA: hca_attn bench Δ.
                    latency += t_with - t_without
                    if compress_ratio == 4:
                        # topk_512 IO formula: Δ_bytes = M*past_kv (fp32 scan),
                        # eff≈0.1 (radix bucket atomics dominate).  Empirically
                        # within 8% of real on H20.
                        M = b * s  # noqa: N806
                        mem_bw = self.system_spec["gpu"]["mem_bw"]
                        latency += M * prefix / (mem_bw * 0.1) * 1000.0
                else:
                    # SOL ratio scaling (fallback when sparse data unavailable).
                    base_sol = self._deepseek_v4_attention_sol(
                        is_context=True,
                        b=b,
                        s=s + prefix,
                        prefix=0,
                        num_heads=num_heads,
                        hidden_size=hidden_size,
                        q_lora_rank=q_lora_rank,
                        o_lora_rank=o_lora_rank,
                        head_dim=head_dim,
                        rope_head_dim=rope_head_dim,
                        index_n_heads=index_n_heads,
                        index_head_dim=index_head_dim,
                        index_topk=index_topk,
                        window_size=window_size,
                        compress_ratio=compress_ratio,
                        o_groups=o_groups,
                        kvcache_quant_mode=kvcache_quant_mode,
                        fmha_quant_mode=fmha_quant_mode,
                        gemm_quant_mode=gemm_quant_mode,
                    )[0]
                    target_sol = get_sol()[0]
                    correction = 1.0 if base_sol <= 0 else target_sol / base_sol
                    latency *= correction
                    energy *= correction
            return PerformanceResult(latency, energy=energy)

        return self._query_silicon_or_hybrid(
            get_silicon=get_silicon,
            get_empirical=get_empirical,
            database_mode=database_mode,
            error_msg=(
                f"Failed to query DeepSeek-V4 context attention module for {b=}, {s=}, {prefix=}, "
                f"{num_heads=}, {compress_ratio=}, {architecture=}"
            ),
        )

    @functools.lru_cache(maxsize=32768)
    def query_generation_deepseek_v4_attention_module(
        self,
        b: int,
        s: int,
        num_heads: int,
        hidden_size: int,
        q_lora_rank: int,
        o_lora_rank: int,
        head_dim: int,
        rope_head_dim: int,
        index_n_heads: int,
        index_head_dim: int,
        index_topk: int,
        window_size: int,
        compress_ratio: int,
        o_groups: int,
        kvcache_quant_mode: common.KVCacheQuantMode,
        fmha_quant_mode: common.FMHAQuantMode,
        gemm_quant_mode: common.GEMMQuantMode = common.GEMMQuantMode.bfloat16,
        database_mode: common.DatabaseMode | None = None,
        *,
        architecture: str = "DeepseekV4ForCausalLM",
    ) -> PerformanceResult | tuple[float, float, float]:
        def get_sol() -> tuple[float, float, float]:
            return self._deepseek_v4_attention_sol(
                is_context=False,
                b=b,
                s=s,
                prefix=0,
                num_heads=num_heads,
                hidden_size=hidden_size,
                q_lora_rank=q_lora_rank,
                o_lora_rank=o_lora_rank,
                head_dim=head_dim,
                rope_head_dim=rope_head_dim,
                index_n_heads=index_n_heads,
                index_head_dim=index_head_dim,
                index_topk=index_topk,
                window_size=window_size,
                compress_ratio=compress_ratio,
                o_groups=o_groups,
                kvcache_quant_mode=kvcache_quant_mode,
                fmha_quant_mode=fmha_quant_mode,
                gemm_quant_mode=gemm_quant_mode,
            )

        def get_empirical() -> float:
            return get_sol()[0] / 0.6

        if database_mode is None:
            database_mode = self._default_database_mode
        if database_mode == common.DatabaseMode.SOL:
            return PerformanceResult(get_sol()[0], energy=0.0)
        if database_mode == common.DatabaseMode.SOL_FULL:
            return get_sol()
        if database_mode == common.DatabaseMode.EMPIRICAL:
            return PerformanceResult(get_empirical(), energy=0.0)

        def get_silicon():
            data = getattr(self, "_generation_deepseek_v4_attention_module_data", None)
            if not data:
                raise PerfDataNotAvailableError(
                    f"DeepSeek-V4 generation attention module data not loaded for system='{self.system}', "
                    f"backend='{self.backend}', version='{self.version}'."
                )
            deepseek_v4_dict = data[kvcache_quant_mode][gemm_quant_mode][architecture][compress_ratio]
            # V4-Flash special-case: data keyed by ``tp_size`` (heads aren't
            # actually sharded — see note at top of file).
            head_axis = (
                _dsv4_flash_tp_from_num_heads(num_heads) if architecture == "DeepseekV4ForCausalLM" else num_heads
            )
            # V4-Flash robust lookup (exact → cubic → linear) — see helper
            # docstring; generic ``_interp_3d`` left untouched for others.
            result = (
                _dsv4_flash_robust_3d_lookup(self, deepseek_v4_dict, head_axis, b, s)
                if architecture == "DeepseekV4ForCausalLM"
                else self._interp_3d(head_axis, b, s, deepseek_v4_dict, "cubic")
            )
            latency = result["latency"]
            energy = result.get("energy", 0.0)
            return PerformanceResult(latency, energy=energy)

        return self._query_silicon_or_hybrid(
            get_silicon=get_silicon,
            get_empirical=get_empirical,
            database_mode=database_mode,
            error_msg=(
                f"Failed to query DeepSeek-V4 generation attention module for {b=}, {s=}, "
                f"{num_heads=}, {compress_ratio=}, {architecture=}"
            ),
        )


if __name__ == "__main__":
    database_dict = get_all_databases()
