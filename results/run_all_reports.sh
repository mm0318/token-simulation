#!/bin/bash
# 批量重跑 results/ 下所有 md 报告（排除 run.md 与 summary_normalization_report.md）
# 用法: bash results/run_all_reports.sh
# 生成时间: 自动批量重跑脚本
set -u

cd "$(dirname "$0")/.."
ROOT="$(pwd)"
LOG="$ROOT/results/_rerun.log"
: > "$LOG"

MD_FILES=(
  "llm-decode-DeepSeek-V3.md"
  "llm-decode-GLM5.md"
  "llm-decode-MiniMax-M2.5.md"
  "llm-decode-Qwen3-235B-A22B-FP8.md"
  "llm-decode-Qwen3-32B.md"
  "llm-decode-Qwen3.5-397B-A17B.md"
  "llm-prefill-DeepSeek-V3.md"
  "llm-prefill-GLM5.md"
  "llm-prefill-MiniMax-M2.5.md"
  "llm-prefill-Qwen3-235B-A22B-FP8.md"
  "llm-prefill-Qwen3-32B.md"
  "llm-prefill-Qwen3.5-397B-A17B.md"
  "vl-Qwen2.5-VL-72B-Instruct.md"
  "vl-Qwen2.5-VL-7B-Instruct.md"
  "wan-Wan2.2-I2V-A14B.md"
)

TOTAL=${#MD_FILES[@]}
IDX=0
OK=0
FAIL=0
FAIL_FILES=()

echo "批量重跑开始: $(date)" | tee -a "$LOG"
echo "总共 $TOTAL 个报告" | tee -a "$LOG"
echo "=========================================================" | tee -a "$LOG"

for md in "${MD_FILES[@]}"; do
  IDX=$((IDX + 1))
  md_path="$ROOT/results/$md"
  if [ ! -f "$md_path" ]; then
    echo "[$IDX/$TOTAL] ❌ 找不到 $md (跳过)" | tee -a "$LOG"
    FAIL=$((FAIL + 1))
    FAIL_FILES+=("$md")
    continue
  fi

  # 第 4 行就是命令，把 python 替换为 python3
  raw_cmd=$(sed -n '4p' "$md_path")
  cmd=$(echo "$raw_cmd" | sed -E 's/^python /python3 /')

  echo "" | tee -a "$LOG"
  echo "[$IDX/$TOTAL] ▶ $md  @  $(date +%H:%M:%S)" | tee -a "$LOG"
  echo "  CMD: $cmd" | tee -a "$LOG"

  start=$(date +%s)
  if eval "$cmd" >>"$LOG" 2>&1; then
    dur=$(( $(date +%s) - start ))
    OK=$((OK + 1))
    echo "[$IDX/$TOTAL] ✅ $md  用时 ${dur}s" | tee -a "$LOG"
  else
    dur=$(( $(date +%s) - start ))
    FAIL=$((FAIL + 1))
    FAIL_FILES+=("$md")
    echo "[$IDX/$TOTAL] ❌ $md  失败  用时 ${dur}s" | tee -a "$LOG"
  fi
done

echo "" | tee -a "$LOG"
echo "=========================================================" | tee -a "$LOG"
echo "全部完成: $(date)" | tee -a "$LOG"
echo "✅ 成功: $OK / $TOTAL" | tee -a "$LOG"
echo "❌ 失败: $FAIL / $TOTAL" | tee -a "$LOG"
if [ $FAIL -gt 0 ]; then
  echo "失败报告:" | tee -a "$LOG"
  for f in "${FAIL_FILES[@]}"; do echo "  - $f" | tee -a "$LOG"; done
fi
