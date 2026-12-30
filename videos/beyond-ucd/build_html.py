"""Embed fonts, audio and cues into template.html -> one self-contained HTML file.
Usage: python3 build_html.py OUT.html  (needs beyond-ucd-kb.m4a and cues.json from timeline.py)"""
import base64, json, os, sys
A = os.path.expanduser("~/.45b-video-assets")
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
h = open("template.html").read()
h = (h.replace("__AUDIOWIDE__", b64(f"{A}/Audiowide-Regular.ttf")).replace("__CHIVO__", b64(f"{A}/Chivo.ttf"))
      .replace("__CUES__", json.dumps(json.load(open("cues.json")))).replace("__AUDIO_SRC__", "data:audio/mp4;base64," + b64("beyond-ucd-kb.m4a")))
open(sys.argv[1], "w").write(h); print(sys.argv[1], len(h) // 1024, "KB")
