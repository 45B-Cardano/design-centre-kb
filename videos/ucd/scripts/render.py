import cairocffi as cairo, math, json, sys, subprocess, random

W, H, FPS = 1920, 1080, 30
META = json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + "/../voice-meta.json"))
GAP = 0.42

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)
BG = '#121314'; CARD = '#2a2a2a'; IND = '#4455BB'; GRN = '#aaddaa'; COR = '#ec6476'
BODY = '#dddddd'; HEAD = '#f2f2ee'; MUTED = '#8a8c92'; SCREEN = '#1a1b1d'; LINE = '#3a3b40'; WIRE = '#3a3b3f'

# ---------- timeline ----------
SCENES = [  # key, lead, tail
    ("s1",0.8,2.2),("s2",0.6,1.3),("s3",0.6,1.0),("s4a",0.6,0.9),("s4b",0.5,1.0),
    ("s4c",0.5,1.8),("s4d",0.5,1.6),("s5",0.6,3.2),("s6",0.6,1.6),("s7",0.8,9.5)]
TL = {}; t0 = 0.0
for k, lead, tail in SCENES:
    d = lead + META[k]["dur"] + tail
    TL[k] = dict(start=t0, dur=d, lead=lead); t0 += d
TOTAL = t0

def sent(k, i, frac=0.0):
    """time (relative to scene start) of sentence i of scene k, frac through it"""
    m = META[k]; st = m["starts"]
    end = st[i+1]-GAP if i+1 < len(st) else m["dur"]
    return TL[k]["lead"] + st[i] + frac*(end-st[i])

# ---------- helpers ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return x*x*(3-2*x)
def eout(x):
    x = clamp(x); return 1-(1-x)**3
def prog(t, a, d=0.5): return ease((t-a)/d)
def lerp(a, b, x): return a+(b-a)*x
def mix(c1, c2, x):
    a, b = hexc(c1), hexc(c2); return tuple(lerp(a[i], b[i], x) for i in range(4))

def setc(ctx, c, alpha=1.0):
    if isinstance(c, str): c = hexc(c)
    ctx.set_source_rgba(c[0], c[1], c[2], c[3]*alpha)

def rrect(ctx, x, y, w, h, r):
    r = min(r, w/2, h/2)
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

def font(ctx, fam="Chivo", size=30, bold=False):
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def twidth(ctx, s): return ctx.text_extents(s)[4]

def text(ctx, s, x, y, size=30, fam="Chivo", bold=False, color=BODY, alpha=1.0, align="c", maxw=None):
    if alpha <= 0.001: return
    font(ctx, fam, size, bold)
    if maxw:
        while twidth(ctx, s) > maxw and size > 10:
            size -= 1; font(ctx, fam, size, bold)
    w = twidth(ctx, s)
    if align == "c": x -= w/2
    elif align == "r": x -= w
    setc(ctx, color, alpha); ctx.move_to(x, y); ctx.show_text(s); ctx.new_path()
    return w

def wrap(ctx, s, maxw, size, fam="Chivo", bold=False):
    font(ctx, fam, size, bold); words = s.split(); lines = []; cur = ""
    for wd in words:
        trial = (cur+" "+wd).strip()
        if twidth(ctx, trial) > maxw and cur: lines.append(cur); cur = wd
        else: cur = trial
    if cur: lines.append(cur)
    return lines

def pill(ctx, x, y, w, h, fill, alpha=1.0, stroke=None):
    rrect(ctx, x, y, w, h, h/2)
    if fill: setc(ctx, fill, alpha); ctx.fill_preserve() if stroke else ctx.fill()
    if stroke: setc(ctx, stroke, alpha); ctx.set_line_width(2); ctx.stroke()

def chip(ctx, s, cx, cy, size=22, fill=CARD, color=BODY, alpha=1.0, stroke=None, bold=False):
    font(ctx, "Chivo", size, bold); w = twidth(ctx, s)+size*1.4; h = size*1.9
    pill(ctx, cx-w/2, cy-h/2, w, h, fill, alpha, stroke)
    text(ctx, s, cx, cy+size*0.36, size, bold=bold, color=color, alpha=alpha)
    return w

def person(ctx, x, y, s, color, alpha=1.0):
    """flat person icon, (x,y)=centre of base; s=height"""
    ctx.new_path(); setc(ctx, color, alpha)
    ctx.arc(x, y-s*0.72, s*0.2, 0, 2*math.pi); ctx.fill()
    bw = s*0.62; bh = s*0.42
    ctx.new_sub_path()
    ctx.arc(x-bw/2+bh*0.9, y-bh+bh*0.9, bh*0.9, math.pi, 1.5*math.pi)
    ctx.arc(x+bw/2-bh*0.9, y-bh+bh*0.9, bh*0.9, 1.5*math.pi, 2*math.pi)
    ctx.line_to(x+bw/2, y); ctx.line_to(x-bw/2, y); ctx.close_path(); ctx.fill()

def check(ctx, cx, cy, r, color=GRN, alpha=1.0, p=1.0, bg=True):
    if bg:
        setc(ctx, color, alpha*0.18); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill()
    setc(ctx, color, alpha); ctx.set_line_width(max(2, r*0.22)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(cx-r*0.45, cy+r*0.02), (cx-r*0.12, cy+r*0.35), (cx+r*0.48, cy-r*0.33)]
    ctx.move_to(*pts[0])
    if p < 0.4: q = p/0.4; ctx.line_to(lerp(pts[0][0], pts[1][0], q), lerp(pts[0][1], pts[1][1], q))
    else:
        ctx.line_to(*pts[1]); q = (p-0.4)/0.6; ctx.line_to(lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q))
    ctx.stroke()

