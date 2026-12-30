#!/usr/bin/env bash
# One-time setup for the 45B explainer-video pipeline, on Linux or macOS.
# Everything goes in ~/.45b-video-assets (outside the repo): a private Python
# environment (venv/), the Kokoro voice model (~330 MB) and the two fonts.
# Needs: uv (~/.local/bin/uv), ffmpeg, the cairo C library, network access to GitHub.
# Safe to re-run: it skips what is already there.
set -euo pipefail
DIR="${VIDEO_ASSETS:-$HOME/.45b-video-assets}"
UV="${UV:-$(command -v uv || echo "$HOME/.local/bin/uv")}"
mkdir -p "$DIR"
cd "$DIR"
[ -x venv/bin/python ] || "$UV" venv --quiet venv
"$UV" pip install --quiet --python venv/bin/python kokoro-onnx soundfile cairocffi numpy scipy pillow playwright
[ -f Audiowide-Regular.ttf ] || curl -sfL -o Audiowide-Regular.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/audiowide/Audiowide-Regular.ttf
[ -f Chivo.ttf ] || curl -sfL -o Chivo.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/chivo/Chivo%5Bwght%5D.ttf"
[ -f voices-v1.0.bin ] || curl -sfL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
[ -f kokoro-v1.0.onnx ] || curl -sfL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
# Make the fonts visible to cairo/fontconfig
FONTDIR="$HOME/.fonts"; [ "$(uname)" = "Darwin" ] && FONTDIR="$HOME/Library/Fonts"
mkdir -p "$FONTDIR"; cp -n Audiowide-Regular.ttf Chivo.ttf "$FONTDIR"/ 2>/dev/null || true
command -v fc-cache >/dev/null && fc-cache -f >/dev/null || true
command -v ffmpeg >/dev/null || { echo "ffmpeg missing: install it"; exit 1; }
echo "Assets ready in $DIR. Run the scripts with $DIR/venv/bin/python"
