import sys, math, json, subprocess, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)) + "/../../ucd/scripts")
import render as B
from render import (hexc, setc, rrect, font, twidth, text, wrap, pill, person, check, cross, arrow,
                    clamp, ease, eout, prog, lerp, mix, BG, CARD, IND, GRN, COR, BODY, HEAD, MUTED)
import cairocffi as cairo

W, H, FPS = 1920, 1080, 30
META = json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + "/../voice-meta.json"))
GAP = 0.36
SEG = 11.0

NAMES = ["Visibility of System Status", "Match Between the System and the Real World", "User Control and Freedom",
         "Consistency and Standards", "Error Prevention", "Recognition Rather than Recall",
         "Flexibility and Efficiency of Use", "Aesthetic and Minimalist Design",
         "Help Users Recognize, Diagnose, and Recover from Errors", "Help and Documentation"]
CAPS = ["Show what's going on", "Speak the user's language", "Always a clear way out", "Same thing, same look",
        "Prevent the error", "Show it, don't ask", "Shortcuts and guidance", "Keep only what matters",
        "Plain words, plus a fix", "Help right where they're stuck"]
SHORT = ["System status", "Real world", "User control", "Consistency", "Error prevention", "Recognition",
         "Flexibility", "Minimalism", "Error recovery", "Help and docs"]

# ---------- timeline ----------
def sdur(k, i):
    m = META[k]; st = m["starts"]
    return (st[i+1]-GAP if i+1 < len(st) else m["dur"]) - st[i]

SEGS = []; TL = {}; VO = []   # VO: (abs_time, key, sentence_index)
t0 = 0.0
def add(k, d):
    global t0
    TL[k] = dict(start=t0, dur=d); SEGS.append(k); t0 += d
add("title", 0.6+META["title"]["dur"]+1.0)
for i in range(len(META["title"]["starts"])): VO.append((TL["title"]["start"]+0.6+META["title"]["starts"][i], "title", i))
SPOT = {}  # per heuristic: local times
for n in range(1, 11):
    k = f"h{n}"; ns = len(META[k]["starts"])
    n0 = 0.35; n1 = n0+sdur(k, 0)+0.5; name_end = n1+sdur(k, 1)
    s2 = max(3.5, name_end+0.85)
    times = [n0, n1, s2]
    if ns == 4: times.append(s2+sdur(k, 2)+0.5)
    fix = times[3] if ns == 4 else s2+0.6*sdur(k, 2)
    end = times[-1]+sdur(k, ns-1)
    add(k, max(SEG, end+3.3))
    for i, tt in enumerate(times): VO.append((TL[k]["start"]+tt, k, i))
    SPOT[k] = dict(demo=max(2.45, name_end+0.3), fix=fix, times=times)
add("recap", 0.4+META["recap"]["dur"]+2.3)
VO.append((TL["recap"]["start"]+0.4, "recap", 0))
add("close", 0.6+META["close"]["dur"]+9.5)
for i in range(2): VO.append((TL["close"]["start"]+0.6+META["close"]["starts"][i], "close", i))
TOTAL = t0

# ---------- shared drawing ----------
FX0, FY0, FW, FH = 360, 150, 1200, 710
CX, CY = FX0+FW/2, FY0+FH/2

def T(ctx, s, x, y, size, color=HEAD, alpha=1.0, align="c", bold=True, fam="Chivo", maxw=None):
    return text(ctx, s, x, y, size, fam=fam, bold=bold, color=color, alpha=alpha, align=align, maxw=maxw)

def bpill(ctx, s, cx, cy, w, h, fill=IND, color=HEAD, size=64, alpha=1.0, stroke=None):
    pill(ctx, cx-w/2, cy-h/2, w, h, fill, alpha, stroke)
    T(ctx, s, cx, cy+size*0.36, size, color, alpha)

def frame(ctx, q, a):
    """q: 0 broken (coral) -> 1 fixed (green)"""
    if a <= 0: return
    rrect(ctx, FX0, FY0, FW, FH, 52); setc(ctx, '#1c1d20', a); ctx.fill()
    col = mix(COR, GRN, q)
    rrect(ctx, FX0, FY0, FW, FH, 52); setc(ctx, col, a); ctx.set_line_width(12); ctx.stroke()
    # status badge top-right
    bx, by = FX0+FW, FY0
    ctx.new_path(); setc(ctx, BG, a); ctx.arc(bx, by, 66, 0, 2*math.pi); ctx.fill()
    if q < 0.5:
        cross(ctx, bx, by, 56, COR, a*(1-q*2))
    else:
        check(ctx, bx, by, 56, GRN, a*(q*2-1), p=(q-0.5)*2)

