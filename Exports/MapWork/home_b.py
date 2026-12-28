# Kitchen, bathroom and cat furniture of the houses, four looks each. Run: bash hm.sh home_b [Names]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from home_a import *
def tap(m, x, y, z, k=GOLD, s=1.0): m.cyl(.26 * s, .16, (x, y, z), n=10, bevel=.04, **k); m.tube([(x, y, z), (x, y, z + .9 * s), (x, y - .25 * s, z + 1.2 * s), (x, y - .75 * s, z + 1.15 * s), (x, y - .85 * s, z + .85 * s)], .13 * s, 8, **k); [m.ball(.17 * s, (x + q * .5 * s, y, z + .2), sub=1, **k) for q in (-1, 1)]
SIL = K("DCE3F2"); WAT = dict(col="7FD6F5", hi="C8F4FF", lo="58C4F0")
def water(m, o, z): m.on("Water", transparency=.25, ao=False); m.slab(o, .08, (0, 0, z), bevel=0, **WAT); m.on("Main")
def fridge(t):
    m = M_("Fridge", t); w, d = 5.0, 3.8
    if t == 0:
        soft(m, (w, d, 9.4), (0, 0, .4), e=.22, nu=20, **MINTK); m.box((w - .5, d - .6, .5), (0, 0, 0), bevel=.08, **GREY); f = -d / 2 - .02
        up(m, rr(w - .5, 5.3, .7, 4), .22, (0, f + .1, .9), bevel=.1, **MINTK); up(m, rr(w - .5, 2.8, .7, 4), .22, (0, f + .1, 6.45), bevel=.1, **MINTK); [m.tube([(-1.8, f - .2, z), (-1.8, f - .42, z + .2), (-1.8, f - .42, z + h), (-1.8, f - .2, z + h + .2)], .13, 7, **WHITE) for z, h in ((4.2, 1.2), (6.9, .8))]
        block(m, heart(.38), .1, (.9, f - .12, 7.9), FRONT, bevel=.02, **ROSE); m.box((1.1, .06, 1.3), (.8, f - .14, 3.8), (0, .1, 0), bevel=0, **CREAM); m.ball(.13, (.8, f - .2, 5.0), sub=1, **CORAL)
    elif t == 1:
        up(m, rr(w, 9.4, 1.4, 5), d, (0, d / 2, .3), bevel=.28, **PINK); ears2(m, w, 9.45, 0, 1.8, PINK, spread=.31, d=1.2); f = -d / 2; up(m, rr(w - .6, 5.0, 1.0, 5), .22, (0, f, .7), bevel=.08, **BLUSH); up(m, rr(w - .6, 3.2, 1.0, 5), .22, (0, f, 6.0), bevel=.08, **BLUSH); face(m, f - .24, 7.8, 1.2); m.tube([(-1.75, f - .2, 3.4), (-1.75, f - .5, 3.6), (-1.75, f - .5, 5.0), (-1.75, f - .2, 5.2)], .16, 7, **ROSE); pawp(m, .8, (.3, f - .22, 3.0), h=.12, **PINK); [soft(m, (1.4, .9, .7), (q * 1.3, f - .1, 0), e=.7, **PINK) for q in (-1, 1)]
    elif t == 2:
        m.box((w, d, 9.0), (0, 0, .5), bevel=.22, **WHITE); legs(m, 2, w - 1, d - 1, .6, .3); f = -d / 2
        for q in (-1, 1): up(m, [(a + q * 1.22, b) for a, b in rr(2.2, 5.4, .8, 4)], .2, (0, f, 3.8), bevel=.07, **LILA); rim(m, [(a + q * 1.22, b) for a, b in ins(rr(2.2, 5.4, .8, 4), .25)], .12, .1, (0, f - .18, 3.8), bevel=.03, **GOLD); m.tube([(q * .3, f - .15, 5.6), (q * .3, f - .4, 5.8), (q * .3, f - .4, 7.2), (q * .3, f - .15, 7.4)], .11, 7, **GOLD)
        fr(m, 2, 4.6, 2.5, 0, f, .9, LILA, [(0, .5)]); up(m, shellout(3.0, 1.5, 7, .1), .7, (0, .3, 9.4), bevel=.12, **GOLD); lay(m, rr(w + .3, d + .3, .4, 3, -d / 2 - .15), .25, (0, 0, 9.4), bevel=.08, **GOLD)
    else:
        m.box((w, d, 9.4), (0, 0, .3), bevel=.2, **DEEP); f = -d / 2; m.box((w + .4, d + .4, .4), (0, 0, .1), bevel=.1, **GOLD); m.box((w + .4, d + .4, .45), (0, 0, 9.5), bevel=.12, **GOLD); crown(m, (0, 0, 9.9), 1.2); fr(m, 3, 2.2, 8.4, -1.2, f, .8, VIOL, [(.8, 0)]); fr(m, 3, 2.2, 5.2, 1.2, f, .8, VIOL, [(-.8, 1)]); up(m, rr(2.2, 2.9, .3), .2, (1.2, f, 6.3), bevel=.06, **GOLD) if 0 else up(m, [(a + 1.2, b) for a, b in rr(2.2, 2.9, .3)], .2, (0, f, 6.3), bevel=.06, **GOLD); glo(m, up, m, [(a + 1.2, b) for a, b in rr(1.6, 2.2, .2)], .06, (0, f - .2, 6.65), bevel=0, col="BFF0FF", hi="F0FCFF", lo="9BD8F5"); fish(m, (1.15, f - .35, 7.6), .42, CORAL)
    return m
