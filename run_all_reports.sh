#!/bin/bash
# 批量重跑 results/ 下所有 md 报告（除 run.md 外）
# 每个任务命令取自对应 md 文件顶部（第 4 行）
set -u
cd "$(dirname "$0")"

LOG=results/_rerun.log
: > "$LOG"

FILES=(
  results/llm-decode-DeepSeek-V3.md
  results/llm-decode-GLM5.md
  results/llm-decode-MiniMax-M2.5.md
  results/llm-decode-Qwen3-235B-A22B-FP8.md
  results/llm-decode-Qwen3-32B.md
  results/llm-decode-Qwen3.5-397B-A17B.md
  results/llm-prefill-DeepSeek-V3.md
  results/llm-prefill-DeepSeek-V4.md
  results/llm-prefill-GLM5.md
  results/llm-prefill-MiniMax-M2.5.md
  results/llm-prefill-Qwen3-235B-A22B-FP8.md
  results/llm-prefill-Qwen3-32B.md
  results/llm-prefill-Qwen3.5-397B-A17B.md
  results/vl-Qwen2.5-VL-72B-Instruct.md
  results/vl-Qwen2.5-VL-7B-Instruct.md
  results/wan-Wan2.2-I2V-A14B.md
)

TOTAL=${#FILES[@]}
IDX=0
OK=0
FAIL=0

echo "[$(date '+%F %T')] START total=$TOTAL" | tee -a "$LOG"

for f in "${FILES[@]}"; do
  IDX=$((IDX+1))
  cmd=$(sed -n '4p' "$f")
  # 把 python -m 换成 python3 -m 以适配本机
  cmd=${cmd/#python /python3 }
  echo "----" | tee -a "$LOG"
  echo "[$(date '+%F %T')] [$IDX/$TOTAL] $f" | tee -a "$LOG"
  echo "CMD: $cmd" | tee -a "$LOG"
  START=$(date +%s)
  bash -c "$cmd" >>"$LOG" 2>&1
  RC=$?
  END=$(date +%s)
  DUR=$((END-START))
  if [ $RC -eq 0 ]; then
    OK=$((OK+1))
    echo "[$(date '+%F %T')] [$IDX/$TOTAL] ✅ OK  ${DUR}s  $f" | tee -a "$LOG"
  else
    FAIL=$((FAIL+1))
    echo "[$(date '+%F %T')] [$IDX/$TOTAL] ❌ FAIL(rc=$RC) ${DUR}s  $f" | tee -a "$LOG"
  fi
done

echo "----" | tee -a "$LOG"
echo "[$(date '+%F %T')] DONE total=$TOTAL ok=$OK fail=$FAIL" | tee -a "$LOG"
