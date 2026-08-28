#!/usr/bin/env python3
"""
Batch sweep 可视化模板。

从 JSON 结果文件读取数据，生成：
1. 吞吐 vs batch size 曲线
2. TPOT vs batch size 曲线
3. 显存组成 stacked bar
4. 延时拆解 stacked bar

用法：
    python skills/inference-analysis/scripts/batch_sweep_chart.py results.json
"""

import json
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def load_results(path: str) -> list[dict]:
    with open(path) as f:
        return json.load(f)


def plot_throughput_vs_batch(results: list[dict], output: str = "throughput_vs_batch.png"):
    """吞吐 vs local batch size"""
    fig, ax1 = plt.subplots(figsize=(12, 6))
    ax2 = ax1.twinx()

    for r in results:
        label = f"{r['system']} ISL={r['isl']}"
        bs = [b["local_batch"] for b in r["batch_sweep"]]
        tps = [b["tokens_s_gpu"] for b in r["batch_sweep"]]
        tpot = [b["tpot_ms"] for b in r["batch_sweep"]]

        ax1.plot(bs, tps, "o-", label=f"{label} tok/s/gpu")
        ax2.plot(bs, tpot, "s--", alpha=0.5, label=f"{label} TPOT")

    ax1.set_xlabel("Local Batch Size (per card)")
    ax1.set_ylabel("Throughput (tok/s/gpu)")
    ax2.set_ylabel("TPOT (ms)")
    ax1.set_xscale("log", base=2)
    ax1.legend(loc="upper left", fontsize=8)
    ax2.legend(loc="upper right", fontsize=8)
    ax1.set_title("Decode Throughput & TPOT vs Batch Size")
    ax1.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(f"Saved {output}")


def plot_latency_breakdown(results: list[dict], output: str = "latency_breakdown.png"):
    """延时拆解 stacked bar"""
    fig, ax = plt.subplots(figsize=(14, 6))

    labels = [f"{r['system']}\nISL={r['isl']}" for r in results]
    categories = list(results[0]["category_breakdown"].keys())
    colors = plt.cm.Set3(np.linspace(0, 1, len(categories)))

    x = np.arange(len(results))
    width = 0.6
    bottom = np.zeros(len(results))

    for i, cat in enumerate(categories):
        values = [r["category_breakdown"].get(cat, 0) for r in results]
        ax.bar(x, values, width, bottom=bottom, label=cat, color=colors[i])
        bottom += values

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("Per-step latency (ms)")
    ax.set_title("Decode Latency Breakdown by Category")
    ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8)
    fig.tight_layout()
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(f"Saved {output}")


def plot_memory_composition(results: list[dict], output: str = "memory_composition.png"):
    """显存组成 stacked bar"""
    fig, ax = plt.subplots(figsize=(12, 6))

    labels = [f"{r['system']}\nISL={r['isl']}\nBS={r['max_local_batch']}" for r in results]
    mem_keys = ["weights", "kvcache", "activations"]
    colors = ["#4e79a7", "#f28e2b", "#59a14f"]

    x = np.arange(len(results))
    width = 0.5
    bottom = np.zeros(len(results))

    for key, color in zip(mem_keys, colors):
        values = [r["memory"].get(key, 0) for r in results]
        ax.bar(x, values, width, bottom=bottom, label=key, color=color)
        bottom += values

    # 显存上限线
    for i, r in enumerate(results):
        cap = r.get("mem_cap_gib", 288)
        ax.hlines(cap, i - 0.3, i + 0.3, colors="red", linestyles="--", linewidth=1.5)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("Memory (GiB)")
    ax.set_title("Memory Composition at Max Batch")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(f"Saved {output}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python batch_sweep_chart.py <results.json>")
        sys.exit(1)

    results = load_results(sys.argv[1])
    plot_throughput_vs_batch(results)
    plot_latency_breakdown(results)
    plot_memory_composition(results)
    print("Done.")


if __name__ == "__main__":
    main()
