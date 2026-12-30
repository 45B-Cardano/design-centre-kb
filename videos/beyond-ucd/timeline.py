"""Place every sentence on one timeline; writes timeline.json (for mix.py) and cues.json (for the HTML)."""
import json
M = json.load(open("vo/meta.json")); G = M["_gap"]
order = ["intro"] + [f"s{i}" for i in range(1, 10)] + ["outro"]
def sdur(k, i):
    st = M[k]["starts"]; return (st[i+1] - G - st[i]) if i+1 < len(st) else M[k]["dur"] - st[i]
t = 1.5; vo = []; scenes = []
for k in order:
    scenes.append({"key": k, "start": round(t - (1.5 if k == "intro" else 0.4), 2), "lines": []})
    for i, s in enumerate(M[k]["text"]):
        vo.append([round(t, 3), k, i]); scenes[-1]["lines"].append({"t": round(t, 3), "d": round(sdur(k, i), 3), "text": s})
        t += sdur(k, i)
        t += 1.1 if (k == "intro" and i == 0) else 0.6 if (k != "intro" and k != "outro" and i == 0) else 0.45
    t += 1.3
total = round(t + 3.5, 2)   # knowledgebase cut: short closing hold (the call's teaser held 8 s)
json.dump({"total": total, "vo": vo}, open("timeline.json", "w"))
json.dump({"total": total, "scenes": scenes}, open("cues.json", "w"), indent=1)
print(total, [s["start"] for s in scenes])
