#!/bin/bash
# 10 usability heuristics: voice -> frames -> music -> MP4. Run ../tools/setup.sh once first.
# Writes usability-heuristics.mp4 (1080p) here and the web copy in ../../explainers/.
set -e; cd "$(dirname "$0")"; P=~/.45b-video-assets/venv/bin/python
$P scripts/tts.py && cp vo/meta.json voice-meta.json
$P scripts/hr.py render 0 $($P scripts/hr.py info | cut -d" " -f2) video.mp4
$P scripts/mix.py
ffmpeg -loglevel error -y -i video.mp4 -i mix_raw.wav -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart usability-heuristics.mp4
ffmpeg -loglevel error -y -i usability-heuristics.mp4 -vf scale=-2:720 -c:v libx264 -crf 30 -preset slow -pix_fmt yuv420p \
  -c:a aac -ac 1 -b:a 48k -movflags +faststart ../../explainers/usability-heuristics.mp4