def cross(ctx, cx, cy, r, color=COR, alpha=1.0):
    setc(ctx, color, alpha*0.18); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill()
    setc(ctx, color, alpha); ctx.set_line_width(max(2, r*0.2)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    d = r*0.36
    ctx.move_to(cx-d, cy-d); ctx.line_to(cx+d, cy+d); ctx.move_to(cx+d, cy-d); ctx.line_to(cx-d, cy+d); ctx.stroke()

def exit_icon(ctx, cx, cy, r, color=COR, alpha=1.0):
    setc(ctx, color, alpha*0.18); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill()
    setc(ctx, color, alpha); ctx.set_line_width(max(2, r*0.18)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); d = r*0.38
    ctx.move_to(cx-d, cy+d); ctx.line_to(cx+d, cy-d); ctx.stroke()
    ctx.move_to(cx-d*0.1, cy-d); ctx.line_to(cx+d, cy-d); ctx.line_to(cx+d, cy+d*0.1); ctx.stroke()

def arrow(ctx, x1, y1, x2, y2, color=MUTED, alpha=1.0, w=3, head=12, p=1.0):
    if p <= 0: return
    x2 = lerp(x1, x2, p); y2 = lerp(y1, y2, p)
    setc(ctx, color, alpha); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke()
    a = math.atan2(y2-y1, x2-x1)
    ctx.move_to(x2, y2); ctx.line_to(x2-head*math.cos(a-0.45), y2-head*math.sin(a-0.45))
    ctx.move_to(x2, y2); ctx.line_to(x2-head*math.cos(a+0.45), y2-head*math.sin(a+0.45)); ctx.stroke()

def eye(ctx, cx, cy, r, color=IND, alpha=1.0):
    setc(ctx, color, alpha); ctx.set_line_width(3)
    ctx.move_to(cx-r, cy); ctx.curve_to(cx-r*0.5, cy-r*0.7, cx+r*0.5, cy-r*0.7, cx+r, cy)
    ctx.curve_to(cx+r*0.5, cy+r*0.7, cx-r*0.5, cy+r*0.7, cx-r, cy); ctx.stroke()
    ctx.arc(cx, cy, r*0.28, 0, 2*math.pi); ctx.fill()

# ---------- phone + screens ----------
def phone(ctx, x, y, w, h, alpha, content, *args):
    if alpha <= 0.001: return
    ctx.push_group()
    rrect(ctx, x, y, w, h, w*0.13); setc(ctx, CARD); ctx.fill_preserve()
    setc(ctx, '#3c3d42'); ctx.set_line_width(2); ctx.stroke()
    m = w*0.04; sx, sy, sw, sh = x+m, y+m, w-2*m, h-2*m
    rrect(ctx, sx, sy, sw, sh, w*0.1); setc(ctx, SCREEN); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    content(ctx, sx, sy, sw, sh, *args)
    ctx.restore()
    pill(ctx, x+w/2-w*0.14, y+m+8, w*0.28, w*0.05, '#0d0e0f')
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

SEED = "abandon orbit velvet cactus ladder silent ripple anchor forest glide humble cobalt " \
       "mirror pepper quantum tribe ocean lantern zebra marble canyon violet echo summit".split()

def scr_seed(ctx, x, y, w, h, p=1.0):
    s = w/300
    text(ctx, "Step 1", x+20*s, y+64*s, 15*s, color=MUTED, align="l")
    text(ctx, "Your recovery phrase", x+20*s, y+92*s, 21*s, bold=True, color=HEAD, align="l")
    for i, ln in enumerate(["Write down all 24 words in order.", "BIP-39 mnemonic · ed25519 keys"]):
        text(ctx, ln, x+20*s, y+(118+i*20)*s, 13*s, color=MUTED, align="l")
    n = int(round(24*p))
    for i in range(n):
        c, r = i % 2, i//2
        bx = x+20*s+c*(w/2-14*s); by = y+150*s+r*30*s
        rrect(ctx, bx, by, w/2-26*s, 24*s, 8*s); setc(ctx, '#26272b'); ctx.fill()
        text(ctx, f"{i+1}  {SEED[i]}", bx+10*s, by+16.5*s, 12*s, color=BODY, align="l")
    pill(ctx, x+20*s, y+h-62*s, w-40*s, 44*s, IND)
    text(ctx, "I've saved it securely", x+w/2, y+h-34.5*s, 15*s, bold=True, color=HEAD)

def scr_welcome(ctx, x, y, w, h):
    s = w/300
    setc(ctx, IND); ctx.arc(x+w/2, y+h*0.3, 38*s, 0, 2*math.pi); ctx.fill()
    setc(ctx, HEAD); ctx.set_line_width(5*s); rrect(ctx, x+w/2-18*s, y+h*0.3-12*s, 36*s, 26*s, 6*s); ctx.stroke()
    text(ctx, "Welcome", x+w/2, y+h*0.47, 26*s, bold=True, color=HEAD)
    text(ctx, "Your money, in your hands.", x+w/2, y+h*0.47+30*s, 14*s, color=MUTED)
    pill(ctx, x+24*s, y+h-128*s, w-48*s, 46*s, IND)
    text(ctx, "Create a new wallet", x+w/2, y+h-99*s, 15*s, bold=True, color=HEAD)
    pill(ctx, x+24*s, y+h-72*s, w-48*s, 46*s, None, stroke=LINE)
    text(ctx, "I already have one", x+w/2, y+h-43*s, 15*s, color=BODY)

def scr_proto(ctx, x, y, w, h, pass_q=1.0, hes=None):
    s = w/300
    text(ctx, "Create your wallet", x+22*s, y+110*s, 23*s, bold=True, color=HEAD, align="l")
    text(ctx, "No crypto knowledge needed.", x+22*s, y+138*s, 14*s, color=MUTED, align="l")
    text(ctx, "Name your wallet", x+22*s, y+190*s, 13*s, color=MUTED, align="l")
    rrect(ctx, x+22*s, y+200*s, w-44*s, 44*s, 12*s); setc(ctx, '#26272b'); ctx.fill()
    text(ctx, "My first wallet", x+36*s, y+228*s, 15*s, color=BODY, align="l")
    text(ctx, "Unlock with", x+22*s, y+282*s, 13*s, color=MUTED, align="l")
    rrect(ctx, x+22*s, y+292*s, w-44*s, 44*s, 12*s); setc(ctx, '#26272b'); ctx.fill()
    text(ctx, "Phone passcode", x+36*s, y+320*s, 15*s, color=BODY, align="l")
    # toggle
    pill(ctx, x+w-82*s, y+304*s, 44*s, 22*s, GRN); setc(ctx, SCREEN); ctx.arc(x+w-49*s, y+315*s, 8*s, 0, 2*math.pi); ctx.fill()
    # reassurance line (improves with pass_q)
    rrect(ctx, x+22*s, y+356*s, w-44*s, 54*s, 12*s); setc(ctx, GRN, 0.10+0.1*pass_q); ctx.fill()
    text(ctx, "Back up later. We'll remind you", x+34*s, y+378*s, 12.5*s, color=GRN, align="l")
    text(ctx, "and explain each step.", x+34*s, y+396*s, 12.5*s, color=GRN, align="l")
    pill(ctx, x+22*s, y+h-68*s, w-44*s, 48*s, IND)
    text(ctx, "Create wallet", x+w/2, y+h-37.5*s, 16*s, bold=True, color=HEAD)
    if hes is not None and hes > 0:
        cx, cy = x+w-60*s, y+378*s
        pr = (hes*1.6) % 1.0
        setc(ctx, COR, 0.6*(1-pr)); ctx.set_line_width(3*s); ctx.arc(cx, cy, 16*s+22*s*pr, 0, 2*math.pi); ctx.stroke()

def jitter_line(ctx, pts, seed, amp):
    rnd = random.Random(seed)
    ctx.move_to(pts[0][0]+rnd.uniform(-amp, amp), pts[0][1]+rnd.uniform(-amp, amp))
    for (px, py) in pts[1:]:
        ctx.line_to(px+rnd.uniform(-amp, amp), py+rnd.uniform(-amp, amp))

def scr_sketch(ctx, x, y, w, h):
    s = w/300; setc(ctx, '#c8c8c4', 0.85); ctx.set_line_width(2.2*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    def box(bx, by, bw, bh, sd):
        jitter_line(ctx, [(bx, by), (bx+bw, by), (bx+bw, by+bh), (bx, by+bh), (bx, by)], sd, 2.5*s); ctx.stroke()
    jitter_line(ctx, [(x+22*s, y+105*s), (x+200*s, y+103*s)], 1, 2*s); ctx.stroke()
    jitter_line(ctx, [(x+22*s, y+130*s), (x+150*s, y+131*s)], 2, 2*s); ctx.stroke()
    box(x+22*s, y+190*s, w-44*s, 44*s, 3); box(x+22*s, y+280*s, w-44*s, 44*s, 4)
    box(x+22*s, y+356*s, w-44*s, 54*s, 5)
    jitter_line(ctx, [(x+34*s, y+380*s), (x+170*s, y+381*s)], 7, 1.5*s); ctx.stroke()
    box(x+22*s, y+h-68*s, w-44*s, 48*s, 6)
    text(ctx, "Create!", x+w/2, y+h-38*s, 17*s, color='#c8c8c4')
    text(ctx, "no seed yet?", x+w-30*s, y+170*s, 12*s, color='#c8c8c4', align="r", alpha=0.8)

def scr_wire(ctx, x, y, w, h):
    s = w/300
    for (bx, by, bw, bh, r) in [(22, 92, 200, 20, 6), (22, 126, 140, 12, 6), (22, 180, 90, 10, 5), (22, 200, w/s-44, 44, 12),
                                (22, 272, 70, 10, 5), (22, 292, w/s-44, 44, 12), (22, 356, w/s-44, 54, 12)]:
        rrect(ctx, x+bx*s, y+by*s, bw*s, bh*s, r*s); setc(ctx, WIRE); ctx.fill()
    pill(ctx, x+22*s, y+h-68*s, w-44*s, 48*s, '#4a4b50')

# ---------- loop diagram ----------
LCX, LCY, LR = 500, 510, 190
PHASES = ["Understand context", "Specify requirements", "Design solutions", "Evaluate"]

def loop(ctx, grow, active, alpha=1.0, comet=None, center_alpha=1.0, labels=True, cx=LCX, cy=LCY, R=LR):
    if alpha <= 0.001: return
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    gap = math.radians(7); wid = 34
    ctx.new_path()
    setc(ctx, CARD); ctx.set_line_width(wid); ctx.arc(cx, cy, R, 0, 2*math.pi); ctx.stroke()
    for k in range(4):
        a0 = -math.pi/2 + k*math.pi/2 + gap/2; sweep = math.pi/2 - gap
        g = grow[k]
        if g > 0:
            col = IND if k == active else mix(IND, CARD, 0.45)
            setc(ctx, col); ctx.set_line_width(wid)
            ctx.arc(cx, cy, R, a0, a0+sweep*g); ctx.stroke()
            if g >= 0.999:  # arrow tip
                ae = a0+sweep; tx, ty = cx+R*math.cos(ae), cy+R*math.sin(ae)
                nx, ny = math.cos(ae), math.sin(ae); txd, tyd = -math.sin(ae), math.cos(ae)
                setc(ctx, col)
                ctx.move_to(tx+nx*wid/2, ty+ny*wid/2); ctx.line_to(tx+txd*14, ty+tyd*14); ctx.line_to(tx-nx*wid/2, ty-ny*wid/2)
                ctx.close_path(); ctx.fill()
        # number + label
        am = a0+sweep/2
        la = clamp(g*1.5)
        if la > 0:
            nxp, nyp = cx+R*math.cos(am), cy+R*math.sin(am)
            setc(ctx, HEAD if k == active else BODY, la)
            font(ctx, "Audiowide", 22)
            n = str(k+1); ctx.move_to(nxp-twidth(ctx, n)/2, nyp+8); ctx.show_text(n); ctx.new_path()
            if labels:
                lx, ly = cx+(R+48)*math.cos(am), cy+(R+48)*math.sin(am)
                al = "l" if math.cos(am) > 0 else "r"
                col = HEAD if k == active else MUTED
                text(ctx, PHASES[k], lx, ly+9, 27, bold=(k == active), color=col, alpha=la, align=al)
    if comet is not None:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(24):
            q = i/24; a = -math.pi/2 + 2*math.pi*comet - q*0.9
            setc(ctx, '#7f8cff', (1-q)*0.9); ctx.set_line_width(wid*0.42*(1-q*0.6))
            ctx.arc(cx, cy, R, a-0.04, a); ctx.stroke()
    # centre: user
    if center_alpha > 0:
        g = cairo.RadialGradient(cx, cy, 10, cx, cy, R-40)
        c = hexc(IND); g.add_color_stop_rgba(0, c[0], c[1], c[2], 0.35*center_alpha); g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
        ctx.set_source(g); ctx.arc(cx, cy, R-30, 0, 2*math.pi); ctx.fill()
        person(ctx, cx, cy+46, 120, HEAD, center_alpha)
        text(ctx, "Users", cx, cy+82, 22, bold=True, color=BODY, alpha=center_alpha)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

# ---------- captions ----------
def caption(ctx, s, a):
    if a <= 0.001 or not s: return
    font(ctx, "Chivo", 32, True); w = twidth(ctx, s)+96; h = 70
    y = 968 + (1-a)*10
    pill(ctx, W/2-w/2, y, w, h, CARD, a*0.95)
    setc(ctx, IND, a); ctx.arc(W/2-w/2+34, y+h/2, 7, 0, 2*math.pi); ctx.fill()
    text(ctx, s, W/2+12, y+h/2+11, 32, bold=True, color=HEAD, alpha=a)

def cap_window(t, a, b, fade=0.35):
    return ease((t-a)/fade)*ease((b-t)/fade)

def heading(ctx, s, x, y, a, size=44, align="l"):
    text(ctx, s, x, y, size, fam="Audiowide", color=HEAD, alpha=a, align=align)

# ---------- background ----------
BGS = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
_c = cairo.Context(BGS); setc(_c, BG); _c.paint()
_g = cairo.RadialGradient(W*0.5, H*0.42, 50, W*0.5, H*0.42, W*0.75)
_ci = hexc(IND); _g.add_color_stop_rgba(0, _ci[0], _ci[1], _ci[2], 0.07); _g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
_c.set_source(_g); _c.paint()
_g = cairo.RadialGradient(W/2, H/2, H*0.45, W/2, H/2, W*0.75)
_g.add_color_stop_rgba(0, 0, 0, 0, 0); _g.add_color_stop_rgba(1, 0, 0, 0, 0.35); _c.set_source(_g); _c.paint()

def brand(ctx, a):
    text(ctx, "45B  ·  CARDANO DESIGN CENTRE", 72, 78, 18, bold=True, color=MUTED, alpha=a*0.8, align="l")

# ---------- scenes ----------
def sc1(ctx, t, d):
    ring = prog(t, 0.0, 1.6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        a0 = -math.pi/2 + k*math.pi/2 + 0.06 + t*0.05
        ctx.new_path(); setc(ctx, IND, 0.18 if k else 0.45); ctx.set_line_width(5)
        ctx.arc(W/2, 500, 420, a0, a0+(math.pi/2-0.12)*ring); ctx.stroke()
    a = prog(t, 0.6, 0.8)
    ctx.save(); ctx.translate(0, (1-a)*16)
    text(ctx, "User-Centered Design", W/2, 480, 92, fam="Audiowide", color=HEAD, alpha=a, maxw=1600)
    ctx.restore()
    a2 = prog(t, sent("s1", 1)-0.2, 0.7)
    text(ctx, "Designing with users, not just for them", W/2, 560, 38, color=BODY, alpha=a2)
    a3 = prog(t, sent("s1", 1)+1.4, 0.8)
    text(ctx, "45B's Cardano Design Centre  ·  Call #18", W/2, 900, 24, bold=True, color=GRN, alpha=a3*0.9)
    return None

def sc2(ctx, t, d):
    brand(ctx, prog(t, 0, 0.6))
    # team
    ta = prog(t, 0.2, 0.6)
    tx = 330
    for i, (dx, sz) in enumerate([(-80, 120), (80, 120), (0, 150)]):
        person(ctx, tx+dx, 610+(0 if sz == 150 else -12), sz, mix(IND, HEAD, 0.25) if sz == 150 else IND, ta)
    text(ctx, "The team", tx, 660, 28, bold=True, color=HEAD, alpha=ta)
    chip(ctx, "Crypto experts", tx, 712, 20, CARD, BODY, ta)
    # phone
    pa = prog(t, 1.0, 0.7)
    sp = clamp((t-sent("s2", 1, 0.25))/2.2)
    phone(ctx, 790, 190, 340, 690, pa, scr_seed if sp > 0 else (lambda c, *a: None), sp)
    # 'designed for themselves': arrow loop phone->team
    s4 = sent("s2", 3)
    la = prog(t, s4, 0.6)
    if la > 0:
        setc(ctx, IND, la); ctx.set_line_width(3); ctx.set_dash([10, 8])
        ctx.new_path(); ctx.move_to(780, 360); ctx.curve_to(640, 260, 450, 300, 380, 420); ctx.stroke(); ctx.set_dash([])
        arrow(ctx, 392, 400, 378, 428, IND, la, 3, 14)
        text(ctx, "Designed for themselves", 600, 255, 24, bold=True, color=BODY, alpha=la)
    # jargon chips
    jar = [("Seed phrase", 1270, 190), ("UTxO", 1330, 320), ("Stake key", 1310, 450), ("Derivation path", 600, 800),
           ("Collateral", 1300, 640), ("ed25519", 660, 520), ("Delegation", 1260, 800)]
    j0 = sent("s2", 1, 0.55); j1 = sent("s2", 1, 0.98)
    users_t = sent("s2", 2)
    fade_j = 1-prog(t, users_t-0.3, 0.6)*0.55
    for i, (s, x, y) in enumerate(jar):
        ja = prog(t, lerp(j0, j1, i/len(jar)), 0.35)
        if ja > 0:
            if x < 800 and i == 0 and la > 0: y += 0
            ctx.save(); ctx.translate(x, y); ctx.scale(lerp(0.8, 1, eout(ja)), lerp(0.8, 1, eout(ja)))
            chip(ctx, s, 0, 0, 21, '#2b1d20', COR, ja*fade_j, stroke=None)
            ctx.restore()
    # users arriving and leaving
    ua = users_t
    for i in range(5):
        arrive = ua + i*0.25
        leave = ua + 1.3 + i*0.55
        ax = prog(t, arrive, 0.8)
        lv = eout((t-leave)/0.9)
        if ax <= 0: continue
        bx = lerp(2000, 1440+i*80, ax); by = 620
        col = mix(BODY, COR, prog(t, leave-0.25, 0.3))
        x = bx + lv*60; y = by - lv*200
        alpha = (1-lv*0.85)
        person(ctx, x, y, 110, col, alpha)
        if t > leave-0.25:
            exit_icon(ctx, x+34, y-118, 20, COR, prog(t, leave-0.25, 0.3)*alpha)
    na = prog(t, ua+0.6, 0.5)*(1-prog(t, s4-0.2, 0.4))
    text(ctx, "Real people arrive", 1600, 700, 24, bold=True, color=BODY, alpha=na)
    c = cap_window(t, sent("s2", 4)-0.1, d+1)
    return ("We are not our users.", c)

def sc3(ctx, t, d):
    brand(ctx, 1)
    cx, cy = W/2, 480
    a = prog(t, 0.1, 0.7)
    # orbit path
    ctx.new_path(); setc(ctx, LINE, a); ctx.set_line_width(2); ctx.set_dash([6, 10])
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.48); ctx.arc(0, 0, 470, 0, 2*math.pi); ctx.restore(); ctx.stroke(); ctx.set_dash([])
    team = ["Design", "Engineering", "Research", "Product"]
    items = []
    for i, nm in enumerate(team):
        ang = t*0.22 + i*math.pi/2
        x = cx + 470*math.cos(ang); y = cy + 0.48*470*math.sin(ang)
        items.append((math.sin(ang), x, y, nm, i))
    def draw_member(x, y, nm, i, depth):
        sc = lerp(0.82, 1.05, (depth+1)/2)
        ia = prog(t, 0.6+i*0.25, 0.5)
        person(ctx, x, y+40*sc, 92*sc, mix(IND, HEAD, 0.15), ia)
        chip(ctx, nm, x, y+72*sc, 19, CARD, BODY, ia)
    for it in sorted(items):
        if it[0] < 0: draw_member(it[1], it[2], it[3], it[4], it[0])
    # user at centre
    ua = prog(t, 0.2, 0.8)
    g = cairo.RadialGradient(cx, cy, 10, cx, cy, 190); ci = hexc(IND)
    g.add_color_stop_rgba(0, ci[0], ci[1], ci[2], 0.45*ua); g.add_color_stop_rgba(1, ci[0], ci[1], ci[2], 0)
    ctx.set_source(g); ctx.arc(cx, cy, 190, 0, 2*math.pi); ctx.fill()
    setc(ctx, IND, ua); ctx.set_line_width(4); ctx.arc(cx, cy, 112, 0, 2*math.pi); ctx.stroke()
    person(ctx, cx, cy+62, 150, HEAD, ua)
    for it in sorted(items):
        if it[0] >= 0: draw_member(it[1], it[2], it[3], it[4], it[0])
    text(ctx, "The user, at the centre", cx, 170, 30, fam="Audiowide", color=HEAD, alpha=prog(t, 0.6, 0.6))
    # idea -> product strip (sentence 2)
    s2 = sent("s3", 1)
    sa = prog(t, s2+2.6, 0.6)
    if sa > 0:
        y = 860
        text(ctx, "First idea", 560, y+9, 24, bold=True, color=BODY, alpha=sa, align="r")
        text(ctx, "Finished product", 1360, y+9, 24, bold=True, color=BODY, alpha=sa, align="l")
        arrow(ctx, 590, y, 1330, y, LINE, sa, 3, 14, p=prog(t, s2+2.8, 1.4))
        for k in range(5):
            px = lerp(640, 1280, k/4); pa = prog(t, s2+3.0+k*0.3, 0.3)
            setc(ctx, IND, pa); ctx.arc(px, y, 16, 0, 2*math.pi); ctx.fill()
            person(ctx, px, y+9, 24, HEAD, pa)
    caps = [("An iterative design process", sent("s3", 0, 0.1), s2-0.1),
            ("Users involved in every phase", s2+0.3, d+1)]
    for s, a0, a1 in caps:
        c = cap_window(t, a0, a1)
        if c > 0: return (s, c)
    return None

VX0 = 1000

def sc4a(ctx, t, d):
    a = prog(t, 0.1, 0.5)
    heading(ctx, "1  Understand the context of use", VX0, 190, a, 34)
    qs = ["Who are the users?", "What are they trying to do?", "Where?", "On what device?"]
    qt = [sent("s4a", 1), sent("s4a", 2), sent("s4a", 2, 0.55), sent("s4a", 2, 0.85)]
    rrect(ctx, VX0, 225, 840, 190, 26); setc(ctx, CARD, a); ctx.fill()
    for i, q in enumerate(qs):
        qa = prog(t, qt[i]-0.1, 0.4)
        x = VX0+36+(i % 2)*392; y = 300+(i//2)*72
        check(ctx, x+16, y-9, 17, GRN, qa, p=prog(t, qt[i]+0.2, 0.4))
        text(ctx, q, x+46, y, 24, color=BODY if qa > 0 else MUTED, alpha=max(0.25*a, qa), align="l")
    # observation: phone + user
    oa = prog(t, 0.6, 0.6)
    phone(ctx, VX0+60, 450, 225, 455, oa, scr_welcome)
    person(ctx, VX0+430, 830, 190, HEAD, oa)
    # tap dot
    tp = (t*0.7) % 1
    if t > 1.2:
        setc(ctx, IND, oa*(1-tp)); ctx.set_line_width(3); ctx.arc(VX0+172, 450+455-112, 10+18*tp, 0, 2*math.pi); ctx.stroke()
    eye(ctx, VX0+430, 540, 34, IND, oa)
    text(ctx, "Observe", VX0+430, 600, 20, bold=True, color=MUTED, alpha=oa)
    pa = prog(t, sent("s4a", 3, 0.2), 0.45); pb = prog(t, sent("s4a", 3, 0.6), 0.45)
    if pa > 0:
        chip(ctx, "Never held crypto", VX0+690, 700, 23, '#1e2a1e', GRN, pa)
    if pb > 0:
        chip(ctx, "Signing up on a phone", VX0+690, 770, 23, '#1e2a1e', GRN, pb)
    c = cap_window(t, sent("s4a", 0, 0.3), sent("s4a", 1)-0.1)
    if c > 0: return ("Context of use", c)
    c = cap_window(t, sent("s4a", 3), d+1)
    if c > 0: return ("A first-time user, on a phone", c)
    return None

def sc4b(ctx, t, d):
    a = prog(t, 0.1, 0.5)
    heading(ctx, "2  Specify user requirements", VX0, 190, a, 34)
    notes = ["Never held crypto", "Signs up on a phone", "Afraid of losing funds"]
    for i, n in enumerate(notes):
        na = prog(t, 0.4+i*0.35, 0.45)
        y = 260+i*120
        ctx.save(); ctx.translate((1-na)*-20, 0)
        rrect(ctx, VX0, y, 330, 92, 20); setc(ctx, CARD, na); ctx.fill()
        rrect(ctx, VX0, y, 8, 92, 4); setc(ctx, IND, na); ctx.fill()
        text(ctx, "Finding", VX0+28, y+36, 16, bold=True, color=MUTED, alpha=na, align="l")
        text(ctx, n, VX0+28, y+68, 24, color=BODY, alpha=na, align="l")
        ctx.restore()
    aa = prog(t, sent("s4b", 0, 0.55), 0.6)
    arrow(ctx, VX0+350, 450, VX0+440, 450, IND, aa, 4, 16, p=aa)
    ra = prog(t, sent("s4b", 0, 0.65), 0.6)
    x0 = VX0+460; wdt = 380
    rrect(ctx, x0, 240, wdt, 560, 26); setc(ctx, CARD, ra); ctx.fill()
    text(ctx, "Requirements", x0+30, 296, 28, fam="Audiowide", color=HEAD, alpha=ra, align="l")
    text(ctx, "Goals the design must meet", x0+30, 330, 18, color=MUTED, alpha=ra, align="l")
    r1 = prog(t, sent("s4b", 1, 0.1), 0.5)
    y = 380
    if r1 > 0:
        rrect(ctx, x0+18, y, wdt-36, 200, 18); setc(ctx, GRN, 0.12*r1); ctx.fill()
        rrect(ctx, x0+18, y, wdt-36, 200, 18); setc(ctx, GRN, 0.7*r1); ctx.set_line_width(2); ctx.stroke()
        check(ctx, x0+52, y+40, 18, GRN, r1, p=prog(t, sent("s4b", 1, 0.3), 0.5))
        for i, ln in enumerate(wrap(ctx, "A new user can create a wallet without first understanding seed phrases", wdt-110, 24, bold=True)):
            text(ctx, ln, x0+84, y+48+i*33, 24, bold=True, color=HEAD, alpha=r1, align="l")
    others = ["Plain words, no jargon", "Works well on a phone"]
    for i, s in enumerate(others):
        oa = prog(t, sent("s4b", 1, 0.75)+i*0.3, 0.45)*ra
        yy = 630+i*70
        setc(ctx, IND, oa); ctx.arc(x0+52, yy-8, 7, 0, 2*math.pi); ctx.fill()
        text(ctx, s, x0+84, yy, 23, color=BODY, alpha=oa, align="l")
    c = cap_window(t, sent("s4b", 0, 0.2), sent("s4b", 1)-0.1)
    if c > 0: return ("Requirements: goals the design must meet", c)
    return None

def sc4c(ctx, t, d):
    a = prog(t, 0.1, 0.5)
    heading(ctx, "3  Design solutions", VX0, 190, a, 34)
    times = [sent("s4c", 1, 0.18), sent("s4c", 1, 0.42), sent("s4c", 1, 0.62)]
    labels = ["Sketch", "Wireframe", "Prototype"]
    fns = [scr_sketch, scr_wire, scr_proto]
    pw, ph = 236, 480
    for i in range(3):
        x = VX0+i*302; pa = prog(t, times[i]-0.15, 0.5)
        ctx.save(); ctx.translate(0, (1-eout(pa))*30)
        text(ctx, labels[i], x+pw/2, 270, 26, bold=True, color=HEAD if i == 2 else BODY, alpha=pa)
        phone(ctx, x, 300, pw, ph, pa, fns[i])
        ctx.restore()
        if i < 2:
            arrow(ctx, x+pw+12, 540, x+302-12, 540, MUTED, prog(t, times[i+1]-0.3, 0.4), 3, 12, p=prog(t, times[i+1]-0.3, 0.4))
    tryit = prog(t, sent("s4c", 1, 0.85), 0.5)
    if tryit > 0:
        chip(ctx, "People can try it", VX0+604+pw/2, 840, 22, '#1e2a1e', GRN, tryit)
    c = cap_window(t, sent("s4c", 1, 0.05), d+1)
    if c > 0: return ("Sketch, then wireframe, then prototype", c)
    return None

def sc4d(ctx, t, d):
    a = prog(t, 0.1, 0.5)
    heading(ctx, "4  Evaluate", VX0, 190, a, 34)
    pa = prog(t, 0.3, 0.5)
    hes_t = sent("s4d", 1, 0.42)
    hes = (t-hes_t) if t > hes_t else None
    phone(ctx, VX0, 240, 290, 590, pa, scr_proto, 1.0, hes)
    # tapping finger
    if t > 1.2:
        fx = VX0+145 + 60*math.sin(t*1.3); fy = 240+430
        if hes is not None: fx, fy = VX0+290-60*290/300-0, 240+14+378*290/300  # hover on hesitation
        setc(ctx, HEAD, 0.5*pa); ctx.arc(fx, fy, 14, 0, 2*math.pi); ctx.fill()
    if hes is not None:
        ha = prog(t, hes_t, 0.4)
        chip(ctx, "Hesitates here", VX0+290+30+95, 620, 21, '#2b1d20', COR, ha)
        arrow(ctx, VX0+325, 620, VX0+270, 598, COR, ha, 3, 12, p=ha)
    person(ctx, VX0+400, 880, 130, HEAD, pa)
    text(ctx, "Real user", VX0+400, 905, 20, bold=True, color=MUTED, alpha=pa, align="c")
    eye(ctx, VX0+620, 300, 30, IND, prog(t, sent("s4d", 1, 0.3), 0.4))
    text(ctx, "Team watching", VX0+665, 308, 22, bold=True, color=BODY, alpha=prog(t, sent("s4d", 1, 0.3), 0.4), align="l")
    # checklist vs requirements
    ca = prog(t, sent("s4d", 1, 0.68), 0.5)
    x0 = VX0+520; y0 = 380
    rrect(ctx, x0, y0, 320, 300, 24); setc(ctx, CARD, ca); ctx.fill()
    text(ctx, "Against requirements", x0+26, y0+48, 21, bold=True, color=HEAD, alpha=ca, align="l")
    reqs = [("No seed phrase first", True), ("Plain words", True), ("Backup step clear", False)]
    for i, (s, ok) in enumerate(reqs):
        ia = prog(t, sent("s4d", 1, 0.74)+i*0.35, 0.35)*ca
        y = y0+108+i*62
        if ok: check(ctx, x0+44, y-8, 17, GRN, ia, p=ia)
        else: cross(ctx, x0+44, y-8, 17, COR, ia)
        text(ctx, s, x0+74, y, 21, color=BODY, alpha=ia, align="l")
    c = cap_window(t, sent("s4d", 1, 0.05), d+1)
    if c > 0: return ("Test with real users", c)
    return None

def sc5(ctx, t, d):
    starts = [sent("s5", 0, 0.0)+0.1, None, None]
    span = (d-0.6-starts[0])/3
    starts = [starts[0]+i*span for i in range(3)]
    pidx = max([i for i in range(3) if t >= starts[i]] or [0])
    a = prog(t, 0.0, 0.4)
    labels_good = [2, 4, 5]
    heading(ctx, f"Pass {pidx+1}", VX0, 190, a, 34)
    # pass dots
    for i in range(3):
        setc(ctx, IND if i <= pidx else CARD, a); ctx.arc(VX0+230+i*30, 178, 8, 0, 2*math.pi); ctx.fill()
    q = [0.3, 0.65, 1.0][pidx]
    phone(ctx, VX0, 240, 260, 530, a, scr_proto, q)
    local = t - starts[pidx]
    good = labels_good[pidx]
    order = [0, 2, 4, 1, 3]
    for i in range(5):
        x = VX0+370+i*95; y = 620
        ok = order.index(i) < good
        res = prog(local, 0.8+i*0.25, 0.35)
        col = mix(BODY, GRN if ok else COR, res)
        if ok:
            person(ctx, x, y, 100, col, a)
            if res > 0: check(ctx, x, y-128, 20, GRN, res*a, p=res)
        else:
            lv = eout((local-1.0-i*0.25)/0.8)
            person(ctx, x+lv*40, y-lv*80, 100, col, a*(1-lv*0.7))
            if res > 0: exit_icon(ctx, x+lv*40, y-128-lv*80, 20, COR, res*a*(1-lv*0.5))
    text(ctx, "Same five people, each pass", VX0+370+190, 700, 21, color=MUTED, alpha=a, align="c")
    c = cap_window(t, sent("s5", 1, 0.0), d+1)
    if c > 0: return ("Repeat until it works for them.", c)
    c = cap_window(t, sent("s5", 0, 0.1), sent("s5", 1)-0.1)
    if c > 0: return ("What you learn feeds the next loop", c)
    return None

def icon_target(ctx, cx, cy, a):
    for r, al in [(44, 0.35), (30, 0.6), (15, 1.0)]:
        setc(ctx, GRN, a*al); ctx.set_line_width(5); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.stroke()
    setc(ctx, GRN, a); ctx.arc(cx, cy, 5, 0, 2*math.pi); ctx.fill()

def icon_magnify(ctx, cx, cy, a):
    setc(ctx, GRN, a); ctx.set_line_width(6); ctx.arc(cx-8, cy-8, 30, 0, 2*math.pi); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); ctx.move_to(cx+15, cy+15); ctx.line_to(cx+40, cy+40); ctx.stroke()
    check(ctx, cx-8, cy-8, 18, GRN, a, bg=False)

def icon_shield(ctx, cx, cy, a):
    setc(ctx, GRN, a*0.18)
    def path():
        ctx.move_to(cx, cy-48); ctx.curve_to(cx+20, cy-36, cx+34, cy-34, cx+42, cy-34)
        ctx.curve_to(cx+42, cy+6, cx+30, cy+32, cx, cy+50); ctx.curve_to(cx-30, cy+32, cx-42, cy+6, cx-42, cy-34)
        ctx.curve_to(cx-34, cy-34, cx-20, cy-36, cx, cy-48); ctx.close_path()
    path(); ctx.fill(); path(); setc(ctx, GRN, a); ctx.set_line_width(5); ctx.stroke()
    check(ctx, cx, cy, 20, GRN, a, bg=False)

def sc6(ctx, t, d):
    brand(ctx, 1)
    ha = prog(t, sent("s6", 0)-0.2, 0.5)
    text(ctx, "Why it pays off", W/2, 230, 52, fam="Audiowide", color=HEAD, alpha=ha)
    cards = [("Fits real needs", icon_target, sent("s6", 1, 0.2)),
             ("Less rework", icon_magnify, sent("s6", 2, 0.15)),
             ("Higher adoption and trust", icon_shield, sent("s6", 3, 0.2))]
    cw, ch, gap = 500, 330, 50
    x0 = W/2-(3*cw+2*gap)/2
    trust = prog(t, sent("s6", 4, 0.55), 0.6)
    for i, (s, ic, tt) in enumerate(cards):
        a = prog(t, tt-0.1, 0.5)
        if a <= 0: continue
        x = x0+i*(cw+gap); y = 330+(1-eout(a))*30
        if i == 2 and trust > 0:
            rrect(ctx, x-6, y-6, cw+12, ch+12, 34); setc(ctx, GRN, 0.5*trust); ctx.set_line_width(3); ctx.stroke()
        rrect(ctx, x, y, cw, ch, 28); setc(ctx, CARD, a); ctx.fill()
        rrect(ctx, x+40, y+0, 90, 6, 3); setc(ctx, GRN, a); ctx.fill()
        ic(ctx, x+cw/2, y+130, a)
        text(ctx, s, x+cw/2, y+262, 32, bold=True, color=HEAD, alpha=a, maxw=cw-60)
    sub = prog(t, sent("s6", 2, 0.3), 0.5)*(1-prog(t, sent("s6", 3)-0.2, 0.4))
    text(ctx, "Problems found before launch, when they're cheap to fix", W/2, 760, 26, color=BODY, alpha=sub)
    tl = trust
    text(ctx, "In Web3, trust is the product.", W/2, 800, 50, fam="Audiowide", color=GRN, alpha=tl)
    return None

def sc7(ctx, t, d):
    a0 = prog(t, 0.0, 0.8)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        a = -math.pi/2 + k*math.pi/2 + 0.06 + t*0.04
        setc(ctx, IND, 0.22*a0); ctx.set_line_width(5); ctx.arc(W/2, 500, 420, a, a+math.pi/2-0.12); ctx.stroke()
    l1 = prog(t, sent("s7", 1)-0.15, 0.6); l2 = prog(t, sent("s7", 2)-0.15, 0.6)
    text(ctx, "A question for you", W/2, 330, 28, bold=True, color=GRN, alpha=prog(t, sent("s7", 0), 0.6))
    ctx.save(); ctx.translate(0, (1-l1)*14)
    text(ctx, "Who are your users?", W/2, 480, 68, fam="Audiowide", color=HEAD, alpha=l1, maxw=1700)
    ctx.restore(); ctx.save(); ctx.translate(0, (1-l2)*14)
    text(ctx, "When did you last watch one use your product?", W/2, 600, 46, fam="Audiowide", color=HEAD, alpha=l2, maxw=1700)
    ctx.restore()
    fa = prog(t, sent("s7", 2, 1.0)+1.5, 1.0)
    text(ctx, "45B's Cardano Design Centre  ·  Call #18", W/2, 880, 24, bold=True, color=MUTED, alpha=fa)
    return None

FUN = dict(s1=sc1, s2=sc2, s3=sc3, s4a=sc4a, s4b=sc4b, s4c=sc4c, s4d=sc4d, s5=sc5, s6=sc6, s7=sc7)
ORDER = [k for k, _, _ in SCENES]
LOOPSCENES = ["s4a", "s4b", "s4c", "s4d", "s5"]

def scene_at(T):
    for k in ORDER:
        s = TL[k]
        if T < s["start"]+s["dur"]: return k, T-s["start"]
    k = ORDER[-1]; return k, T-TL[k]["start"]

def draw(ctx, T):
    ctx.set_source_surface(BGS); ctx.paint()
    k, t = scene_at(T); d = TL[k]["dur"]
    # loop diagram across phases
    if k in LOOPSCENES:
        idx = LOOPSCENES.index(k)
        la = prog(T, TL["s4a"]["start"]+0.1, 0.6) * (1-prog(T, TL["s5"]["start"]+TL["s5"]["dur"]-0.45, 0.4))
        grow = []
        for j in range(4):
            kk = LOOPSCENES[j]
            grow.append(prog(T, TL[kk]["start"]+0.15, 1.1))
        if k == "s5":
            sts = TL["s5"]; st0 = sent("s5", 0)+0.1; span = (sts["dur"]-0.6-st0)/3
            lt = t - st0
            comet = (lt/span) if lt > 0 else None
            if comet is not None and comet > 3: comet = None
            loop(ctx, [1]*4, -1, la, comet=comet)
        else:
            loop(ctx, grow, idx, la)
        brand(ctx, la)
    # scene content w/ fade
    fin = 0.45 if k not in ("s4b", "s4c", "s4d", "s5") else 0.35
    alpha = ease(t/fin) * ease((d-t)/0.4)
    if k == "s7": alpha = ease(t/0.6) * ease((d-t)/1.2)
    ctx.push_group()
    cap = FUN[k](ctx, t, d)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    if cap: caption(ctx, cap[0], cap[1]*alpha)
    # global fade from/to black at very ends
    edge = min(ease(T/0.5), ease((TOTAL-T)/1.2))
    if edge < 1:
        ctx.set_source_rgba(0, 0, 0, 1-edge); ctx.paint()

def render(f0, f1, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        draw(ctx, f/FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); return p.wait()

def still(T, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    draw(ctx, T); surf.write_to_png(out)

if __name__ == "__main__":
    if sys.argv[1] == "info":
        print(round(TOTAL, 2), {k: (round(v["start"], 2), round(v["dur"], 2)) for k, v in TL.items()})
    elif sys.argv[1] == "still":
        for i, T in enumerate(sys.argv[2:]):
            still(float(T), f"st_{float(T):06.1f}.png")
    elif sys.argv[1] == "render":
        f0, f1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        sys.exit(render(f0, f1, out))
