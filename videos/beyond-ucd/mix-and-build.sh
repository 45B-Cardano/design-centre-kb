#!/bin/bash
# Knowledgebase cut of the Beyond UCD teaser (call #21): new closing lines, short hold, section titles that wrap.
# voice -> timeline -> music mix -> AAC -> self-contained HTML -> the knowledgebase's page (explainers/beyond-ucd/).
set -e; cd "$(dirname "$0")"; P=~/.45b-video-assets/venv/bin/python; S=../tools
$P $S/tts.py narration.json vo --voice am_puck --speed 1.0 --gap 0.42
$P timeline.py
TR=$($P -c "import json;print(','.join(str(s['start']+0.2) for s in json.load(open('cues.json'))['scenes'][1:]))")
LAST=$($P -c "import json;c=json.load(open('cues.json'));l=c['scenes'][-1]['lines'][-1];print(round(l['t']+l['d']+0.5,2))")
$P $S/mix.py timeline.json vo mix.wav --style bubbly --swell-until 1.4 --swell-from $LAST --transitions $TR
ffmpeg -loglevel error -y -i mix.wav -af "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k beyond-ucd-kb.m4a
python3 build_html.py beyond-ucd-kb.html
# the article plays the HTML itself (build_web.py); the MP4 route is parked in rebuild-video.sh (2026-12-21)
python3 build_web.py > chapters.html
python3 script_md.py
