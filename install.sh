#!/usr/bin/env bash
# 張氏財務分析套件 — 全域安裝腳本（無需 sudo）
# 用法：在套件倉根目錄執行 ./install.sh
# 安裝目標：
#   skill  → ~/.agents/skills/zhang-financial-analysis/   （本機全域技能註冊目錄）
#   agents → ~/.config/opencode/agents/zhang-*.md        （OpenCode V2 全域 agents 目錄）
#   說明：全域副本中 SKILL.md 與 zhang-extractor.md 內的腳本路徑會由 .opencode/... 改寫為 ~/.agents/skills/...
#       （repo 內保持報告原文，單一真相；重跑本腳本即重新同步全域副本）
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_SRC="$REPO_DIR/.opencode/skills/zhang-financial-analysis"
AGENTS_SRC="$REPO_DIR/.opencode/agents"
SKILL_DST="$HOME/.agents/skills/zhang-financial-analysis"
AGENTS_DST="$HOME/.config/opencode/agents"

[ -d "$SKILL_SRC" ] || { echo "[ERROR] 找不到 $SKILL_SRC（請在套件倉根目錄執行）" >&2; exit 1; }
[ -d "$AGENTS_SRC" ] || { echo "[ERROR] 找不到 $AGENTS_SRC" >&2; exit 1; }

echo "將寫入以下位置（覆蓋同名舊檔）："
echo "  $SKILL_DST/SKILL.md"
echo "  $SKILL_DST/references/industry-matrix.md"
echo "  $SKILL_DST/references/report-blueprint.md"
echo "  $SKILL_DST/scripts/verify_financials.py"
for a in extractor forensic market visualizer auditor; do
  echo "  $AGENTS_DST/zhang-$a.md"
done
echo ""

# 1. skill 三檔 + 腳本
mkdir -p "$SKILL_DST/references" "$SKILL_DST/scripts"
cp "$SKILL_SRC/SKILL.md" "$SKILL_DST/SKILL.md"
cp "$SKILL_SRC/references/industry-matrix.md" "$SKILL_DST/references/industry-matrix.md"
cp "$SKILL_SRC/references/report-blueprint.md" "$SKILL_DST/references/report-blueprint.md"
cp "$SKILL_SRC/scripts/verify_financials.py" "$SKILL_DST/scripts/verify_financials.py"

# 2. 五個 subagent
mkdir -p "$AGENTS_DST"
for a in extractor forensic market visualizer auditor; do
  cp "$AGENTS_SRC/zhang-$a.md" "$AGENTS_DST/zhang-$a.md"
done

# 3. 全域副本：腳本路徑 .opencode/... → ~/.agents/skills/...（repo 原文不動）
#    同時改寫 SKILL.md 與 zhang-extractor.md（兩檔內含該命令引用）
sed -i 's|python3 \.opencode/skills/zhang-financial-analysis/scripts/verify_financials\.py|python3 ~/.agents/skills/zhang-financial-analysis/scripts/verify_financials.py|g' \
  "$SKILL_DST/SKILL.md" \
  "$AGENTS_DST/zhang-extractor.md"

echo "[OK] 全域安裝完成。新會話（或 opencode 熱載入）後生效。"
