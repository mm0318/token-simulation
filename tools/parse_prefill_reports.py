#!/usr/bin/env python3
"""
解析 prefill md 报告文件并生成 Excel。

按照 batch_all_1.py 的思路和模式，从 md 报告中提取：
1. 紧凑汇总表（主指标）
2. 详细指标表（MFU/MBU/comm%）
3. 详细拆解（JSON 格式的延迟组件分解）

用法:
    cd token-simulation
    python3 tools/parse_prefill_reports.py
    
输出文件: results/prefill_reports_combined.xlsx
"""
import json
import re
import sys
from pathlib import Path
from datetime import datetime

try:
    import openpyxl
    from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    print("错误: 需要安装 openpyxl")
    print("请运行: pip3 install openpyxl")
    sys.exit(1)

# ──────────────────── 配置 ────────────────────

# 要解析的 md 报告文件列表
REPORT_FILES = [
    "results/llm-prefill-Qwen3-235B-A22B-FP8.md",
    "results/llm-prefill-Qwen3.5-397B-A17B.md",
    "results/wan-Wan2.2-I2V-A14B.md",  # WAN DiT 视频生成模型（格式不同）
]

# 输出文件
OUTPUT_FILE = "results/prefill_reports_combined.xlsx"

# 项目根目录
PROJECT_ROOT = Path(__file__).resolve().parent.parent


# ──────────────────── Markdown 表格解析 ────────────────────

def parse_markdown_table(text: str) -> tuple[list[str], list[list[str]]]:
    """解析 Markdown 表格。
    
    返回: (headers, rows)
    """
    lines = text.strip().split('\n')
    if not lines:
        return [], []
    
    # 第一行是表头
    headers = [h.strip() for h in lines[0].split('|')[1:-1]]
    
    # 第二行是分隔线，跳过
    if len(lines) < 3:
        return headers, []
    
    # 第三行开始是数据
    rows = []
    for line in lines[2:]:
        if not line.strip() or line.strip().startswith('|---'):
            continue
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if cells:
            rows.append(cells)
    
    return headers, rows


def detect_report_type(md_path: Path) -> str:
    """检测报告类型：llm_prefill 或 wan_dit"""
    content = md_path.read_text(encoding='utf-8')
    
    if '# WAN DiT' in content or '# WAN' in content:
        return 'wan_dit'
    elif '# Prefill 拆解分析' in content:
        return 'llm_prefill'
    else:
        return 'unknown'


def extract_tables_from_md(md_path: Path) -> dict:
    """从 md 文件中提取所有表格。
    
    根据报告类型使用不同的解析策略。
    
    返回: {
        "model": str,
        "quant": str,
        "report_type": str,  # 'llm_prefill' 或 'wan_dit'
        "compact_summary": {"headers": [...], "rows": [...]},
        "detailed_metrics": {"headers": [...], "rows": [...]},
        "breakdowns": [...]
    }
    """
    report_type = detect_report_type(md_path)
    
    if report_type == 'wan_dit':
        return extract_wan_dit_tables(md_path)
    else:
        return extract_llm_prefill_tables(md_path)


