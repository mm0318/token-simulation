#!/usr/bin/env python3
"""Parse run.md and export normalized performance metrics to Excel."""

import logging
import re
import pandas as pd
from pathlib import Path

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)


def parse_vl_table(lines: list[str], section_name: str) -> dict[str, dict]:
    """Parse VL breakdown table. Key metric: tokens/GPU/s, normalized: vs H20."""
    results = {}
    for line in lines:
        if not line.startswith("|") or line.startswith("| 系统") or line.startswith("|---"):
            continue
        cols = [c.strip() for c in line.split("|")[1:-1]]
        if len(cols) < 6:
            continue
        system = cols[0].strip()
        tokens_per_gpu_s = cols[4].replace("**", "").strip()
        vs_h20 = cols[5].strip()
        # skip unsupported
        if "不支持" in tokens_per_gpu_s or tokens_per_gpu_s == "—":
            continue
        try:
            tok_val = float(tokens_per_gpu_s)
            vs_val = vs_h20.replace("x", "")
            vs_val = float(vs_val) if vs_val != "—" else None
        except ValueError as e:
            logger.warning(f"Failed to parse VL data for {system}: tok={tokens_per_gpu_s}, vs={vs_h20}, error: {e}")
            continue
        results[system] = {
            f"{section_name}_tok/s/gpu": tok_val,
            f"{section_name}_vs_H20": vs_val,
        }
    return results


def parse_decode_prefill_table(
    lines: list[str], section_name: str, is_prefill: bool = False
) -> dict[str, dict]:
    """Parse decode/prefill table. Extract SOL and EMPIRICAL rows for each ISL."""
    results = {}
    for line in lines:
        if not line.startswith("|") or line.startswith("| 卡型") or line.startswith("| ---"):
            continue
        cols = [c.strip() for c in line.split("|")[1:-1]]
        if len(cols) < 5:
            continue
        system = cols[0].replace("`", "").strip()
        mode = cols[1].replace("`", "").strip()

        if "不支持" in line or mode not in ("SOL", "EMPIRICAL"):
            continue

        # Decode table columns: 卡型 | 模式 | 并行 | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20
        # Prefill adds TTFT column: 卡型 | 模式 | 并行 | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ...

        if is_prefill:
            # cols: 0=卡型, 1=模式, 2=并行, 3=BS_4k, 4=TTFT_4k, 5=tok_4k, 6=MFU_4k, 7=vs_4k,
            #        8=BS_32k, 9=TTFT_32k, 10=tok_32k, 11=MFU_32k, 12=vs_32k,
            #        13=BS_64k, 14=TTFT_64k, 15=tok_64k, 16=MFU_64k, 17=vs_64k
            isl_indices = {
                "4k": {"tok": 5, "vs": 7},
                "32k": {"tok": 10, "vs": 12},
                "64k": {"tok": 15, "vs": 17},
            }
        else:
            # cols: 0=卡型, 1=模式, 2=并行, 3=BS_4k, 4=tok_4k, 5=MFU_4k, 6=vs_4k,
            #        7=BS_32k, 8=tok_32k, 9=MFU_32k, 10=vs_32k,
            #        11=BS_64k, 12=tok_64k, 13=MFU_64k, 14=vs_64k
            isl_indices = {
                "4k": {"tok": 4, "vs": 6},
                "32k": {"tok": 8, "vs": 10},
                "64k": {"tok": 12, "vs": 14},
            }

        key = f"{system}"
        if key not in results:
            results[key] = {}

        for isl, idx_map in isl_indices.items():
            try:
                tok_raw = cols[idx_map["tok"]].replace("**", "").strip()
                vs_raw = cols[idx_map["vs"]].replace("x", "").strip()
                tok_val = float(tok_raw)
                vs_val = float(vs_raw) if vs_raw != "—" else None
            except (ValueError, IndexError) as e:
                logger.warning(f"Failed to parse line for {system} {mode} {isl}: {line.strip()}, error: {e}")
                continue

            prefix = f"{section_name}_{mode}_ISL{isl}"
            results[key][f"{prefix}_tok/s/gpu"] = tok_val
            results[key][f"{prefix}_vs_H20"] = vs_val

    return results


def parse_wan_table(lines: list[str]) -> dict[str, dict]:
    """Parse WAN breakdown table."""
    results = {}
    for line in lines:
        if not line.startswith("|") or line.startswith("| 系统") or line.startswith("|---"):
            continue
        cols = [c.strip() for c in line.split("|")[1:-1]]
        if len(cols) < 5:
            continue
        system = cols[0].strip()
        frames_raw = cols[3].replace("**", "").strip()
        vs_raw = cols[4].replace("x", "").strip()
        try:
            frames_val = float(frames_raw)
            vs_val = float(vs_raw) if vs_raw != "—" else None
        except ValueError as e:
            logger.warning(f"Failed to parse WAN data for {system}: frames={frames_raw}, vs={vs_raw}, error: {e}")
            continue
        results[system] = {
            "WAN_frames/GPU/s": frames_val,
            "WAN_vs_H20": vs_val,
        }
    return results