def ctop(m, t, w, d, z): m.box((w + .1, d + .3, .4), (0, 0, z), bevel=.12, **(OAKL, PINK, WHITE, GOLD)[t]); t == 3 and m.box((w - .4, d - .2, .06), (0, 0, z + .38), bevel=.02, **K("F6E7FF"))
def counter(t):
    m = M_("Counter", t); w, d, h = 11.8, 3.6, 4.0; f = -d / 2; b = (K("F7EFE4"), CREAM, LILA, VIOL)[t]; fk = (OAKL, BLUSH, WHITE, DEEP)[t]
    m.box((w - .2, d - .5, .6), (0, .1, 0), bevel=.05, **(NUT, ROSE, GOLD, GOLD)[t]); m.box((w, d, h - .5), (0, 0, .5), bevel=.16, **b); ctop(m, t, w, d, h)
    if t == 0: [fr(m, 0, 2.6, 2.0, x, f, .75, fk, [(0, .5)]) for x in (-4.4, -1.5, 1.5, 4.4)]; [fr(m, 0, 2.6, .8, x, f, 2.95, fk, [(0, 0)]) for x in (-4.4, 4.4)]; fr(m, 0, 5.6, .8, 0, f, 2.95, fk)
    elif t == 1: [up(m, [(a + x, b_) for a, b_ in rr(3.3, 2.9, 1.0, 5)], .2, (0, f, .75), bevel=.07, **fk) or pawp(m, .5, (x, f - .2, 2.2), h=.12, **PINK) for x in (-3.9, 0, 3.9)]; scall(m, -w / 2 + .1, w / 2 - .1, 4.0, f + .1, PINK, WHITE, .5)
    elif t == 2: [up(m, [(a + x, b_) for a, b_ in archline(2.4, 0, 1.7, 7)], .2, (0, f, .8), bevel=.06, **fk) or rim(m, [(a + x, b_) for a, b_ in ins(archline(2.4, 0, 1.7, 7), .2)], .12, .08, (0, f - .18, .8), bevel=.02, **GOLD) or m.ball(.2, (x, f - .32, 2.2), sub=1, **GOLD) for x in (-4.4, -1.47, 1.47, 4.4)]
    else: [fr(m, 3, 2.6, 3.0, x, f, .7, fk, [(0, 0)]) for x in (-4.4, -1.47, 1.47, 4.4)]
    sk = (SIL, WHITE, GOLD, GOLD)[t]; z = h + .36; o = [(a - 2.6, b_ - .1) for a, b_ in rr(3.0, 2.3, .6, 4, -1.15)]; lay(m, o, .14, (0, 0, z), bevel=.05, **sk); lay(m, ins(o, .3), .04, (0, 0, z + .12), bevel=0, **K("9FB3D6")); lay(m, [(a - 2.6, b_ - .1) for a, b_ in rr(1.7, 1.1, .4, 4, -.55)], .02, (0, 0, z + .16), bevel=0, **WAT); tap(m, -2.6, 1.35, z, (SIL, ROSE, GOLD, GOLD)[t])
    if t == 3: up(m, [(w / 2, 0), (w / 2, 1.6), (2, 2.0), (0, 2.8), (-2, 2.0), (-w / 2, 1.6), (-w / 2, 0)], .3, (0, d / 2, h + .3), bevel=.08, **VIOL); pawp(m, .7, (0, d / 2 - .3, h + 1.7), h=.12, **GOLD)
    if t == 1: up(m, [(w / 2, 0)] + [(a, .9 + .45 * abs(math.sin(a * 1.06))) for a in np.linspace(w / 2, -w / 2, 34)] + [(-w / 2, 0)], .25, (0, d / 2, h + .3), bevel=.06, **BLUSH)
    return top(m, h + (.44 if t == 3 else .4), 3.15, 1.35, 2.4, -.1)