def extract_wan_dit_tables(md_path: Path) -> dict:
    """解析 WAN DiT 视频生成报告。
    
    返回: {
        "model": str,
        "quant": "N/A",
        "report_type": "wan_dit",
        "compact_summary": {"headers": [...], "rows": [...]},
        "detailed_metrics": {"headers": [], "rows": []},
        "breakdowns": [...]
    }
    """
    content = md_path.read_text(encoding='utf-8')
    
    result = {
        "model": "",
        "quant": "N/A",
        "report_type": "wan_dit",
        "compact_summary": {"headers": [], "rows": []},
        "detailed_metrics": {"headers": [], "rows": []},
        "breakdowns": [],
    }
    
    # 提取模型名称
    model_match = re.search(r'--model ([^\s]+)', content)
    if model_match:
        result["model"] = model_match.group(1).strip()
    
    # 提取执行汇总表
    summary_match = re.search(
        r'# 执行总结\n\n(.*?)(?=\n# |\Z)',
        content,
        re.DOTALL
    )
    if summary_match:
        headers, rows = parse_markdown_table(summary_match.group(1))
        result["compact_summary"] = {"headers": headers, "rows": rows}
    
    # 提取每个系统的详细拆解
    breakdown_sections = re.finditer(
        r'# 系统 `([^`]+)` 详细拆解.*?'
        r'### 每步耗时大类汇总\n\n'
        r'\| 组件 \| 延迟 \(ms\) \| 占比 \| 说明 \|\n'
        r'\|---\|---\|---\|---\|\n'
        r'(.*?)(?=# 系统 |\Z)',
        content,
        re.DOTALL
    )
    
    for match in breakdown_sections:
        gpu = match.group(1)
        table_text = match.group(2)
        
        # 解析延迟拆解表格
        components = []
        comp_lines = table_text.strip().split('\n')
        for line in comp_lines:
            if not line.strip() or line.startswith('|---'):
                continue
            
            # 解析表格行
            comp_match = re.match(
                r'\|\s*(.+?)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)%\s*\|\s*(.+?)\s*\|',
                line
            )
            if comp_match:
                component = comp_match.group(1).strip()
                latency_ms = float(comp_match.group(2))
                percentage = float(comp_match.group(3))
                description = comp_match.group(4).strip()
                
                # 跳过总计行
                if '总计' in component or '**总计**' in component:
                    continue
                
                # 清理 Markdown 格式
                description = re.sub(r'<br>', '\n', description)
                description = re.sub(r'\*\*([^*]+)\*\*', r'\1', description)
                description = re.sub(r'`([^`]+)`', r'\1', description)
                
                components.append({
                    "component": component,
                    "latency_ms": latency_ms,
                    "percentage": percentage,
                    "description": description,
                })
        
        # 从紧凑汇总表中提取 BS（这里用帧数替代）和 TTFT（总延迟）
        bs = "N/A"
        ttft_ms = "N/A"
        
        for row_data in result["compact_summary"]["rows"]:
            if row_data[0].strip('`') == gpu:
                # 总延迟在第 5 列
                if len(row_data) > 4:
                    total_s = row_data[4]
                    try:
                        ttft_ms = float(total_s) * 1000
                    except:
                        pass
                bs = "N/A"  # WAN 没有 batch_size 概念
                break
        
        result["breakdowns"].append({
            "gpu": gpu,
            "mode": "N/A",  # WAN 没有 SOL/EMPIRICAL 模式
            "isl": "N/A",   # WAN 没有 ISL 概念
            "bs": bs,
            "ttft_ms": ttft_ms,
            "components": components,
        })
    
    return result


