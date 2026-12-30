#!/bin/bash
# Picture only: rebuild the HTML from the current template and render it, reusing the mixed audio (no re-voicing).
set -e; cd "$(dirname "$0")"; P=~/.45b-video-assets/venv/bin/python
python3 build_html.py beyond-ucd-kb.html
$P capture.py beyond-ucd-kb.html beyond-ucd-kb.m4a beyond-ucd-kb.mp4
ffmpeg -loglevel error -y -i beyond-ucd-kb.mp4 -vf scale=1280:720 -c:v libx264 -crf 30 -preset slow -pix_fmt yuv420p \
  -c:a aac -ac 1 -b:a 48k -movflags +faststart beyond-ucd.tmp.mp4 && mv beyond-ucd.tmp.mp4 beyond-ucd.mp4
ffmpeg -loglevel error -y -ss 20 -i beyond-ucd-kb.mp4 -frames:v 1 -vf scale=1280:720 -q:v 4 beyond-ucd.jpg
python3 script_md.py
