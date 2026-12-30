"""Mobile-readable redesign: same timeline/audio, bigger everything, fewer elements."""
import sys, math, subprocess
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)) + "/../../ucd/scripts")
from render import *          # helpers, timeline, colours, screens
import render as B
import cairocffi as cairo

# ---------- bigger caption ----------
def caption(ctx, s, a):
    if a <= 0.001 or not s: return
    size = 58
    font(ctx, "Chivo", size, True)
    while twidth(ctx, s) > 1640: size -= 2; font(ctx, "Chivo", size, True)
    w = twidth(ctx, s)+130; h = 108
    y = 950 + (1-a)*12
    pill(ctx, W/2-w/2, y, w, h, '#2a2a2a', a*0.97)
    setc(ctx, IND, a); ctx.new_path(); ctx.arc(W/2-w/2+50, y+h/2, 11, 0, 2*math.pi); ctx.fill()
    text(ctx, s, W/2+18, y+h/2+size*0.36, size, bold=True, color=HEAD, alpha=a)

def heading(ctx, s, a, x=80, y=150, size=64, align="l"):
    text(ctx, s, x, y, size, fam="Audiowide", color=HEAD, alpha=a, align=align, maxw=1760)

def bigchip(ctx, s, cx, cy, size=42, fill=CARD, color=BODY, alpha=1.0, bold=True):
    return chip(ctx, s, cx, cy, size, fill, color, alpha, bold=bold)

# ---------- loop: numbers only ----------
LCX, LCY, LR = 370, 590, 230
def loop(ctx, grow, active, alpha=1.0, comet=None, cx=LCX, cy=LCY, R=LR):
    if alpha <= 0.001: return
    ctx.push_group(); ctx.new_path()
    gap = math.radians(8); wid = 54
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    setc(ctx, CARD); ctx.set_line_width(wid); ctx.arc(cx, cy, R, 0, 2*math.pi); ctx.stroke()
    for k in range(4):
        a0 = -math.pi/2 + k*math.pi/2 + gap/2; sweep = math.pi/2 - gap; g = grow[k]
        if g > 0:
            col = IND if (k == active or active == -1) else mix(IND, CARD, 0.5)
            setc(ctx, col); ctx.set_line_width(wid); ctx.new_path(); ctx.arc(cx, cy, R, a0, a0+sweep*g); ctx.stroke()
            if g >= 0.999:
                ae = a0+sweep; tx, ty = cx+R*math.cos(ae), cy+R*math.sin(ae)
                nx, ny = math.cos(ae), math.sin(ae); txd, tyd = -math.sin(ae), math.cos(ae)
                ctx.new_path(); ctx.move_to(tx+nx*wid/2, ty+ny*wid/2); ctx.line_to(tx+txd*20, ty+tyd*20)
                ctx.line_to(tx-nx*wid/2, ty-ny*wid/2); ctx.close_path(); ctx.fill()
            am = a0+sweep/2; la = clamp(g*1.5)
            nxp, nyp = cx+R*math.cos(am), cy+R*math.sin(am)
            text(ctx, str(k+1), nxp, nyp+15, 40, fam="Audiowide", color=HEAD, alpha=la*(1 if (k == active or active == -1) else 0.6))
    if comet is not None:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(24):
            q = i/24; a = -math.pi/2 + 2*math.pi*comet - q*0.9
            setc(ctx, '#9aa4ff', (1-q)*0.9); ctx.set_line_width(wid*0.4*(1-q*0.6))
            ctx.new_path(); ctx.arc(cx, cy, R, a-0.04, a); ctx.stroke()
    g = cairo.RadialGradient(cx, cy, 10, cx, cy, R-30); c = hexc(IND)
    g.add_color_stop_rgba(0, c[0], c[1], c[2], 0.4); g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    ctx.set_source(g); ctx.new_path(); ctx.arc(cx, cy, R-28, 0, 2*math.pi); ctx.fill()
    person(ctx, cx, cy+48, 140, HEAD)
    text(ctx, "Users", cx, cy+100, 38, bold=True, color=BODY)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

