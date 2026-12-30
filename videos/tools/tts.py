"""Voice a narration script one sentence at a time with Kokoro (offline neural TTS).

Usage:
  python3 tts.py script.json OUTDIR [--voice am_puck] [--speed 1.0] [--gap 0.42]

script.json: {"scene_key": ["Sentence one.", "Sentence two."], ...}  (order is kept)
Writes OUTDIR/<scene_key>.wav (24 kHz mono, sentences joined with --gap seconds of silence)
and OUTDIR/meta.json: {key: {"dur": s, "starts": [s, ...], "text": [...]}}.
Per-sentence starts let the renderer sync visuals to words, and let mix.py place sentences
independently on the timeline (e.g. a pause between a number and a name).
"""
import argparse, json, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("outdir")
ap.add_argument("--voice", default="am_puck"); ap.add_argument("--speed", type=float, default=1.0)
ap.add_argument("--gap", type=float, default=0.42)
ap.add_argument("--assets", default=os.environ.get("VIDEO_ASSETS", os.path.expanduser("~/.45b-video-assets")))
a = ap.parse_args()
os.makedirs(a.outdir, exist_ok=True)
k = Kokoro(os.path.join(a.assets, "kokoro-v1.0.onnx"), os.path.join(a.assets, "voices-v1.0.bin"))
lang = "en-gb" if a.voice.startswith("b") else "en-us"
S = json.load(open(a.script)); meta = {}
for key, sents in S.items():
    parts, starts, t = [], [], 0.0
    for i, s in enumerate(sents):
        x, sr = k.create(s, voice=a.voice, speed=a.speed, lang=lang)
        idx = np.where(np.abs(x) > 0.01)[0]
        x = x[max(0, idx[0]-240):min(len(x), idx[-1]+2400)]          # trim silence
        if i: parts.append(np.zeros(int(a.gap*sr), dtype=np.float32)); t += a.gap
        starts.append(round(t, 3)); parts.append(x); t += len(x)/sr
    y = np.concatenate(parts); sf.write(os.path.join(a.outdir, f"{key}.wav"), y, sr)
    meta[key] = {"dur": round(len(y)/sr, 3), "starts": starts, "text": sents}
    print(key, meta[key]["dur"], starts, flush=True)
meta["_gap"] = a.gap; meta["_voice"] = a.voice; meta["_speed"] = a.speed
json.dump(meta, open(os.path.join(a.outdir, "meta.json"), "w"), indent=1)