def extract_sections(text: str) -> list[tuple[str, list[str], str]]:
    """Extract (section_title, table_lines, section_type) from markdown."""
    sections = []
    lines = text.split("\n")
    i = 0
    current_section = None
    current_type = None

    while i < len(lines):
        line = lines[i]
        # Match ### headers
        m = re.match(r"^### \d+\.\d+ (.+)", line)
        if m:
            current_section = m.group(1).strip()
            # Determine type from parent section
            # Look backwards for ## header, increase search range
            found_section = False
            for j in range(i - 1, max(0, i - 50), -1):
                if lines[j].startswith("## "):
                    if "VL" in lines[j]:
                        current_type = "vl"
                    elif "Decode" in lines[j]:
                        current_type = "decode"
                    elif "Prefill" in lines[j]:
                        current_type = "prefill"
                    elif "WAN" in lines[j]:
                        current_type = "wan"
                    found_section = True
                    break
            if not found_section and current_section:
                logger.warning(f"Could not determine section type for: {current_section}")
            i += 1
            continue

        if current_section and line.startswith("| "):
            table_lines = []
            while i < len(lines) and lines[i].startswith("|"):
                table_lines.append(lines[i])
                i += 1
            sections.append((current_section, table_lines, current_type))
            current_section = None
            continue
        i += 1

    return sections


def main():
    run_md = Path(__file__).parent / "run.md"
    text = run_md.read_text(encoding="utf-8")

    sections = extract_sections(text)

    # Collect all data keyed by system name
    all_systems = set()
    all_data: dict[str, dict] = {}

    for title, table_lines, stype in sections:
        short_name = title.split("(")[0].strip()
        # Clean model name for column prefix
        short_name = (
            short_name.replace("Qwen/", "")
            .replace("deepseek-ai/", "")
            .replace("MiniMaxAI/", "")
            .replace("zai-org/", "")
            .replace("Wan-AI/", "")
        )

        if stype == "vl":
            parsed = parse_vl_table(table_lines, f"VL_{short_name}")
        elif stype == "decode":
            parsed = parse_decode_prefill_table(
                table_lines, f"Decode_{short_name}", is_prefill=False
            )
        elif stype == "prefill":
            parsed = parse_decode_prefill_table(
                table_lines, f"Prefill_{short_name}", is_prefill=True
            )
        elif stype == "wan":
            parsed = parse_wan_table(table_lines)
        else:
            continue

        for sys_name, metrics in parsed.items():
            all_systems.add(sys_name)
            if sys_name not in all_data:
                all_data[sys_name] = {}
            all_data[sys_name].update(metrics)

    # Build DataFrame
    df = pd.DataFrame.from_dict(all_data, orient="index")
    df.index.name = "系统"

    # Sort systems in a logical order
    preferred_order = [
        "h20", "h20_96gb", "h100_sxm", "h800_sxm", "h200_sxm",
        "a100_sxm", "b200_sxm", "b300_sxm", "gb200", "gb300",
        "ascend_950pr", "l20", "mi308x", "mi355x",
        "rtx4090", "rtx4090_48gb", "rtx5090",
        "rtx_pro_5000", "rtx_pro_6000",
        "ppu_zw610", "ppu_zw810", "ppu_zw810e",
        "vera_rubin",
    ]
    existing = [s for s in preferred_order if s in df.index]
    remaining = [s for s in df.index if s not in existing]
    df = df.reindex(existing + remaining)

    # --- Build a summary sheet with only vs_H20 columns ---
    vs_cols = [c for c in df.columns if "vs_H20" in c]
    df_vs = df[vs_cols].copy()
    # Rename columns to be more readable
    df_vs.columns = [c.replace("_vs_H20", "") for c in df_vs.columns]

    # Write to Excel with two sheets
    output_path = Path(__file__).parent / "performance_summary.xlsx"
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df_vs.to_excel(writer, sheet_name="归一化性能(vs_H20)")
        df.to_excel(writer, sheet_name="完整数据")

        # Auto-adjust column widths
        for sheet_name in writer.sheets:
            ws = writer.sheets[sheet_name]
            for col_cells in ws.columns:
                max_len = 0
                col_letter = col_cells[0].column_letter
                for cell in col_cells:
                    try:
                        val = str(cell.value) if cell.value else ""
                        max_len = max(max_len, len(val))
                    except Exception:
                        pass
                ws.column_dimensions[col_letter].width = min(max_len + 2, 40)

    print(f"Excel exported to: {output_path}")
    print(f"  - Sheet 1: '归一化性能(vs_H20)' — {len(df_vs.columns)} metrics × {len(df_vs)} systems")
    print(f"  - Sheet 2: '完整数据' — {len(df.columns)} columns × {len(df)} systems")


if __name__ == "__main__":
    main()