# ---------- scenes ----------
def sc1(ctx, t, d):
    ring = prog(t, 0.0, 1.6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        a0 = -math.pi/2 + k*math.pi/2 + 0.06 + t*0.05
        ctx.new_path(); setc(ctx, IND, 0.22 if k else 0.5); ctx.set_line_width(8)
        ctx.arc(W/2, 500, 440, a0, a0+(math.pi/2-0.12)*ring); ctx.stroke()
    a = prog(t, 0.6, 0.8)
    ctx.save(); ctx.translate(0, (1-a)*16)
    text(ctx, "User-Centered", W/2, 430, 132, fam="Audiowide", color=HEAD, alpha=a, maxw=1700)
    text(ctx, "Design", W/2, 580, 132, fam="Audiowide", color=HEAD, alpha=a, maxw=1700)
    ctx.restore()
    a2 = prog(t, sent("s1", 1)-0.2, 0.7)
    text(ctx, "Designing with users, not just for them", W/2, 720, 58, color=BODY, alpha=a2, maxw=1700)
    a3 = prog(t, sent("s1", 1)+1.4, 0.8)
    text(ctx, "45B's Cardano Design Centre  ·  Call #18", W/2, 900, 42, bold=True, color=GRN, alpha=a3, maxw=1700)

def sc2(ctx, t, d):
    ta = prog(t, 0.2, 0.6); tx = 250
    for (dx, sz, dy) in [(-95, 150, -18), (95, 150, -18), (0, 190, 0)]:
        person(ctx, tx+dx, 560+dy, sz, mix(IND, HEAD, 0.25) if sz == 190 else IND, ta)
    text(ctx, "The team", tx, 640, 52, bold=True, color=HEAD, alpha=ta)
    pa = prog(t, 1.0, 0.7)
    sp = clamp((t-sent("s2", 1, 0.25))/2.2)
    phone(ctx, 770, 150, 380, 760, pa, scr_seed if sp > 0 else (lambda c, *a: None), sp)
    s4 = sent("s2", 3); la = prog(t, s4, 0.6)
    if la > 0:
        ctx.new_path(); setc(ctx, IND, la); ctx.set_line_width(6); ctx.set_dash([16, 12])
        ctx.move_to(750, 330); ctx.curve_to(620, 230, 400, 250, 300, 380); ctx.stroke(); ctx.set_dash([])
        arrow(ctx, 318, 352, 298, 392, IND, la, 6, 22)
        text(ctx, "Built for themselves", 400, 240, 46, bold=True, color=HEAD, alpha=la, align="c")
    users_t = sent("s2", 2)
    jar = [("Seed phrase", 1440, 260), ("UTxO", 1380, 420), ("Stake key", 1480, 580), ("Derivation path", 1440, 740),
           ("Collateral", 560, 830)]
    j0 = sent("s2", 1, 0.5); j1 = sent("s2", 1, 0.95)
    fade_j = 1-prog(t, users_t-0.4, 0.6)
    for i, (s, x, y) in enumerate(jar):
        ja = prog(t, lerp(j0, j1, i/len(jar)), 0.35)*fade_j
        if ja > 0:
            ctx.save(); ctx.translate(x, y); sc = lerp(0.8, 1, eout(ja)); ctx.scale(sc, sc)
            bigchip(ctx, s, 0, 0, 44, '#3a1f25', COR, ja)
            ctx.restore()
    for i in range(4):
        arrive = users_t + i*0.25; leave = users_t + 1.3 + i*0.6
        ax = prog(t, arrive, 0.8); lv = eout((t-leave)/0.9)
        if ax <= 0: continue
        bx = lerp(2050, 1340+i*150, ax); by = 640
        col = mix(BODY, COR, prog(t, leave-0.25, 0.3))
        x = bx + lv*60; y = by - lv*170; al = 1-lv*0.8
        person(ctx, x, y, 170, col, al)
        if t > leave-0.25: exit_icon(ctx, x+46, y-178, 30, COR, prog(t, leave-0.25, 0.3)*al)
    na = prog(t, users_t+0.6, 0.5)*(1-prog(t, s4-0.2, 0.4))
    text(ctx, "Real people arrive", 1565, 760, 46, bold=True, color=HEAD, alpha=na)
    c = cap_window(t, sent("s2", 4)-0.1, d+1)
    return ("We are not our users.", c)

def sc3(ctx, t, d):
    cx, cy = W/2, 520
    a = prog(t, 0.1, 0.7)
    ctx.new_path(); setc(ctx, LINE, a); ctx.set_line_width(4); ctx.set_dash([10, 14])
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.42); ctx.arc(0, 0, 600, 0, 2*math.pi); ctx.restore(); ctx.stroke(); ctx.set_dash([])
    team = ["Design", "Engineering", "Research", "Product"]; items = []
    for i, nm in enumerate(team):
        ang = t*0.2 + i*math.pi/2 + 0.4
        items.append((math.sin(ang), cx+600*math.cos(ang), cy+0.42*600*math.sin(ang), nm, i))
    def member(x, y, nm, i, depth):
        sc = lerp(0.85, 1.05, (depth+1)/2); ia = prog(t, 0.6+i*0.25, 0.5)
        person(ctx, x, y+30*sc, 120*sc, mix(IND, HEAD, 0.15), ia)
        bigchip(ctx, nm, x, y+80*sc, 38, CARD, BODY, ia)
    for it in sorted(items):
        if it[0] < 0: member(*it[1:], it[0])
    ua = prog(t, 0.2, 0.8)
    g = cairo.RadialGradient(cx, cy, 10, cx, cy, 230); ci = hexc(IND)
    g.add_color_stop_rgba(0, ci[0], ci[1], ci[2], 0.5*ua); g.add_color_stop_rgba(1, ci[0], ci[1], ci[2], 0)
    ctx.set_source(g); ctx.new_path(); ctx.arc(cx, cy, 230, 0, 2*math.pi); ctx.fill()
    ctx.new_path(); setc(ctx, IND, ua); ctx.set_line_width(7); ctx.arc(cx, cy, 140, 0, 2*math.pi); ctx.stroke()
    person(ctx, cx, cy+78, 190, HEAD, ua)
    for it in sorted(items):
        if it[0] >= 0: member(*it[1:], it[0])
    heading(ctx, "The user, at the centre", prog(t, 0.6, 0.6), x=W/2, y=150, size=72, align="c")
    s2 = sent("s3", 1)
    c = cap_window(t, sent("s3", 0, 0.1), s2-0.1)
    if c > 0: return ("An iterative design process", c)
    c = cap_window(t, s2+0.3, d+1)
    if c > 0: return ("Users involved in every phase", c)

