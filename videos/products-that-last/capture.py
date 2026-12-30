"""HTML video -> MP4, in parallel parts: python capture.py <folder> [workers]. Steps the page's own clock in headless Chrome.
Stops if any text overflows its scene, the caption band or its own box. Also writes stills: --stills "t:name,t:name" DIR (960x540)."""
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
FPS = 30; v = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), v); CL = {"x": 0, "y": 0, "width": 1920, "height": 1080}
def page(p):
    pg = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome")).new_page(viewport={"width": 1920, "height": 1080})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.goto(f"file://{D}/{v}.html")
    pg.add_style_tag(content="*{transition:none!important} #big,#ctl{display:none!important}")
    pg.evaluate("frame = () => {}; document.body.classList.add('started')"); pg.evaluate("document.fonts.ready.then(() => 1)")
    if errs: raise SystemExit(f"page errors: {errs}")
    return pg
def guard():
    with sync_playwright() as p:
        bad = page(p).evaluate("""() => { const bad = [];
          for (const s of scenes) { draw(s.end - 0.45);
            for (const e of s.el.querySelectorAll('.a')) { if (+e.style.opacity < 0.5) continue; const r = e.getBoundingClientRect();
              if (r.left < 60 || r.right > 1860 || r.bottom > 898 || r.top < 40 || e.scrollWidth > e.clientWidth + 2 || e.scrollHeight > e.clientHeight + 20)
                bad.push([s.key, e.className, e.textContent.slice(0, 30), Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom), e.scrollWidth - e.clientWidth, e.scrollHeight - e.clientHeight]); } }
          for (const s of scenes) for (const l of [...s.lines.map(l => l.t + l.d), s.end - 0.45]) { draw(l);
            const v = [...s.el.querySelectorAll('.a')].filter(e => +e.style.opacity > 0.5 && !/pencil|coin|rail|here|bar/.test(e.className) && e.textContent.trim());
            v.forEach((a, i) => v.slice(i + 1).forEach(b => { if (a.contains(b) || b.contains(a)) return; const p = a.getBoundingClientRect(), q = b.getBoundingClientRect();
              const x = Math.min(p.right, q.right) - Math.max(p.left, q.left), y = Math.min(p.bottom, q.bottom) - Math.max(p.top, q.top);
              if (x > 4 && y > 4) bad.push([s.key, 'OVERLAP', a.textContent.slice(0, 25), b.textContent.slice(0, 25), Math.round(x), Math.round(y)]); })); }
          for (const c of caps) { capt.textContent = c.text; if (capt.offsetWidth > 1720 || capt.offsetHeight > 120) bad.push(['caption', c.text]); }
          return bad; }""")
    return bad
def part(a):
    i, f0, f1 = a; out = f"{D}/part{i}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-threads", "1", "-c:v", "libx264",
        "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), out], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        pg = page(p)
        for n in range(f0, f1):
            pg.evaluate("t => draw(t)", n / FPS); ff.stdin.write(pg.screenshot(type="jpeg", quality=95, clip=CL))
    ff.stdin.close()
    if ff.wait(): raise SystemExit("ffmpeg failed")
    return out
if __name__ == "__main__":
    bad = guard()
    if bad: print("LAYOUT", *bad, sep="\n"); raise SystemExit(1)
    print("layout ok", flush=True)
    if "--guard" in sys.argv: raise SystemExit(0)
    if "--stills" in sys.argv:
        k = sys.argv.index("--stills"); out = sys.argv[k + 2]; os.makedirs(out, exist_ok=True)
        with sync_playwright() as p:
            pg = page(p)
            for x in sys.argv[k + 1].split(","):
                t, name = x.split(":"); pg.evaluate("t => draw(t)", float(t)); png = pg.screenshot(type="png", clip=CL)
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-i", "-", "-vf", "scale=960:540", "-q:v", "4", f"{out}/{name}.jpg"], input=png, check=True)
        raise SystemExit(0)
    W = int(sys.argv[2]) if len(sys.argv) > 2 else 7; n = int(json.load(open(f"{D}/cues.json"))["total"] * FPS); cut = [n * i // W for i in range(W + 1)]
    with ProcessPoolExecutor(W) as ex: parts = list(ex.map(part, [(i, cut[i], cut[i + 1]) for i in range(W)]))
    open(f"{D}/parts.txt", "w").write("".join(f"file '{p}'\n" for p in parts)); tmp = f"{D}/{v}.part.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/parts.txt", "-i", f"{D}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, f"{D}/{v}.mp4"); [os.remove(p) for p in parts + [f"{D}/parts.txt"]]; print("wrote", f"{v}.mp4")