def badge(ctx, n, a):
    if a <= 0: return
    ctx.new_path(); setc(ctx, IND, a); ctx.arc(205, 230, 78, 0, 2*math.pi); ctx.fill()
    T(ctx, str(n), 205, 230+(32 if n < 10 else 25), 88 if n < 10 else 66, HEAD, a, fam="Audiowide", bold=False)

def caption(ctx, s, a):
    if a <= 0 or not s: return
    setc(ctx, '#0b0c0d', 0.96*a); ctx.rectangle(0, 900, W, 150); ctx.fill()
    setc(ctx, IND, a); ctx.rectangle(0, 900, W, 6); ctx.fill()
    T(ctx, s, W/2, 900+75+25, 70, HEAD, a, maxw=1600)

def tri_warn(ctx, cx, cy, r, color, a):
    ctx.new_path(); setc(ctx, color, a)
    ctx.move_to(cx, cy-r); ctx.line_to(cx+r*0.95, cy+r*0.7); ctx.line_to(cx-r*0.95, cy+r*0.7); ctx.close_path()
    ctx.set_line_width(r*0.16); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    ctx.set_line_width(r*0.17); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx, cy-r*0.35); ctx.line_to(cx, cy+r*0.15); ctx.stroke()
    ctx.arc(cx, cy+r*0.42, r*0.09, 0, 2*math.pi); ctx.fill()

def info_icon(ctx, cx, cy, r, color, a, inner='#121314'):
    ctx.new_path(); setc(ctx, color, a); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill()
    setc(ctx, inner, a); ctx.arc(cx, cy-r*0.45, r*0.14, 0, 2*math.pi); ctx.fill()
    rrect(ctx, cx-r*0.12, cy-r*0.18, r*0.24, r*0.68, r*0.1); ctx.fill()

def qmark(ctx, cx, cy, r, color, a):
    ctx.new_path(); setc(ctx, color, a*0.2); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill()
    T(ctx, "?", cx, cy+r*0.42, r*1.25, color, a)

def finger(ctx, x, y, a, press=0.0):
    ctx.new_path(); setc(ctx, HEAD, 0.75*a); ctx.arc(x, y, 30-8*press, 0, 2*math.pi); ctx.fill()
    if press > 0:
        setc(ctx, HEAD, 0.5*a*(1-press)); ctx.set_line_width(6); ctx.arc(x, y, 30+50*press, 0, 2*math.pi); ctx.stroke()

def bolt(ctx, cx, cy, s, color, a):
    ctx.new_path(); setc(ctx, color, a)
    pts = [(0.15, -1), (-0.55, 0.12), (-0.02, 0.12), (-0.18, 1), (0.55, -0.15), (0.02, -0.15)]
    ctx.move_to(cx+pts[0][0]*s, cy+pts[0][1]*s)
    for px, py in pts[1:]: ctx.line_to(cx+px*s, cy+py*s)
    ctx.close_path(); ctx.fill()

