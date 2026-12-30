"""45B explainer-video drawing + rendering library (cairo, 1920x1080, 30 fps).

Import in a per-video scene script:  from vlib import *
Every drawing helper takes the cairo context first. Times are seconds.
"""
import math, random, subprocess, json, glob, os
import cairocffi as cairo

W, H, FPS = 1920, 1080, 30

# ---- 45B design tokens ----
BG = '#121314'; CARD = '#2a2a2a'; IND = '#4455BB'; GRN = '#aaddaa'; COR = '#ec6476'
BODY = '#dddddd'; HEAD = '#f2f2ee'; MUTED = '#8a8c92'; SCREEN = '#1a1b1d'; INK = '#121314'
HFONT = "Audiowide"; BFONT = "Chivo"

# ---- easing / timing ----
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)
def eout(x): x = clamp(x); return 1-(1-x)**3
def prog(t, start, dur=0.5): return ease((t-start)/dur)
def lerp(a, b, x): return a+(b-a)*x
def window(t, a, b, fade=0.35): return ease((t-a)/fade)*ease((b-t)/fade)

# ---- colour ----
def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)
def mix(c1, c2, x):
    a, b = hexc(c1), hexc(c2); return tuple(lerp(a[i], b[i], x) for i in range(4))
def setc(ctx, c, alpha=1.0):
    if isinstance(c, str): c = hexc(c)
    ctx.set_source_rgba(c[0], c[1], c[2], c[3]*alpha)

# ---- shapes ----
def rrect(ctx, x, y, w, h, r):
    r = min(r, w/2, h/2); ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi); ctx.close_path()

def card(ctx, x, y, w, h, r=32, fill=CARD, alpha=1.0, stroke=None, lw=8):
    rrect(ctx, x, y, w, h, r); setc(ctx, fill, alpha); ctx.fill()
    if stroke: rrect(ctx, x, y, w, h, r); setc(ctx, stroke, alpha); ctx.set_line_width(lw); ctx.stroke()

def pill(ctx, x, y, w, h, fill, alpha=1.0, stroke=None, lw=6):
    rrect(ctx, x, y, w, h, h/2)
    if fill: setc(ctx, fill, alpha); ctx.fill()
    if stroke: rrect(ctx, x, y, w, h, h/2); setc(ctx, stroke, alpha); ctx.set_line_width(lw); ctx.stroke()

# ---- text (IMPORTANT: new_path() after show_text, or the next arc/line draws a stray line from the text) ----
def font(ctx, fam=BFONT, size=40, bold=False):
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
def twidth(ctx, s): return ctx.text_extents(s)[4]

def text(ctx, s, x, y, size=48, color=HEAD, alpha=1.0, align="c", bold=True, fam=BFONT, maxw=None):
    """y is the baseline. align: l/c/r. maxw shrinks the size until it fits."""
    if alpha <= 0.001: return 0
    if fam == HFONT: bold = False
    font(ctx, fam, size, bold)
    if maxw:
        while twidth(ctx, s) > maxw and size > 10: size -= 1; font(ctx, fam, size, bold)
    w = twidth(ctx, s)
    if align == "c": x -= w/2
    elif align == "r": x -= w
    setc(ctx, color, alpha); ctx.move_to(x, y); ctx.show_text(s); ctx.new_path()
    return w

def wrap(ctx, s, maxw, size, fam=BFONT, bold=True):
    font(ctx, fam, size, bold and fam != HFONT); lines, cur = [], ""
    for wd in s.split():
        trial = (cur+" "+wd).strip()
        if twidth(ctx, trial) > maxw and cur: lines.append(cur); cur = wd
        else: cur = trial
    if cur: lines.append(cur)
    return lines

def heading(ctx, s, x, y, alpha=1.0, size=120, align="c", color=HEAD, maxw=1680, lh=1.17):
    """Audiowide heading, auto-wrapped. Returns number of lines."""
    lines = wrap(ctx, s, maxw, size, HFONT)
    for i, ln in enumerate(lines): text(ctx, ln, x, y+i*size*lh, size, color, alpha, align, fam=HFONT)
    return len(lines)

def button(ctx, s, cx, cy, w, h, fill=IND, color=HEAD, size=64, alpha=1.0, stroke=None):
    pill(ctx, cx-w/2, cy-h/2, w, h, fill, alpha, stroke)
    text(ctx, s, cx, cy+size*0.36, size, color, alpha)

def chip(ctx, s, cx, cy, size=44, fill=CARD, color=BODY, alpha=1.0):
    font(ctx, BFONT, size, True); w = twidth(ctx, s)+size*1.4; h = size*1.9
    pill(ctx, cx-w/2, cy-h/2, w, h, fill, alpha); text(ctx, s, cx, cy+size*0.36, size, color, alpha)
    return w

