#!/bin/bash
# 批量重跑 results 下的 md 报告，添加三款 PPU 1.5 GPU
# 去除 vera_rubin，加入 ppu_m890p ppu_m890l ppu_m530

set -e
cd "$(dirname "$0")"

PPU_NEW="ppu_m890p ppu_m890l ppu_m530"
TOTAL=0
DONE=0
FAILED=0

# 收集需要重跑的文件
FILES=(
  results/llm-prefill-DeepSeek-V3.md
  results/llm-prefill-DeepSeek-V4.md
  results/llm-prefill-GLM5.1.md
  results/llm-prefill-GLM5.md
  results/llm-prefill-Kimi-K2.5.md
  results/llm-prefill-Kimi-K2.6.md
  results/llm-prefill-MiniMax-M2.5.md
  results/llm-prefill-MiniMax-M2.7.md
  results/llm-prefill-Qwen3-235B-A22B-FP8.md
  results/llm-prefill-Qwen3-32B.md
  results/llm-prefill-Qwen3.5-35B-A3B.md
  results/llm-prefill-Qwen3.5-397B-A17B.md
  results/llm-prefill-Qwen3.6-Flash.md
  results/llm-prefill-Qwen3.6-Plus.md
  results/llm-prefill-Qwen3.6-Max.md
  results/llm-decode-DeepSeek-V3.md
  results/llm-decode-GLM5.md
  results/llm-decode-Kimi-K2.5.md
  results/llm-decode-Kimi-K2.6.md
  results/llm-decode-MiniMax-M2.5.md
  results/llm-decode-MiniMax-M2.7.md
  results/llm-decode-Qwen3-235B-A22B-FP8.md
  results/llm-decode-Qwen3-32B.md
  results/llm-decode-Qwen3.5-35B-A3B.md
  results/llm-decode-Qwen3.5-397B-A17B.md
  results/llm-decode-Qwen3.6-Flash.md
  results/llm-decode-Qwen3.6-Plus.md
  results/llm-decode-Qwen3.6-Max.md
  results/wan-Wan2.2-I2V-A14B.md
  results/vl-Qwen2.5-VL-72B-Instruct.md
  results/vl-Qwen2.5-VL-7B-Instruct.md
)

TOTAL=${#FILES[@]}
echo "=== 批量重跑报告: 共 $TOTAL 个文件, 添加 PPU 1.5 ==="
echo ""

for f in "${FILES[@]}"; do
  echo "[$((DONE+1))/$TOTAL] 处理: $f"
  
  # 从文件中提取原始 python 命令
  CMD=$(sed -n '/^python -m/p' "$f" | head -1)
  
  if [ -z "$CMD" ]; then
    echo "  [SKIP] 无法提取命令"
    DONE=$((DONE+1))
    continue
  fi
  
  # 去除 vera_rubin
  CMD=$(echo "$CMD" | sed 's/ vera_rubin//g')
  
  # 如果已有 ppu_m890p 则跳过
  if echo "$CMD" | grep -q "ppu_m890p"; then
    echo "  [SKIP] 已包含 PPU 1.5"
    DONE=$((DONE+1))
    continue
  fi
  
  # 在 --model 之前插入三款 PPU（找到最后一个 ppu_zw 系列后追加）
  CMD=$(echo "$CMD" | sed "s/ppu_zw810e/ppu_zw810e $PPU_NEW/g")
  
  # 如果没有 ppu_zw810e（兜底：在 --model 前插入）
  if ! echo "$CMD" | grep -q "ppu_m890p"; then
    CMD=$(echo "$CMD" | sed "s/--model/$PPU_NEW --model/")
  fi
  
  echo "  执行命令..."
  if python3 -c "pass" && eval "python3 -m ${CMD#python -m }" 2>&1 | tail -3; then
    DONE=$((DONE+1))
    echo "  [OK] 完成"
  else
    DONE=$((DONE+1))
    FAILED=$((FAILED+1))
    echo "  [FAIL] 执行失败"
  fi
  echo ""
done

echo "=== 完成: $DONE/$TOTAL, 失败: $FAILED ==="