def back_arrow(ctx, cx, cy, s, color, a):
    ctx.new_path(); setc(ctx, color, a); ctx.set_line_width(s*0.22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(cx+s*0.6, cy); ctx.line_to(cx-s*0.6, cy); ctx.move_to(cx-s*0.1, cy-s*0.5); ctx.line_to(cx-s*0.6, cy); ctx.line_to(cx-s*0.1, cy+s*0.5); ctx.stroke()

# ---------- the ten demos: draw(ctx, t, q, a) where t = time since demo start, q = fix progress ----------
def d1(ctx, t, q, a, lt):
    if q <= 0:
        press = ((t-0.5) % 1.3)/0.5 if t > 0.5 else -1
        pr = clamp(press) if 0 <= press <= 1 else 0
        sc = 1-0.04*math.sin(math.pi*pr) if 0 < pr < 1 else 1
        ctx.save(); ctx.translate(CX, CY); ctx.scale(sc, sc)
        bpill(ctx, "Send", 0, 0, 700, 220, IND, HEAD, 110, a); ctx.restore()
        finger(ctx, CX+120, CY+40, a, pr if 0 < pr < 1 else 0)
    else:
        m = ease(q*1.4)
        w = lerp(700, 360, m); ctx.save()
        cx = lerp(CX, CX-260, m)
        if m < 1:
            bpill(ctx, "Send" if m < 0.5 else "", cx, CY, w, lerp(220, 360, m), IND, HEAD, 110, a*(1-m))
        # ring
        rq = clamp((lt-0.25)/1.8)
        rc = mix(IND, GRN, clamp((rq-0.95)/0.05))
        ctx.new_path(); setc(ctx, CARD, a*m); ctx.set_line_width(40); ctx.arc(CX-260, CY, 150, 0, 2*math.pi); ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, rc, a*m)
        if rq < 1:
            ctx.new_path(); ctx.arc(CX-260, CY, 150, -math.pi/2, -math.pi/2+2*math.pi*max(0.02, rq)); ctx.stroke()
        else:
            ctx.new_path(); ctx.arc(CX-260, CY, 150, 0, 2*math.pi); ctx.stroke()
            check(ctx, CX-260, CY, 95, GRN, a, p=clamp((lt-2.1)/0.4), bg=False)
        T(ctx, "Sent!" if rq >= 1 else "Sending", CX+20, CY+40, 110, GRN if rq >= 1 else HEAD, a*m, align="l")
        ctx.restore()

def d2(ctx, t, q, a, lt):
    b = 1-ease(q*1.6); f = ease(q*1.6-0.3)
    if b > 0:
        tri_warn(ctx, CX, CY-170, 80, COR, a*b)
        T(ctx, "UTxO collateral", CX, CY+40-30*f, 96, COR, a*b, fam="Chivo")
        T(ctx, "insufficient", CX, CY+160-30*f, 96, COR, a*b)
    if f > 0:
        info_icon(ctx, CX, CY-170, 70, GRN, a*f)
        T(ctx, "You need a", CX, CY+40+30*(1-f), 104, HEAD, a*f)
        T(ctx, "little more ADA", CX, CY+170+30*(1-f), 104, HEAD, a*f)

def d3(ctx, t, q, a, lt):
    # step track
    m = ease(q*1.5)
    for i in range(3):
        x = CX-260+i*260; y = CY-170
        ctx.new_path(); setc(ctx, IND if i < 2 or q > 0 else IND, a); ctx.arc(x, y, 44, 0, 2*math.pi); ctx.fill()
        T(ctx, str(i+1), x, y+24, 64, HEAD, a, fam="Audiowide", bold=False)
        if i < 2:
            ctx.new_path(); setc(ctx, IND, a); ctx.set_line_width(12); ctx.move_to(x+54, y); ctx.line_to(x+206, y); ctx.stroke()
    if q <= 0:
        # one-way chevrons pulsing
        for j in range(3):
            ph = ((t*1.6) - j*0.25) % 1
            x = CX+330+j*60
            ctx.new_path(); setc(ctx, COR, a*(0.3+0.7*(1-ph))); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(x, CY-210); ctx.line_to(x+34, CY-170); ctx.line_to(x, CY-130); ctx.stroke()
    w = lerp(820, 360, m); cx = lerp(CX, CX+380, m)
    bpill(ctx, "Sign and stake" if m < 0.4 else "Sign", cx, CY+150, w, 190, IND, HEAD, 80 if m < 0.4 else 76, a)
    if m > 0:
        # Back
        bx = CX-380; s = lerp(0.7, 1, eout(q*1.5))
        ctx.save(); ctx.translate(bx, CY+150); ctx.scale(s, s)
        pill(ctx, -170, -95, 340, 190, None, a*m, stroke=HEAD); ctx.set_line_width(8)
        rrect(ctx, -170, -95, 340, 190, 95); setc(ctx, HEAD, a*m); ctx.stroke()
        back_arrow(ctx, -100, 0, 52, HEAD, a*m); T(ctx, "Back", 52, 27, 72, HEAD, a*m)
        ctx.restore()
        ctx.save(); ctx.translate(CX, CY+150); ctx.scale(s, s)
        rrect(ctx, -165, -95, 330, 190, 95); setc(ctx, GRN, a*m); ctx.set_line_width(8); ctx.stroke()
        T(ctx, "Cancel", 0, 27, 72, GRN, a*m); ctx.restore()