VX = 720
def sc4a(ctx, t, d):
    heading(ctx, "1  Understand the context", prog(t, 0.1, 0.5))
    oa = prog(t, 0.5, 0.6)
    phone(ctx, VX+40, 250, 330, 660, oa, scr_welcome)
    tp = (t*0.7) % 1
    if t > 1.2:
        ctx.new_path(); setc(ctx, IND, oa*(1-tp)); ctx.set_line_width(5)
        ctx.arc(VX+40+165, 791, 16+26*tp, 0, 2*math.pi); ctx.stroke()
    qs = ["Who?", "Doing what?", "Where?", "Which device?"]
    qt = [sent("s4a", 1), sent("s4a", 2), sent("s4a", 2, 0.55), sent("s4a", 2, 0.85)]
    for i, q in enumerate(qs):
        qa = prog(t, qt[i]-0.1, 0.4)
        x = 1250 + (i % 2)*360; y = 300 + (i//2)*120
        if qa > 0:
            ctx.save(); ctx.translate(x, y); s = lerp(0.85, 1, eout(qa)); ctx.scale(s, s)
            bigchip(ctx, q, 0, 0, 46, CARD, HEAD, qa); ctx.restore()
    pa = prog(t, sent("s4a", 3, 0.05), 0.5)
    person(ctx, 1260, 880, 220, HEAD, pa)
    eye(ctx, 1260, 580, 48, IND, pa)
    p1 = prog(t, sent("s4a", 3, 0.25), 0.45); p2 = prog(t, sent("s4a", 3, 0.65), 0.45)
    if p1 > 0: bigchip(ctx, "New to crypto", 1610, 700, 44, '#1f2d21', GRN, p1)
    if p2 > 0: bigchip(ctx, "On a phone", 1610, 820, 44, '#1f2d21', GRN, p2)
    c = cap_window(t, sent("s4a", 0, 0.3), sent("s4a", 1)-0.1)
    if c > 0: return ("Who, what, where, which device?", c)

def sc4b(ctx, t, d):
    heading(ctx, "2  Specify requirements", prog(t, 0.1, 0.5))
    notes = ["New to crypto", "Uses a phone", "Fears losing funds"]
    for i, n in enumerate(notes):
        na = prog(t, 0.4+i*0.35, 0.45); y = 260+i*150
        ctx.save(); ctx.translate((1-na)*-20, 0)
        rrect(ctx, VX, y, 470, 120, 26); setc(ctx, CARD, na); ctx.fill()
        rrect(ctx, VX, y, 12, 120, 6); setc(ctx, IND, na); ctx.fill()
        text(ctx, n, VX+44, y+76, 42, bold=True, color=BODY, alpha=na, align="l", maxw=400)
        ctx.restore()
    aa = prog(t, sent("s4b", 0, 0.55), 0.6)
    arrow(ctx, VX+500, 485, VX+600, 485, IND, aa, 7, 26, p=aa)
    ra = prog(t, sent("s4b", 0, 0.65), 0.6)
    x0 = 1350; wdt = 500
    rrect(ctx, x0, 230, wdt, 680, 30); setc(ctx, CARD, ra); ctx.fill()
    text(ctx, "Requirements", x0+40, 310, 44, fam="Audiowide", color=HEAD, alpha=ra, align="l", maxw=wdt-80)
    r1 = prog(t, sent("s4b", 1, 0.1), 0.5); y = 350
    if r1 > 0:
        rrect(ctx, x0+24, y, wdt-48, 300, 22); setc(ctx, GRN, 0.14*r1); ctx.fill()
        rrect(ctx, x0+24, y, wdt-48, 300, 22); setc(ctx, GRN, 0.8*r1); ctx.set_line_width(3); ctx.stroke()
        check(ctx, x0+76, y+60, 28, GRN, r1, p=prog(t, sent("s4b", 1, 0.3), 0.5))
        for i, ln in enumerate(["Create a wallet", "without first", "understanding", "seed phrases"]):
            text(ctx, ln, x0+124, y+74+i*58, 42, bold=True, color=HEAD, alpha=r1, align="l")
    for i, s in enumerate(["Plain words", "Easy on a phone"]):
        oa = prog(t, sent("s4b", 1, 0.75)+i*0.3, 0.45)*ra; yy = 740+i*80
        ctx.new_path(); setc(ctx, IND, oa); ctx.arc(x0+76, yy-14, 11, 0, 2*math.pi); ctx.fill()
        text(ctx, s, x0+124, yy, 40, color=BODY, alpha=oa, align="l")
    c = cap_window(t, sent("s4b", 0, 0.2), sent("s4b", 1)-0.1)
    if c > 0: return ("Goals the design must meet", c)

def sc4c(ctx, t, d):
    heading(ctx, "3  Design solutions", prog(t, 0.1, 0.5))
    times = [sent("s4c", 1, 0.18), sent("s4c", 1, 0.42), sent("s4c", 1, 0.62)]
    labels = ["Sketch", "Wireframe", "Prototype"]; fns = [scr_sketch, scr_wire, scr_proto]
    pw, ph = 310, 600; gap = 75
    for i in range(3):
        x = VX+20+i*(pw+gap); pa = prog(t, times[i]-0.15, 0.5)
        ctx.save(); ctx.translate(0, (1-eout(pa))*30)
        text(ctx, labels[i], x+pw/2, 262, 46, bold=True, color=GRN if i == 2 else HEAD, alpha=pa)
        phone(ctx, x, 300, pw, ph, pa, fns[i]); ctx.restore()
    c = cap_window(t, sent("s4c", 1, 0.8), d+1)
    if c > 0: return ("A prototype people can try", c)
    c = cap_window(t, sent("s4c", 0, 0.2), sent("s4c", 1, 0.75))
    if c > 0: return ("Start rough", c)

def sc4d(ctx, t, d):
    heading(ctx, "4  Evaluate", prog(t, 0.1, 0.5))
    pa = prog(t, 0.3, 0.5)
    hes_t = sent("s4d", 1, 0.42); hes = (t-hes_t) if t > hes_t else None
    PW = 320; PX, PY = VX+20, 250
    phone(ctx, PX, PY, PW, 650, pa, scr_proto, 1.0, hes)
    s = (PW-2*PW*0.04)/300; sx = PX+PW*0.04; sy = PY+PW*0.04
    if t > 1.2:
        fx = sx+150*s + 70*math.sin(t*1.3); fy = sy+430*s
        if hes is not None: fx, fy = sx+(300-60)*s, sy+378*s
        ctx.new_path(); setc(ctx, HEAD, 0.55*pa); ctx.arc(fx, fy, 20, 0, 2*math.pi); ctx.fill()
    if hes is not None:
        ha = prog(t, hes_t, 0.4)
        bigchip(ctx, "They hesitate", 1270, 830, 42, '#3a1f25', COR, ha)
        arrow(ctx, 1150, 780, sx+(300-30)*s, sy+400*s, COR, ha, 6, 22, p=ha)
    wa = prog(t, sent("s4d", 1, 0.3), 0.4)
    eye(ctx, 1170, 300, 46, IND, wa)
    text(ctx, "Team watches", 1240, 316, 44, bold=True, color=HEAD, alpha=wa, align="l")
    ca = prog(t, sent("s4d", 1, 0.68), 0.5)
    x0 = 1380; y0 = 400
    rrect(ctx, x0, y0, 470, 330, 28); setc(ctx, CARD, ca); ctx.fill()
    reqs = [("No seed first", True), ("Plain words", True), ("Backup is clear", False)]
    for i, (st, ok) in enumerate(reqs):
        ia = prog(t, sent("s4d", 1, 0.74)+i*0.35, 0.35)*ca; y = y0+90+i*95
        if ok: check(ctx, x0+60, y-14, 28, GRN, ia, p=ia)
        else: cross(ctx, x0+60, y-14, 28, COR, ia)
        text(ctx, st, x0+110, y, 42, bold=True, color=BODY, alpha=ia, align="l", maxw=340)
    c = cap_window(t, sent("s4d", 0, 0.2), sent("s4d", 1, 0.6))
    if c > 0: return ("Test with real users", c)
    c = cap_window(t, sent("s4d", 1, 0.7), d+1)
    if c > 0: return ("Check against the requirements", c)

def sc5(ctx, t, d):
    st0 = sent("s5", 0)+0.1; span = (d-0.6-st0)/3
    starts = [st0+i*span for i in range(3)]
    pidx = max([i for i in range(3) if t >= starts[i]] or [0])
    a = prog(t, 0.0, 0.4)
    heading(ctx, f"Loop again  ·  pass {pidx+1}", a)
    q = [0.3, 0.65, 1.0][pidx]
    phone(ctx, VX+20, 250, 320, 640, a, scr_proto, q)
    local = t-starts[pidx]; good = [2, 4, 5][pidx]; order = [0, 2, 4, 1, 3]
    for i in range(5):
        x = 1200+i*150; y = 760
        ok = order.index(i) < good; res = prog(local, 0.8+i*0.25, 0.35)
        col = mix(BODY, GRN if ok else COR, res)
        if ok:
            person(ctx, x, y, 170, col, a)
            if res > 0: check(ctx, x, y-210, 32, GRN, res*a, p=res)
        else:
            lv = eout((local-1.0-i*0.25)/0.8)
            person(ctx, x+lv*40, y-lv*100, 170, col, a*(1-lv*0.7))
            if res > 0: exit_icon(ctx, x+lv*40, y-210-lv*100, 32, COR, res*a*(1-lv*0.5))
    c = cap_window(t, sent("s5", 1, 0.0), d+1)
    if c > 0: return ("Repeat until it works for them.", c)
    c = cap_window(t, sent("s5", 0, 0.1), sent("s5", 1)-0.1)
    if c > 0: return ("What you learn feeds the loop", c)

def sc6(ctx, t, d):
    text(ctx, "Why it pays off", W/2, 190, 84, fam="Audiowide", color=HEAD, alpha=prog(t, sent("s6", 0)-0.2, 0.5))
    cards = [(["Fits real", "needs"], B.icon_target, sent("s6", 1, 0.2)),
             (["Less", "rework"], B.icon_magnify, sent("s6", 2, 0.15)),
             (["Adoption", "and trust"], B.icon_shield, sent("s6", 3, 0.2))]
    cw, ch, gap = 540, 470, 50; x0 = W/2-(3*cw+2*gap)/2
    trust = prog(t, sent("s6", 4, 0.55), 0.6)
    for i, (ls, ic, tt) in enumerate(cards):
        a = prog(t, tt-0.1, 0.5)
        if a <= 0: continue
        x = x0+i*(cw+gap); y = 270+(1-eout(a))*30
        if i == 2 and trust > 0:
            rrect(ctx, x-8, y-8, cw+16, ch+16, 40); setc(ctx, GRN, 0.7*trust); ctx.set_line_width(5); ctx.stroke()
        rrect(ctx, x, y, cw, ch, 34); setc(ctx, CARD, a); ctx.fill()
        rrect(ctx, x+48, y, 120, 8, 4); setc(ctx, GRN, a); ctx.fill()
        ctx.save(); ctx.translate(x+cw/2, y+150); ctx.scale(1.7, 1.7); ic(ctx, 0, 0, a); ctx.restore()
        for j, ln in enumerate(ls):
            text(ctx, ln, x+cw/2, y+330+j*68, 58, bold=True, color=HEAD, alpha=a)
    text(ctx, "In Web3, trust is the product.", W/2, 900, 70, fam="Audiowide", color=GRN, alpha=trust, maxw=1760)

def sc7(ctx, t, d):
    a0 = prog(t, 0.0, 0.8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        a = -math.pi/2 + k*math.pi/2 + 0.06 + t*0.04
        ctx.new_path(); setc(ctx, IND, 0.2*a0); ctx.set_line_width(8); ctx.arc(W/2, 520, 470, a, a+math.pi/2-0.12); ctx.stroke()
    text(ctx, "A question for you", W/2, 250, 48, bold=True, color=GRN, alpha=prog(t, sent("s7", 0), 0.6))
    l1 = prog(t, sent("s7", 1)-0.15, 0.6); l2 = prog(t, sent("s7", 2)-0.15, 0.6)
    ctx.save(); ctx.translate(0, (1-l1)*14)
    text(ctx, "Who are your users?", W/2, 430, 100, fam="Audiowide", color=HEAD, alpha=l1, maxw=1760)
    ctx.restore(); ctx.save(); ctx.translate(0, (1-l2)*14)
    text(ctx, "When did you last watch", W/2, 600, 78, fam="Audiowide", color=HEAD, alpha=l2, maxw=1760)
    text(ctx, "one use your product?", W/2, 710, 78, fam="Audiowide", color=HEAD, alpha=l2, maxw=1760)
    ctx.restore()
    fa = prog(t, sent("s7", 2, 1.0)+1.5, 1.0)
    text(ctx, "45B's Cardano Design Centre  ·  Call #18", W/2, 900, 42, bold=True, color=MUTED, alpha=fa, maxw=1700)

FUN = dict(s1=sc1, s2=sc2, s3=sc3, s4a=sc4a, s4b=sc4b, s4c=sc4c, s4d=sc4d, s5=sc5, s6=sc6, s7=sc7)

def draw(ctx, T):
    ctx.set_source_surface(B.BGS); ctx.paint()
    k, t = B.scene_at(T); d = TL[k]["dur"]
    if k in B.LOOPSCENES:
        idx = B.LOOPSCENES.index(k)
        la = prog(T, TL["s4a"]["start"]+0.1, 0.6)*(1-prog(T, TL["s5"]["start"]+TL["s5"]["dur"]-0.45, 0.4))
        grow = [prog(T, TL[B.LOOPSCENES[j]]["start"]+0.15, 1.1) for j in range(4)]
        if k == "s5":
            st0 = sent("s5", 0)+0.1; span = (TL["s5"]["dur"]-0.6-st0)/3; lt = t-st0
            comet = lt/span if 0 < lt < 3*span else None
            loop(ctx, [1]*4, -1, la, comet=comet)
        else:
            loop(ctx, grow, idx, la)
    fin = 0.45 if k not in ("s4b", "s4c", "s4d", "s5") else 0.35
    alpha = ease(t/fin)*ease((d-t)/0.4)
    if k == "s7": alpha = ease(t/0.6)*ease((d-t)/1.2)
    ctx.push_group(); cap = FUN[k](ctx, t, d); ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    if cap: caption(ctx, cap[0], cap[1]*alpha)
    edge = min(ease(T/0.5), ease((B.TOTAL-T)/1.2))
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
    if sys.argv[1] == "still":
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
        for T in sys.argv[2:]:
            draw(ctx, float(T)); surf.write_to_png(f"v_{float(T):06.1f}.png")
    elif sys.argv[1] == "render":
        sys.exit(render(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