def stove(t):
    m = M_("Stove", t); w = d = 3.8; h = 4.0; f = -d / 2; b = (WHITE, PINK, WHITE, DEEP)[t]
    m.box((w - .3, d - .4, .5), (0, .1, 0), bevel=.05, **(GREY, ROSE, GOLD, GOLD)[t]); m.box((w, d, h - .3), (0, 0, .4), bevel=.3 if t == 1 else .16, **b); m.box((w + .1, d + .1, .3), (0, 0, h), bevel=.1, **(K("5C6B94"), CREAM, GOLD, GOLD)[t])
    o = rr(2.9, 1.8, .5, 4) if t != 2 else archline(2.9, 0, .9, 8); up(m, o, .2, (0, f, .75), bevel=.07, **(SKYB, BLUSH, LILA, VIOL)[t]); glo(m, up, m, ins(o, .35), .06, (0, f - .18, .75), bevel=0, col="FFC98A", hi="FFE3B0", lo="FF9E6A"); m.tube([(-1.1, f - .15, 2.78), (-1.1, f - .4, 2.8), (1.1, f - .4, 2.8), (1.1, f - .15, 2.78)], .11, 7, **(SIL, ROSE, GOLD, GOLD)[t]); [knob(m, t, x, f - .02, 3.4, .2) for x in (-1.2, -.4, .4, 1.2)]
    for x in (-.88, .88):
        for y in (-.85, .85): 
            if t == 1: m.paw(.6, (x, y, h + .28), h=.1, **ROSE)
            else: m.lathe([(.66, 0), (.66, .1), (.5, .1), (.42, .04), (0, .04)], (x, y, h + .28), n=14, **(INK, INK, LILA, REDK)[t])
    if t == 0: up(m, rr(w, 1.5, .3), .35, (0, d / 2, h + .2), bevel=.1, **WHITE); up(m, oval(.45, .45, 14), .1, (0, d / 2 - .35, h + 1.0), bevel=.03, **BUT)
    if t == 1: up(m, rr(w, 1.6, .7, 4), .4, (0, d / 2, h + .2), bevel=.12, **PINK); ears2(m, w, h + 1.65, d / 2 - .2, 1.0, PINK, spread=.32, d=.4); face(m, d / 2 - .42, h + 1.15, .7)
    if t == 2: up(m, shellout(w, 2.2, 7), .35, (0, d / 2, h + .2), bevel=.1, **LILA)
    if t == 3: up(m, archout(w, 2.2, 9, .4), .35, (0, d / 2, h + .2), bevel=.1, **VIOL); crown(m, (0, d / 2 - .2, h + 2.3), .5)
    m.lathe([(.62, 0), (.7, .1), (.72, .75), (.64, .8), (.6, .7), (0, .7)], (.88, .85, h + .4), n=14, **(REDK, WHITE, PINK, GOLD)[t]); m.tube([(.88 + .7, .85, h + 1.0), (.88 + 1.0, .85, h + 1.05)], .12, 6, **(NUT, ROSE, GOLD, VIOL)[t]); m.lathe([(.66, .8), (.4, 1.05), (.1, 1.1), (.14, 1.25), (0, 1.3)], (.88, .85, h + .4), n=14, **(REDK, WHITE, PINK, GOLD)[t]); return m
def table(t):
    m = M_("Table", t)
    if t == 0: legs(m, 0, 3.0, 3.0, 3.6, .34); m.cyl(2.85, .45, (0, 0, 3.5), n=24, bevel=.14, smooth=False, **OAKL); [(m.box((3.0, .28, .5), (0, q * 1.5, 3.1), bevel=.06, **OAK), m.box((.28, 3.0, .5), (q * 1.5, 0, 3.1), bevel=.06, **OAK)) for q in (-1, 1)]; return top(m, 3.95, 1.95, 1.95)
    if t == 1:
        m.lathe([(1.6, 0), (1.65, .25), (.8, .6), (.55, 1.2), (.7, 3.0), (1.3, 3.5)], n=18, **CREAM); m.cyl(2.7, .4, (0, 0, 3.5), n=26, bevel=.12, smooth=False, **WHITE); n = 14; m.cyl(2.78, .1, (0, 0, 3.87), n=28, bevel=0, smooth=False, **PINK)
        for i in range(n):
            a = 2 * PI * i / n
            with moved(m, Matrix.Rotation(a, 4, "Z")): up(m, [(.62 * math.cos(q), .95 * math.sin(q)) for q in np.linspace(PI, 2 * PI, 7)], .14, (0, -2.66, 3.95), bevel=.04, **(PINK if i % 2 else WHITE))
        return top(m, 3.98, 1.9, 1.9)
    if t == 2: m.lathe([(1.7, 0), (1.75, .2), (1.0, .5), (.35, 1.2), (.5, 1.7), (.3, 2.2), (.8, 3.2), (1.6, 3.55)], n=16, **GOLD); lay(m, flowerout(2.9, 8, .09), .4, (0, 0, 3.5), bevel=.13, **WHITE); m.lathe([(2.1, 0), (2.16, .05), (1.98, .05)], (0, 0, 3.89), n=28, **GOLD); return top(m, 3.91, 1.95, 1.95)
    m.box((3.0, 3.0, .5), (0, 0, 0), bevel=.14, **GOLD); m.box((1.7, 1.7, 3.0), (0, 0, .4), bevel=.14, taper=.7, **DEEP); [pawp(m, .5, (0, -.72, 1.9), h=.14, **GOLD)]; o = rr(5.6, 5.6, .8, 3, -2.8); lay(m, o, .5, (0, 0, 3.4), bevel=.12, **GOLD); lay(m, ins(o, .3), .06, (0, 0, 3.88), bevel=.02, **VIOL); return top(m, 3.94, 2.3, 2.3)