POS4 = [(-330, -150, 520, 150, IND), (300, 180, 380, 190, COR), (-60, 40, 620, 120, '#7a7f8c'), (330, -190, 440, 160, GRN)]
def d4(ctx, t, q, a, lt):
    scr = int(t/0.75)
    # screen dots
    for i in range(3):
        ctx.new_path(); setc(ctx, HEAD if i == scr % 3 else '#4a4c52', a); ctx.arc(CX-60+i*60, FY0+70, 16, 0, 2*math.pi); ctx.fill()
    # placeholder content blocks change per screen
    rnd = random.Random(scr)
    for j in range(2):
        rrect(ctx, FX0+120, FY0+130+j*95, rnd.randint(380, 900), 56, 28); setc(ctx, '#2e3034', a); ctx.fill()
    if q <= 0:
        dx, dy, w, h, col = POS4[scr % len(POS4)]
        bpill(ctx, "Confirm", CX+dx, CY+80+dy*0.6, w, h, col, HEAD if col != GRN else '#121314', 70, a)
    else:
        m = ease(q*1.5)
        dx, dy, w, h, col = POS4[scr % len(POS4)]
        bpill(ctx, "Confirm", lerp(CX+dx, CX, m), lerp(CY+80+dy*0.6, CY+220, m), lerp(w, 640, m), lerp(h, 170, m),
              IND if m > 0.5 else col, HEAD, 76, a)

def d5(ctx, t, q, a, lt):
    addr = "addr1q9xw7k...mtk2"
    n = int(clamp(t/1.4)*len(addr)) if q <= 0 else len(addr)
    col = mix(COR, GRN, ease(q*2))
    rrect(ctx, FX0+90, CY-250, FW-180, 170, 40); setc(ctx, '#26282c', a); ctx.fill()
    rrect(ctx, FX0+90, CY-250, FW-180, 170, 40); setc(ctx, col, a); ctx.set_line_width(8); ctx.stroke()
    T(ctx, addr[:n], FX0+150, CY-140, 80, HEAD, a, align="l")
    m = ease(q*1.6)
    if q <= 0:
        bpill(ctx, "Send", CX, CY+150, 600, 180, IND, HEAD, 90, a)
    else:
        check(ctx, FX0+FW-170, CY-165, 50, GRN, a*m, p=m)
        # recipient preview
        ctx.new_path(); setc(ctx, IND, a*m); ctx.arc(FX0+190, CY+60, 62, 0, 2*math.pi); ctx.fill()
        T(ctx, "M", FX0+190, CY+86, 72, HEAD, a*m, fam="Audiowide", bold=False)
        T(ctx, "Maria's wallet", FX0+290, CY+88, 84, HEAD, a*m, align="l")
        bpill(ctx, "Confirm send", CX, CY+250, 640, 160, IND, HEAD, 72, a*ease(q*1.6-0.4))

POOLS = [("North", IND, "N"), ("Lumen", '#c9a04a', "L"), ("Tide", '#3aa6a0', "T")]
def d6(ctx, t, q, a, lt):
    b = 1-ease(q*1.8); f = ease(q*1.8-0.4)
    if b > 0:
        T(ctx, "Pool ID", FX0+120, CY-150, 80, MUTED, a*b, align="l")
        rrect(ctx, FX0+110, CY-90, FW-220, 190, 40); setc(ctx, '#26282c', a*b); ctx.fill()
        rrect(ctx, FX0+110, CY-90, FW-220, 190, 40); setc(ctx, COR, a*b); ctx.set_line_width(8); ctx.stroke()
        if (t*1.6) % 1 < 0.55:
            setc(ctx, HEAD, a*b); ctx.rectangle(FX0+170, CY-40, 10, 90); ctx.fill()
        qmark(ctx, FX0+FW-230, CY+5, 70, COR, a*b)
    if f > 0:
        for i, (nm, col, L) in enumerate(POOLS):
            y = FY0+110+i*170; sel = (i == 1 and lt > 1.6)
            rrect(ctx, FX0+100, y, FW-200, 140, 40); setc(ctx, '#26282c', a*f); ctx.fill()
            if sel:
                rrect(ctx, FX0+100, y, FW-200, 140, 40); setc(ctx, GRN, a*f); ctx.set_line_width(8); ctx.stroke()
            ctx.new_path(); setc(ctx, col, a*f); ctx.arc(FX0+190, y+70, 46, 0, 2*math.pi); ctx.fill()
            T(ctx, L, FX0+190, y+96, 64, '#121314', a*f, fam="Audiowide", bold=False)
            T(ctx, nm, FX0+280, y+96, 80, HEAD, a*f, align="l")
            if sel: check(ctx, FX0+FW-180, y+70, 42, GRN, a*f, p=clamp((lt-1.6)/0.4))

