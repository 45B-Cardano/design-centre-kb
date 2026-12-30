"""Build one video's page: python3 build.py <folder>  (after voice.sh)
Writes <folder>/<folder>.html (self-contained, for watching anywhere) and explainers/<slug>/{index.html,<slug>.m4a} (the knowledgebase embed)."""
import base64, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.expanduser("~/.45b-video-assets")
T = {"pencil-test": "The pencil test", "follow-one-fee": "Follow one fee", "article-tour": "Products that last: a quick tour"}
v = sys.argv[1]; slug = "products-that-last" if v == "article-tour" else v; D = f"{HERE}/{v}"
OUT = f"{HERE}/../../explainers/{slug}" if v != "pencil-test" else D   # the article plays the pencil test as an MP4 (capture.py), so its page stays here
os.makedirs(OUT, exist_ok=True)
cues = json.load(open(f"{D}/cues.json")); by = {s["key"]: s for s in cues["scenes"]}
js = open(f"{D}/scenes.js").read()
js = re.sub(r"__P:(\w+):(\d+)__", lambda m: str(round((lambda l: l["t"] + l["d"] + 0.3)(by[m[1]]["lines"][int(m[2])]), 2)), js)
h = open(f"{HERE}/shell.html").read()
for a, b in (("__TITLE__", T[v]), ("__CSS__", open(f"{D}/scenes.css").read()), ("__SCENES__", js), ("__CUES__", json.dumps(cues))):
    assert h.count(a) == 1, a; h = h.replace(a, b)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{D}/mix.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000", "-ac", "1",
                "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", f"{OUT}/{slug}.m4a"], check=True)
web = (h.replace("url(data:font/ttf;base64,__AUDIOWIDE__)", "url(../../assets/fonts/Audiowide-Regular.ttf)")
        .replace("url(data:font/ttf;base64,__CHIVO__)", "url(../../assets/fonts/Chivo-VariableFont_wght.ttf)").replace("__AUDIO_SRC__", f"{slug}.m4a"))
assert "__" not in web, "placeholder left"
if OUT != D: open(f"{OUT}/index.html", "w").write(web)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
one = (h.replace("__AUDIOWIDE__", b64(f"{A}/Audiowide-Regular.ttf")).replace("__CHIVO__", b64(f"{A}/Chivo.ttf"))
        .replace("__AUDIO_SRC__", "data:audio/mp4;base64," + b64(f"{OUT}/{slug}.m4a")))
open(f"{D}/{v}.html", "w").write(one)
f = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
md = [f"# {T[v]}: narration", "", f"Voice Kokoro am_puck 1.0, music bubbly. Length {f(cues['total'])}.", ""]
for s in cues["scenes"]: md += [f"## {s['key']} ({f(s['start'])})", ""] + [f"- {f(l['t'])} {l['text']}" for l in s["lines"]] + [""]
open(f"{D}/narration.md", "w").write("\n".join(md)); print(v, f(cues["total"]), "built")
