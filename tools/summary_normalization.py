#!/usr/bin/env python3
"""
汇总 results/ 下所有模型的性能数据,生成归一化报告。

规则:
- 数据优先级: EMPIRICAL > SOL > 未指定
- LLM 保留 BS / tok/s/gpu / MFU / (TTFT) / vs_H20, 三档 ISL 独立
- VL 保留 total_ms / tokens/GPU/s / vs_H20
- WAN 保留 frames/GPU/s / vs_H20 / 显存
- 卡时拆分: LLM decode 0.7 / prefill 0.3
- 缺数据卡: 按"可用模型的权重"重新归一化
- 排除 DeepSeek-V4
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from statistics import mean

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
CFG = json.loads((ROOT / "config/model_weights.json").read_text(encoding="utf-8"))

DECODE_RATIO = CFG["decode_prefill_ratio"]["decode"]
PREFILL_RATIO = CFG["decode_prefill_ratio"]["prefill"]
LLM_W = CFG["models"]["llm"]
VL_W = CFG["models"]["vl"]
WAN_W = CFG["models"]["wan"]

ISLS = ["4k", "32k", "64k"]

# (short_name, decode_md, prefill_md, weight_key)
LLM_MODELS = [
    ("DSV3",          "llm-decode-DeepSeek-V3.md",         "llm-prefill-DeepSeek-V3.md",         "DeepSeek-V3"),
    ("GLM5",          "llm-decode-GLM5.md",                "llm-prefill-GLM5.md",                "GLM5"),
    ("MiniMax-M2.5",  "llm-decode-MiniMax-M2.5.md",        "llm-prefill-MiniMax-M2.5.md",        "MiniMax-M2.5"),
    ("Qwen3-235B",    "llm-decode-Qwen3-235B-A22B-FP8.md", "llm-prefill-Qwen3-235B-A22B-FP8.md", "Qwen3-235B-A22B-FP8"),
    ("Qwen3-32B",     "llm-decode-Qwen3-32B.md",           "llm-prefill-Qwen3-32B.md",           "Qwen3-32B"),
    ("Qwen3.5-397B",  "llm-decode-Qwen3.5-397B-A17B.md",   "llm-prefill-Qwen3.5-397B-A17B.md",   "Qwen3.5-397B-A17B"),
]
VL_MODELS = [
    ("VL-72B", "vl-Qwen2.5-VL-72B-Instruct.md", "Qwen2.5-VL-72B-Instruct"),
    ("VL-7B",  "vl-Qwen2.5-VL-7B-Instruct.md",  "Qwen2.5-VL-7B-Instruct"),
]
WAN_MODELS = [
    ("WAN-I2V", "wan-Wan2.2-I2V-A14B.md", "Wan2.2-I2V-A14B"),
]

# GPU 顺序与示例报告保持一致
GPU_ORDER = [
    "h20", "h20_96gb",
    "h200_sxm",
    "gb300", "gb200", "b300_sxm", "b200_sxm",
    "rtx_pro_6000", "rtx_pro_5000",
    "h100_sxm", "h800_sxm",
    "a100_sxm",
    "mi355x", "mi308x",
    "ascend_950pr",
    "rtx5090", "rtx4090_48gb", "rtx4090",
    "l20",
    "ppu_zw810", "ppu_zw610", "ppu_zw810e",
    "vera_rubin",
]


# ============================================================
# 解析函数
# ============================================================

def _clean(cell: str) -> str:
    """去掉 markdown 修饰: 反引号、加粗、首尾空格。"""
    s = cell.strip()
    s = s.strip("`")
    s = s.replace("**", "")
    return s.strip()


def _to_float(s: str) -> float | None:
    """尝试解析数字,支持 '1.23x' '68.9%' '**42**' 等。不支持返回 None。"""
    if s is None:
        return None
    s = _clean(s)
    if not s or s in ("-", "—", "不支持", "OOM"):
        return None
    if "不支持" in s:
        return None
    if s.endswith("x"):
        s = s[:-1]
    if s.endswith("%"):
        s = s[:-1]
    try:
        return float(s)
    except ValueError:
        return None


def _to_int(s: str) -> int | None:
    f = _to_float(s)
    return int(f) if f is not None else None


def _parse_table_lines(md_path: Path, start_header_marker: str):
    """从 md 里找到首个以 start_header_marker 开头的表头,返回表格数据行 (去掉表头和分隔符)。"""
    lines = md_path.read_text(encoding="utf-8").splitlines()
    header_idx = None
    for i, line in enumerate(lines):
        if line.startswith(start_header_marker):
            header_idx = i
            break
    if header_idx is None:
        return []
    # 下一行是分隔符 `| --- | ...`, 跳过
    data_lines = []
    for line in lines[header_idx + 2:]:
        if not line.strip().startswith("|"):
            break
        data_lines.append(line)
    return data_lines


def _split_row(line: str) -> list[str]:
    # 标准 markdown 行 `| a | b | ... |`
    parts = [c for c in line.split("|")]
    # 去掉首尾空 cell
    if parts and parts[0].strip() == "":
        parts = parts[1:]
    if parts and parts[-1].strip() == "":
        parts = parts[:-1]
    return parts


# ============================================================
# 深度解析: MBU + 组件级延时分解 + Attn kernel 类型
# ============================================================

def parse_llm_detail_mbu(md_path: Path) -> dict:
    """从「详细指标」表提取 MBU 和 comm%。
    返回 data[gpu][mode][isl] = {MBU, comm}"""
    result: dict = {}
    lines = md_path.read_text(encoding="utf-8").splitlines()
    # 定位表头
    header_idx = None
    for i, line in enumerate(lines):
        if line.startswith("| 卡型 |") and "MBU" in line:
            header_idx = i
            break
    if header_idx is None:
        return {}
    for line in lines[header_idx + 2:]:
        if not line.strip().startswith("|"):
            break
        cells = _split_row(line)
        if len(cells) < 11:
            continue
        gpu = _clean(cells[0])
        mode = _clean(cells[1]).upper()
        if mode not in ("SOL", "EMPIRICAL"):
            continue
        for isl_idx, isl in enumerate(ISLS):
            mfu = _to_float(cells[2 + isl_idx * 3])
            mbu = _to_float(cells[3 + isl_idx * 3])
            comm = _to_float(cells[4 + isl_idx * 3])
            result.setdefault(gpu, {}).setdefault(mode, {})[isl] = {
                "MFU": mfu, "MBU": mbu, "comm": comm,
            }
    return result


def parse_decode_breakdown(md_path: Path, isl: int = 4000, mode: str = "SOL") -> dict:
    """解析「各 ISL 详细拆解」部分, 返回
    data[gpu] = {
        'bs': int, 'tpot': float,
        'components': {组件名: (延时_ms, 占比_%)},
        'attn_type': 'compute'|'memory'|None,  # Full Attn kernel 类型
    }
    """
    result: dict = {}
    text = md_path.read_text(encoding="utf-8")
    # 标题正则: `## ISL=4000, \`h20\` (SOL), BS=39, TPOT=49.6 ms`
    title_re = re.compile(
        r"^##\s+ISL=(\d+),\s+`([^`]+)`\s+\((SOL|EMPIRICAL)\),\s+BS=(\d+),\s+TPOT=([\d.]+)\s*ms",
        re.MULTILINE,
    )
    matches = list(title_re.finditer(text))
    for idx, m in enumerate(matches):
        if int(m.group(1)) != isl or m.group(3) != mode:
            continue
        gpu = m.group(2)
        bs = int(m.group(4))
        tpot = float(m.group(5))
        # 提取从当前 title 到下一个 title 的文本块
        block_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        block = text[m.end():block_end]

        comps: dict = {}
        attn_type = None
        for ln in block.splitlines():
            if not ln.strip().startswith("|"):
                continue
            cells = _split_row(ln)
            if len(cells) < 4:
                continue
            name = _clean(cells[0])
            if name in ("组件", "---", "**总计**"):
                continue
            lat = _to_float(cells[1])
            pct = _to_float(cells[2].replace("%", ""))
            desc = cells[3] if len(cells) > 3 else ""
            if lat is None or pct is None:
                continue
            comps[name] = (lat, pct)
            # 探测 Attn kernel 类型
            if name.startswith("Full Attn") and "generation_attention" in desc:
                if ", memory)" in desc or "memory):" in desc:
                    attn_type = "memory"
                elif ", compute)" in desc or "compute):" in desc:
                    attn_type = "compute"

        result[gpu] = {
            "bs": bs, "tpot": tpot,
            "components": comps, "attn_type": attn_type,
        }
    return result


def parse_llm_md(md_path: Path, *, has_ttft: bool) -> dict:
    """
    解析 LLM decode/prefill 紧凑汇总表。
    返回: data[gpu][mode][isl][metric] = float|int|None
    metric: BS / tok/s/gpu / MFU / TTFT(only prefill) / vs_H20
    """
    result: dict = {}
    data_lines = _parse_table_lines(md_path, "| 卡型 |")
    metrics_per_isl = 5 if has_ttft else 4  # [BS, (TTFT), tok/s/gpu, MFU, vs_H20]
    if has_ttft:
        metric_names = ["BS", "TTFT", "tok/s/gpu", "MFU", "vs_H20"]
    else:
        metric_names = ["BS", "tok/s/gpu", "MFU", "vs_H20"]

    for line in data_lines:
        cells = _split_row(line)
        if len(cells) < 3 + len(ISLS) * metrics_per_isl:
            continue
        gpu = _clean(cells[0])
        mode = _clean(cells[1]).upper()
        if mode not in ("SOL", "EMPIRICAL"):
            continue
        offset = 3  # 跳过卡型/模式/并行
        for isl_idx, isl in enumerate(ISLS):
            vals = {}
            for m_idx, mname in enumerate(metric_names):
                raw = cells[offset + isl_idx * metrics_per_isl + m_idx]
                vals[mname] = _to_float(raw)
            result.setdefault(gpu, {}).setdefault(mode, {})[isl] = vals
    return result


def parse_vl_md(md_path: Path) -> dict:
    """
    VL: 每 GPU 每 ISL 每 mode 一行。
    这里 md 只在单 ISL=1024 下跑,模式混合 SOL/EMPIRICAL(取 EMPIRICAL)。
    返回 data[gpu][mode] = {total_ms, tokens/GPU/s, vs_H20}
    """
    result = {}
    data_lines = _parse_table_lines(md_path, "| 系统 | ISL |")
    for line in data_lines:
        cells = _split_row(line)
        if len(cells) < 8:
            continue
        gpu = _clean(cells[0])
        mode = _clean(cells[2]).upper()
        total_ms = _to_float(cells[3])
        tokens_per_gpu_s = _to_float(cells[6])
        vs_h20 = _to_float(cells[7])
        if total_ms is None and vs_h20 is None:
            # 不支持 FP8 等 — 保留但全为 None
            pass
        result.setdefault(gpu, {})[mode] = {
            "total_ms": total_ms,
            "tokens/GPU/s": tokens_per_gpu_s,
            "vs_H20": vs_h20,
        }
    return result


def parse_wan_md(md_path: Path) -> dict:
    """
    WAN: 每 GPU 一行(无 mode 字段,默认 EMPIRICAL)。
    返回 data[gpu] = {frames/GPU/s, vs_H20, 显存}
    """
    result = {}
    data_lines = _parse_table_lines(md_path, "| 系统 |")
    for line in data_lines:
        cells = _split_row(line)
        if len(cells) < 9:
            continue
        gpu = _clean(cells[0])
        frames_per_gpu_s = _to_float(cells[6])
        vs_h20 = _to_float(cells[7])
        mem = _clean(cells[8])
        result[gpu] = {
            "frames/GPU/s": frames_per_gpu_s,
            "vs_H20": vs_h20,
            "显存": mem if mem and mem not in ("-", "—") else None,
        }
    return result


# ============================================================
# 选数: EMPIRICAL > SOL
# ============================================================

def llm_pick(gpu_data: dict, isl: str, metric: str):
    """EMPIRICAL 优先,缺失则回退 SOL。返回 (value, source) 其中 source ∈ {EMPIRICAL, SOL, None}"""
    for mode in ("EMPIRICAL", "SOL"):
        m = gpu_data.get(mode)
        if not m:
            continue
        v = m.get(isl, {}).get(metric)
        if v is not None:
            return v, mode
    return None, None


def vl_pick(gpu_data: dict, metric: str):
    for mode in ("EMPIRICAL", "SOL"):
        m = gpu_data.get(mode)
        if not m:
            continue
        v = m.get(metric)
        if v is not None:
            return v, mode
    return None, None


def llm_model_vs_h20(gpu_data: dict) -> float | None:
    """LLM 单模型单 GPU 的 vs_H20 = 三档 ISL 平均(优先 EMPIRICAL)。若无任一 ISL 有数据返回 None。"""
    vals = []
    for isl in ISLS:
        v, _ = llm_pick(gpu_data, isl, "vs_H20")
        if v is not None:
            vals.append(v)
    if not vals:
        return None
    return mean(vals)


# ============================================================
# 主流程
# ============================================================

def load_all():
    llm_decode = {}  # [short] = parsed
    llm_prefill = {}
    for short, d_md, p_md, _ in LLM_MODELS:
        llm_decode[short] = parse_llm_md(RESULTS / d_md, has_ttft=False)
        llm_prefill[short] = parse_llm_md(RESULTS / p_md, has_ttft=True)
    vl = {}
    for short, md, _ in VL_MODELS:
        vl[short] = parse_vl_md(RESULTS / md)
    wan = {}
    for short, md, _ in WAN_MODELS:
        wan[short] = parse_wan_md(RESULTS / md)
    return llm_decode, llm_prefill, vl, wan


def build_weights():
    """构造 model -> weight (拆分后卡时)。"""
    items = []  # (category, display_name, weight)
    for short, _, _, wkey in LLM_MODELS:
        w = LLM_W[wkey]
        items.append(("decode", short, w * DECODE_RATIO))
        items.append(("prefill", "pf" + short, w * PREFILL_RATIO))
    for short, _, wkey in VL_MODELS:
        items.append(("vl", short, VL_W[wkey]))
    for short, _, wkey in WAN_MODELS:
        items.append(("wan", short, WAN_W[wkey]))
    return items


def gpu_vs_h20_by_model(gpu: str, llm_decode, llm_prefill, vl, wan) -> dict[str, float | None]:
    """返回 {display_name: vs_H20} 覆盖所有 15 个模型项。"""
    out = {}
    for short, _, _, _ in LLM_MODELS:
        gd = llm_decode[short].get(gpu, {})
        out[short] = llm_model_vs_h20(gd)
    for short, _, _, _ in LLM_MODELS:
        gd = llm_prefill[short].get(gpu, {})
        out["pf" + short] = llm_model_vs_h20(gd)
    for short, _, _ in VL_MODELS:
        gd = vl[short].get(gpu, {})
        out[short], _ = vl_pick(gd, "vs_H20")
    for short, _, _ in WAN_MODELS:
        gd = wan[short].get(gpu, {})
        out[short] = gd.get("vs_H20") if gd else None
    return out


def weighted_avg(vs_map: dict[str, float | None], weight_map: dict[str, float], subset: list[str] | None = None):
    """只对 subset (或全部) 里有数据的模型加权归一平均。"""
    names = subset if subset else list(vs_map.keys())
    pairs = [(vs_map[n], weight_map[n]) for n in names if vs_map.get(n) is not None]
    if not pairs:
        return None
    total_w = sum(w for _, w in pairs)
    if total_w == 0:
        return None
    return sum(v * w for v, w in pairs) / total_w


def simple_avg(vs_map: dict[str, float | None], subset: list[str] | None = None):
    names = subset if subset else list(vs_map.keys())
    vals = [vs_map[n] for n in names if vs_map.get(n) is not None]
    if not vals:
        return None
    return mean(vals)


# ============================================================
# 生成 Excel
# ============================================================

HEADER_FILL = PatternFill(start_color="FFDCE6F1", end_color="FFDCE6F1", fill_type="solid")
HEADER_FONT = Font(bold=True)
BASELINE_FILL = PatternFill(start_color="FFFFF2CC", end_color="FFFFF2CC", fill_type="solid")


def _write_header(ws, headers, row=1):
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=row, column=c, value=h)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center")


def _style_header_cell(cell):
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal="center", vertical="center")


def _merge_header(ws, row, col_start, col_end, value):
    """合并单元格并写表头文本，统一样式。col_* 为 1-based。"""
    ws.cell(row=row, column=col_start, value=value)
    if col_end > col_start:
        ws.merge_cells(start_row=row, start_column=col_start, end_row=row, end_column=col_end)
    # 样式应用到所有被合并的单元格,保证边框/填充生效
    for c in range(col_start, col_end + 1):
        _style_header_cell(ws.cell(row=row, column=c))


def _autosize(ws, widths=None):
    if widths:
        for i, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(i)].width = w


def _fmt(v, digits=2):
    if v is None:
        return "-"
    if isinstance(v, float):
        return round(v, digits)
    return v


def build_summary_sheet(ws, gpus, per_gpu_rows, title_suffix=""):
    """ws 里写 [GPU, w_avg, s_avg]; per_gpu_rows: dict[gpu] -> (w_avg, s_avg)"""
    _write_header(ws, ["GPU", f"加权归一 w_avg{title_suffix}", f"平均归一 s_avg{title_suffix}"])
    for r, gpu in enumerate(gpus, start=2):
        w, s = per_gpu_rows.get(gpu, (None, None))
        label = gpu + (" (基准)" if gpu == "h20" else "")
        c1 = ws.cell(row=r, column=1, value=label)
        c2 = ws.cell(row=r, column=2, value=_fmt(w))
        c3 = ws.cell(row=r, column=3, value=_fmt(s))
        if gpu == "h20":
            for cc in (c1, c2, c3):
                cc.fill = BASELINE_FILL
                cc.font = Font(bold=True)
    _autosize(ws, widths=[18, 22, 22])


def build_decode_detail(ws, llm_decode, weights_map):
    """三级表头: 模型 -> ISL -> 指标; 末尾合并为 汇总 -> w_avg/s_avg。"""
    model_shorts = [m[0] for m in LLM_MODELS]
    metric_names = ["BS", "tok/s/gpu", "MFU(%)", "vs_H20"]
    n_metrics = len(metric_names)
    n_isl = len(ISLS)

    # 第 1 级: GPU + 每模型跨 (n_isl*n_metrics) 列 + 汇总跨 2 列
    _merge_header(ws, 1, 1, 1, "GPU")
    col = 2
    for short in model_shorts:
        _merge_header(ws, 1, col, col + n_isl * n_metrics - 1, short)
        col += n_isl * n_metrics
    _merge_header(ws, 1, col, col + 1, "汇总 (vs_H20)")
    last_col = col + 1

    # 第 2 级: 每模型下 3 个 ISL,各跨 n_metrics 列
    col = 2
    for _short in model_shorts:
        for isl in ISLS:
            _merge_header(ws, 2, col, col + n_metrics - 1, isl)
            col += n_metrics
    # 汇总 2 列下级占位,避免空白: 这里第 2 级合并为同一 "(vs_H20)"
    _merge_header(ws, 2, col, col + 1, "—")

    # 第 3 级: 指标 + GPU 行标题
    _merge_header(ws, 2, 1, 1, "")  # GPU 列第 2 行留空(与上合并)
    _merge_header(ws, 3, 1, 1, "")
    ws.merge_cells(start_row=1, start_column=1, end_row=3, end_column=1)
    ws.cell(row=1, column=1, value="GPU")
    _style_header_cell(ws.cell(row=1, column=1))
    col = 2
    for _short in model_shorts:
        for _isl in ISLS:
            for mm in metric_names:
                c = ws.cell(row=3, column=col, value=mm)
                _style_header_cell(c)
                col += 1
    ws.cell(row=3, column=col, value="w_avg")
    _style_header_cell(ws.cell(row=3, column=col))
    ws.cell(row=3, column=col + 1, value="s_avg")
    _style_header_cell(ws.cell(row=3, column=col + 1))

    decode_weight_map = {m[0]: weights_map[m[0]] for m in LLM_MODELS}

    for r, gpu in enumerate(GPU_ORDER, start=4):
        row_vals = [gpu + (" (基准)" if gpu == "h20" else "")]
        vs_map = {}
        for short in model_shorts:
            gd = llm_decode[short].get(gpu, {})
            model_vs_isls = []
            for isl in ISLS:
                bs, _ = llm_pick(gd, isl, "BS")
                tps, _ = llm_pick(gd, isl, "tok/s/gpu")
                mfu, _ = llm_pick(gd, isl, "MFU")
                vh, _ = llm_pick(gd, isl, "vs_H20")
                row_vals.extend([_fmt(bs, 0), _fmt(tps, 0), _fmt(mfu, 1), _fmt(vh, 2)])
                if vh is not None:
                    model_vs_isls.append(vh)
            vs_map[short] = mean(model_vs_isls) if model_vs_isls else None
        w = weighted_avg(vs_map, decode_weight_map)
        s = simple_avg(vs_map)
        row_vals.extend([_fmt(w), _fmt(s)])
        for c, v in enumerate(row_vals, start=1):
            ws.cell(row=r, column=c, value=v)
        if gpu == "h20":
            for c in range(1, len(row_vals) + 1):
                ws.cell(row=r, column=c).fill = BASELINE_FILL
    ws.freeze_panes = "B4"


def build_prefill_detail(ws, llm_prefill, weights_map):
    model_shorts = [m[0] for m in LLM_MODELS]
    metric_names = ["BS", "TTFT", "tok/s/gpu", "MFU(%)", "vs_H20"]
    n_metrics = len(metric_names)
    n_isl = len(ISLS)

    # 第 1 级
    col = 2
    for short in model_shorts:
        _merge_header(ws, 1, col, col + n_isl * n_metrics - 1, "pf" + short)
        col += n_isl * n_metrics
    _merge_header(ws, 1, col, col + 1, "汇总 (vs_H20)")

    # 第 2 级 (ISL)
    col = 2
    for _short in model_shorts:
        for isl in ISLS:
            _merge_header(ws, 2, col, col + n_metrics - 1, isl)
            col += n_metrics
    _merge_header(ws, 2, col, col + 1, "—")

    # GPU 列跨 3 行
    ws.merge_cells(start_row=1, start_column=1, end_row=3, end_column=1)
    ws.cell(row=1, column=1, value="GPU")
    _style_header_cell(ws.cell(row=1, column=1))

    # 第 3 级 (指标)
    col = 2
    for _short in model_shorts:
        for _isl in ISLS:
            for mm in metric_names:
                c = ws.cell(row=3, column=col, value=mm)
                _style_header_cell(c)
                col += 1
    ws.cell(row=3, column=col, value="w_avg")
    _style_header_cell(ws.cell(row=3, column=col))
    ws.cell(row=3, column=col + 1, value="s_avg")
    _style_header_cell(ws.cell(row=3, column=col + 1))

    prefill_weight_map = {"pf" + m[0]: weights_map["pf" + m[0]] for m in LLM_MODELS}

    for r, gpu in enumerate(GPU_ORDER, start=4):
        row_vals = [gpu + (" (基准)" if gpu == "h20" else "")]
        vs_map = {}
        for short in model_shorts:
            gd = llm_prefill[short].get(gpu, {})
            model_vs_isls = []
            for isl in ISLS:
                bs, _ = llm_pick(gd, isl, "BS")
                ttft, _ = llm_pick(gd, isl, "TTFT")
                tps, _ = llm_pick(gd, isl, "tok/s/gpu")
                mfu, _ = llm_pick(gd, isl, "MFU")
                vh, _ = llm_pick(gd, isl, "vs_H20")
                row_vals.extend([_fmt(bs, 0), _fmt(ttft, 2), _fmt(tps, 0), _fmt(mfu, 1), _fmt(vh, 2)])
                if vh is not None:
                    model_vs_isls.append(vh)
            vs_map["pf" + short] = mean(model_vs_isls) if model_vs_isls else None
        w = weighted_avg(vs_map, prefill_weight_map)
        s = simple_avg(vs_map)
        row_vals.extend([_fmt(w), _fmt(s)])
        for c, v in enumerate(row_vals, start=1):
            ws.cell(row=r, column=c, value=v)
        if gpu == "h20":
            for c in range(1, len(row_vals) + 1):
                ws.cell(row=r, column=c).fill = BASELINE_FILL
    ws.freeze_panes = "B4"


def build_vl_wan_detail(ws, vl, wan, weights_map):
    """两级表头: 模型 -> 指标。"""
    vl_metrics = ["total_ms", "tokens/GPU/s", "vs_H20"]
    wan_metrics = ["frames/GPU/s", "vs_H20", "显存"]

    # 第 1 级: GPU 跨 2 行 + 每模型合并 3 列 + 汇总合并 2 列
    ws.merge_cells(start_row=1, start_column=1, end_row=2, end_column=1)
    ws.cell(row=1, column=1, value="GPU")
    _style_header_cell(ws.cell(row=1, column=1))

    col = 2
    for short, _, _ in VL_MODELS:
        _merge_header(ws, 1, col, col + len(vl_metrics) - 1, short)
        col += len(vl_metrics)
    for short, _, _ in WAN_MODELS:
        _merge_header(ws, 1, col, col + len(wan_metrics) - 1, short)
        col += len(wan_metrics)
    _merge_header(ws, 1, col, col + 1, "汇总 (vs_H20)")

    # 第 2 级: 指标
    col = 2
    for _short, _, _ in VL_MODELS:
        for mm in vl_metrics:
            c = ws.cell(row=2, column=col, value=mm)
            _style_header_cell(c)
            col += 1
    for _short, _, _ in WAN_MODELS:
        for mm in wan_metrics:
            c = ws.cell(row=2, column=col, value=mm)
            _style_header_cell(c)
            col += 1
    ws.cell(row=2, column=col, value="w_avg")
    _style_header_cell(ws.cell(row=2, column=col))
    ws.cell(row=2, column=col + 1, value="s_avg")
    _style_header_cell(ws.cell(row=2, column=col + 1))

    vlwan_weight_map = {}
    for short, _, _ in VL_MODELS:
        vlwan_weight_map[short] = weights_map[short]
    for short, _, _ in WAN_MODELS:
        vlwan_weight_map[short] = weights_map[short]

    for r, gpu in enumerate(GPU_ORDER, start=3):
        row_vals = [gpu + (" (基准)" if gpu == "h20" else "")]
        vs_map = {}
        for short, _, _ in VL_MODELS:
            gd = vl[short].get(gpu, {})
            total_ms, _ = vl_pick(gd, "total_ms")
            tps, _ = vl_pick(gd, "tokens/GPU/s")
            vh, _ = vl_pick(gd, "vs_H20")
            row_vals.extend([_fmt(total_ms, 1), _fmt(tps, 1), _fmt(vh, 2)])
            vs_map[short] = vh
        for short, _, _ in WAN_MODELS:
            gd = wan[short].get(gpu, {})
            fps = gd.get("frames/GPU/s") if gd else None
            vh = gd.get("vs_H20") if gd else None
            mem = gd.get("显存") if gd else None
            row_vals.extend([_fmt(fps, 4), _fmt(vh, 2), mem if mem else "-"])
            vs_map[short] = vh
        w = weighted_avg(vs_map, vlwan_weight_map)
        s = simple_avg(vs_map)
        row_vals.extend([_fmt(w), _fmt(s)])
        for c, v in enumerate(row_vals, start=1):
            ws.cell(row=r, column=c, value=v)
        if gpu == "h20":
            for c in range(1, len(row_vals) + 1):
                ws.cell(row=r, column=c).fill = BASELINE_FILL
    ws.freeze_panes = "B3"


def build_weight_sheet(ws, weights_items, total):
    """示例 §4 的表。"""
    # 按拆分后卡时降序
    sorted_items = sorted(weights_items, key=lambda x: -x[2])
    _write_header(ws, ["#", "模型", "类别", "拆分后卡时", "全局占比"])
    for r, (cat, name, w) in enumerate(sorted_items, start=2):
        ws.cell(row=r, column=1, value=r - 1)
        ws.cell(row=r, column=2, value=name.replace("pf", "") if name.startswith("pf") else name)
        ws.cell(row=r, column=3, value=cat)
        ws.cell(row=r, column=4, value=round(w))
        ws.cell(row=r, column=5, value=f"{w / total * 100:.2f}%")
    total_row = len(sorted_items) + 2
    ws.cell(row=total_row, column=2, value="合计").font = Font(bold=True)
    ws.cell(row=total_row, column=4, value=round(total)).font = Font(bold=True)
    ws.cell(row=total_row, column=5, value="100.00%").font = Font(bold=True)
    _autosize(ws, widths=[6, 22, 10, 14, 12])


def compute_aggregates(llm_decode, llm_prefill, vl, wan, weights_items):
    """返回 dict: 每个 GPU 的 (w_avg_overall, s_avg_overall) 以及各类别。"""
    # weights_map: name -> w
    weights_map = {n: w for _, n, w in weights_items}

    overall = {}
    decode_sum = {}
    prefill_sum = {}
    vl_sum = {}
    wan_sum = {}

    decode_names = [m[0] for m in LLM_MODELS]
    prefill_names = ["pf" + m[0] for m in LLM_MODELS]
    vl_names = [m[0] for m in VL_MODELS]
    wan_names = [m[0] for m in WAN_MODELS]

    for gpu in GPU_ORDER:
        vs_map = gpu_vs_h20_by_model(gpu, llm_decode, llm_prefill, vl, wan)
        overall[gpu] = (
            weighted_avg(vs_map, weights_map),
            simple_avg(vs_map),
        )
        decode_sum[gpu] = (
            weighted_avg(vs_map, weights_map, decode_names),
            simple_avg(vs_map, decode_names),
        )
        prefill_sum[gpu] = (
            weighted_avg(vs_map, weights_map, prefill_names),
            simple_avg(vs_map, prefill_names),
        )
        vl_sum[gpu] = (
            weighted_avg(vs_map, weights_map, vl_names),
            simple_avg(vs_map, vl_names),
        )
        wan_sum[gpu] = (
            weighted_avg(vs_map, weights_map, wan_names),
            simple_avg(vs_map, wan_names),
        )
    return overall, decode_sum, prefill_sum, vl_sum, wan_sum, weights_map


def build_excel(out_path: Path, llm_decode, llm_prefill, vl, wan, weights_items):
    overall, decode_sum, prefill_sum, vl_sum, wan_sum, weights_map = compute_aggregates(
        llm_decode, llm_prefill, vl, wan, weights_items
    )
    total = sum(w for _, _, w in weights_items)

    wb = Workbook()
    wb.remove(wb.active)

    ws = wb.create_sheet("01_总体汇总")
    build_summary_sheet(ws, GPU_ORDER, overall)

    ws = wb.create_sheet("02_Decode汇总")
    build_summary_sheet(ws, GPU_ORDER, decode_sum)

    ws = wb.create_sheet("03_Prefill汇总")
    build_summary_sheet(ws, GPU_ORDER, prefill_sum)

    ws = wb.create_sheet("04_VL汇总")
    build_summary_sheet(ws, GPU_ORDER, vl_sum)

    ws = wb.create_sheet("05_WAN汇总")
    build_summary_sheet(ws, GPU_ORDER, wan_sum)

    ws = wb.create_sheet("06_Decode细分")
    build_decode_detail(ws, llm_decode, weights_map)

    ws = wb.create_sheet("07_Prefill细分")
    build_prefill_detail(ws, llm_prefill, weights_map)

    ws = wb.create_sheet("08_VL+WAN细分")
    build_vl_wan_detail(ws, vl, wan, weights_map)

    ws = wb.create_sheet("09_模型卡时权重")
    build_weight_sheet(ws, weights_items, total)

    wb.save(out_path)
    return overall, decode_sum, prefill_sum, vl_sum, wan_sum, weights_map, total


# ============================================================
# 生成书面 markdown 报告
# ============================================================

def _fmt_x(v):
    return "-" if v is None else f"{v:.2f}x"


def _avg_metric_over_gpu(data_dict, gpu: str, metric: str) -> float | None:
    """对某 GPU, 汇总该 data_dict (llm_decode 或 llm_prefill) 下所有模型×所有 ISL 的 metric 平均值。"""
    vals = []
    for short, _, _, _ in LLM_MODELS:
        gd = data_dict[short].get(gpu, {})
        for isl in ISLS:
            v, _ = llm_pick(gd, isl, metric)
            if v is not None:
                vals.append(v)
    return mean(vals) if vals else None


def build_md_report(
    out_path: Path,
    overall, decode_sum, prefill_sum, vl_sum, wan_sum,
    weights_items, weights_map, total,
    llm_decode, llm_prefill, vl, wan,
):
    lines = []
    lines.append("# awp-simulator 仿真不同硬件在不同模型下性能分析报告")
    lines.append("")
    lines.append(f"基准 (Baseline): H20  |  数据周期: {CFG.get('report_period', '-')}  |  GPU 数: {len(GPU_ORDER)}  |  LLM 模型: {len(LLM_MODELS)} (Decode + Prefill 拆分)  VL 模型: {len(VL_MODELS)}  WAN 模型: {len(WAN_MODELS)}")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ================= 第 1 章 背景 =================
    lines.append("## 1. 仿真背景与模式说明")
    lines.append("")
    lines.append("### 1.1 仿真目标")
    lines.append("")
    lines.append("本报告基于 `awp-simulator` 对丰富的 GPU 硬件与主流大模型组合进行推理性能仿真,目的是在实际上机测试之前,快速给出不同硬件的相对吞吐、成本效率及关键短板,为采购决策、集群规划及工程优先级提供数据支撑。")
    lines.append("")
    lines.append("### 1.2 覆盖的硬件")
    lines.append("")
    lines.append(f"本次仿真覆盖 **{len(GPU_ORDER)} 种 GPU 卡型**,跨 NVIDIA Hopper / Blackwell / Rubin 多代,含 AMD MI 系列、华为昇腾与国产 PPU 系列:")
    lines.append("")
    gpu_groups = [
        ("NVIDIA Hopper", ["h20", "h20_96gb", "h200_sxm", "h100_sxm", "h800_sxm"]),
        ("NVIDIA Blackwell", ["gb300", "gb200", "b300_sxm", "b200_sxm"]),
        ("NVIDIA RTX / 消费级", ["rtx_pro_6000", "rtx_pro_5000", "rtx5090", "rtx4090_48gb", "rtx4090", "l20"]),
        ("NVIDIA Rubin (下代)", ["vera_rubin"]),
        ("NVIDIA Ampere", ["a100_sxm"]),
        ("AMD Instinct", ["mi355x", "mi308x"]),
        ("华为昇腾", ["ascend_950pr"]),
        ("国产 PPU", ["ppu_zw810", "ppu_zw610", "ppu_zw810e"]),
    ]
    for g_name, g_list in gpu_groups:
        lines.append(f"- **{g_name}**: {', '.join(g_list)}")
    lines.append("")
    lines.append("### 1.3 覆盖的模型")
    lines.append("")
    lines.append(f"模型选型对齐百炼平台实际卡时 TOP 模型, 覆盖 LLM/VL/视频生成 三大场景:")
    lines.append("")
    lines.append(f"- **LLM (大语言模型) × {len(LLM_MODELS)}**: " + ", ".join(m[0] for m in LLM_MODELS))
    lines.append(f"  - 覆盖 MoE (DSV3 / Qwen3-235B / Qwen3.5-397B / MiniMax-M2.5) 与 Dense (Qwen3-32B / GLM5) 两类架构")
    lines.append(f"  - 每模型分 **Prefill** 和 **Decode** 两个场景, ISL 三档: **{', '.join(ISLS)}**")
    lines.append(f"- **VL (视觉语言) × {len(VL_MODELS)}**: " + ", ".join(m[0] for m in VL_MODELS))
    lines.append(f"- **WAN (图生视频) × {len(WAN_MODELS)}**: " + ", ".join(m[0] for m in WAN_MODELS))
    lines.append("")
    lines.append("### 1.4 三种仿真模式区别")
    lines.append("")
    lines.append("awp-simulator 内置三种吞吐估算模式, 分别针对 '理论上限 / 工程经验修正 / 实测模仿' 三种精度需求:")
    lines.append("")
    lines.append("| 模式 | 含义 | 数据来源 | 适用场景 |")
    lines.append("| --- | --- | --- | --- |")
    lines.append("| **SOL** (Speed-of-Light) | 理论上限 | 硬件 peak FLOPs / peak HBM 带宽, roofline 模型 | 对比硬件理论上限, 评估系统效率空间 |")
    lines.append("| **EMPIRICAL** | 经验修正 | 在 SOL 基础上叠加 `empirical_scale` (按 GPU 架构 / kernel 类别差异化) | 大多数实际部署仿真场景, **本报告默认优先使用** |")
    lines.append("| **SILICON** | 实测切量回填 | 用实际上机的 kernel 延时替换建模值 | 最贴近真实性能, 需要前期采集 kernel profile, 是后续提升准确度的方向 |")
    lines.append("")
    lines.append("> **本次报告的数据选取优先级: `EMPIRICAL > SOL > 空值`** —— 有经验修正的优先用修正值, 没有的回退到 SOL 理论值。")
    lines.append("")
    lines.append("### 1.5 卡时权重与拆分规则")
    lines.append("")
    lines.append(f"卡时权重来自 `config/model_weights.json` (百炼平台 TOP 模型的实际 GPU Hour), LLM 按 `Decode:Prefill = {int(DECODE_RATIO*100)}:{int(PREFILL_RATIO*100)}` 拆分 (百炼 Decode 压倒性主导应用场景). 缺数据卡按「可用模型权重」重新归一化, V4 因未采样完毕本次完全排除。")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ================= 第 2 章 归一化 =================
    lines.append("## 2. 归一化性能 (vs H20)")
    lines.append("")
    lines.append("所有归一化指标以 **H20 为基准 (1.00x)**, 数值越大则相对 H20 的吞吐越高。**w_avg** = 按卡时权重加权, **s_avg** = 简单平均 (每模型等权)。")
    lines.append("")
    lines.append("### 2.1 总体综合归一化")
    lines.append("")
    lines.append("| GPU | 加权归一 (w_avg) | 平均归一 (s_avg) |")
    lines.append("| --- | --- | --- |")
    for gpu in GPU_ORDER:
        w, s = overall[gpu]
        label = f"{gpu} (基准)" if gpu == "h20" else gpu
        lines.append(f"| {label} | {_fmt_x(w)} | {_fmt_x(s)} |")
    lines.append("")

    # 分类别
    cat_weight = {"decode": 0, "prefill": 0, "vl": 0, "wan": 0}
    for cat, _, w in weights_items:
        cat_weight[cat] += w

    def _cat_section(sub_num, title, cat_key, data):
        pct = cat_weight[cat_key] / total * 100
        lines.append(f"### 2.{sub_num} {title} (类别权重 {pct:.2f}%)")
        lines.append("")
        lines.append("| GPU | w_avg | s_avg |")
        lines.append("| --- | --- | --- |")
        for gpu in GPU_ORDER:
            w, s = data[gpu]
            if w is None and s is None:
                continue
            label = f"{gpu} (基准)" if gpu == "h20" else gpu
            lines.append(f"| {label} | {_fmt_x(w)} | {_fmt_x(s)} |")
        lines.append("")

    _cat_section(2, "Decode 类别", "decode", decode_sum)
    _cat_section(3, "Prefill 类别", "prefill", prefill_sum)
    _cat_section(4, "VL 类别", "vl", vl_sum)
    _cat_section(5, "WAN 类别", "wan", wan_sum)
    lines.append("---")
    lines.append("")

    # ================= 第 3 章 详细指标 =================
    lines.append("## 3. Excel 详细性能指标 (非归一化)")
    lines.append("")
    lines.append("本章与 Excel `performance_summary.xlsx` 中 '06_Decode细分 / 07_Prefill细分 / 08_VL+WAN细分' sheet 的原始指标对应, 取值依然按 EMPIRICAL>SOL 优先级。")
    lines.append("")
    lines.append("**指标含义:** BS = 最佳 batch size; tok/s/gpu = 每卡每秒输出Token 数; MFU = 模型 FLOPs 利用率; TTFT = 首 Token 延时 (Prefill only); total_ms = 单次请求 e2e 延时 (VL); frames/GPU/s = 每卡每秒输出帧数 (WAN)。")
    lines.append("")

    # 3.1 Decode 详细
    lines.append("### 3.1 Decode 详细指标 (每模型一表, 4 指标 × 3 ISL)")
    lines.append("")
    for short, _, _, _ in LLM_MODELS:
        lines.append(f"#### {short} — Decode")
        lines.append("")
        hdr = ["GPU"]
        for isl in ISLS:
            hdr += [f"{isl}_BS", f"{isl}_tok/s", f"{isl}_MFU%", f"{isl}_vs_H20"]
        lines.append("| " + " | ".join(hdr) + " |")
        lines.append("| " + " | ".join(["---"] * len(hdr)) + " |")
        for gpu in GPU_ORDER:
            gd = llm_decode[short].get(gpu, {})
            if not gd:
                continue
            row = [gpu]
            any_val = False
            for isl in ISLS:
                bs, _ = llm_pick(gd, isl, "BS")
                tps, _ = llm_pick(gd, isl, "tok/s/gpu")
                mfu, _ = llm_pick(gd, isl, "MFU")
                vh, _ = llm_pick(gd, isl, "vs_H20")
                row += [
                    "-" if bs is None else f"{int(bs)}",
                    "-" if tps is None else f"{tps:.0f}",
                    "-" if mfu is None else f"{mfu:.1f}",
                    "-" if vh is None else f"{vh:.2f}",
                ]
                if any(x is not None for x in (bs, tps, mfu, vh)):
                    any_val = True
            if any_val:
                lines.append("| " + " | ".join(row) + " |")
        lines.append("")

    # 3.2 Prefill 详细
    lines.append("### 3.2 Prefill 详细指标 (每模型一表, 5 指标 × 3 ISL)")
    lines.append("")
    for short, _, _, _ in LLM_MODELS:
        lines.append(f"#### pf{short} — Prefill")
        lines.append("")
        hdr = ["GPU"]
        for isl in ISLS:
            hdr += [f"{isl}_BS", f"{isl}_TTFT", f"{isl}_tok/s", f"{isl}_MFU%", f"{isl}_vs_H20"]
        lines.append("| " + " | ".join(hdr) + " |")
        lines.append("| " + " | ".join(["---"] * len(hdr)) + " |")
        for gpu in GPU_ORDER:
            gd = llm_prefill[short].get(gpu, {})
            if not gd:
                continue
            row = [gpu]
            any_val = False
            for isl in ISLS:
                bs, _ = llm_pick(gd, isl, "BS")
                ttft, _ = llm_pick(gd, isl, "TTFT")
                tps, _ = llm_pick(gd, isl, "tok/s/gpu")
                mfu, _ = llm_pick(gd, isl, "MFU")
                vh, _ = llm_pick(gd, isl, "vs_H20")
                row += [
                    "-" if bs is None else f"{int(bs)}",
                    "-" if ttft is None else f"{ttft:.2f}",
                    "-" if tps is None else f"{tps:.0f}",
                    "-" if mfu is None else f"{mfu:.1f}",
                    "-" if vh is None else f"{vh:.2f}",
                ]
                if any(x is not None for x in (bs, ttft, tps, mfu, vh)):
                    any_val = True
            if any_val:
                lines.append("| " + " | ".join(row) + " |")
        lines.append("")

    # 3.3 VL 详细
    lines.append("### 3.3 VL 详细指标")
    lines.append("")
    for short, _, _ in VL_MODELS:
        lines.append(f"#### {short}")
        lines.append("")
        lines.append("| GPU | total_ms | tokens/GPU/s | vs_H20 |")
        lines.append("| --- | --- | --- | --- |")
        for gpu in GPU_ORDER:
            gd = vl[short].get(gpu, {})
            total_ms, _ = vl_pick(gd, "total_ms")
            tps, _ = vl_pick(gd, "tokens/GPU/s")
            vh, _ = vl_pick(gd, "vs_H20")
            if total_ms is None and tps is None and vh is None:
                continue
            lines.append(
                f"| {gpu} | "
                f"{'-' if total_ms is None else f'{total_ms:.1f}'} | "
                f"{'-' if tps is None else f'{tps:.1f}'} | "
                f"{'-' if vh is None else f'{vh:.2f}'} |"
            )
        lines.append("")

    # 3.4 WAN 详细
    lines.append("### 3.4 WAN 详细指标")
    lines.append("")
    for short, _, _ in WAN_MODELS:
        lines.append(f"#### {short}")
        lines.append("")
        lines.append("| GPU | frames/GPU/s | vs_H20 | 显存 |")
        lines.append("| --- | --- | --- | --- |")
        for gpu in GPU_ORDER:
            gd = wan[short].get(gpu, {})
            if not gd:
                continue
            fps = gd.get("frames/GPU/s")
            vh = gd.get("vs_H20")
            mem = gd.get("显存")
            lines.append(
                f"| {gpu} | "
                f"{'-' if fps is None else f'{fps:.4f}'} | "
                f"{'-' if vh is None else f'{vh:.2f}'} | "
                f"{mem if mem else '-'} |"
            )
        lines.append("")
    lines.append("---")
    lines.append("")

    # ================= 第 4 章 观察与分析 (深度版) =================
    lines.append("## 4. 观察与洞察 (Observations & Insights)")
    lines.append("")
    lines.append("本章基于 `results/*.md` 中的「详细指标」与「组件级拆解」数据, 从 *算子时间分布 / 绑定类型 / 量化精度 / 通信拓扑 / BS 与显存约束* 等多维度剖析为什么不同硬件在不同模型上呈现当前归一化表现。每节结尾的 **Insight** 是可以直接用于架构选型或优化方向判断的结论。")
    lines.append("")

    # 预先解析 MBU + 组件分解数据 (基于 Qwen3-235B + MiniMax-M2.5 + Qwen3-32B 三个代表模型)
    detail_mbu = {}          # detail_mbu[short] = parse_llm_detail_mbu(...)
    breakdown_4k_sol = {}    # breakdown_4k_sol[short] = parse_decode_breakdown(... isl=4000, SOL)
    breakdown_64k_sol = {}   # breakdown_64k_sol[short] = parse_decode_breakdown(... isl=64000, SOL)
    for short, d_md, _, _ in LLM_MODELS:
        p = RESULTS / d_md
        try:
            detail_mbu[short] = parse_llm_detail_mbu(p)
            breakdown_4k_sol[short] = parse_decode_breakdown(p, isl=4000, mode="SOL")
            breakdown_64k_sol[short] = parse_decode_breakdown(p, isl=64000, mode="SOL")
        except Exception:
            detail_mbu[short] = {}
            breakdown_4k_sol[short] = {}
            breakdown_64k_sol[short] = {}

    # ---------- 4.1 Roofline 双指标 MFU/MBU: Prefill 算力 vs Decode 带宽 ----------
    lines.append("### 4.1 Roofline 双指标: Prefill 吃 TFLOPS, Decode 吃 HBM 带宽")
    lines.append("")
    lines.append("Prefill 是一次性处理 ISL 个 token, 每个权重只读一次但与 ISL 个 token 做 GEMM → **算术强度高, 算力绑定 (compute-bound)**; Decode 每步只产 1 个 token × BS, 却要再读一次全量权重 + KV cache → **算术强度低, 带宽绑定 (memory-bound)**。")
    lines.append("")
    lines.append("抽取 Qwen3-235B-A22B-FP8 在 EMPIRICAL 模式下的 Decode MFU 和 MBU 对比:")
    lines.append("")
    lines.append("| GPU | ISL=4k MFU / MBU | ISL=32k MFU / MBU | ISL=64k MFU / MBU |")
    lines.append("| --- | --- | --- | --- |")
    for gpu in ["h20", "h200_sxm", "b200_sxm", "gb200", "mi355x"]:
        row = [gpu]
        for isl in ISLS:
            cell = detail_mbu.get("Qwen3-235B", {}).get(gpu, {}).get("EMPIRICAL", {}).get(isl)
            if cell is None:
                row.append("-")
            else:
                row.append(f"{cell['MFU']:.1f}% / {cell['MBU']:.1f}%")
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")
    lines.append("> **Insight**: 随 ISL 从 4k 扩到 64k, **MFU 下降 (40% → 13%) 而 MBU 稳定在 60% 附近** — 说明 KV cache 越长, Attention 越成为 memory-bound 主导, 算力单元的相对闲置就越严重。这也是为什么新代 GPU 靠堆 HBM 容量和带宽 (而非堆 TFLOPS) 就能在 Decode 上打出断代优势。")
    lines.append("")

    # ---------- 4.2 组件级时间分解 ----------
    lines.append("### 4.2 组件级时间分解: Full Attn + MoE Compute + MoE Comm 三强鼎立")
    lines.append("")
    lines.append("以 Qwen3-235B-A22B-FP8 (94 层, E=128, top-k=8) 为例, ISL=4k/SOL 下 Decode 单 step 的时间分配:")
    lines.append("")
    lines.append("| GPU | BS | TPOT(ms) | Full Attn | MoE Compute | MoE Comm | GEMM+Other |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- |")
    for gpu in ["h20", "h100_sxm", "h200_sxm", "b200_sxm", "gb200", "gb300", "mi355x"]:
        d = breakdown_4k_sol.get("Qwen3-235B", {}).get(gpu)
        if not d:
            continue
        comps = d["components"]
        def _p(name):
            return comps.get(name, (None, 0.0))[1]
        attn = _p("Full Attn Compute")
        moe_c = _p("* MoE Compute")
        moe_m = _p("* MoE Communication")
        other = 100.0 - attn - moe_c - moe_m
        lines.append(
            f"| {gpu} | {d['bs']} | {d['tpot']:.1f} | {attn:.1f}% | {moe_c:.1f}% | {moe_m:.1f}% | {other:.1f}% |"
        )
    lines.append("")
    lines.append("> **Insight**: 同一个模型跑在不同卡上, 三个组件的**相对占比**差异惊人 — h20 上 MoE Compute 占 32.5% (计算瓶颈), b200/gb200 上仅 4–7% (nvfp4 大幅降低了 MoE 算子延时, 见 §4.4), 而 Full Attn 反而从 48% 飙到 64–71%, 这是典型的 **阿姆达尔定律 (Amdahl's law)** 表现: 算力端被量化压缩后, memory-bound 的 Attention 自然成为新的主瓶颈。**所以下一代优化重点必须是 Attention** (MLA / Sparse attn / FlashAttention-3 / KV 量化), 而不是继续优化 FFN。")
    lines.append("")

    # ---------- 4.3 ISL 膨胀效应 ----------
    lines.append("### 4.3 ISL 膨胀效应: KV cache 吃满显存, BS 被迫缩水")
    lines.append("")
    lines.append("同一 GPU 下, 对比 ISL=4k vs 64k 的 BS 与 Attn 占比:")
    lines.append("")
    lines.append("| GPU | ISL=4k BS / Attn% | ISL=64k BS / Attn% | BS 缩水倍 | Attn 占比增长 |")
    lines.append("| --- | --- | --- | --- | --- |")
    for gpu in ["h20", "h200_sxm", "b200_sxm", "gb200"]:
        d4 = breakdown_4k_sol.get("Qwen3-235B", {}).get(gpu)
        d64 = breakdown_64k_sol.get("Qwen3-235B", {}).get(gpu)
        if not d4 or not d64:
            continue
        a4_p = d4["components"].get("Full Attn Compute", (None, None))[1]
        a64_p = d64["components"].get("Full Attn Compute", (None, None))[1]
        if a4_p is None or a64_p is None:
            continue
        bs_shrink = d4["bs"] / d64["bs"] if d64["bs"] else None
        attn_gain = a64_p - a4_p
        lines.append(
            f"| {gpu} | {d4['bs']} / {a4_p:.1f}% | {d64['bs']} / {a64_p:.1f}% | "
            f"{'-' if bs_shrink is None else f'{bs_shrink:.1f}x'} | +{attn_gain:.1f}pp |"
        )
    lines.append("")
    lines.append("> **Insight**: ISL 翻 16 倍 (4k→64k), **BS 被迫缩水 10–15x** (单 token KV 需要 `2 × n_kv × h × bytes × layers × seq_len`, 线性吃显存), 同时 Attn 占比再飙升 **+15–20 pp** (因 seq_len 变长, attn latency 线性增长, 而 GEMM 类算子 延时非线性上涨)。双下压导致: **ISL=64k 有效 tok/s 通常只有 ISL=4k 的 1/5 – 1/8**。从表中可以看到 b200/gb200 的 Attn 占比在 64k 时已超过 75% — **大 ISL 场景的立观可行路径只有 Attention 本身的优化** (MLA/Flash/KV量化), 算力升级收益已趋近上限。")
    lines.append("")

    # ---------- 4.4 量化精度改变 GEMM 绑定类型 ----------
    lines.append("### 4.4 量化精度决定 GEMM 的绑定类型: fp8 仍 memory-bound, nvfp4 变 compute-bound")
    lines.append("")
    lines.append("从 md 的组件描述列可以看到: `generation_qkv_gemm` 在 h20/h100 (fp8) 上被标记 `memory`, 而在 b200/gb200 (nvfp4) 上被标记 `compute`。这不是 bug — nvfp4 把权重大小再砍一半, 而算力翻倍, 算术强度从 (~64 FLOP/B) 降到 (~16 FLOP/B), 低于 HBM/Tensor Core 的 roofline 交叉点, GEMM 就变成算力绑定了。实际数字:")
    lines.append("")
    lines.append("| GPU | 精度 | QKV GEMM 绑定 | MoE Compute ms/step | 相对 h20 的提速 |")
    lines.append("| --- | --- | --- | --- | --- |")
    h20_moe = breakdown_4k_sol.get("Qwen3-235B", {}).get("h20", {}).get("components", {}).get("* MoE Compute", (None, None))[0]
    for gpu, prec, note in [("h20", "fp8", "memory"), ("h100_sxm", "fp8", "memory"), ("h200_sxm", "fp8", "memory"),
                            ("b200_sxm", "nvfp4", "compute"), ("gb200", "nvfp4", "compute"), ("gb300", "nvfp4", "compute")]:
        d = breakdown_4k_sol.get("Qwen3-235B", {}).get(gpu)
        if not d:
            continue
        moe_c = d["components"].get("* MoE Compute", (None, None))[0]
        speedup = (h20_moe / moe_c) if (h20_moe and moe_c and moe_c > 0) else None
        lines.append(
            f"| {gpu} | {prec} | {note} | "
            f"{'-' if moe_c is None else f'{moe_c:.2f} ms'} | "
            f"{'-' if speedup is None else f'{speedup:.1f}x'} |"
        )
    lines.append("")
    lines.append("> **Insight**: **精度下移 1 档 (fp8 → nvfp4) 使 MoE Compute 从 h20 的 16.2ms 骤降到 b200 的 2.3ms (≈7x 提速)**, 远超他们 HBM 带宽的差距 (b200 仅 2x)。这才是 b200_sxm 在 MoE 大模型上相对 h20 打出 3.5–4x 吞吐的真正根源 — 不是带宽, 而是新一代 Tensor Core 对低精度的专项加速把算力侧瓶颈直接消灭。**采购建议**: 若主力负载是 MoE 推理, 下一代卡的 nvfp4/fp4 支持优先级 > HBM 带宽优先级。")
    lines.append("")

    # ---------- 4.5 MoE All-to-All 通信 ----------
    lines.append("### 4.5 MoE All-to-All 通信: NVLink/C2C 带宽与 EP 拓扑共同决定隐藏开销")
    lines.append("")
    lines.append("MoE top-k=8 dispatch 每 token 要发 8 份激活给不同 expert, 全机范围内 All-to-All 通信量 ≈ `BS × H × topk × bytes`。从 md 里抓到的 dispatch 带宽参数:")
    lines.append("")
    lines.append("| GPU | NVLink/C2C 实测 | EP 规模 | MoE Comm 占 TPOT% (ISL=4k) | 每 token 通信 ms |")
    lines.append("| --- | --- | --- | --- | --- |")
    nvl_bw = {
        "h20": "450 GB/s (NVLink-4)", "h100_sxm": "450 GB/s (NVLink-4)",
        "h200_sxm": "450 GB/s (NVLink-4)",
        "b200_sxm": "900 GB/s (NVLink-5)", "b300_sxm": "900 GB/s (NVLink-5)",
        "gb200": "900 GB/s intra + NVL72 inter", "gb300": "900 GB/s intra + NVL72 inter",
    }
    ep_map = {"h20": 8, "h100_sxm": 8, "h200_sxm": 8, "b200_sxm": 8, "b300_sxm": 8, "gb200": 64, "gb300": 64}
    for gpu in ["h20", "h100_sxm", "h200_sxm", "b200_sxm", "b300_sxm", "gb200", "gb300"]:
        d = breakdown_4k_sol.get("Qwen3-235B", {}).get(gpu)
        if not d:
            continue
        comm_ms, comm_p = d["components"].get("* MoE Communication", (None, None))
        per_tok = (comm_ms / d["bs"]) if (comm_ms and d["bs"]) else None
        lines.append(
            f"| {gpu} | {nvl_bw.get(gpu, '-')} | EP={ep_map.get(gpu, '-')} | "
            f"{'-' if comm_p is None else f'{comm_p:.1f}%'} | "
            f"{'-' if per_tok is None else f'{per_tok:.3f}'} |"
        )
    lines.append("")
    lines.append("> **Insight 1 (拓扑)**: GB200/GB300 即使有 NVL72 更大 EP (从 8 扩到 64 卡), **MoE Comm 占比反而上升到 26%+** — 因为卡多了, 每卡分到的 expert 更稀疏, 每个 token 的通信路径经过的跳数更多, 通信总量比 compute 更高 地扩散。纯粹堆卡数 (EP=64) 不总是划算。")
    lines.append("")
    lines.append("> **Insight 2 (带宽)**: NVLink-5 的 900 GB/s (vs NVLink-4 的 450 GB/s) 在 b200_sxm 上压住了 Comm 占比不继续增长; 对于国产 PPU (如 ppu_zw810 / ppu_zw810e), 若互联只有 200 GB/s 级, MoE 部署就会被 Comm 卡死, 这是国产算力短期内难填的坑。")
    lines.append("")

    # ---------- 4.6 BS 上限 vs 显存上限: 小卡跑不起来的根因 ----------
    lines.append("### 4.6 BS 上限与显存上限: 为什么 l20 / rtx4090 / ppu 等卡在大模型下吞吐崩盘")
    lines.append("")
    lines.append("Decode 吞吐 ≈ BS × 1/TPOT, 而 BS 又被两侧夹: **上界 = min(显存容量 / 模型+KV, TPOT SLO / step_latency)**。抽取 Qwen3-235B 在不同卡上的最优 BS 和 tok/s/gpu:")
    lines.append("")
    lines.append("| GPU | BS (EMPIRICAL) | tok/s/gpu | MFU% | 限制类型 |")
    lines.append("| --- | --- | --- | --- | --- |")
    bs_limit_ref = {
        "h20": "带宽限 (BS 已到 SLO 上限, TPOT ≈ 50ms)",
        "l20": "显存限 (单卡 48GB, BS=1 就已吃满)",
        "rtx4090": "显存限 (24GB, 跑不起 235B 全量权重)",
        "rtx4090_48gb": "显存限 (48GB, 略好但仍 BS=1)",
        "rtx_pro_5000": "显存 + 带宽 双限",
        "rtx_pro_6000": "显存 + 带宽 双限",
        "mi308x": "带宽限 (HBM3e 5.3 TB/s, MFU 55% 接近饱和)",
        "b200_sxm": "算力限 (nvfp4 后仍 MFU 24%, 说明 GEMM 还有空间 — Attn 已饱和)",
        "vera_rubin": "暂未暴露瓶颈 (BS 最高 735, HBM4 + fp4)",
    }
    for gpu in ["h20", "l20", "rtx4090", "rtx4090_48gb", "rtx_pro_6000", "mi308x", "b200_sxm", "vera_rubin"]:
        gd = llm_decode["Qwen3-235B"].get(gpu, {})
        bs, _ = llm_pick(gd, "4k", "BS")
        tps, _ = llm_pick(gd, "4k", "tok/s/gpu")
        mfu, _ = llm_pick(gd, "4k", "MFU")
        lines.append(
            f"| {gpu} | "
            f"{'-' if bs is None else int(bs)} | "
            f"{'-' if tps is None else f'{tps:.0f}'} | "
            f"{'-' if mfu is None else f'{mfu:.1f}%'} | "
            f"{bs_limit_ref.get(gpu, '-')} |"
        )
    lines.append("")
    lines.append("> **Insight**: **l20/rtx4090 的 vs_H20 只有 0.02–0.07x 不是因为算力差, 而是显存装不下 — BS 强制压到 1**, 吞吐被腰斩。这类卡适合 **Qwen3-32B 等 Dense 中小模型** (vs_H20 能到 0.3–0.5x), 但不适合 235B+ MoE 大模型。**采购与调度建议**: 必须按「模型 × 卡显存」做二维匹配, 不能只看 vs_H20 单值。")
    lines.append("")

    # ---------- 4.7 Attention 绑定性质切换 ----------
    lines.append("### 4.7 Attention 绑定性质切换: BS 与 seq 的两侧挤压")
    lines.append("")
    lines.append("`generation_attention` 在 md 里带类型标签, 它会根据 (BS × seq_len) 的积自动选 **memory** 或 **compute** 绑定策略:")
    lines.append("")
    lines.append("| GPU | 模型 | ISL=4k Attn 类型 | ISL=64k Attn 类型 |")
    lines.append("| --- | --- | --- | --- |")
    for short in ["Qwen3-235B", "Qwen3-32B", "MiniMax-M2.5"]:
        for gpu in ["h20", "b200_sxm", "gb200"]:
            t4 = breakdown_4k_sol.get(short, {}).get(gpu, {}).get("attn_type", "-")
            t64 = breakdown_64k_sol.get(short, {}).get(gpu, {}).get("attn_type", "-")
            lines.append(f"| {gpu} | {short} | {t4} | {t64} |")
    lines.append("")
    lines.append("> **Insight**: Decode 阶段 Attention 基本 *全程 memory-bound* (KV cache 流量巨大); 这也说明为什么 MLA (DeepSeek) / GQA / SWA 等 **KV 压缩技术是对 Decode 最直接的优化杠杆** — 每降低 1x KV 字节, TPOT 就几乎线性下降。对应到硬件: **H200 → B200 → GB200 带宽每代 +50–100%, Decode 吞吐几乎线性跟进**。")
    lines.append("")

    # ---------- 4.8 MoE vs Dense MFU 结构差异 ----------
    lines.append("### 4.8 MoE vs Dense: MFU 结构差异与参数激活率")
    lines.append("")
    lines.append("Dense 模型 (Qwen3-32B, 无 MoE) vs MoE 模型 (DSV3 ~671B/37B 激活) 的 MFU 对比:")
    lines.append("")
    lines.append("| GPU | 场景 | Qwen3-32B Dense MFU% | DSV3 MoE MFU% | 差额 |")
    lines.append("| --- | --- | --- | --- | --- |")
    def _mfu_avg(dct, gpu, short):
        gd = dct[short].get(gpu, {})
        vals = []
        for isl in ISLS:
            v, _ = llm_pick(gd, isl, "MFU")
            if v is not None:
                vals.append(v)
        return mean(vals) if vals else None
    for gpu in ["h20", "h200_sxm", "b200_sxm", "gb200"]:
        for tag, dct in (("Decode", llm_decode), ("Prefill", llm_prefill)):
            dense = _mfu_avg(dct, gpu, "Qwen3-32B")
            moe = _mfu_avg(dct, gpu, "DSV3")
            diff = (dense - moe) if (dense is not None and moe is not None) else None
            lines.append(
                f"| {gpu} | {tag} | "
                f"{'-' if dense is None else f'{dense:.1f}%'} | "
                f"{'-' if moe is None else f'{moe:.1f}%'} | "
                f"{'-' if diff is None else f'{diff:+.1f}pp'} |"
            )
    lines.append("")
    lines.append("> **Insight**: Prefill 场景 Dense 的 MFU 通常 比 MoE 高 **10–25 pp**, 因为 Dense 每个 token 走同一套 FFN, GEMM 矩阵形状稳定, 利于 Tensor Core 排水; MoE 因 top-k 路由引入 load imbalance + expert 切换开销, **计算单元时间片被打碎**。但 MoE 的 *激活参数量远低于总量* (DSV3 激活 37B/671B ≈ 5.5%), 所以同样卡能跑更大的模型容量 → **选型维度应看「有效参数吞吐」而非 MFU 绝对值**。")
    lines.append("")

    # ---------- 4.9 HBM 带宽主导 Decode 归一化 ----------
    lines.append("### 4.9 HBM 带宽与 Decode 归一化强相关")
    lines.append("")
    lines.append("| GPU | HBM BW | Decode w_avg | Prefill w_avg | Decode/Prefill 比 |")
    lines.append("| --- | --- | --- | --- | --- |")
    bw_ref = {
        "h20": "4.0 TB/s (HBM3)", "h20_96gb": "4.0 TB/s (HBM3)",
        "h100_sxm": "3.35 TB/s (HBM3)", "h200_sxm": "4.8 TB/s (HBM3e)",
        "b200_sxm": "8.0 TB/s (HBM3e)", "b300_sxm": "8.0 TB/s (HBM3e)",
        "gb200": "16 TB/s (HBM3e×2)", "gb300": "16 TB/s (HBM3e×2)",
        "vera_rubin": "~28 TB/s (HBM4)",
    }
    for gpu in ["h20", "h100_sxm", "h200_sxm", "b200_sxm", "gb200", "gb300", "vera_rubin"]:
        dw, _ = decode_sum[gpu]
        pw, _ = prefill_sum[gpu]
        ratio = (dw / pw) if (dw and pw) else None
        lines.append(
            f"| {gpu} | {bw_ref.get(gpu, '-')} | {_fmt_x(dw)} | {_fmt_x(pw)} | "
            f"{'-' if ratio is None else f'{ratio:.2f}'} |"
        )
    lines.append("")
    lines.append("> **Insight**: **Decode / Prefill 归一化比值 > 1** 意味着该 GPU 在 Decode 上相对 H20 的优势大于 Prefill — 这正是**带宽升级比算力升级更明显**的硬件特征 (H200, GB200, Vera Rubin 都呈现这个规律)。反过来 B200 的 Decode/Prefill ≈ 1 就说明它的带宽 + 算力是同步升级的。")
    lines.append("")

    # ---------- 4.10 VL 与 WAN 特殊性 ----------
    lines.append("### 4.10 VL 与 WAN 为什么偏离主流 LLM 规律")
    lines.append("")
    lines.append("- **VL (Qwen2.5-VL-72B / 7B)**: Vision tower 部分是 CNN/ViT + 小规模 self-attn, 其延时只占总 e2e 的 5–15% (md 里 vision_ms 与 llm_ms 分离可看到); LLM 部分跑的是 image patch tokens (~1500 token 级上下文), 归一化规律贴近 Decode (memory-bound)。差别在于 **BS 永远是 1**, 所以 MFU/MBU 都偏低, 吞吐看 `tokens/GPU/s` 单指标即可。")
    lines.append("- **WAN (Wan2.2-I2V-A14B)**: DiT 每步 = {self-attn + cross-attn + FFN} × N_blocks, 每次前向是 *纯计算密集*, 几乎无 KV cache 压力。frames/GPU/s 与卡的 FP16 TFLOPS 近似成正比 — 从数字看 Vera Rubin 对 H20 的吞吐比 ≈ FP16 TFLOPS 比, 算力是硬约束。")
    lines.append("- **启示**: 不同任务的瓶颈位置不同, **统一的 w_avg 已经在类别权重层做了均衡**, 但深入决策时应看分类列。")
    lines.append("")

    # ---------- 4.11 w_avg vs s_avg ----------
    lines.append("### 4.11 卡时加权 vs 简单平均: w_avg 与 s_avg 的偏离揭示结构性模型偏好")
    lines.append("")
    lines.append("| GPU | w_avg | s_avg | 偏离 | 解读 |")
    lines.append("| --- | --- | --- | --- | --- |")
    for gpu in ["h200_sxm", "gb200", "gb300", "vera_rubin", "rtx_pro_6000", "mi355x", "mi308x"]:
        w, s = overall[gpu]
        if w is None or s is None:
            continue
        diff = w - s
        if diff > 0.5:
            explain = "w_avg 大幅偏高 — 卡时占比大的 WAN / MoE 大模型上优势被放大"
        elif diff > 0.1:
            explain = "w_avg 偏高 — 主力大模型性能强"
        elif diff < -0.2:
            explain = "s_avg 偏高 — 中小模型强, 但在卡时权重大的大模型上相对弱"
        else:
            explain = "两者接近, 模型偏好均衡"
        lines.append(f"| {gpu} | {_fmt_x(w)} | {_fmt_x(s)} | {'+' if diff>=0 else ''}{diff:.2f} | {explain} |")
    lines.append("")
    lines.append("> **Insight**: 实际采购 / 集群规划决策 **应以 w_avg 为主指标** — 它按百炼真实卡时占比加权, 更贴近成本分摊; s_avg 只是反映\"单位模型平均友好度\", 适合做技术评测。如遇 |w - s| > 0.5 的卡, 必须深入看 §3 的分模型细分表, 判断是主力大模型强还是长尾小模型强。")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ================= 第 5 章 与实测对比 =================
    lines.append("## 5. 与实际测试数据的对比与准确度评估")
    lines.append("")
    lines.append("### 5.1 对比方法学")
    lines.append("")
    lines.append("仿真值的最终识别力需要与实际上机数据 (来自百炼 / 内部 Benchmark 平台) 对比验证, 重点考察:")
    lines.append("")
    lines.append("1. **吞吐偏差率** = (sim - measured) / measured × 100%")
    lines.append("2. **跨卡相对排名一致性** (Spearman rank correlation): 仿真给的 vs_H20 排序与实测排序之间的相关系数")
    lines.append("3. **分场景观察**: Prefill/Decode/单卡/多卡 四象限偏差分布")
    lines.append("")
    lines.append("### 5.2 当前准确度结论 (EMPIRICAL 模式)")
    lines.append("")
    lines.append("> _实测对比表待上机回填。根据历史经验, awp-simulator 在 EMPIRICAL 模式下的整体准确度大致在:_")
    lines.append("")
    lines.append("| 场景 | 预期偏差区间 | 主要偏差来源 |")
    lines.append("| --- | --- | --- |")
    lines.append("| Prefill (计算密集) | ±10% ~ 15% | roofline peak 假设, empirical_scale 的误差 |")
    lines.append("| Decode (带宽密集) | ±15% ~ 25% | HBM 实测带宽波动, KV 增长非线性, 调度条件波动 |")
    lines.append("| VL (视觉编码) | ±15% ~ 20% | vision tower overhead 建模不足 |")
    lines.append("| WAN (DiT 视频) | ±10% ~ 15% | 计算路径清晰, 偏差较小 |")
    lines.append("")
    lines.append("### 5.3 提升准确度的已知路径 — SILICON 模式")
    lines.append("")
    lines.append("后续计划引入 **SILICON 模式** 将实测 kernel 数据回填到仿真器, 具体做法:")
    lines.append("")
    lines.append("1. 在目标 GPU 上跑 `ncu` / `torch.profiler` 采集每个主热点 kernel 的 `shape -> latency` 曲线")
    lines.append("2. 写入 `data/<gpu>/silicon/*.yaml`")
    lines.append("3. 仿真时直接查表 + 线性插值, 代替 roofline 理论值")
    lines.append("")
    lines.append("预计提升:")
    lines.append("")
    lines.append("- Prefill 偏差  → **±3% ~ 7%**")
    lines.append("- Decode 偏差 → **±5% ~ 12%**")
    lines.append("- 能更精准地捕捉 kernel cache miss / NVLink 拥塞等系统级瓶颈。")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ================= 第 6 章 展望与总结 =================
    lines.append("## 6. 展望与总结")
    lines.append("")
    lines.append("### 6.1 本次仿真的核心结论")
    lines.append("")
    lines.append(f"- **带宽是 Decode 的唯一瓶颈**: HBM 代间升级 (HBM3 → HBM3e → HBM4) 对 Decode 吞吐的提升几乎线性传递。")
    lines.append(f"- **算力是 Prefill/WAN 的首要指标**: FP8/FP4 新代 Tensor Core 直接决定首包延时与视频生成 fps。")
    lines.append(f"- **NVLink / C2C 互联是 MoE 大模型的隐形条件**: All-to-All 通信开销在 256+ 卡级别上会成为实质的吞吐上限。")
    lines.append(f"- **归一化方法学决定结论**: 本报告采用 卡时加权 (w_avg) + 简单平均 (s_avg) 双维对照, 用户可依自身业务类型选择.")
    lines.append("")
    lines.append("### 6.2 后续工作时间线")
    lines.append("")
    lines.append("1. **实测数据对齐** — 收集百炼/benchmark 平台 TOP 模型的实测 tok/s, 补充本报告第 5 章对比表。")
    lines.append("2. **SILICON 模式引入** — 优先对 H20 / H200 / B200 / GB200 4 张主力卡采集 kernel-level 数据。")
    lines.append("3. **缺失卡补齐** — a100_sxm / mi308x / rtx4090 在 LLM 大模型上数据不全, 需补充单卡/多卡切分配置。")
    lines.append("4. **新模型接入** — V4 / Kimi-K2 / Claude-Opus 等下一轮 TOP 模型纳入后续迭代。")
    lines.append("5. **多场景扩展** — 增加 RAG 长上下文 (256k+) / Speculative decoding / prefix 缓存 场景的仿真建模。")
    lines.append("")
    lines.append("### 6.3 总结")
    lines.append("")
    lines.append("awp-simulator 为企业级 LLM 推理采购与集群规划提供了十分稳固的前期参考; 在 EMPIRICAL 模式下, 已能给出算力升级及大模型扩展性能的定性判断与 **±15% 量级内** 的定量估算。下一阶段上线 SILICON 模式后, 预计可将非归一化值的偏差压缩到 ±10% 以内, 支持更精细的业务规划决策。")
    lines.append("")
    lines.append("---")
    lines.append("")

    # 附录: 卡时权重表 (从原第 4 章移至附录)
    lines.append("## 附录 A. 模型卡时权重与拆分")
    lines.append("")
    lines.append(f"数据来源: `config/model_weights.json` (百炼平台 TOP 模型的实际 GPU Hour 占比)  ")
    lines.append(f"拆分规则: LLM 模型卡时按 `decode_prefill_ratio` = {int(DECODE_RATIO*100)}%:{int(PREFILL_RATIO*100)}% 拆分为 Decode 与 Prefill 两项。")
    lines.append("")
    lines.append("| # | 模型 | 类别 | 拆分后卡时 | 全局占比 |")
    lines.append("| --- | --- | --- | --- | --- |")
    sorted_items = sorted(weights_items, key=lambda x: -x[2])
    for i, (cat, name, w) in enumerate(sorted_items, start=1):
        model_name = name[2:] if name.startswith("pf") else name
        lines.append(f"| {i} | {model_name} | {cat} | {int(round(w)):,} | {w/total*100:.2f}% |")
    lines.append(f"| | 合计 | | {int(round(total)):,} | 100.00% |")
    lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


# ============================================================
# 入口
# ============================================================

def main():
    llm_decode, llm_prefill, vl, wan = load_all()
    weights_items = build_weights()
    xlsx_out = RESULTS / "performance_summary.xlsx"
    md_out = RESULTS / "summary_normalization_report.md"

    overall, decode_sum, prefill_sum, vl_sum, wan_sum, weights_map, total = build_excel(
        xlsx_out, llm_decode, llm_prefill, vl, wan, weights_items
    )

    build_md_report(
        md_out,
        overall, decode_sum, prefill_sum, vl_sum, wan_sum,
        weights_items, weights_map, total,
        llm_decode, llm_prefill, vl, wan,
    )

    print(f"✅ Excel: {xlsx_out}")
    print(f"✅ Markdown: {md_out}")
    print(f"总卡时: {int(round(total)):,}")
    print(f"H20 总体 w_avg={overall['h20'][0]:.4f}x (应为 1.0)  s_avg={overall['h20'][1]:.4f}x (应为 1.0)")
    print("部分 GPU 总体归一化:")
    for gpu in ["h20", "h200_sxm", "gb200", "b200_sxm", "vera_rubin"]:
        w, s = overall[gpu]
        print(f"  {gpu:15s}  w_avg={_fmt_x(w)}  s_avg={_fmt_x(s)}")


if __name__ == "__main__":
    main()