def d7(ctx, t, q, a, lt):
    m = ease(q*1.5)
    y = lerp(CY, CY+200, m); r = lerp(70, 50, m); sp = lerp(230, 190, m)
    for i in range(5):
        x = CX-2*sp+i*sp
        done = (t*1.3) > i if q <= 0 else True
        col = COR if (q <= 0 and done) else ('#4a4c52' if q <= 0 else mix(COR, IND, m))
        ctx.new_path(); setc(ctx, col, a*(1-0.35*m)); ctx.arc(x, y, r, 0, 2*math.pi); ctx.fill()
        T(ctx, str(i+1), x, y+r*0.45, r*1.15, HEAD, a*(1-0.35*m), fam="Audiowide", bold=False)
        if i < 4:
            ctx.new_path(); setc(ctx, '#4a4c52', a); ctx.set_line_width(10); ctx.move_to(x+r+8, y); ctx.line_to(x+sp-r-8, y); ctx.stroke()
    if m > 0:
        T(ctx, "Guided", CX, y+r+80, 64, MUTED, a*m)
        s = lerp(0.6, 1, eout(q*1.5))
        ctx.save(); ctx.translate(CX, CY-150); ctx.scale(s, s)
        pill(ctx, -380, -100, 760, 200, GRN, a*m)
        bolt(ctx, -290, 0, 62, '#121314', a*m)
        T(ctx, "Quick send", 45, 34, 92, '#121314', a*m)
        ctx.restore()

NUMS = ["+2.41%", "0.3817", "17 tx", "Epoch 512", "-0.08", "APY 3.1", "#81922", "1.2M", "ROA 4%", "0x3f2a", "9 NFTs", "Δ 0.2"]
def d8(ctx, t, q, a, lt):
    m = ease(q*1.5)
    for i, s in enumerate(NUMS):
        c, r = i % 4, i//4
        x = FX0+70+c*270; y = FY0+70+r*200
        jit = 4*math.sin(t*7+i) if q <= 0 else 0
        sc = 1-m
        if sc <= 0.01: continue
        ox = (x+120-CX)*m*0.6
        rrect(ctx, x+ox, y+jit, 250, 170, 26); setc(ctx, '#2a2b2f', a*sc); ctx.fill()
        T(ctx, s, x+125+ox, y+100+jit, 46, COR if i % 3 == 0 else BODY, a*sc)
    if m > 0:
        T(ctx, "1,250 ADA", CX, CY-20, 150, HEAD, a*m)
        bpill(ctx, "Send", CX-230, CY+190, 400, 160, IND, HEAD, 72, a*ease(q*1.5-0.3))
        bpill(ctx, "Receive", CX+230, CY+190, 400, 160, None, HEAD, 72, a*ease(q*1.5-0.3), stroke=HEAD)

def d9(ctx, t, q, a, lt):
    b = 1-ease(q*1.8); f = ease(q*1.8-0.4)
    if b > 0:
        tri_warn(ctx, CX, CY-150, 100, COR, a*b)
        sh = 8*math.sin(t*30)*max(0, 1-t*2)
        T(ctx, "Error 0x3f", CX+sh, CY+110, 150, COR, a*b)
    if f > 0:
        info_icon(ctx, CX, CY-220, 60, GRN, a*f)
        T(ctx, "Not enough ADA", CX, CY-40, 100, HEAD, a*f)
        T(ctx, "for the fee", CX, CY+80, 100, HEAD, a*f)
        bpill(ctx, "Fix it", CX, CY+240, 460, 160, GRN, '#121314', 80, a*ease(q*1.8-0.8))