def stool(t):
    m = M_("Stool", t)
    if t == 0: legs(m, 0, 1.1, 1.1, 2.4, .2); m.cyl(1.15, .4, (0, 0, 2.3), n=18, bevel=.12, smooth=False, **OAKL); soft(m, (2.0, 2.0, .5), (0, 0, 2.6), e=.75, **ROSE)
    elif t == 1: m.lathe([(1.0, 0), (1.05, .2), (.3, .45), (.26, 1.8), (.7, 2.3)], n=14, **CREAM); soft(m, (2.4, 2.4, .8), (0, 0, 2.2), e=.75, **PINK); ears2(m, 2.2, 2.6, .85, .85, PINK, spread=.33, d=.45); pawp(m, .0001 + .55, (0, -.0, 2.98), rot=(0, 0, 0), h=.08, **BLUSH)
    elif t == 2: legs(m, 2, 1.1, 1.1, 2.3, .2); lay(m, flowerout(1.2, 8, .1), .3, (0, 0, 2.2), bevel=.1, **GOLD); soft(m, (2.0, 2.0, .6), (0, 0, 2.4), e=.75, **LILA); up(m, shellout(2.2, 2.8, 5), .25, (0, 1.15, 2.4), bevel=.08, **LILA); [m.tube([(q * .75, 1.0, 2.2), (q * .75, 1.0, 3.6)], .1, 6, **GOLD) for q in (-1, 1)]
    else: m.box((2.2, 2.2, .4), (0, 0, 2.0), bevel=.1, **GOLD); legs(m, 3, 1.3, 1.3, 2.1, .2); soft(m, (2.1, 2.1, .7), (0, -.05, 2.35), e=.4, **REDK); up(m, archout(2.2, 4.0, 9, .7), .35, (0, 1.15, 2.2), bevel=.08, **GOLD); up(m, archout(1.6, 3.2, 9, .7), .1, (0, .82, 2.7), bevel=.03, **REDK); m.ball(.24, (0, .95, 6.3), sub=1, **GOLD)
    return m
def bowlin(m, o, S_, k):
    """the inside of a tub or basin: rings (inset, height) from the rim down, closed by a floor; its faces look inward"""
    bm = bmesh.new(); n = len(o); R = [[bm.verts.new((a, b, z)) for a, b in ins(o, q)] for q, z in S_]; e = R[-1]; cc = bm.verts.new((sum(v.co.x for v in e) / n, sum(v.co.y for v in e) / n, S_[-1][1]))
    for A, B in zip(R, R[1:]): [bm.faces.new([A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]]) for i in range(n)]
    [bm.faces.new([cc, e[i], e[(i + 1) % n]]) for i in range(n)]; m.add(bm, smooth=True, **k)
def ringwall(m, o, th, h, z, k, bev=.12, kin=None): strip(m, o, ins(o, th), h, (0, 0, z), (0, 0, 0), bevel=bev, closed=True, **k)
def tub(t):
    m = M_("Tub", t); w, d = 10.4, 5.2; m.on("Tub"); s = S[t]; h = 4.0
    o = rr(w, d, 1.6 if t != 3 else .9, 6, -d / 2) if t != 2 else flowerout(1, 10, .06); o = o if t != 2 else [(a * w / 2, b * d / 2) for a, b in o]
    k = (WHITE, PINK, LILA, VIOL)[t]; z0 = .5
    bm = bmesh.new(); R = []      # a rounded outside wall
    for z, q in ((z0, .80), (z0 + .5, .90), (2.0, .97), (h - .2, 1.0)): R.append([bm.verts.new((a * q, b * q, z)) for a, b in o])
    for A_, B_ in zip(R, R[1:]): [bm.faces.new([A_[i], A_[(i + 1) % len(o)], B_[(i + 1) % len(o)], B_[i]]) for i in range(len(o))]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, smooth=True, **k); c0 = sum(f.calc_center_median().x for f in []) if 0 else 0
    oi = ins(o, .55); bowlin(m, oi, [(0, h - .15), (.1, 2.6), (.28, 1.85), (.7, 1.55)], WHITE)
    ring = [(a * 1.03, b * 1.04) for a, b in o]; strip(m, ring, ins(ring, .75), .5, (0, 0, h - .3), (0, 0, 0), bevel=.16, closed=True, back=True, **(WHITE, BLUSH, GOLD, GOLD)[t])
    if t == 0: [m.ball(.6, (x, y, .5), sub=2, **SIL) for x in (-3.4, 3.4) for y in (-1.4, 1.4)]; m.lathe([(0, 0)] * 0 or [(.01, 0), (.02, .01)], (0, 0, 1.7), n=4, **WHITE)
    elif t == 1: ears2(m, d, h, 0, 1.5, PINK, spread=0) if 0 else None; [ear(m, (-w / 2 + .5, q * 1.5, h - .1), 1.5, 1.7, .7, (0, -.1, PI / 2), inner="blossom", **PINK) for q in (-1, 1)]; [soft(m, (1.8, 1.8, 1.1), (x, y, 0), e=.7, **BLUSH) for x in (-3.2, 3.2) for y in (-1.4, 1.4)]; face(m, -d / 2 - .02, 2.7, 1.5)
    elif t == 2: [m.lathe([(.35, 0), (.5, .3), (.3, .6), (.55, 1.1)], (x, y, 0), n=10, **GOLD) for x in (-3.3, 3.3) for y in (-1.5, 1.5)]; [up(m, [(a + x, b) for a, b in shellout(1.7, 1.5, 5)], .2, (0, -d / 2 + .12, 1.7), bevel=.06, **GOLD) for x in (-2.6, 0, 2.6)]
    else: [m.ball(.7, (x, y, .7), sub=2, **GOLD) for x in (-3.6, 3.6) for y in (-1.6, 1.6)]; [pawp(m, .7, (x, -d / 2 - .0, 2.4), h=.3, **GOLD) for x in (-3, 0, 3)]; crown(m, (w / 2 - .6, 0, h + .1), .55)
    tk = (SIL, ROSE, GOLD, GOLD)[t]; x = w / 2 - .35 if t != 3 else -w / 2 + .35; q = 1 if x > 0 else -1; m.tube([(x, 0, h), (x, 0, h + 1.1), (x - q * .5, 0, h + 1.4), (x - q * 1.2, 0, h + 1.2), (x - q * 1.25, 0, h + .8)], .2, 8, **tk); [m.ball(.26, (x, e * .8, h + .35), sub=1, **tk) for e in (-1, 1)]
    water(m, ins(o, .56), 3.3); return m