# ---- caption on a solid dark band (reads over anything) ----
def caption(ctx, s, alpha, size=70):
    if alpha <= 0.001 or not s: return
    setc(ctx, '#0b0c0d', 0.96*alpha); ctx.rectangle(0, 900, W, 150); ctx.fill()
    setc(ctx, IND, alpha); ctx.rectangle(0, 900, W, 6); ctx.fill()
    text(ctx, s, W/2, 900+75+size*0.36, size, HEAD, alpha, maxw=1600)

# ---- icons (all thick, big) ----
def person(ctx, x, y, s, color=HEAD, alpha=1.0):
    """flat person; (x,y) = bottom centre; s = height"""
    ctx.new_path(); setc(ctx, color, alpha)
    ctx.arc(x, y-s*0.72, s*0.2, 0, 2*math.pi); ctx.fill()
    bw, bh = s*0.62, s*0.42; ctx.new_sub_path()
    ctx.arc(x-bw/2+bh*0.9, y-bh+bh*0.9, bh*0.9, math.pi, 1.5*math.pi)
    ctx.arc(x+bw/2-bh*0.9, y-bh+bh*0.9, bh*0.9, 1.5*math.pi, 2*math.pi)
    ctx.line_to(x+bw/2, y); ctx.line_to(x-bw/2, y); ctx.close_path(); ctx.fill()

def check(ctx, cx, cy, r, color=GRN, alpha=1.0, p=1.0, bg=True):
    ctx.new_path()
    if bg: setc(ctx, color, alpha*0.18); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill()
    setc(ctx, color, alpha); ctx.set_line_width(max(3, r*0.22)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(cx-r*0.45, cy+r*0.02), (cx-r*0.12, cy+r*0.35), (cx+r*0.48, cy-r*0.33)]
    ctx.move_to(*pts[0])
    if p < 0.4: q = p/0.4; ctx.line_to(lerp(pts[0][0], pts[1][0], q), lerp(pts[0][1], pts[1][1], q))
    else: ctx.line_to(*pts[1]); q = (p-0.4)/0.6; ctx.line_to(lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q))
    ctx.stroke()

def cross(ctx, cx, cy, r, color=COR, alpha=1.0):
    ctx.new_path(); setc(ctx, color, alpha*0.18); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill()
    setc(ctx, color, alpha); ctx.set_line_width(max(3, r*0.2)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); d = r*0.36
    ctx.move_to(cx-d, cy-d); ctx.line_to(cx+d, cy+d); ctx.move_to(cx+d, cy-d); ctx.line_to(cx-d, cy+d); ctx.stroke()

def warn(ctx, cx, cy, r, color=COR, alpha=1.0):
    ctx.new_path(); setc(ctx, color, alpha); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx, cy-r); ctx.line_to(cx+r*0.95, cy+r*0.7); ctx.line_to(cx-r*0.95, cy+r*0.7); ctx.close_path()
    ctx.set_line_width(r*0.16); ctx.stroke(); ctx.set_line_width(r*0.17)
    ctx.move_to(cx, cy-r*0.35); ctx.line_to(cx, cy+r*0.15); ctx.stroke(); ctx.arc(cx, cy+r*0.42, r*0.09, 0, 2*math.pi); ctx.fill()

def info(ctx, cx, cy, r, color=GRN, alpha=1.0, inner=INK):
    ctx.new_path(); setc(ctx, color, alpha); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill()
    setc(ctx, inner, alpha); ctx.arc(cx, cy-r*0.45, r*0.14, 0, 2*math.pi); ctx.fill()
    rrect(ctx, cx-r*0.12, cy-r*0.18, r*0.24, r*0.68, r*0.1); ctx.fill()

def arrow(ctx, x1, y1, x2, y2, color=MUTED, alpha=1.0, w=6, head=22, p=1.0):
    """Draw arrows as shapes: the Chivo font has no '→' glyph."""
    if p <= 0: return
    x2, y2 = lerp(x1, x2, p), lerp(y1, y2, p); ctx.new_path()
    setc(ctx, color, alpha); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke(); a = math.atan2(y2-y1, x2-x1)
    for s in (-0.45, 0.45):
        ctx.move_to(x2, y2); ctx.line_to(x2-head*math.cos(a+s), y2-head*math.sin(a+s))
    ctx.stroke()

def status_frame(ctx, x, y, w, h, q, alpha=1.0):
    """The broken->fixed frame: coral (q=0) to green (q=1), with a big badge on the top-right corner."""
    card(ctx, x, y, w, h, 52, '#1c1d20', alpha, stroke=mix(COR, GRN, q), lw=12)
    ctx.new_path(); setc(ctx, BG, alpha); ctx.arc(x+w, y, 66, 0, 2*math.pi); ctx.fill()
    if q < 0.5: cross(ctx, x+w, y, 56, COR, alpha*(1-q*2))
    else: check(ctx, x+w, y, 56, GRN, alpha*(q*2-1), p=(q-0.5)*2)

