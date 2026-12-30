"""Turn the self-contained HTML video into an MP4: step its clock frame by frame in headless Chrome, mux the audio.
Usage: python capture.py IN.html AUDIO.m4a OUT.mp4 [--fps 30]"""
import argparse, json, os, subprocess
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(); ap.add_argument("html"); ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--fps", type=int, default=30); a = ap.parse_args()
total = json.load(open("cues.json"))["total"]; n = int(total * a.fps)
tmp = a.out + ".part.mp4"
ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", str(a.fps), "-c:v", "png", "-i", "-",
    "-i", a.audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
    "-r", str(a.fps), "-c:a", "copy", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto("file://" + os.path.abspath(a.html))
    pg.add_style_tag(content="*{transition:none!important} #big,#ctl{display:none!important} body{cursor:none}")
    pg.evaluate("frame = () => {}; document.body.classList.add('started')")   # stop the page's own audio-driven loop; we drive draw(t)
    pg.evaluate("document.fonts.ready.then(() => layoutSections())")
    # guard: a section's title, subheading and chips must not overlap, nor reach the caption band
    bad = pg.evaluate("""() => scenes.filter(s => s.el.querySelector('.stitle')).map(s => {
        const sh = s.el.style.display; s.el.style.display = '';
        const box = q => { const e = s.el.querySelector(q); return [e.offsetTop, e.offsetTop + e.offsetHeight]; };
        const ti = box('.stitle'), su = box('.sub'), ch = box('.chips');
        s.el.style.display = sh;
        return [s.key, ti[1] > su[0], su[1] > ch[0], ch[1] > 880, ch[1]];
      }).filter(x => x[1] || x[2] || x[3])""")
    if bad: raise SystemExit(f"layout overlap: {bad}")
    stage = pg.locator("#stage")
    for i in range(n):
        pg.evaluate("t => draw(t)", i / a.fps)
        ff.stdin.write(pg.screenshot(type="png", clip={"x": 0, "y": 0, "width": 1920, "height": 1080}))
        if i % 300 == 0: print(f"{i}/{n}", flush=True)
    b.close()
ff.stdin.close()
if ff.wait(): raise SystemExit("ffmpeg failed")
os.replace(tmp, a.out); print("wrote", a.out)