def toilet(t):
    m = M_("Toilet", t); b = (WHITE, PINK, WHITE, VIOL)[t]; s = (K("BFE0FA"), BLUSH, LILA, GOLD)[t]
    m.lathe([(.95, 0), (1.0, .2), (.7, .9), (1.2, 2.0), (1.35, 2.3)], (0, -.5, 0), n=18, sy=1.15, **b); m.lathe([(1.45, 0), (1.5, .15), (1.4, .3), (.8, .3), (.7, .05)], (0, -.5, 2.25), n=22, sy=1.18, **s); m.lathe([(.8, 0), (0, .01)], (0, -.5, 2.3), n=16, sy=1.18, **WAT)
    if t == 2: up(m, shellout(3.4, 4.0, 6), 1.0, (0, 1.85, 2.0), bevel=.2, **LILA); m.box((1.6, 1.4, 2.4), (0, 1.0, 0), bevel=.14, **WHITE); m.ball(.22, (0, .8, 4.2), sub=1, **GOLD)
    else: m.box((3.0, 1.3, 3.2 if t < 3 else 3.8), (0, 1.25, 2.2), bevel=.24, **b); m.box((3.3, 1.5, .4), (0, 1.25, 5.3 if t < 3 else 5.9), bevel=.14, **s); m.box((1.6, 1.4, 2.4), (0, 1.0, 0), bevel=.14, **b)
    if t == 0: m.ball(.24, (0, 1.25, 5.8), sub=1, **SIL)
    if t == 1: ears2(m, 3.0, 5.6, 1.25, 1.1, PINK, spread=.33, d=.6); face(m, .58, 4.3, .75)
    if t == 3: crown(m, (0, 1.25, 6.25), .65); pawp(m, .6, (0, .6, 4.3), h=.14, **GOLD)
    up(m, oval(1.25, 1.35, 20), .22, (0, .55, 3.6), bevel=.08, **s) if t in (0, 3) and 0 else None; return m
def sink(t):
    m = M_("Sink", t); w, d = 4.4, 2.8
    if t == 0: m.lathe([(.9, 0), (.95, .2), (.5, .6), (.5, 2.6), (.9, 3.2)], (0, .2, 0), n=14, **WHITE); lay(m, rr(w - .2, d, .9, 5, -d / 2), .9, (0, 0, 3.0), bevel=.2, **WHITE); up(m, rr(3.4, 4.2, .4), .3, (0, d / 2, 5.4), bevel=.1, **OAK); up(m, rr(2.8, 3.6, .3), .06, (0, d / 2 - .28, 5.7), bevel=0, **MIR); z = 3.9; k = SIL
    elif t == 1: m.box((w, d - .1, 3.2), (0, 0, .3), bevel=.3, **CREAM); [up(m, [(a + q * 1.0, b) for a, b in rr(1.7, 2.3, .7, 4)], .2, (0, -d / 2 + .05, .6), bevel=.06, **BLUSH) or knob(m, 1, q * .5, -d / 2 - .15, 1.8) for q in (-1, 1)]; lay(m, rr(w + .1, d, .8, 5, -d / 2), .5, (0, 0, 3.4), bevel=.16, **PINK); up(m, rr(3.8, 3.8, 1.6, 6), .35, (0, d / 2, 5.4), bevel=.1, **PINK); ears2(m, 3.8, 8.75, d / 2 - .18, 1.3, PINK, spread=.33, d=.35); up(m, rr(3.1, 3.1, 1.3, 6), .06, (0, d / 2 - .33, 5.75), bevel=0, **MIR); z = 3.9; k = ROSE
    elif t == 2: legs(m, 2, w - 1, d - .9, 3.0, .28); lay(m, [(a * 2.3, b * 1.4) for a, b in flowerout(1, 8, .1)], .9, (0, 0, 2.9), bevel=.16, **WHITE); m.lathe([(2.0, 0), (2.06, .06), (1.95, .1)], (0, 0, 3.75), n=26, sy=.6, **GOLD); up(m, shellout(4.2, 4.6, 7), .3, (0, d / 2, 5.2), bevel=.1, **GOLD); up(m, shellout(3.4, 3.8, 7), .06, (0, d / 2 - .28, 5.6), bevel=0, **MIR); z = 3.8; k = GOLD
    else: m.box((w, d, 3.2), (0, 0, .2), bevel=.16, **DEEP); [fr(m, 3, 1.8, 2.4, q * 1.05, -d / 2, .5, VIOL, [(-q * .5, 0)]) for q in (-1, 1)]; m.box((w + .3, d + .2, .45), (0, 0, 3.4), bevel=.12, **GOLD); up(m, archout(4.0, 5.0, 11, .6), .35, (0, d / 2, 5.2), bevel=.1, **GOLD); up(m, archout(3.2, 4.2, 11, .6), .06, (0, d / 2 - .33, 5.55), bevel=0, **MIR); crown(m, (0, d / 2 - .2, 10.0), .55); z = 3.85; k = GOLD
    m.lathe([(1.25, 0), (1.3, .05), (1.1, .03), (0, .03)], (0, -.25, z), n=20, sy=.68, **K("A9BEE0")); m.lathe([(.8, 0), (0, .01)], (0, -.25, z + .05), n=16, sy=.68, **WAT); tap(m, 0, .95, z, k, .8); m.box((.26, .26, 1.6), (0, d / 2 - .15, z), bevel=.05, **(OAK, PINK, GOLD, GOLD)[t]); return m
