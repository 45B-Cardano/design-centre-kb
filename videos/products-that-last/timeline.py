"""Place every sentence on one timeline: vo/meta.json -> timeline.json (mix.py) and cues.json (the page). Run inside a video's folder."""
import json
M = json.load(open("vo/meta.json")); G = M["_gap"]; order = [k for k in M if k[0] != "_"]
def sdur(k, i):
    st = M[k]["starts"]; return (st[i+1] - G - st[i]) if i+1 < len(st) else M[k]["dur"] - st[i]
t = 1.5; vo = []; scenes = []
for n, k in enumerate(order):
    scenes.append({"key": k, "start": round(t - (1.5 if n == 0 else 0.4), 2), "lines": []})
    for i, s in enumerate(M[k]["text"]):
        vo.append([round(t, 3), k, i]); scenes[-1]["lines"].append({"t": round(t, 3), "d": round(sdur(k, i), 3), "text": s})
        t += sdur(k, i) + (1.0 if (n == 0 and i == 0) else 0.6 if (k[0] == "s" and k[1:].isdigit() and i == 0) else 0.45)
    t += 1.0
total = round(t + 3.2, 2)
json.dump({"total": total, "vo": vo}, open("timeline.json", "w"))
json.dump({"total": total, "scenes": scenes}, open("cues.json", "w"), indent=1)
print("total", total, [s["start"] for s in scenes])
