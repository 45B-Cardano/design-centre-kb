"""Minimal, working template for a new 45B explainer video. Copy it next to your vo/ folder and edit.

  python3 tts.py example_script.json vo --voice am_puck          # 1. voice
  python3 example_video.py stills                                  # 2. look at key frames + sheet.png (phone-size test)
  python3 example_video.py render                                  # 3. video.mp4 (two processes, concat)
  python3 mix.py timeline.json vo mix.wav --style bubbly \\
      --swell-until <title end> --swell-from <closing narration end> --transitions <segment starts>   # 4. audio
  ffmpeg ... (see mix.py docstring)                                # 5. mux

example_script.json:
{"title": ["Ten usability heuristics.", "So, let's get into it."],
 "h1": ["One.", "Visibility of system status.", "You press Send, and nothing happens.", "Always show people what's going on."],
 "close": ["So, pick one screen of your product.", "Which heuristic does it break?"]}
"""
import sys, os, json, glob, subprocess
sys.path.insert(0, os.environ.get("VLIB_DIR", os.path.dirname(os.path.abspath(__file__))))  # VLIB_DIR = skill scripts/ folder
from vlib import *

META = json.load(open("vo/meta.json"))
TLN = Timeline(META)

# ---------- timeline: decide every voice line's time here ----------
TLN.add("title", 0.6+META["title"]["dur"]+1.0); TLN.say_all("title", 0.6, "title")
# Number and name voiced as separate clips with a ~0.5 s pause (one clip "One: visibility..." sounds glued).
TLN.add("h1", 11.0)
t = TLN.say("h1", 0.35, "h1", 0) + 0.5           # "One."
name_end = TLN.say("h1", t, "h1", 1)              # "Visibility of system status."
s2 = max(3.5, name_end+0.85)
t = TLN.say("h1", s2, "h1", 2) + 0.5              # the problem
FIX = t; TLN.say("h1", t, "h1", 3)                # the principle: visual fix lands here
DEMO = name_end+0.3                                # broken state appears after the name
TLN.add("close", 0.6+META["close"]["dur"]+9.5)     # >= 8 s silent hold with music for live discussion
TLN.say_all("close", 0.6, "close")
TLN.save("timeline.json")

# ---------- scenes ----------
def title(ctx, t, d):
    a = prog(t, 0.5, 0.7)
    heading(ctx, "10 Usability Heuristics", W/2, 420, a, size=150)
    text(ctx, "Nielsen, 1994. Still true.", W/2, 720, 76, BODY, prog(t, 2.0, 0.6))

FX, FY, FW, FH = 360, 150, 1200, 710
def h1(ctx, t, d):
    ta = ease(t/0.35)*(1-ease((t-DEMO+0.2)/0.35))          # 1) big number + exact name
    if ta > 0:
        text(ctx, "1", W/2, 330, 190, IND, ta, fam=HFONT)
        heading(ctx, "Visibility of System Status", W/2, 500, ta, size=120)
    da = ease((t-DEMO)/0.4)                                  # 2) one zoomed element, broken -> fixed
    if da > 0:
        q = clamp((t-FIX)/0.9)
        status_frame(ctx, FX, FY, FW, FH, ease(q), da)
        if q <= 0: button(ctx, "Send", FX+FW/2, FY+FH/2, 700, 220, IND, HEAD, 110, da)
        else:
            check(ctx, FX+FW/2-260, FY+FH/2, 150, GRN, da*q, p=q)
            text(ctx, "Sent!", FX+FW/2+20, FY+FH/2+40, 110, GRN, da*q, align="l")
        number_badge(ctx, 1, da)
    return ("Show what's going on", ease((t-FIX-0.1)/0.35))   # 3) one caption, <= 6 words

def close(ctx, t, d):
    for i, ln in enumerate(["Which heuristic", "does your product", "break?"]):
        text(ctx, ln, W/2, 450+i*150, 124, HEAD, prog(t, 2.5, 0.6), fam=HFONT, maxw=1680)

SCENES = dict(title=title, h1=h1, close=close)
def draw(ctx, T):
    k, t = TLN.at(T); d = TLN.tl[k]["dur"]
    alpha = ease(t/0.3)*ease((d-t)/(1.2 if k == "close" else 0.3))
    ctx.push_group(); cap = SCENES[k](ctx, t, d); ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    if cap: caption(ctx, cap[0], cap[1]*alpha)
    edge = min(ease(T/0.5), ease((TLN.total-T)/1.2))
    if edge < 1: ctx.set_source_rgba(0, 0, 0, 1-edge); ctx.paint()

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if cmd == "stills":       # busiest moments of each scene, then a phone-size contact sheet
        ts = [TLN.tl["title"]["start"]+3, TLN.tl["h1"]["start"]+1.5, TLN.tl["h1"]["start"]+DEMO+1,
              TLN.tl["h1"]["start"]+10.4, TLN.tl["close"]["start"]+5]
        stills(draw, ts, "stills"); contact_sheet(sorted(glob.glob("stills/*.png")), "sheet.png")
        print("total", round(TLN.total, 2), "s -> look at stills/ and sheet.png")
    elif cmd == "render":     # 2 processes, then lossless concat
        n = int(round(TLN.total*FPS)); h = n//2
        if len(sys.argv) == 5: sys.exit(render_range(draw, int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
        ps = [subprocess.Popen([sys.executable, __file__, "render", str(a), str(b), f"part{i}.mp4"])
              for i, (a, b) in enumerate([(0, h), (h, n)])]
        assert all(p.wait() == 0 for p in ps)
        open("parts.txt", "w").write("file 'part0.mp4'\nfile 'part1.mp4'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "parts.txt", "-c", "copy", "video.mp4"], check=True)
        print("video.mp4", round(TLN.total, 2), "s; transitions at", round(TLN.tl["h1"]["start"], 2),
              "; swell-until", round(TLN.tl["title"]["start"]+TLN.tl["title"]["dur"], 2),
              "; swell-from", round(TLN.tl["close"]["start"]+0.6+META["close"]["dur"], 2))