def bathmat(t):
    m = M_("BathMat", t); w, d = 4.8, 2.9
    if t == 0: rug(m, rr(w, d, .5, 4, -d / 2), SKYB, .14); [lay(m, rr(w - .8, .3, .14, 3, -d / 2 + .45 + .55 * i), .06, (0, 0, .13), bevel=.02, **WHITE) for i in range(4)]
    elif t == 1: rug(m, [(a * 1.5, b * .82 - .45) for a, b in oval(1.3, 1.2, 22)], PINK, .16); [rug(m, [(a + x, b + y) for a, b in oval(.52, .55, 14)], ROSE, .16) for x, y in ((-1.75, .55), (-.62, 1.0), (.62, 1.0), (1.75, .55))]
    elif t == 2: rug(m, shellout(w, d, 7, .3), LILA, .14); [m.tube([(0, .3, .15), (math.cos(a) * 1.7, .6 + math.sin(a) * 1.6, .15)], .07, 4, **WHITE) for a in np.linspace(.4, PI - .4, 6)]
    else: rug(m, rr(w, d, 1.4, 5, -d / 2), GOLD, .12); rug(m, rr(w - .5, d - .5, 1.2, 5, -d / 2 + .25), VIOL, .12, .04); m.paw(.8, (0, 0, .15), h=.08, **GOLD)
    return flat(m)
def bowls(t):
    m = M_("Bowls", t)
    def bowl(x, r, k, fill, z=0): m.lathe([(r * .75, 0), (r * 1.0, .1), (r * .85, .8), (r * .72, .8), (r * .66, .55), (0, .5)], (x, 0, z), n=18, **k); m.lathe([(r * .7, .58), (r * .4, .74 if fill is not WAT else .6), (0, .78 if fill is not WAT else .6)], (x, 0, z), n=14, **fill)
    KIB = K("B9754A")
    if t == 0: m.box((4.6, 2.4, .3), (0, 0, 0), bevel=.1, **OAKL); bowl(-1.15, 1.0, BLUE, KIB, .28); bowl(1.15, 1.0, CORAL, WAT, .28)
    elif t == 1: lay(m, [(a, b * .62) for a, b in rr(5.0, 4.4, 1.7, 6, -2.2)], .3, (0, 0, 0), bevel=.1, **BLUSH); bowl(-1.15, 1.05, PINK, KIB, .28); bowl(1.15, 1.05, PINK, WAT, .28); [ear(m, (x + q * .55, .5, .95), .6, .65, .35, (0, q * .2, 0), inner="blossom", **PINK) for x in (-1.15, 1.15) for q in (-1, 1)]
    elif t == 2: m.box((4.8, 2.2, 1.0), (0, .1, .5), bevel=.2, **WHITE); legs(m, 2, 3.8, 1.4, .6, .2); bowl(-1.15, .95, GOLD, KIB, 1.4); bowl(1.15, .95, GOLD, WAT, 1.4); up(m, shellout(2.6, 1.8, 7), .25, (0, 1.2, 1.4), bevel=.07, **LILA); fish(m, (-.1, .85, 2.3), .4, GOLD)
    else: m.box((5.0, 2.8, .7), (0, 0, 0), bevel=.16, **VIOL); m.box((4.6, 2.4, .14), (0, 0, .66), bevel=.04, **GOLD); bowl(-1.2, 1.0, GOLD, KIB, .78); bowl(1.2, 1.0, GOLD, WAT, .78); m.cyl(.24, 2.2, (0, .95, .7), n=8, **GOLD); crown(m, (0, .95, 2.8), .45); [pawp(m, .3, (x, -1.42, .36), h=.1, **GOLD) for x in (-1.5, 0, 1.5)]
    return m
def rope(m, r, h, at, k=K("E3C08E")): 
    n = max(2, round(h / .42)); [m.lathe([(r * .92, 0), (r * 1.06, .11), (r * 1.06, h / n - .11), (r * .92, h / n)], (at[0], at[1], at[2] + h / n * i), n=12, **k) for i in range(n)]