def extract_llm_prefill_tables(md_path: Path) -> dict:
    """解析 LLM Prefill 报告。
    
    返回: {
        "model": str,
        "quant": str,
        "report_type": "llm_prefill",
        "compact_summary": {"headers": [...], "rows": [...]},
        "detailed_metrics": {"headers": [...], "rows": [...]},
        "breakdowns": [...]
    }
    """
    content = md_path.read_text(encoding='utf-8')
    
    result = {
        "model": "",
        "quant": "",
        "report_type": "llm_prefill",
        "compact_summary": {"headers": [], "rows": []},
        "detailed_metrics": {"headers": [], "rows": []},
        "breakdowns": [],
    }
    
    # 提取模型名称
    model_match = re.search(r'\*\*模型\**:([^\s]+)', content)
    if model_match:
        result["model"] = model_match.group(1).strip()
    
    # 提取量化
    quant_match = re.search(r'\*\*量化\*\*:`([^`]+)`', content)
    if quant_match:
        result["quant"] = quant_match.group(1).strip()
    
    # 提取紧凑汇总表
    compact_match = re.search(
        r'# 紧凑汇总.*?\n(.*?)\n# ',
        content,
        re.DOTALL
    )
    if compact_match:
        headers, rows = parse_markdown_table(compact_match.group(1))
        result["compact_summary"] = {"headers": headers, "rows": rows}
    
    # 提取详细指标表
    detailed_match = re.search(
        r'## 详细指标.*?\n(.*?)\n>',
        content,
        re.DOTALL
    )
    if detailed_match:
        headers, rows = parse_markdown_table(detailed_match.group(1))
        result["detailed_metrics"] = {"headers": headers, "rows": rows}
    
    # 提取详细拆解（每个 ISL × GPU × mode 的组合）
    breakdown_sections = re.finditer(
        r'## ISL=(\d+), `([^`]+)` \((\w+)\), BS=(\d+), TTFT=([\d.]+) ms\n\n'
        r'\| 组件 \| 延迟 \(ms\) \| 占比 \| 说明 \|\n'
        r'\|---\|---\|---\|---\|\n'
        r'(.*?)(?=\n## ISL=|\n# |\Z)',
        content,
        re.DOTALL
    )
    
    for match in breakdown_sections:
        isl = int(match.group(1))
        gpu = match.group(2)
        mode = match.group(3)
        bs = int(match.group(4))
        ttft_ms = float(match.group(5))
        table_text = match.group(6)
        
        # 解析延迟拆解表格
        components = []
        comp_lines = table_text.strip().split('\n')
        for line in comp_lines:
            if not line.strip() or line.startswith('|---'):
                continue
            
            # 解析表格行: | 组件 | 延迟 (ms) | 占比 | 说明 |
            comp_match = re.match(
                r'\|\s*(.+?)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)%\s*\|\s*(.+?)\s*\|',
                line
            )
            if comp_match:
                component = comp_match.group(1).strip()
                latency_ms = float(comp_match.group(2))
                percentage = float(comp_match.group(3))
                description = comp_match.group(4).strip()
                
                # 跳过总计行
                if '总计' in component or '**总计**' in component:
                    continue
                
                # 清理 Markdown 格式
                description = re.sub(r'<br>', '\n', description)
                description = re.sub(r'\*\*([^*]+)\*\*', r'\1', description)
                description = re.sub(r'`([^`]+)`', r'\1', description)
                
                components.append({
                    "component": component,
                    "latency_ms": latency_ms,
                    "percentage": percentage,
                    "description": description,
                })
        
        result["breakdowns"].append({
            "gpu": gpu,
            "mode": mode,
            "isl": isl,
            "bs": bs,
            "ttft_ms": ttft_ms,
            "components": components,
        })
    
    return result


# ──────────────────── Excel 生成 ────────────────────

