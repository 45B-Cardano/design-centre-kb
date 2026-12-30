#!/bin/bash
# User-Centered Design: voice -> frames -> music -> MP4. Run ../tools/setup.sh once first.
# 4067 frames: change the number below if you change the narration.
# Writes ucd-explainer.mp4 (1080p) here and the web copy in ../../explainers/.
set -e; cd "$(dirname "$0")"; P=~/.45b-video-assets/venv/bin/python
$P scripts/tts2.py && cp vo/meta.json voice-meta.json
$P scripts/render2.py render 0 4067 video.mp4
$P scripts/mix.py
ffmpeg -loglevel error -y -i video.mp4 -i mix_raw.wav -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart ucd-explainer.mp4
ffmpeg -loglevel error -y -i ucd-explainer.mp4 -vf scale=-2:720 -c:v libx264 -crf 30 -preset slow -pix_fmt yuv420p \
  -c:a aac -ac 1 -b:a 48k -movflags +faststart ../../explainers/ucd-explainer.mp4