def cattree(t):
    m = M_("CatTree", t); pk = (OAKL, PINK, WHITE, VIOL)[t]
    if t == 0: m.box((5.4, 3.8, .5), (0, 0, 0), bevel=.14, **OAKL); rope(m, .4, 5.0, (-1.4, .3, .5)); rope(m, .4, 8.4, (1.4, .4, .5)); lay(m, rr(3.0, 2.8, .5, 4, -1.2), .4, (-1.2, 0, 5.4), bevel=.1, **OAKL); soft(m, (2.6, 2.4, .4), (-1.2, .2, 5.7), e=.5, **BLUE); lay(m, rr(3.0, 2.8, .5, 4, -1.2), .4, (1.2, .1, 8.8), bevel=.1, **OAKL); soft(m, (2.6, 2.4, .4), (1.2, .3, 9.1), e=.5, **BLUE); m.tube([(1.0, -1.0, 8.9), (1.0, -1.0, 7.2)], .05, 4, **CREAM); m.ball(.4, (1.0, -1.0, 6.9), sub=2, **ROSE)
    elif t == 1:      # a house on a post
        m.box((5.4, 3.8, .5), (0, 0, 0), bevel=.18, **PINK); rope(m, .42, 4.4, (-1.5, .2, .5)); rope(m, .42, 4.4, (1.5, .2, .5)); m.cyl(1.7, .4, (-1.2, 0, 4.8), n=20, bevel=.12, smooth=False, **BLUSH) if 0 else m.box((5.2, 3.4, .4), (0, 0, 4.8), bevel=.14, **BLUSH)
        up(m, rr(3.6, 3.4, 1.0, 5), 3.0, (-.6, 1.5, 5.1), bevel=.2, **CREAM); up(m, oval(1.0, 1.05, 18), .06, (-.6, -1.5, 6.7), bevel=0, **K("B9738F")); rim(m, oval(1.2, 1.25, 18), .22, .2, (-.6, -1.48, 6.7), **PINK)
        with moved(m, mat((-.6, 0, 0))): ears2(m, 3.6, 8.3, 0, 1.6, PINK, spread=.33, d=.9)
        rope(m, .3, 2.0, (1.9, .6, 5.2)); m.cyl(1.05, .35, (1.8, .4, 7.2), n=16, bevel=.1, smooth=False, **PINK); m.tube([(1.7, -1.4, 4.9), (1.7, -1.4, 3.4)], .05, 4, **CREAM); m.ball(.4, (1.7, -1.4, 3.1), sub=2, **BLUE); soft(m, (2.2, 2.0, .9), (0, -.3, .4), e=.7, **CREAM)
    elif t == 2:      # a tree with leaves and shells
        lay(m, flowerout(2.7, 9, .1), .5, (0, 0, 0), bevel=.14, **LILA); m.tube([(0, .3, .3), (.5, .3, 3.0), (-.4, .3, 6.0), (.2, .3, 8.2)], [.6, .5, .42, .3], 10, **WHITE); m.tube([(.4, .3, 3.0), (1.7, .1, 4.0)], [.3, .24], 7, **WHITE); m.tube([(-.4, .3, 5.4), (-1.6, .1, 6.2)], [.28, .22], 7, **WHITE)
        for x, y, z in ((1.7, 0, 4.0), (-1.6, 0, 6.2)): lay(m, [(a + x, b + y) for a, b in flowerout(1.45, 8, .1)], .35, (0, 0, z), bevel=.1, **GOLD); soft(m, (2.2, 2.2, .45), (x, y, z + .3), e=.7, **BLUSH)
        m.leaves((.2, .3, 9.0), (1.9, 1.7, 1.2), 170, .65, "lilac", "lilac_hi", "lilac_lo"); [blossom(m, (.2 + a, .3 + b, 9.0 + e), .35, WHITE, tilt=(1.2, 0, 0)) for a, b, e in ((-.9, -1.5, .1), (.6, -1.65, .4), (1.4, -1.0, -.3))]
    else:             # a castle tower
        m.box((5.4, 3.8, .6), (0, 0, 0), bevel=.16, **GOLD); m.cyl(1.5, 6.4, (-1.0, .2, .5), n=14, bevel=.1, **VIOL); m.cyl(1.9, .5, (-1.0, .2, 6.8), n=14, bevel=.12, smooth=False, **GOLD); [m.box((.6, .5, .6), (-1.0 + 1.6 * math.cos(a), .2 + 1.6 * math.sin(a), 7.2), (0, 0, a + PI / 2), bevel=.1, **VIOL) for a in np.linspace(0, 2 * PI, 9)[:-1]]
        up(m, archline(1.7, 0, 1.2, 8), .3, (-1.0, -1.15, .7), bevel=.05, **GOLD); up(m, archline(1.2, 0, 1.1, 8), .06, (-1.0, -1.43, .7), bevel=0, **INK); up(m, oval(.45, .55, 14), .3, (-1.0, -1.15, 4.8), bevel=.05, **GOLD); rope(m, .4, 3.6, (1.8, .3, .6), GOLD); m.cyl(1.25, .4, (1.7, .3, 4.1), n=16, bevel=.1, smooth=False, **GOLD); soft(m, (2.1, 2.1, .5), (1.7, .3, 4.4), e=.7, **REDK); m.tube([(-1.0, .2, 7.0), (-1.0, .2, 10.2)], .1, 6, **GOLD); up(m, [(0, 0), (1.5, .45), (0, .9)], .1, (-.95, .25, 9.2), bevel=.02, **REDK)
    return m