def create_excel(reports: list[dict], output_path: Path):
    """创建 Excel 文件，包含多个 sheet。"""
    wb = openpyxl.Workbook()
    
    # 样式定义
    header_font = Font(bold=True, size=11)
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font_white = Font(bold=True, size=11, color="FFFFFF")
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # ─── Sheet 1: 主指标汇总 ───
    ws_main = wb.active
    ws_main.title = "主指标汇总"
    
    # 表头
    main_headers = [
        "Model", "GPU", "Mode", "Parallel", "ISL", "BS",
        "TTFT (ms)", "tok/s/gpu", "MFU", "vs H20"
    ]
    
    # 写入表头
    for col_idx, header in enumerate(main_headers, 1):
        cell = ws_main.cell(row=1, column=col_idx, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', wrap_text=True)
        cell.border = thin_border
    
    # 写入数据
    row_idx = 2
    for report in reports:
        model = report["model"]
        report_type = report.get("report_type", "llm_prefill")
        table = report["compact_summary"]
        
        if not table["headers"] or not table["rows"]:
            continue
        
        headers = table["headers"]
        
        if report_type == "wan_dit":
            # WAN 格式: 系统 | 分辨率 | 帧数 | 步数 | total (s) | per_step (ms) | frames/GPU/s | vs H20 | 显存
            for row_data in table["rows"]:
                if len(row_data) < 9:
                    continue
                
                gpu = row_data[0].strip('`')
                resolution = row_data[1]
                frames = row_data[2]
                steps = row_data[3]
                total_s = row_data[4]
                per_step_ms = row_data[5]
                frames_gpu_s = row_data[6].strip('**')
                vs_h20 = row_data[7]
                memory = row_data[8]
                
                ws_main.cell(row=row_idx, column=1, value=model)
                ws_main.cell(row=row_idx, column=2, value=gpu)
                ws_main.cell(row=row_idx, column=3, value="DiT")  # WAN 没有 mode
                ws_main.cell(row=row_idx, column=4, value=f"{frames}f/{steps}s")
                ws_main.cell(row=row_idx, column=5, value=resolution)
                ws_main.cell(row=row_idx, column=6, value=f"{total_s}s")
                ws_main.cell(row=row_idx, column=7, value=f"{per_step_ms}ms")
                ws_main.cell(row=row_idx, column=8, value=frames_gpu_s)
                ws_main.cell(row=row_idx, column=9, value="N/A")  # MFU
                ws_main.cell(row=row_idx, column=10, value=vs_h20)
                
                row_idx += 1
        else:
            # LLM Prefill 格式
        
            # LLM Prefill 格式
            # 解析表头找到关键列
            # 示例: 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ...
            for row_data in table["rows"]:
                if len(row_data) < 3:
                    continue
                
                gpu = row_data[0].strip('`')
                mode = row_data[1].strip('`')
                parallel = row_data[2]
                
                # 检查是否是不支持的行
                if '不支持' in row_data[3]:
                    continue
                
                # 提取不同 ISL 的数据
                # 假设: ISL=4k, ISL=32k, ISL=64k
                isl_values = [4000, 32000, 64000]
                base_col = 3  # 从第 4 列开始（并行之后）
                
                for i, isl in enumerate(isl_values):
                    col_offset = base_col + i * 5  # 每 5 列一组: BS, TTFT, tok/s/gpu, MFU, vs H20
                    
                    if col_offset + 4 >= len(row_data):
                        break
                    
                    bs = row_data[col_offset]
                    ttft = row_data[col_offset + 1]
                    tok_s_gpu = row_data[col_offset + 2].strip('**')
                    mfu = row_data[col_offset + 3]
                    vs_h20 = row_data[col_offset + 4]
                    
                    # 清理 TTFT 格式（如 "4.52s" -> "4520" ms）
                    ttft_clean = ttft.replace('s', '').strip()
                    try:
                        ttft_ms = float(ttft_clean) * 1000 if 's' in ttft else float(ttft_clean)
                    except:
                        ttft_ms = ttft_clean
                    
                    ws_main.cell(row=row_idx, column=1, value=model)
                    ws_main.cell(row=row_idx, column=2, value=gpu)
                    ws_main.cell(row=row_idx, column=3, value=mode)
                    ws_main.cell(row=row_idx, column=4, value=parallel)
                    ws_main.cell(row=row_idx, column=5, value=isl)
                    ws_main.cell(row=row_idx, column=6, value=bs)
                    ws_main.cell(row=row_idx, column=7, value=ttft_ms)
                    ws_main.cell(row=row_idx, column=8, value=tok_s_gpu)
                    ws_main.cell(row=row_idx, column=9, value=mfu)
                    ws_main.cell(row=row_idx, column=10, value=vs_h20)
                    
                    row_idx += 1
    
    # 设置列宽
    column_widths = [25, 15, 10, 15, 10, 8, 12, 12, 10, 10]
    for col_idx, width in enumerate(column_widths, 1):
        ws_main.column_dimensions[get_column_letter(col_idx)].width = width
    
    # ─── Sheet 2: 详细指标 (MFU/MBU/comm%) ───
    ws_detail = wb.create_sheet("详细指标")
    
    # 写入详细指标数据
    row_idx = 1
    for report in reports:
        model = report["model"]
        table = report["detailed_metrics"]
        
        if not table["headers"] or not table["rows"]:
            continue
        
        # 写入表头
        headers = ["Model"] + table["headers"]
        for col_idx, header in enumerate(headers, 1):
            cell = ws_detail.cell(row=row_idx, column=col_idx, value=header)
            cell.font = header_font_white
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal='center', wrap_text=True)
            cell.border = thin_border
        
        row_idx += 1
        
        # 写入数据
        for row_data in table["rows"]:
            if '不支持' in ' '.join(row_data):
                continue
            
            ws_detail.cell(row=row_idx, column=1, value=model)
            for col_idx, value in enumerate(row_data, 2):
                ws_detail.cell(row=row_idx, column=col_idx, value=value.strip('`'))
            row_idx += 1
        
        # 空一行分隔
        row_idx += 1
    
    # ─── Sheet 3: 延迟拆解 (JSON) ───
    ws_breakdown = wb.create_sheet("延迟拆解")
    
    # 表头
    breakdown_headers = [
        "Model", "GPU", "Mode", "ISL", "BS", "TTFT (ms)", "分解 (JSON)"
    ]
    
    for col_idx, header in enumerate(breakdown_headers, 1):
        cell = ws_breakdown.cell(row=1, column=col_idx, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', wrap_text=True)
        cell.border = thin_border
    
    # 写入数据
    row_idx = 2
    for report in reports:
        model = report["model"]
        report_type = report.get("report_type", "llm_prefill")
        
        for breakdown in report["breakdowns"]:
            gpu = breakdown["gpu"]
            mode = breakdown["mode"]
            isl = breakdown["isl"]
            bs = breakdown["bs"]
            ttft_ms = breakdown["ttft_ms"]
            components = breakdown["components"]
            
            # JSON 格式
            breakdown_json = json.dumps(components, ensure_ascii=False, indent=2)
            
            ws_breakdown.cell(row=row_idx, column=1, value=model)
            ws_breakdown.cell(row=row_idx, column=2, value=gpu)
            
            if report_type == "wan_dit":
                # WAN 格式
                ws_breakdown.cell(row=row_idx, column=3, value="DiT")
                ws_breakdown.cell(row=row_idx, column=4, value="N/A")  # ISL
                ws_breakdown.cell(row=row_idx, column=5, value="N/A")  # BS
                ws_breakdown.cell(row=row_idx, column=6, value=ttft_ms if ttft_ms != "N/A" else "")
            else:
                # LLM Prefill 格式
                ws_breakdown.cell(row=row_idx, column=3, value=mode)
                ws_breakdown.cell(row=row_idx, column=4, value=isl)
                ws_breakdown.cell(row=row_idx, column=5, value=bs)
                ws_breakdown.cell(row=row_idx, column=6, value=ttft_ms)
            
            ws_breakdown.cell(row=row_idx, column=7, value=breakdown_json)
            
            row_idx += 1
    
    # 设置列宽
    breakdown_widths = [25, 15, 10, 10, 8, 12, 80]
    for col_idx, width in enumerate(breakdown_widths, 1):
        ws_breakdown.column_dimensions[get_column_letter(col_idx)].width = width
    
    # 保存
    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(output_path))
    print(f"✅ Excel 已保存: {output_path}")


