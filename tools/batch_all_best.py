#!/usr/bin/env python3
"""
batch_all_best.py - 按 extracted_configs.json 中的配置一对一执行仿真（独立单文件版）

与 batch_all_2.py（做笛卡尔积参数扫描）不同，本脚本严格按照
results/extracted_configs.json 中每一条显式配置执行一次仿真，
不做任何额外的参数组合扩展，从而精确复现紧凑汇总表里的实验点。

本文件已合并了原 tools/batch_all_2.py 中的命令构造、子进程执行、
结果解析、Excel/缓存写入等逻辑，不再依赖 tools.batch_all_2 或
tools.run_from_reports，可独立运行。

默认行为：
  1. 读取 results/extracted_configs.json
  2. 按 db_mode (SOL / EMPIRICAL) 分成两组
  3. 分别并发执行仿真
  4. 输出：
     - results/batch_sol_best.xlsx
     - results/batch_empirical_best.xlsx

用法：
    python3 tools/batch_all_best.py                                   # 跑全部（两种 db_mode）
    python3 tools/batch_all_best.py --config path/to/configs.json     # 指定配置路径
    python3 tools/batch_all_best.py --db-mode sol                     # 只跑 SOL
    python3 tools/batch_all_best.py --dry-run                         # 打印全部命令
    python3 tools/batch_all_best.py --resume                          # 断点续跑

每条任务最终会以子进程形式执行以下命令（由 build_decode_cmd / build_prefill_cmd 生成）：

    # decode 任务（build_decode_cmd）
    python3 -m tools.decode_breakdown.analyze \
        --system <gpu> \
        --model <model_path> \
        --tp <tp> --dp <dp> --ep <ep> \
        --quant <quant> \
        --db-mode <sol|empirical> \
        --isl <isl> --osl 200 \
        --batch-size <bs> \
        --wordy \
        --json <json_path>

    # prefill 任务（build_prefill_cmd）
    python3 -m tools.prefill_breakdown.analyze \
        --system <gpu> \
        --model <model_path> \
        --tp <tp> --dp <dp> --ep <ep> \
        --quant <quant> \
        --db-mode <sol|empirical> \
        --isl <isl> \
        --batch-size <bs> \
        --wordy \
        --json <json_path>

具体示例（可直接复制执行）：

    python3 -m tools.decode_breakdown.analyze \
        --system h200_sxm --model deepseek-ai/DeepSeek-V3 \
        --tp 1 --dp 8 --ep 8 --quant fp8 --db-mode sol \
        --isl 4096 --osl 200 --batch-size 64 --wordy \
        --json /tmp/decode_run.json

    python3 -m tools.prefill_breakdown.analyze \
        --system gb200 --model Qwen/Qwen3.5-397B-A17B \
        --tp 1 --dp 64 --ep 64 --quant fp8 --db-mode empirical \
        --isl 8192 --batch-size 16 --wordy \
        --json /tmp/prefill_run.json
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

# ──────────────────── 全局常量 ────────────────────
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"
CONFIG_FILE = RESULTS_DIR / "extracted_configs.json"

# decode 阶段固定 OSL
DECODE_OSL = 200

# 模型路径 → 短名（用于 Excel 的 model_name 列与 task_key 可读性）
MODEL_PATH_TO_NAME = {
    "deepseek-ai/DeepSeek-V3":      "DeepSeek-V3",
    "zai-org/GLM-5":                "GLM5",
    "MiniMaxAI/MiniMax-M2.5":       "MiniMax-M2.5",
    "Qwen/Qwen3-235B-A22B-FP8":     "Qwen3-235B",
    "Qwen/Qwen3-32B-FP8":           "Qwen3-32B",
    "Qwen/Qwen3.5-397B-A17B":       "Qwen3.5-397B",
}


def _model_short_name(model_path: str) -> str:
    return MODEL_PATH_TO_NAME.get(model_path, model_path.split("/")[-1])


# ──────────────────── 命令构造 ────────────────────

def build_decode_cmd(gpu, model_path, tp, dp, ep, quant, isl, bs, json_path, db_mode):
    """构建 decode 分析命令（带 --wordy）"""
    return [
        sys.executable, "-m", "tools.decode_breakdown.analyze",
        "--system", gpu,
        "--model", model_path,
        "--tp", str(tp), "--dp", str(dp), "--ep", str(ep),
        "--quant", quant,
        "--db-mode", db_mode,
        "--isl", str(isl), "--osl", str(DECODE_OSL),
        "--batch-size", str(bs),
        "--wordy",
        "--json", json_path,
    ]


def build_prefill_cmd(gpu, model_path, tp, dp, ep, quant, isl, bs, json_path, db_mode):
    """构建 prefill 分析命令（带 --wordy）"""
    return [
        sys.executable, "-m", "tools.prefill_breakdown.analyze",
        "--system", gpu,
        "--model", model_path,
        "--tp", str(tp), "--dp", str(dp), "--ep", str(ep),
        "--quant", quant,
        "--db-mode", db_mode,
        "--isl", str(isl),
        "--batch-size", str(bs),
        "--wordy",
        "--json", json_path,
    ]


# ──────────────────── 结果解析 ────────────────────

def parse_wordy_breakdown(stdout: str) -> list[dict]:
    """解析 --wordy 输出的详细延迟拆解表格。"""
    breakdown = []

    # 表格行：| 组件 | 延迟(ms) | 占比% | 说明 |
    pattern = r'\|\s*([^|]+?)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)%\s*\|\s*(.*)$'

    lines = stdout.split('\n')
    in_breakdown_table = False
    current_line_parts = []

    for line in lines:
        if '## ISL=' in line:
            in_breakdown_table = True
            current_line_parts = []
            continue

        if in_breakdown_table and (line.startswith('>') or (line.startswith('#') and '## ISL=' not in line)):
            in_breakdown_table = False
            current_line_parts = []
            continue

        if in_breakdown_table and line.strip().startswith('|---'):
            continue

        if not in_breakdown_table:
            continue

        match = re.search(pattern, line)
        if match:
            if current_line_parts:
                current_line_parts = []

            component = match.group(1).strip()
            latency_ms = float(match.group(2))
            percentage = float(match.group(3))
            description = match.group(4).strip()

            if description and not description.endswith('|'):
                current_line_parts = [component, str(latency_ms), str(percentage), description]
                continue

            description = description.rstrip('|').strip()
            description = re.sub(r'<br>', '\n', description)
            description = re.sub(r'\*\*([^*]+)\*\*', r'\1', description)
            description = re.sub(r'`([^`]+)`', r'\1', description)

            if '总计' in component or '**总计**' in component:
                continue

            breakdown.append({
                "component": component,
                "latency_ms": latency_ms,
                "percentage": percentage,
                "description": description,
            })
        elif current_line_parts:
            current_line_parts[3] += '\n' + line.strip()
            if '|' in line:
                desc = current_line_parts[3]
                if '|' in desc:
                    desc = desc.split('|')[0].strip()

                component = current_line_parts[0]
                latency_ms = float(current_line_parts[1])
                percentage = float(current_line_parts[2])

                desc = re.sub(r'<br>', '\n', desc)
                desc = re.sub(r'\*\*([^*]+)\*\*', r'\1', desc)
                desc = re.sub(r'`([^`]+)`', r'\1', desc)

                if '总计' not in component and '**总计**' not in component:
                    breakdown.append({
                        "component": component,
                        "latency_ms": latency_ms,
                        "percentage": percentage,
                        "description": desc,
                    })

                current_line_parts = []

    return breakdown


def parse_json_result(json_path: str, phase: str = "decode") -> dict | None:
    """从 JSON 输出解析关键指标（线程安全）。

    Prefill 阶段的 tokens/s/gpu 用 seq/s × ISL / num_gpus 重算；
    Decode 阶段直接取 SDK 返回的 tokens/s/gpu。
    """
    try:
        with open(json_path) as f:
            data = json.load(f)
        if not data or not isinstance(data, list):
            return None
        entry = data[0]
        if entry.get("oom"):
            return {"oom": True}
        summary = entry.get("summary", [{}])
        if not summary:
            return None
        s = summary[0]

        isl = s.get("isl", 4096)
        seq_s = s.get("seq/s", 0)
        num_gpus = s.get("num_total_gpus", 1)

        if phase == "prefill" and seq_s > 0 and isl > 0:
            tokens_s_gpu = (seq_s * isl) / max(num_gpus, 1)
        else:
            tokens_s_gpu = s.get("tokens/s/gpu", 0)

        return {
            "oom": False,
            "ttft_ms": s.get("ttft", 0),
            "tpot_ms": s.get("tpot", 0),
            "tokens_s_gpu": tokens_s_gpu,
            "tokens_s": s.get("tokens/s", 0),
            "seq_s": seq_s,
            "seq_s_gpu": s.get("seq/s/gpu", 0),
            "batch_size": s.get("bs", 0),
            "global_bs": s.get("global_bs", 0),
            "concurrency": s.get("concurrency", 0),
            "memory_gib": s.get("memory", 0),
            "parallel_str": s.get("parallel", ""),
            "num_gpus": num_gpus,
        }
    except Exception:
        return None


def run_single(cmd, json_path, timeout=120, phase="decode"):
    """执行单次仿真，返回 (metrics, breakdown)（线程安全）。"""
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=timeout,
            cwd=str(PROJECT_ROOT),
        )
        if result.returncode != 0:
            stderr_short = (result.stderr or "")[:200]
            if "OOM" in stderr_short or "oom" in stderr_short.lower():
                return {"oom": True}, []
            return {"error_msg": (result.stderr or "")[:500]}, []

        metrics = parse_json_result(json_path, phase=phase)
        breakdown = parse_wordy_breakdown(result.stdout)

        if metrics is None:
            out = (result.stdout or "") + (result.stderr or "")
            reason = None
            for line in out.splitlines():
                if "运行失败" in line or "should be equal" in line or "AssertionError" in line:
                    reason = line.strip()[:300]
                    break
            return {"error_msg": reason or "empty json / 0 runs"}, breakdown
        return metrics, breakdown
    except subprocess.TimeoutExpired:
        return {"error_msg": "timeout"}, []
    except Exception as exc:
        return {"error_msg": f"exception: {str(exc)[:200]}"}, []


# ──────────────────── 配置加载 ────────────────────

def load_configs(config_file: Path) -> list[dict]:
    """从外部 JSON 加载配置。"""
    if not config_file.exists():
        print(f"[ERROR] 配置文件不存在: {config_file}")
        print("        请使用 --config 指定有效的 extracted_configs.json 路径")
        sys.exit(1)

    print(f"[INFO] 从外部 JSON 加载: {config_file}")
    with open(config_file, encoding="utf-8") as f:
        data = json.load(f)

    configs = data.get("configs", [])
    if not configs:
        print("[ERROR] 配置文件中没有 configs")
        sys.exit(1)

    required = {"phase", "model_path", "gpu", "db_mode", "tp", "dp", "ep",
                "quant", "isl", "batch_size"}
    missing = required - set(configs[0].keys())
    if missing:
        print(f"[ERROR] 配置缺少字段: {missing}")
        print("        JSON 每条配置需要包含: phase/model_path/gpu/db_mode/"
              "tp/dp/ep/quant/isl/batch_size")
        sys.exit(1)

    return configs


def config_to_task(cfg: dict) -> dict:
    """将 JSON 配置转换为内部 task 格式"""
    tp, dp, ep = cfg["tp"], cfg["dp"], cfg["ep"]
    n = tp * dp
    # par_label 格式与 batch_all_2.py 的 generate_parallel_configs 保持一致：
    #   Dense (ep=1):  g{n}_tp{tp}dp{dp}       例：g8_tp1dp8
    #   MoE   (ep>1):  g{n}_tp{tp}dp{dp}ep{ep} 例：g8_tp1dp8ep8
    # 使下游解析脚本通用，并避免 Excel 将 "1/8/8" 自动识别为日期“2001/8/8”。
    par_label = f"g{n}_tp{tp}dp{dp}ep{ep}" if ep != 1 else f"g{n}_tp{tp}dp{dp}"
    return {
        "phase":       cfg["phase"],
        "model_name":  _model_short_name(cfg["model_path"]),
        "model_path":  cfg["model_path"],
        "gpu":         cfg["gpu"],
        "tp":          tp,
        "dp":          dp,
        "ep":          ep,
        "par_label":   par_label,
        "total_gpus":  n,
        "quant":       cfg["quant"],
        "isl":         cfg["isl"],
        "batch_size":  cfg["batch_size"],
        "db_mode":     cfg["db_mode"].lower(),  # "SOL" -> "sol"
    }


def task_key(task: dict) -> str:
    """生成任务的唯一键（用于断点续跑去重）"""
    return (
        f"{task['phase']}|{task['model_name']}|{task['gpu']}|"
        f"{task['par_label']}|{task.get('quant','best')}|{task['isl']}|{task['batch_size']}"
    )


# ──────────────────── Excel / CSV 输出 ────────────────────

ALL_HEADERS = [
    "Phase", "Model", "GPU", "TP", "DP", "EP", "Parallel", "Quant",
    "ISL", "Batch Size", "Global BS", "Num GPUs",
    "TTFT (ms)", "TPOT (ms)", "tok/s/gpu", "tok/s",
    "seq/s", "seq/s/gpu", "Memory (GiB)", "OOM", "Concurrency",
    "Simulation Success", "Fail Reason", "分解 (JSON)",
]


def _simulation_status(r: dict) -> tuple[str, str]:
    """判定仿真是否成功。"""
    if r.get("error"):
        msg = r.get("error_msg", "runtime_error")
        if "should be equal" in msg:
            return "NO", "invalid_parallel"
        if "timeout" in msg:
            return "NO", "timeout"
        if "不支持" in msg or "ZeroDivision" in msg:
            return "NO", "quant_unsupported"
        return "NO", msg[:60]
    if r.get("oom"):
        return "NO", "oom"
    tsg = r.get("tokens_s_gpu", "")
    if tsg == "" or tsg is None:
        return "NO", "no_metrics"
    try:
        if float(tsg) <= 0:
            return "NO", "zero_throughput"
    except (TypeError, ValueError):
        return "NO", "parse_error"
    return "YES", ""


def _row_values(r: dict) -> list:
    success, reason = _simulation_status(r)
    breakdown = r.get("breakdown", [])
    breakdown_json = json.dumps(breakdown, ensure_ascii=False, indent=2) if breakdown else ""

    return [
        r.get("phase", ""), r.get("model_name", ""), r.get("gpu", ""),
        r.get("tp", ""), r.get("dp", ""), r.get("ep", ""),
        r.get("par_label", ""), r.get("quant", ""),
        r.get("isl", ""), r.get("batch_size", ""), r.get("global_bs", ""),
        r.get("num_gpus", r.get("total_gpus", "")),
        r.get("ttft_ms", ""), r.get("tpot_ms", ""),
        r.get("tokens_s_gpu", ""), r.get("tokens_s", ""),
        r.get("seq_s", ""), r.get("seq_s_gpu", ""),
        r.get("memory_gib", ""),
        "YES" if r.get("oom") else "NO",
        r.get("concurrency", ""),
        success, reason,
        breakdown_json,
    ]


def _write_phase_summary(ws, results):
    """汇总页：按 GPU×模型×并行×量化×ISL 分组，取 tok/s/gpu 最优的 BS"""
    ws.append(["Phase Summary - 按 GPU × 模型 × 并行 × 量化 × ISL 汇总 (batch_size=最优)"])
    ws.append([])
    headers = ["GPU", "Model", "Parallel", "Quant", "ISL", "Best BS",
               "TTFT (ms)", "TPOT (ms)", "tok/s/gpu", "Memory (GiB)", "OOM"]
    ws.append(headers)

    groups = defaultdict(list)
    for r in results:
        if r.get("oom"):
            continue
        key = (r["gpu"], r["model_name"], r["par_label"], r.get("quant", "best"), r["isl"])
        groups[key].append(r)

    for key in sorted(groups.keys()):
        rows = groups[key]
        best = max(rows, key=lambda x: x.get("tokens_s_gpu", 0))
        ws.append([
            best["gpu"], best["model_name"], best["par_label"],
            best.get("quant", ""), best["isl"], best["batch_size"],
            best.get("ttft_ms", ""), best.get("tpot_ms", ""),
            best.get("tokens_s_gpu", ""), best.get("memory_gib", ""), "NO",
        ])


def write_excel(results: list[dict], output_path: str):
    """将结果写入 Excel（多 Sheet：全部 / decode / prefill / 按模型分页）"""
    # 如果用户指定 .csv 扩展名，直接走 CSV 输出
    if output_path.endswith(".csv"):
        write_csv(results, output_path)
        return
    try:
        import openpyxl
    except ImportError:
        csv_path = os.path.splitext(output_path)[0] + ".csv"
        print(f"\n[ERROR] 需要安装 openpyxl: pip install openpyxl，降级写入 {csv_path}")
        write_csv(results, csv_path)
        return

    wb = openpyxl.Workbook()

    # Sheet 1: 全部数据
    ws_all = wb.active
    ws_all.title = "All Results"
    ws_all.append(ALL_HEADERS)
    for col_idx, h in enumerate(ALL_HEADERS, 1):
        ws_all.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = max(len(h) + 2, 12)
    ws_all.column_dimensions['X'].width = 80
    for r in results:
        ws_all.append(_row_values(r))

    # Sheet 2/3: Decode / Prefill 汇总
    for phase_name in ("decode", "prefill"):
        ws = wb.create_sheet(f"{phase_name.capitalize()} Summary")
        _write_phase_summary(ws, [r for r in results if r.get("phase") == phase_name])

    # Sheet 4+: 按模型分页
    for model_name in MODEL_PATH_TO_NAME.values():
        model_results = [r for r in results if r.get("model_name") == model_name]
        if not model_results:
            continue
        ws_m = wb.create_sheet(model_name[:31])
        ws_m.append(ALL_HEADERS)
        ws_m.column_dimensions['X'].width = 80
        for r in model_results:
            ws_m.append(_row_values(r))

    wb.save(output_path)
    print(f"\n[OK] Excel 已保存: {output_path}")


def write_csv(results: list[dict], output_path: str):
    """降级 CSV 输出"""
    import csv
    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(ALL_HEADERS)
        for r in results:
            writer.writerow(_row_values(r))
    print(f"\n[OK] CSV 已保存: {output_path}")


# ──────────────────── 缓存 ────────────────────

def _derive_cache_path(output_path: str) -> str:
    """从输出路径派生缓存 JSON 路径（安全处理任意扩展名）"""
    base, ext = os.path.splitext(output_path)
    return f"{base}_cache.json"


def load_existing_results(output_path: str) -> dict[str, dict]:
    """加载已有结果用于续跑"""
    existing: dict[str, dict] = {}
    json_cache = _derive_cache_path(output_path)
    if os.path.exists(json_cache):
        with open(json_cache) as f:
            for r in json.load(f):
                existing[task_key(r)] = r
        print(f"[INFO] 已加载 {len(existing)} 条缓存结果")
    return existing


def save_cache(results: list[dict], output_path: str):
    json_cache = _derive_cache_path(output_path)
    with open(json_cache, "w") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)


# ──────────────────── 主执行流程 ────────────────────

def run_db_mode(tasks: list[dict], db_mode: str, output_path: str,
                workers: int, timeout: int, resume: bool,
                save_every: int, dry_run: bool):
    """针对单个 db_mode 执行所有 task。"""
    print(f"\n{'='*70}")
    print(f"  db_mode = {db_mode.upper()}   任务数 = {len(tasks)}")
    print(f"  输出: {output_path}")
    print(f"{'='*70}")

    if dry_run:
        print(f"[DRY RUN] 全部 {len(tasks)} 条命令:\n")
        for i, task in enumerate(tasks):
            builder = build_decode_cmd if task["phase"] == "decode" else build_prefill_cmd
            cmd = builder(task["gpu"], task["model_path"],
                          task["tp"], task["dp"], task["ep"],
                          task["quant"], task["isl"], task["batch_size"],
                          "/tmp/test.json", db_mode)
            print(f"  [{i+1:>4d}/{len(tasks)}] {' '.join(cmd)}")
        return

    # 加载缓存（续跑）
    existing: dict[str, dict] = {}
    results: list[dict] = []
    if resume:
        existing = load_existing_results(output_path)
        results = list(existing.values())

    pending = []
    skipped = 0
    for t in tasks:
        if resume and task_key(t) in existing:
            skipped += 1
        else:
            pending.append(t)

    if skipped:
        print(f"[INFO] 跳过 {skipped} 条已缓存，待执行 {len(pending)} 条\n")

    if not pending:
        print("[INFO] 所有任务已完成")
        write_excel(results, output_path)
        return

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    tmp_dir = tempfile.mkdtemp(prefix="batch_all_best_")

    start = time.time()
    ok = oom = fail = 0
    lock = threading.Lock()
    total = len(pending)

    def _worker(idx_task):
        idx, task = idx_task
        json_path = os.path.join(tmp_dir, f"run_{idx}.json")
        builder = build_decode_cmd if task["phase"] == "decode" else build_prefill_cmd
        cmd = builder(task["gpu"], task["model_path"],
                      task["tp"], task["dp"], task["ep"],
                      task["quant"], task["isl"], task["batch_size"],
                      json_path, db_mode)

        t0 = time.time()
        metrics, breakdown = run_single(cmd, json_path, timeout=timeout, phase=task["phase"])
        dt = time.time() - t0

        row = {**task}
        if metrics is None:
            row.update({"oom": False, "ttft_ms": "", "tpot_ms": "",
                        "tokens_s_gpu": "", "error": True,
                        "error_msg": "unknown", "breakdown": []})
            status, detail = "FAIL", "unknown"
        elif metrics.get("oom"):
            row.update({"oom": True, "ttft_ms": "", "tpot_ms": "",
                        "tokens_s_gpu": "", "breakdown": []})
            status, detail = "OOM", ""
        elif metrics.get("error_msg"):
            row.update({"oom": False, "ttft_ms": "", "tpot_ms": "",
                        "tokens_s_gpu": "", "error": True,
                        "error_msg": metrics["error_msg"], "breakdown": breakdown})
            status, detail = "FAIL", metrics["error_msg"][:80]
        else:
            row.update(metrics)
            row["breakdown"] = breakdown
            tsg = metrics.get("tokens_s_gpu", 0)
            tpot = metrics.get("tpot_ms", 0)
            ttft = metrics.get("ttft_ms", 0)
            mem = metrics.get("memory_gib", 0)
            status = "OK"
            detail = (f"tok/s/gpu={tsg:>8.1f}  TPOT={tpot:>7.2f}ms  "
                      f"TTFT={ttft:>7.1f}ms  mem={mem:.1f}G")

        if os.path.exists(json_path):
            os.remove(json_path)
        return idx, row, status, detail, dt

    print(f"[RUN] 启动 {workers} 个并发 worker，共 {total} 个任务 ...\n")

    done = 0
    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_map = {executor.submit(_worker, (i, t)): i
                      for i, t in enumerate(pending)}

        for future in as_completed(future_map):
            try:
                idx, row, status, detail, dt = future.result()
                task = pending[idx]
            except Exception as exc:
                idx = future_map[future]
                task = pending[idx]
                row = {**task, "oom": False, "error": True, "ttft_ms": "",
                       "tpot_ms": "", "tokens_s_gpu": "", "breakdown": []}
                status, detail, dt = "ERR", str(exc)[:60], 0

            with lock:
                done += 1
                if status == "OK":
                    ok += 1
                elif status == "OOM":
                    oom += 1
                else:
                    fail += 1
                results.append(row)

                elapsed = time.time() - start
                speed = done / elapsed if elapsed > 0 else 0
                eta = (total - done) / speed if speed > 0 else 0
                pct = done / total * 100
                tag = (f"{task['phase']:>7s}|{task['model_name']:<15s}|"
                       f"{task['gpu']:<15s}|{task['par_label']:<10s}|"
                       f"{task['quant']:<6s}")
                print(f"  [{done:>5d}/{total} {pct:5.1f}%] {tag}  "
                      f"ISL={task['isl']:>6} BS={task['batch_size']:>4}  "
                      f"{status:<4s} {detail}  ({dt:.1f}s)  "
                      f"ETA={eta/60:.0f}min")

                if done % save_every == 0:
                    save_cache(results, output_path)

    elapsed = time.time() - start
    print(f"\n{'='*70}")
    print(f"  {db_mode.upper()} 完成  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  成功: {ok}   OOM: {oom}   失败: {fail}   跳过: {skipped}")
    print(f"  耗时: {elapsed/60:.1f} 分钟")
    print(f"{'='*70}")

    write_excel(results, output_path)
    save_cache(results, output_path)

    try:
        import shutil
        shutil.rmtree(tmp_dir, ignore_errors=True)
    except Exception:
        pass


def main():
    parser = argparse.ArgumentParser(
        description="按 extracted_configs.json 一对一执行仿真（独立单文件，不做笛卡尔积）"
    )
    parser.add_argument("--config", default=str(CONFIG_FILE),
                        help="配置 JSON 文件路径（默认 results/extracted_configs.json）")
    parser.add_argument("--db-mode", choices=["sol", "empirical", "all"], default="all",
                        help="只执行指定 db_mode（默认 all = SOL + EMPIRICAL 全跑）")
    parser.add_argument("--output-dir", default=str(RESULTS_DIR),
                        help="Excel 输出目录（默认 results/）")
    parser.add_argument("--workers", type=int, default=32, help="并发 worker 数")
    parser.add_argument("--timeout", type=int, default=120, help="单次超时秒数")
    parser.add_argument("--save-every", type=int, default=100, help="每 N 次保存中间缓存")
    parser.add_argument("--dry-run", action="store_true", help="打印全部命令不执行")
    parser.add_argument("--resume", action="store_true", help="续跑模式")
    args = parser.parse_args()

    # 加载配置
    configs = load_configs(Path(args.config))
    print(f"[INFO] 读取 {len(configs)} 个配置 from {args.config}")

    # 转换为 task
    all_tasks = [config_to_task(c) for c in configs]

    # 按 db_mode 分组
    sol_tasks = [t for t in all_tasks if t["db_mode"] == "sol"]
    emp_tasks = [t for t in all_tasks if t["db_mode"] == "empirical"]

    print(f"[INFO] SOL: {len(sol_tasks)} 条   EMPIRICAL: {len(emp_tasks)} 条")

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # 执行 SOL
    if args.db_mode in ("sol", "all") and sol_tasks:
        run_db_mode(
            tasks=sol_tasks,
            db_mode="sol",
            output_path=str(output_dir / "batch_sol_best.xlsx"),
            workers=args.workers,
            timeout=args.timeout,
            resume=args.resume,
            save_every=args.save_every,
            dry_run=args.dry_run,
        )

    # 执行 EMPIRICAL
    if args.db_mode in ("empirical", "all") and emp_tasks:
        run_db_mode(
            tasks=emp_tasks,
            db_mode="empirical",
            output_path=str(output_dir / "batch_empirical_best.xlsx"),
            workers=args.workers,
            timeout=args.timeout,
            resume=args.resume,
            save_every=args.save_every,
            dry_run=args.dry_run,
        )

    print("\n✅ 全部完成")


if __name__ == "__main__":
    main()