def d10(ctx, t, q, a, lt):
    y = CY-150
    T(ctx, "Network fee", FX0+110, y+30, 92, HEAD, a, align="l")
    T(ctx, "0.17 ADA", FX0+FW-110, y+30, 92, BODY, a, align="r")
    ctx.new_path(); setc(ctx, '#3a3c42', a); ctx.rectangle(FX0+100, y+90, FW-200, 6); ctx.fill()
    b = 1-ease(q*2)
    if b > 0:
        for j in range(3):
            ph = (t*0.9+j*0.33) % 1
            qmark(ctx, CX-260+j*260, CY+170-ph*40, 66, COR, a*b*(0.65+0.35*math.sin(math.pi*ph)))
    f = ease(q*1.6-0.2)
    if f > 0:
        s = lerp(0.85, 1, eout(q*1.6)); ctx.save(); ctx.translate(CX, CY+170); ctx.scale(s, s)
        rrect(ctx, -500, -110, 1000, 220, 44); setc(ctx, GRN, a*f); ctx.fill()
        ctx.new_path(); ctx.move_to(-60, -110); ctx.line_to(0, -170); ctx.line_to(60, -110); ctx.close_path(); ctx.fill()
        info_icon(ctx, -400, 0, 52, '#121314', a*f, inner=GRN)
        T(ctx, "It pays the network", 50, 30, 80, '#121314', a*f)
        ctx.restore()

DEMOS = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10]

def seg_h(ctx, n, t, d):
    k = f"h{n}"; sp = SPOT[k]
    # title phase
    ta = ease(t/0.35)*(1-ease((t-sp["demo"]+0.2)/0.35))
    if ta > 0:
        zoom = lerp(0.92, 1.0, eout(t/0.5))
        ctx.save(); ctx.translate(W/2, 520); ctx.scale(zoom, zoom); ctx.translate(-W/2, -520)
        lines = wrap(ctx, NAMES[n-1], 1640, 120, fam="Audiowide")
        lh = 140; tot = 190+len(lines)*lh; y0 = 540-tot/2+150
        T(ctx, str(n), W/2, y0, 190, IND, ta, fam="Audiowide", bold=False)
        for i, ln in enumerate(lines):
            T(ctx, ln, W/2, y0+40+(i+1)*lh, 120, HEAD, ta, fam="Audiowide", bold=False)
        ctx.restore()
    # demo phase
    da = ease((t-sp["demo"])/0.4)
    if da > 0:
        lt = t-sp["fix"]
        q = clamp(lt/0.9) if lt > 0 else 0
        s = lerp(0.94, 1, eout((t-sp["demo"])/0.5))
        ctx.save(); ctx.translate(CX, CY); ctx.scale(s, s); ctx.translate(-CX, -CY)
        frame(ctx, ease(q), da)
        ctx.save(); rrect(ctx, FX0+6, FY0+6, FW-12, FH-12, 48); ctx.clip()
        DEMOS[n-1](ctx, t-sp["demo"], q, da, lt)
        ctx.restore(); ctx.restore()
        badge(ctx, n, da)
    ca = ease((t-sp["fix"]-0.1)/0.35)
    return (CAPS[n-1], ca)

