#!/usr/bin/env bash
# Render a HyperFrames Atlas Micro-Drama project and strip metadata.
# Usage: ./render_and_strip.sh <project_dir> <output_mp4_path> [extra_copy_path]
set -euo pipefail

if [ $# -lt 2 ]; then
  echo "Usage: $0 <project_dir> <output_mp4_path> [extra_copy_path]"
  exit 1
fi

PROJ_DIR="$(cd "$1" && pwd)"
OUT_MP4="$2"
EXTRA_MP4="${3:-}"

# Ensure ~/.cache is not group/other writable so HyperFrames browser check passes
chmod go-w "$HOME/.cache" 2>/dev/null || true

cd "$PROJ_DIR"
echo "[1/3] Linting HyperFrames composition..."
npx -y hyperframes lint

echo "[2/3] Rendering 1080x1920 @ 24fps (CRF 16 looks quality)..."
HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome npx -y hyperframes render \
  --quality looks \
  --fps 24 \
  --output "$OUT_MP4"

if [ -n "$EXTRA_MP4" ]; then
  cp -f "$OUT_MP4" "$EXTRA_MP4"
  echo "[3/3] Stripping metadata from outputs..."
  python3 "$HOME/.gemini/config/skills/strip-media-metadata/scripts/strip_metadata.py" "$OUT_MP4" "$EXTRA_MP4"
else
  echo "[3/3] Stripping metadata from output..."
  python3 "$HOME/.gemini/config/skills/strip-media-metadata/scripts/strip_metadata.py" "$OUT_MP4"
fi

echo "[SUCCESS] Final video ready at: $OUT_MP4"