def catbed(t):
    m = M_("CatBed", t)
    if t == 0:        # a wicker basket
        m.lathe([(1.9, 0), (2.2, .2), (2.45, 1.0), (2.4, 1.15), (2.0, 1.1), (1.9, .5), (0, .5)], n=22, sy=.95, **OAKL); [m.tube([(q * math.cos(a), q * .95 * math.sin(a), z) for a in np.linspace(0, 2 * PI, 23)], .14, 5, **(OAK if i % 2 else OAKL)) for i, (q, z) in enumerate(((2.24, .3), (2.36, .65), (2.44, 1.05)))]; soft(m, (3.7, 3.5, .7), (0, 0, .45), e=.65, **BLUE)
    elif t == 1:      # a cat curled round
        n = 9; m.tube([(1.75 * math.cos(a), 1.7 * math.sin(a), .85) for a in np.linspace(-PI / 2 + .55, 1.5 * PI - .55, 20)], .82, 10, **PINK); soft(m, (3.4, 3.2, .7), (0, 0, .1), e=.7, **BLUSH); m.ball((1.0, .85, .85), (-1.0, -1.7, 1.1), sub=2, **PINK); [ear(m, (-1.0 + q * .52, -1.65, 1.65), .7, .75, .4, (0, q * .25, 0), inner="blossom", **PINK) for q in (-1, 1)]; face(m, -2.52, 1.15, .55, x=-1.0); m.tube([(.6, -1.75, .7), (1.2, -1.7, .75), (.1, -2.1, .45)], [.5, .4, .3], 8, **ROSE)
    elif t == 2: lay(m, [(a, b + .1) for a, b in flowerout(2.45, 9, .1)], .7, (0, 0, 0), bevel=.2, **LILA); soft(m, (3.8, 3.4, .7), (0, -.3, .5), e=.7, **CREAM); up(m, shellout(4.6, 3.6, 7), .5, (0, 2.3, .3), bevel=.16, **LILA); [m.tube([(math.cos(a) * .4, 1.78, 1.2), (math.cos(a) * 1.75, 1.78, 1.6 + 1.7 * math.sin(a))], [.08, .12], 5, **GOLD) for a in np.linspace(.35, PI - .35, 6)]; m.ball(.4, (0, 1.75, .95), sub=2, **WHITE)
    else: m.box((4.8, 4.6, .8), (0, 0, .4), bevel=.2, **GOLD); [m.ball(.36, (x, y, .34), sub=2, **GOLD) for x in (-1.9, 1.9) for y in (-1.8, 1.8)]; soft(m, (4.4, 4.1, .9), (0, -.1, 1.0), e=.4, **REDK); up(m, archout(4.6, 3.2, 10, .5), .6, (0, 2.26, .84), bevel=.14, **VIOL); rim(m, archout(4.7, 3.3, 10, .5), .25, .3, (0, 1.85, .8), **GOLD); crown(m, (0, 2.0, 4.0), .55); [m.ball(.3, (q * 1.8, -1.8, 1.7), sub=1, **GOLD) for q in (-1, 1)]
    return m
def scratcher(t):
    m = M_("Scratcher", t)
    if t == 0: m.box((2.8, 2.8, .45), (0, 0, 0), bevel=.14, **OAKL); rope(m, .5, 5.0, (0, 0, .45)); m.cyl(.62, .35, (0, 0, 5.4), n=14, bevel=.1, **OAK); m.tube([(.3, 0, 5.6), (1.0, 0, 5.9), (1.15, 0, 4.4)], .06, 4, **CREAM); m.ball(.36, (1.15, 0, 4.1), sub=2, **BUT)
    elif t == 1: m.cyl(1.45, .45, (0, 0, 0), n=20, bevel=.14, smooth=False, **PINK); rope(m, .52, 4.2, (0, 0, .4), K("FFE3D2")); m.ball((1.1, .95, .9), (0, 0, 5.2), sub=2, **PINK); [ear(m, (q * .6, 0, 5.8), .75, .85, .45, (0, q * .25, 0), inner="blossom", **PINK) for q in (-1, 1)]; face(m, -.93, 5.2, .6); m.tube([(0, .4, .6), (.9, .9, .7), (1.2, .4, 1.5), (1.0, .3, 2.3)], [.2, .2, .17, .12], 7, **PINK)
    elif t == 2:      # a giant cactus-like flower stem
        lay(m, flowerout(1.5, 8, .12), .4, (0, 0, 0), bevel=.12, **GOLD); rope(m, .5, 4.6, (0, 0, .4), LILA); [m.ball((.85, .85, .4), (math.cos(a) * .95, math.sin(a) * .95, 5.3), (0, 0, a), sub=2, **WHITE) for a in np.linspace(0, 2 * PI, 8)[:-1]]; m.ball((.75, .75, .5), (0, 0, 5.5), sub=2, **BUT); [leafup(m, (0, 0, z), a, 1.4, .7) for z, a in ((1.6, .3), (2.4, 2.9))]
    else: m.box((2.8, 2.8, .7), (0, 0, 0), bevel=.16, **GOLD); rope(m, .55, 4.4, (0, 0, .7), VIOL); m.box((1.7, 1.7, .5), (0, 0, 5.0), bevel=.12, **GOLD); m.ball(.75, (0, 0, 6.1), sub=2, col="A9D8F5", hi="F0FCFF", lo="7FA3DB"); crown(m, (0, 0, 6.7), .5)
    return m
B = dict(Fridge=fridge, Counter=counter, Stove=stove, Table=table, Stool=stool, Tub=tub, Toilet=toilet, Sink=sink, BathMat=bathmat, Bowls=bowls, CatTree=cattree, CatBed=catbed, Scratcher=scratcher)
MK = {k + n: (lambda f=f, i=i: f(i)) for k, f in B.items() for i, n in enumerate(("Basic", "Cozy", "Fancy", "Royal"))}
if __name__ == "__main__": homemain("home_b", MK, cols=8, px=250, views=((28, 24),))
