#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAME="atlas-microdrama-hyperframes"

echo "=== Installing ${SKILL_NAME} ==="

for TARGET_ROOT in "$HOME/.gemini/config/skills" "$HOME/.claude/skills"; do
  mkdir -p "$TARGET_ROOT"
  LINK_PATH="$TARGET_ROOT/$SKILL_NAME"
  if [ "$SKILL_DIR" = "$LINK_PATH" ]; then
    echo "[OK] Already installed directly at $LINK_PATH"
  elif [ -L "$LINK_PATH" ] || [ ! -e "$LINK_PATH" ]; then
    ln -sfn "$SKILL_DIR" "$LINK_PATH"
    echo "[OK] Linked $LINK_PATH -> $SKILL_DIR"
  else
    echo "[SKIP] $LINK_PATH exists as a real directory."
  fi
done

for BIN in ffmpeg ffprobe node npx; do
  if command -v "$BIN" >/dev/null 2>&1; then
    echo "[OK] Found $BIN: $(command -v "$BIN")"
  else
    echo "[WARN] Missing $BIN in PATH."
  fi
done

echo "=== ${SKILL_NAME} installed & ready! ==="
