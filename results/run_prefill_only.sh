#!/bin/bash
# 只重跑 6 个失败的 prefill 报告
set -u
cd "$(dirname "$0")/.."
ROOT="$(pwd)"
LOG="$ROOT/results/_rerun_prefill.log"
: > "$LOG"

MD_FILES=(
  "llm-prefill-DeepSeek-V3.md"
  "llm-prefill-GLM5.md"
  "llm-prefill-MiniMax-M2.5.md"
  "llm-prefill-Qwen3-235B-A22B-FP8.md"
  "llm-prefill-Qwen3-32B.md"
  "llm-prefill-Qwen3.5-397B-A17B.md"
)

TOTAL=${#MD_FILES[@]}
IDX=0; OK=0; FAIL=0; FAIL_FILES=()

echo "prefill 重跑开始: $(date)  共 $TOTAL 个" | tee -a "$LOG"

for md in "${MD_FILES[@]}"; do
  IDX=$((IDX + 1))
  md_path="$ROOT/results/$md"
  raw_cmd=$(sed -n '4p' "$md_path")
  cmd=$(echo "$raw_cmd" | sed -E 's/^python /python3 /')
  echo "" | tee -a "$LOG"
  echo "[$IDX/$TOTAL] ▶ $md  @  $(date +%H:%M:%S)" | tee -a "$LOG"
  start=$(date +%s)
  if eval "$cmd" >>"$LOG" 2>&1; then
    dur=$(( $(date +%s) - start ))
    OK=$((OK + 1))
    echo "[$IDX/$TOTAL] ✅ $md  用时 ${dur}s" | tee -a "$LOG"
  else
    dur=$(( $(date +%s) - start ))
    FAIL=$((FAIL + 1)); FAIL_FILES+=("$md")
    echo "[$IDX/$TOTAL] ❌ $md  失败  用时 ${dur}s" | tee -a "$LOG"
  fi
done

echo "" | tee -a "$LOG"
echo "完成: $(date)  ✅ $OK / $TOTAL   ❌ $FAIL / $TOTAL" | tee -a "$LOG"
[ $FAIL -gt 0 ] && for f in "${FAIL_FILES[@]}"; do echo "  - $f" | tee -a "$LOG"; done
