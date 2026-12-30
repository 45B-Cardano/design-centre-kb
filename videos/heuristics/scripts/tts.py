import soundfile as sf, numpy as np, json, sys
from kokoro_onnx import Kokoro
import os; os.makedirs("vo", exist_ok=True)
k = Kokoro(os.path.expanduser("~/.45b-video-assets/kokoro-v1.0.onnx"), os.path.expanduser("~/.45b-video-assets/voices-v1.0.bin"))
VOICE = sys.argv[1] if len(sys.argv) > 1 else "am_puck"
S = {
"title":["Ten usability heuristics.","Jakob Nielsen published them in nineteen ninety-four, and they still hold today, Web three included.","Rules of thumb to spot problems in any interface.","So, let's get into it."],
"h1":["One.","Visibility of system status.","You press Send, and nothing happens.","Always show people what's going on."],
"h2":["Two.","Match the real world.","Speak the user's language, not the system's."],
"h3":["Three.","User control and freedom.","Give people a clear way out, before anything is final."],
"h4":["Four.","Consistency and standards.","The same thing should always look and work the same way."],
"h5":["Five.","Error prevention.","Better than a good error message is no error at all."],
"h6":["Six.","Recognition rather than recall.","Show the options; don't make people remember them."],
"h7":["Seven.","Flexibility and efficiency.","Shortcuts for experts, guidance for newcomers."],
"h8":["Eight.","Minimalist design.","Every extra element competes with the ones that matter."],
"h9":["Nine.","Help users recover from errors.","Say what went wrong, in plain words, and how to fix it."],
"h10":["Ten.","Help and documentation.","When people need help, put it right where they're stuck."],
"recap":["Ten heuristics: a quick checklist for every screen you build."],
"close":["So, pick one screen of your product.","Which heuristic does it break?"],
}
GAP = 0.42
meta = {}
for key, sents in S.items():
    parts = []; starts = []; t = 0
    for i, s in enumerate(sents):
        a, sr = k.create(s, voice=VOICE, speed=1.0, lang="en-us")
        idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0]-240):min(len(a), idx[-1]+2400)]
        if i: parts.append(np.zeros(int(GAP*sr), dtype=np.float32)); t += GAP
        starts.append(round(t, 3)); parts.append(a); t += len(a)/sr
    x = np.concatenate(parts); sf.write(f"vo/{key}.wav", x, sr)
    meta[key] = {"dur": round(len(x)/sr, 3), "starts": starts, "text": sents}
    print(key, meta[key]["dur"], starts, flush=True)
json.dump(meta, open("vo/meta.json", "w"), indent=1)