# ──────────────────── 主流程 ────────────────────

def main():
    print("=" * 80)
    print("Prefill MD 报告解析器")
    print("=" * 80)
    print()
    
    reports = []
    
    for md_file in REPORT_FILES:
        md_path = PROJECT_ROOT / md_file
        
        if not md_path.exists():
            print(f"⚠️  文件不存在，跳过: {md_path}")
            continue
        
        print(f"📄 解析: {md_path.name}")
        report = extract_tables_from_md(md_path)
        
        print(f"   报告类型: {report.get('report_type', 'unknown')}")
        print(f"   模型: {report['model']}")
        print(f"   量化: {report['quant']}")
        print(f"   紧凑汇总表: {len(report['compact_summary']['rows'])} 行")
        print(f"   详细指标: {len(report['detailed_metrics']['rows'])} 行")
        print(f"   延迟拆解: {len(report['breakdowns'])} 个配置")
        print()
        
        reports.append(report)
    
    if not reports:
        print("❌ 没有解析到任何报告")
        return
    
    # 生成 Excel
    output_path = PROJECT_ROOT / OUTPUT_FILE
    create_excel(reports, output_path)
    
    print()
    print("=" * 80)
    print("处理完成！")
    print(f"  报告数量: {len(reports)}")
    print(f"  输出文件: {output_path}")
    print("=" * 80)


if __name__ == "__main__":
    main()