def seg_title(ctx, t, d):
    ring = prog(t, 0.0, 1.4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(10):
        a0 = -math.pi/2 + k*2*math.pi/10 + 0.05 + t*0.04
        ctx.new_path(); setc(ctx, GRN if k == 0 else IND, 0.35*ring); ctx.set_line_width(14)
        ctx.arc(W/2, 480, 430, a0, a0+(2*math.pi/10-0.1)*ring); ctx.stroke()
    a = prog(t, 0.5, 0.7); st = META["title"]["starts"]
    ctx.save(); ctx.translate(0, (1-a)*18)
    T(ctx, "10 Usability", W/2, 400, 150, HEAD, a, fam="Audiowide", bold=False, maxw=1640)
    T(ctx, "Heuristics", W/2, 560, 150, HEAD, a, fam="Audiowide", bold=False, maxw=1640)
    ctx.restore()
    a2 = prog(t, 0.6+st[1]-0.1, 0.6)
    T(ctx, "Nielsen, 1994. Still true.", W/2, 710, 76, BODY, a2)
    a3 = prog(t, 0.6+st[2], 0.6)
    T(ctx, "45B's Cardano Design Centre  ·  Call #18", W/2, 860, 46, GRN, a3)
    return None

def seg_recap(ctx, t, d):
    T(ctx, "10 heuristics", W/2, 200, 120, HEAD, prog(t, 0.0, 0.4), fam="Audiowide", bold=False)
    cw, ch, g = 304, 262, 26; x0 = W/2-(5*cw+4*g)/2
    for i in range(10):
        c, r = i % 5, i//5; x = x0+c*(cw+g); y = 270+r*(ch+g)
        on = prog(t, 0.45+i*0.24, 0.25)
        rrect(ctx, x, y, cw, ch, 30); setc(ctx, mix(CARD, '#232b45', on)); ctx.fill()
        rrect(ctx, x, y, cw, ch, 30); setc(ctx, GRN, on); ctx.set_line_width(7); ctx.stroke()
        T(ctx, str(i+1), x+36, y+86, 66, mix(MUTED, GRN, on), 1, align="l", fam="Audiowide", bold=False)
        for j, ln in enumerate(wrap(ctx, SHORT[i], cw-56, 46, bold=True)):
            T(ctx, ln, x+36, y+160+j*54, 46, mix(MUTED, HEAD, on), 1, align="l")
    ca = prog(t, 0.6, 0.4)
    return ("A checklist for every screen", ca)

def seg_close(ctx, t, d):
    st = META["close"]["starts"]
    a0 = prog(t, 0, 0.8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(10):
        a = -math.pi/2 + k*2*math.pi/10 + 0.05 + t*0.03
        ctx.new_path(); setc(ctx, IND, 0.2*a0); ctx.set_line_width(12); ctx.arc(W/2, 520, 470, a, a+2*math.pi/10-0.1); ctx.stroke()
    T(ctx, "Pick one screen", W/2, 250, 72, GRN, prog(t, 0.6, 0.5))
    qa = prog(t, 0.6+st[1]-0.1, 0.6)
    ctx.save(); ctx.translate(0, (1-qa)*16)
    for i, ln in enumerate(["Which heuristic", "does your product", "break?"]):
        T(ctx, ln, W/2, 450+i*150, 124, HEAD, qa, fam="Audiowide", bold=False, maxw=1680)
    ctx.restore()
    fa = prog(t, 0.6+META["close"]["dur"]+1.5, 1.0)
    T(ctx, "45B's Cardano Design Centre  ·  Call #18", W/2, 960, 46, MUTED, fa)
    return None

def seg_at(Tm):
    for k in SEGS:
        s = TL[k]
        if Tm < s["start"]+s["dur"]: return k, Tm-s["start"]
    return SEGS[-1], Tm-TL[SEGS[-1]]["start"]

def draw(ctx, Tm):
    ctx.set_source_surface(B.BGS); ctx.paint()
    k, t = seg_at(Tm); d = TL[k]["dur"]
    alpha = ease(t/0.3)*ease((d-t)/0.3)
    if k == "close": alpha = ease(t/0.5)*ease((d-t)/1.2)
    if k == "title": alpha = ease(t/0.5)*ease((d-t)/0.35)
    ctx.push_group()
    if k.startswith("h"): cap = seg_h(ctx, int(k[1:]), t, d)
    else: cap = dict(title=seg_title, recap=seg_recap, close=seg_close)[k](ctx, t, d)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    if cap: caption(ctx, cap[0], cap[1]*alpha)
    edge = min(ease(Tm/0.5), ease((TOTAL-Tm)/1.2))
    if edge < 1: ctx.set_source_rgba(0, 0, 0, 1-edge); ctx.paint()

def render(f0, f1, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        draw(ctx, f/FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); return p.wait()

if __name__ == "__main__":
    if sys.argv[1] == "info":
        print(round(TOTAL, 2), int(round(TOTAL*FPS)))
    elif sys.argv[1] == "still":
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
        for a in sys.argv[3:]:
            draw(ctx, float(a)); surf.write_to_png(f"{sys.argv[2]}/s_{float(a):06.1f}.png")
    elif sys.argv[1] == "render":
        sys.exit(render(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
