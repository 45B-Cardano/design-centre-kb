"""Rewrite narration.md's body (scene and line start times) from cues.json, keeping its header paragraph."""
import json
c = json.load(open("cues.json")); head = open("narration.md").read().split("\n## ")[0].rstrip()
f = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
head = head.split(" Length ")[0] if " Length " in head else head
out = [head + f" Length {f(c['total'])}.", ""]
for s in c["scenes"]:
    out += [f"## {s['key']} — {f(max(s['start'], 0))}", ""] + [f"- {f(l['t'])} {l['text']}" for l in s["lines"]] + [""]
open("narration.md", "w").write("\n".join(out))
