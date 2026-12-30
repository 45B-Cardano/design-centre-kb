"""The knowledgebase embed: template.html as a page of its own on design.45b.io, played in an <iframe> on the article.
Writes explainers/beyond-ucd/{index.html, beyond-ucd.m4a} (fonts from the site's /assets/fonts/),
and prints the chapter buttons to paste under the iframe in pages/beyond-ucd.md.
Usage: python3 build_web.py   (needs mix.wav and cues.json from mix-and-build.sh)"""
import json, os, subprocess
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../explainers/beyond-ucd")
os.makedirs(OUT, exist_ok=True)
cues = json.load(open("cues.json"))
h = open("template.html").read()
h = (h.replace("url(data:font/ttf;base64,__AUDIOWIDE__)", "url(../../assets/fonts/Audiowide-Regular.ttf)")
      .replace("url(data:font/ttf;base64,__CHIVO__)", "url(../../assets/fonts/Chivo-VariableFont_wght.ttf)")
      .replace("__CUES__", json.dumps(cues)).replace("__AUDIO_SRC__", "beyond-ucd.m4a"))
assert "__" not in h.replace("__proto__", ""), "placeholder left"
open(os.path.join(OUT, "index.html"), "w").write(h)
# the music is mono already: mono AAC, small enough for a phone
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "mix.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
                "-ac", "1", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", os.path.join(OUT, "beyond-ucd.m4a")], check=True)
TITLES = ["Process and strategy", "Behavior and cognition", "Accessibility and inclusion", "Content design and UX writing",
          "Ethics and safety", "Design systems and ops", "Research in communities", "Web3-native shifts", "Design in the AI era"]
lis = [f'<li data-t="{s["start"]:.2f}"><span class="n">{i}</span>{TITLES[i-1]}</li>' for i, s in enumerate(cues["scenes"]) if s["key"].startswith("s")]
print('<div class="hvideo">\n<iframe src="/explainers/beyond-ucd/" title="Beyond UCD: a quick tour of the nine sections" allow="fullscreen" allowfullscreen loading="lazy"></iframe>\n<ol class="hvideo-chapters">\n' + "\n".join(lis) + "\n</ol>\n</div>")