def number_badge(ctx, n, alpha=1.0, cx=205, cy=230):
    ctx.new_path(); setc(ctx, IND, alpha); ctx.arc(cx, cy, 78, 0, 2*math.pi); ctx.fill()
    text(ctx, str(n), cx, cy+(32 if n < 10 else 25), 88 if n < 10 else 66, HEAD, alpha, fam=HFONT)

def phone(ctx, x, y, w, h, alpha, content, *args):
    """Phone frame; content(ctx, sx, sy, sw, sh, *args) draws the screen (clipped). Prefer zoomed elements over whole phones."""
    if alpha <= 0.001: return
    ctx.push_group()
    card(ctx, x, y, w, h, w*0.13, CARD, 1, stroke='#3c3d42', lw=3)
    m = w*0.04; sx, sy, sw, sh = x+m, y+m, w-2*m, h-2*m
    rrect(ctx, sx, sy, sw, sh, w*0.1); setc(ctx, SCREEN); ctx.fill_preserve(); ctx.save(); ctx.clip()
    content(ctx, sx, sy, sw, sh, *args); ctx.restore(); ctx.new_path()
    pill(ctx, x+w/2-w*0.14, y+m+8, w*0.28, w*0.05, '#0d0e0f')
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

# ---- background (drawn once) ----
def make_background():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); setc(c, BG); c.paint()
    g = cairo.RadialGradient(W*0.5, H*0.42, 50, W*0.5, H*0.42, W*0.75); ci = hexc(IND)
    g.add_color_stop_rgba(0, ci[0], ci[1], ci[2], 0.07); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
    g = cairo.RadialGradient(W/2, H/2, H*0.45, W/2, H/2, W*0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.35); c.set_source(g); c.paint()
    return s
BGS = make_background()

# ---- timeline helpers ----
class Timeline:
    """Segments in order, each with a duration; vo = [(abs_time, key, sentence_index)] for mix.py."""
    def __init__(self, meta): self.meta = meta; self.segs = []; self.tl = {}; self.vo = []; self.total = 0.0
    def sdur(self, key, i):
        st = self.meta[key]["starts"]; gap = self.meta.get("_gap", 0.42)
        return (st[i+1]-gap if i+1 < len(st) else self.meta[key]["dur"])-st[i]
    def add(self, name, dur):
        self.tl[name] = dict(start=self.total, dur=dur); self.segs.append(name); self.total += dur
    def say(self, seg, local_t, key, i):
        self.vo.append((self.tl[seg]["start"]+local_t, key, i)); return local_t+self.sdur(key, i)
    def say_all(self, seg, local_t, key):
        """Place all sentences of key contiguously (natural TTS gaps). Returns end time (local)."""
        for i, st in enumerate(self.meta[key]["starts"]): self.say(seg, local_t+st, key, i)
        return local_t+self.meta[key]["dur"]
    def at(self, T):
        for k in self.segs:
            s = self.tl[k]
            if T < s["start"]+s["dur"]: return k, T-s["start"]
        k = self.segs[-1]; return k, T-self.tl[k]["start"]
    def save(self, path):
        json.dump({"total": self.total, "tl": self.tl, "vo": self.vo}, open(path, "w"), indent=1)

# ---- rendering ----
def render_range(draw, f0, f1, out):
    """Pipe raw BGRA frames to x264. Writes out+'.tmp.mp4' then renames, so a killed render never looks finished."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); tmp = out+".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        ctx.set_source_surface(BGS); ctx.paint(); draw(ctx, f/FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, out)
    return rc

def stills(draw, times, outdir):
    os.makedirs(outdir, exist_ok=True); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    for T in times:
        ctx.set_source_surface(BGS); ctx.paint(); draw(ctx, T); surf.write_to_png(os.path.join(outdir, f"s_{T:07.2f}.png"))

def contact_sheet(pngs, out, thumb_w=360, cols=4):
    """Readability test: thumbnails at ~360 px wide is about what an upright phone shows of a shared 16:9 screen."""
    from PIL import Image
    th = int(thumb_w*9/16); rows = (len(pngs)+cols-1)//cols
    s = Image.new("RGB", (cols*thumb_w, rows*(th+8)), (40, 40, 40))
    for i, f in enumerate(pngs):
        s.paste(Image.open(f).convert("RGB").resize((thumb_w, th), Image.LANCZOS), ((i % cols)*thumb_w, (i//cols)*(th+8)))
    s.save(out)
