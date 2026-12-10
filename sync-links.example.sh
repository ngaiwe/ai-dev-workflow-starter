#!/usr/bin/env bash
set -euo pipefail

# 示例：将全局工作流规范与 Skill 一键软链挂载到本地 AI 编程工具目录
BRAIN_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${1:-$HOME/.codex}"

mkdir -p "$TARGET_DIR"

link_item() {
  local src="$1"
  local dst="$2"
  if [ -e "$dst" ] && [ ! -L "$dst" ]; then
    mv "$dst" "${dst}.bak.$(date +%Y%m%d%H%M%S)"
    echo "[backup] $dst"
  fi
  ln -sfn "$src" "$dst"
  echo "[linked] $dst -> $src"
}

link_item "$BRAIN_DIR/AGENTS.md" "$TARGET_DIR/AGENTS.md"
link_item "$BRAIN_DIR/agents" "$TARGET_DIR/agents"
link_item "$BRAIN_DIR/skills" "$TARGET_DIR/skills"

echo "Done. Linked ai-dev-workflow-starter into $TARGET_DIR"
