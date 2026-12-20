#!/usr/bin/env bash
# Regenerate all 25 native 2880x1800 (16:10) CarbonOLED comic-book panel WebP
# wallpapers for "The Manhattan Project" (`the-manhattan-project` — A Watchmen Theme).
#
# Usage:
#   ./scripts/adapt-wallpapers.sh [SOURCE_DIR] [OUTPUT_DIR]

set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"
SOURCE_DIR="${1:-$HOME/Pictures/The Manhattan Project A Watchmen Theme}"
OUTPUT_DIR="${2:-$REPO_DIR/backgrounds}"
WATERMARK_TEXT="${WATERMARK_TEXT:-BUILT BY TECHAERIS}"

if [[ ! -d "$SOURCE_DIR" ]]; then
  echo "Error: Source artwork directory not found: $SOURCE_DIR" >&2
  echo "Usage: $0 [SOURCE_DIR] [OUTPUT_DIR]" >&2
  exit 1
fi

if ! command -v rsvg-convert >/dev/null 2>&1; then
  echo "Error: rsvg-convert (librsvg) is required to render the comic drafting backdrops." >&2
  exit 1
fi

echo "==> Generating 25 Manhattan Project 2880x1800 comic-panel WebP wallpapers..."
echo "    Source:    $SOURCE_DIR"
echo "    Output:    $OUTPUT_DIR"
echo "    Watermark: $WATERMARK_TEXT"

if command -v uv >/dev/null 2>&1; then
  uv run --with pillow --with numpy python3 "$SCRIPT_DIR/generate-wallpapers.py" \
    --source-dir "$SOURCE_DIR" \
    --output-dir "$OUTPUT_DIR" \
    --watermark "$WATERMARK_TEXT"
else
  python3 "$SCRIPT_DIR/generate-wallpapers.py" \
    --source-dir "$SOURCE_DIR" \
    --output-dir "$OUTPUT_DIR" \
    --watermark "$WATERMARK_TEXT"
fi
