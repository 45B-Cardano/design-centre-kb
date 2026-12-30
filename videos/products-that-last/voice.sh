#!/bin/bash
# Voice, timeline and music for one video: ./voice.sh <folder>   (then build.py)
set -e; cd "$(dirname "$0")/$1"; P=~/.45b-video-assets/venv/bin/python; S=../../tools
$P $S/tts.py narration.json vo --voice am_puck --speed 1.0 --gap 0.42
$P ../timeline.py
TR=$($P -c "import json;print(','.join(str(s['start']+0.2) for s in json.load(open('cues.json'))['scenes'][1:]))")
LAST=$($P -c "import json;c=json.load(open('cues.json'));l=c['scenes'][-1]['lines'][-1];print(round(l['t']+l['d']+0.5,2))")
$P $S/mix.py timeline.json vo mix.wav --style bubbly --swell-until 1.4 --swell-from $LAST --transitions $TR
