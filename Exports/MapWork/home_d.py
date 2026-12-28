# Furniture that works (owner request 2026-12-25): the pieces of home_b/home_c with real insides and moving parts, and the food for the hand.
# They take the place of the pieces with the same name. A moving part is a layer of its own; move() notes where and how it turns
# (out/home_d_meta.json -> FurnitureKit MOVES). Never larger than the old piece: furnished houses would no longer fit. Run: bash hm.sh home_d [Names]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from home_c import *
import homekit
def move(m, layer, at, axis, deg, kind="Turn"): homekit.META.setdefault(m.name, {}).setdefault("Moves", {})[layer] = dict(At=[round(v, 3) for v in at], Axis=list(axis), Deg=deg, Kind=kind)
def spot(m, name, at): homekit.META.setdefault(m.name, {}).setdefault("Spots", {})[name] = [round(v, 3) for v in at]
def ray(o, c, a):
    dx, dy = math.cos(a), math.sin(a); best = None
    for (x1, y1), (x2, y2) in zip(o, o[1:] + o[:1]):
        ex, ey = x2 - x1, y2 - y1; det = dx * -ey + ex * dy
        if abs(det) < 1e-9: continue
        qx, qy = x1 - c[0], y1 - c[1]; t = (qx * -ey + ex * qy) / det; s = (dx * qy - dy * qx) / det
        if t > 1e-6 and -1e-6 <= s <= 1 + 1e-6: best = max(best or 0, t)
    return (c[0] + dx * best, c[1] + dy * best)
def holed(m, o, hole, h, at, rot=FRONT, bevel=.05, **k):
    """the flat shape o with a hole through it"""
    c0 = (sum(p[0] for p in hole) / len(hole), sum(p[1] for p in hole) / len(hole)); A = sorted({round(math.atan2(p[1] - c0[1], p[0] - c0[0]), 4) for p in list(o) + list(hole)}); A = [a for i, a in enumerate(A) if i == 0 or a - A[i - 1] > .012]
    return strip(m, [ray(o, c0, a) for a in A], [ray(hole, c0, a) for a in A], h, at, rot, bevel=bevel, closed=True, back=True, **k)
sh = lambda o, x=0, z=0: [(a + x, b + z) for a, b in o]
def rect(x0, x1, z0, z1): return [(x1, z0), (x1, z1), (x0, z1), (x0, z0)]
flatk = lambda k: dict(col=k.get("hi", k["col"]), hi=k.get("hi", k["col"]), lo=k.get("hi", k["col"]))
DARK = K("4A3F5C"); GLASS = K("CFEBFA")
# ---- food (also what lies in the fridge and the oven) ----
def f_milk(m, x, y, z, s=1): m.box((.62 * s, .62 * s, 1.0 * s), (x, y, z), bevel=.04, **WHITE); m.box((.64 * s, .64 * s, .3 * s), (x, y, z + .2 * s), bevel=.02, **BLUE); up(m, [(.31 * s + x, 0), (x, .34 * s), (x - .31 * s, 0)], .6 * s, (0, y + .3 * s, z + .98 * s), bevel=.02, **WHITE)
def f_cheese(m, x, y, z, s=1): m.slab([(-.55 * s + x, -.35 * s + y), (.55 * s + x, y), (-.55 * s + x, .35 * s + y)], .5 * s, (0, 0, z), bevel=.05, **BUT); [m.ball(.09 * s, (x + a * s, y - .2 * s + b * s, z + .28 * s), sub=1, **K("F2BE58")) for a, b in ((-.3, -.1), (.05, .02))]
def f_jar(m, x, y, z, k, s=1): m.lathe([(.26 * s, 0), (.3 * s, .06 * s), (.3 * s, .5 * s), (.22 * s, .6 * s)], (x, y, z), n=12, **k); m.cyl(.25 * s, .16 * s, (x, y, z + .58 * s), n=12, bevel=.03, **CREAM)
def f_apple(m, x, y, z, s=1, k=REDK): m.ball((.34 * s, .34 * s, .31 * s), (x, y, z + .3 * s), sub=2, **k); m.tube([(x, y, z + .56 * s), (x + .04 * s, y, z + .76 * s)], .035 * s, 4, **NUT); m.ball((.14 * s, .05 * s, .07 * s), (x + .16 * s, y, z + .7 * s), (0, -.4, 0), sub=1, **GREEN)
def f_fish(m, x, y, z, s=1): lay(m, sh(oval(.75 * s, .32 * s, 16), x, y), .06, (0, 0, z), bevel=.02, **SKYB); fish(m, (x, y, z + .2 * s), .42 * s, CORAL)
def f_cake(m, x, y, z, s=1): m.cyl(.5 * s, .28 * s, (x, y, z), n=16, bevel=.03, **K("F3C98B")); m.cyl(.52 * s, .24 * s, (x, y, z + .27 * s), n=16, bevel=.07, **BLUSH); m.ball(.13 * s, (x, y, z + .58 * s), sub=1, **REDK)
def larder(m, w, y, zs):
    """what lies on the shelves at the heights zs"""
    a, b, c_ = zs; q = w / 2
    f_milk(m, -q + .5, y, a, .95); f_jar(m, -q + 1.25, y, a, CORAL); f_apple(m, q - .45, y - .2, a); f_apple(m, q - 1.1, y - .1, a, .95, K("A6D860")); f_cheese(m, -q + .7, y, b); f_cake(m, q - .75, y, b, 1.05); f_fish(m, -q + .85, y - .1, c_); [f_jar(m, q - .4 - .66 * i, y, c_, k, .9) for i, k in enumerate((BUT, MINTK, ROSE))]
# ---- kitchen ----
def fridge(t):
    m = M_("Fridge", t); w, d = (4.98 if t == 0 else 5.0), 3.8; f = -d / 2; A = (MINTK, PINK, WHITE, DEEP)[t]; B = (MINTK, BLUSH, LILA, VIOL)[t]; tk = (WHITE, ROSE, GOLD, GOLD)[t]; r = (.8, 1.3, .35, .25)[t]; b0, zf, H = .45, 6.3, 9.3
    o = sh(rr(w, H - b0, r, 5), 0, b0); rim(m, o, .4, d - .06, (0, d / 2, 0), bevel=.16, **A); up(m, ins(o, .3), .3, (0, d / 2 - .06, 0), bevel=0, **WHITE)
    m.box((w - .62, d - .5, .3), (0, -.02, b0 + .2), bevel=.04, **WHITE); up(m, sh(rr(w - .6, H - zf - .3, max(r - .3, .1), 5), 0, zf), d - .35, (0, d / 2 - .1, 0), bevel=0, **A); m.box((w - .6, d - .5, .34), (0, -.02, zf - .1), bevel=.04, **WHITE)
    [m.box((.06, d - .5, zf - b0 - .4), (q * (w / 2 - .42), 0, b0 + .4), bevel=0, **WHITE) for q in (-1, 1)]; zs = (b0 + .5, 2.6, 4.45); [m.box((w - .84, d - 1.0, .1), (0, .1, z - .1), bevel=.03, **GLASS) for z in zs[1:]]; larder(m, w - .9, -.3, zs)
    dz, dh = b0 + .22, zf - b0 - .3; rd = min(r, .8)
    # the frame behind the doors: it closes the gaps round them and at their round corners (owner request 2026-12-27)
    body = [(x, min(z, zf + .12)) for x, z in ins(o, .3)]
    if t < 2: holed(m, body, sh(rr(w - .95, dh - .6, max(rd - .25, .2), 5), 0, dz + .3), .2, (0, f + .27, 0), bevel=0, **WHITE)
    else: hx = w / 4 - .2; [holed(m, [p for p in sh(rect(min(0, q * (w / 2 - .32)), max(0, q * (w / 2 - .32)), b0 + .12, zf + .12))], sh(rr(w / 2 - .7, dh - .6, .25, 4), q * hx, dz + .3), .2, (0, f + .27, 0), bevel=0, **WHITE) for q in (-1, 1)]
    def rack(x, wd): [m.box((wd, .5, .3), (x, f + .3, dz + z), bevel=.06, **SKYB) for z in (.7, 2.7)]; [f_jar(m, x + wd * a, f + .3, dz + .9, k, .85) for a, k in ((-.22, ROSE), (.22, BUT))]
    if t < 2:      # one door, hinge on the right; the freezer above it
        m.on("Door", thin=True); up(m, sh(rr(w - .3, dh, rd, 5), 0, dz), .26, (0, f + .06, 0), bevel=.1, **B); hz = dz + dh - 1.1; m.tube([(-1.85, f - .15, hz - 1.6), (-1.85, f - .38, hz - 1.4), (-1.85, f - .38, hz), (-1.85, f - .15, hz + .2)], .15, 8, **tk); rack(0, w - 1.5)
        if t == 0: m.box((1.1, .06, 1.3), (.6, f - .23, 3.4), (0, .1, 0), bevel=0, **CREAM); m.ball(.13, (.6, f - .28, 4.6), sub=1, **CORAL); [m.ball(.12, (.35 + .25 * i, f - .28, 3.9 + .12 * (i % 2)), sub=1, **k) for i, k in enumerate((ROSE, BLUE, MINTK))]
        else: pawp(m, .8, (.3, f - .19, 3.2), h=.12, **PINK)
        m.on("Main"); move(m, "Door", (w / 2 - .15, f + .1, 0), (0, 0, 1), 105); fz = zf + .15; up(m, sh(rr(w - .3, H - fz - .15, max(r - .2, .2), 5), 0, fz), .26, (0, f + .06, 0), bevel=.1, **B)
        if t == 0: m.tube([(-1.85, f - .15, fz + .5), (-1.85, f - .38, fz + .65), (-1.85, f - .38, fz + 1.4), (-1.85, f - .15, fz + 1.55)], .15, 8, **tk); block(m, heart(.38), .1, (.9, f - .19, 8.0), FRONT, bevel=.02, **ROSE); m.box((w - .5, d - .6, .5), (0, 0, 0), bevel=.08, **GREY)
        else: face(m, f - .22, 7.9, 1.15); ears2(m, w, 9.1, 0, 1.8, PINK, spread=.31, d=1.2); [soft(m, (1.4, .9, .7), (q * 1.3, f + .3, 0), e=.7, **PINK) for q in (-1, 1)]; m.box((w - 1, d - 1, .5), (0, .2, 0), bevel=.08, **ROSE)
    else:          # two doors, a panel above them
        for q, n in ((-1, "Door"), (1, "Door2")):
            m.on(n, thin=True); hw = w / 2 - .19; oo = sh(rr(hw, dh, .55 if t == 2 else .12, 4), q * (hw / 2 + .03), dz); up(m, oo, .24, (0, f + .06, 0), bevel=.07, **B); rim(m, ins(oo, .25), .12, .1, (0, f - .15, 0), bevel=.03, **GOLD); m.tube([(q * .28, f - .12, 3.0), (q * .28, f - .37, 3.2), (q * .28, f - .37, 4.6), (q * .28, f - .12, 4.8)], .12, 7, **GOLD); rack(q * (hw / 2 + .03), hw - .7); m.on("Main"); move(m, n, (q * (w / 2 - .16), f + .1, 0), (0, 0, q), 105)
        fz = zf + .2
        if t == 2: fr(m, 2, w - .5, H - fz - .3, 0, f + .06, fz, LILA, [(0, 0)]); up(m, shellout(3.0, 1.5, 7, .1), .7, (0, .3, 9.4), bevel=.12, **GOLD); lay(m, rr(w + .3, d + .3, .4, 3, -d / 2 - .15), .25, (0, 0, 9.25), bevel=.08, **GOLD); legs(m, 2, w - 1, d - 1, .6, .3)
        else: up(m, sh(rr(w - .5, H - fz - .25, .2), 0, fz), .2, (0, f + .06, 0), bevel=.06, **GOLD); glo(m, up, m, sh(rr(w - 1.1, H - fz - .85, .15), 0, fz + .3), .06, (0, f - .12, 0), bevel=0, col="BFF0FF", hi="F0FCFF", lo="9BD8F5"); fish(m, (-.7, f - .25, 7.9), .42, CORAL); fish(m, (.95, f - .25, 8.1), .34, BUT, PI); m.box((w + .4, d + .4, .45), (0, 0, 0), bevel=.1, **GOLD); m.box((w + .4, d + .4, .45), (0, 0, 9.2), bevel=.12, **GOLD); crown(m, (0, 0, 9.6), 1.2)
    return m
def basin(m, o, z, dep, k, y=0):
    """a sunk basin under the outline o (its rim at z)"""
    bowlin(m, o, [(.035, z), (.08, z - dep * .55), (.18, z - dep * .85), (.4, z - dep)], k); n = len(o); cx, cy = sum(p[0] for p in o) / n, sum(p[1] for p in o) / n; m.lathe([(.2, 0), (.16, .04), (0, .03)], (cx, cy, z - dep + .005), n=12, **GREY)
    # the water that rises in it (HouseThingsController moves it; FurnitureKit hides it)
    m.on("Pool", transparency=.25, ao=False); m.slab(ins(o, .06), .04, (0, 0, z - dep * .3), bevel=0, **WAT); m.on("Main")
def counter(t):
    m = M_("Counter", t); w, d, h = 11.8, 3.6, 4.0; f = -d / 2; b = (K("F7EFE4"), CREAM, LILA, VIOL)[t]; fk = (OAKL, BLUSH, WHITE, DEEP)[t]; tk = (OAKL, PINK, WHITE, GOLD)[t]
    m.box((w - .2, d - .5, .6), (0, .1, 0), bevel=.05, **(NUT, ROSE, GOLD, GOLD)[t]); m.box((w, d, 2.5), (0, 0, .5), bevel=0, **b); hole = sh(rr(2.7, 1.9, .5, 4, -.95), -2.6, -.2); holed(m, rect(-w / 2, w / 2, -d / 2, d / 2), ins(hole, -.12), h - 3.0, (0, 0, 3.0), (0, 0, 0), bevel=0, **flatk(b)); holed(m, rect(-w / 2 - .05, w / 2 + .05, -d / 2 - .15, d / 2 + .15), hole, .4, (0, 0, h), (0, 0, 0), bevel=.1, **tk)
    if t == 3: holed(m, rect(-w / 2 + .2, w / 2 - .2, -d / 2 + .1, d / 2 - .1), ins(hole, -.3), .06, (0, 0, h + .38), (0, 0, 0), bevel=.02, **K("F6E7FF"))
    if t == 0: [fr(m, 0, 2.6, 2.0, x, f, .75, fk, [(0, .5)]) for x in (-4.4, -1.5, 1.5, 4.4)]; [fr(m, 0, 2.6, .8, x, f, 2.95, fk, [(0, 0)]) for x in (-4.4, 4.4)]; fr(m, 0, 5.6, .8, 0, f, 2.95, fk)
    elif t == 1: [up(m, sh(rr(3.3, 2.9, 1.0, 5), x), .2, (0, f, .75), bevel=.07, **fk) or pawp(m, .5, (x, f - .2, 2.2), h=.12, **PINK) for x in (-3.9, 0, 3.9)]; scall(m, -w / 2 + .1, w / 2 - .1, 4.0, f + .1, PINK, WHITE, .5)
    elif t == 2: [up(m, sh(archline(2.4, 0, 1.7, 7), x), .2, (0, f, .8), bevel=.06, **fk) or rim(m, sh(ins(archline(2.4, 0, 1.7, 7), .2), x), .12, .08, (0, f - .18, .8), bevel=.02, **GOLD) or m.ball(.2, (x, f - .32, 2.2), sub=1, **GOLD) for x in (-4.4, -1.47, 1.47, 4.4)]
    else: [fr(m, 3, 2.6, 3.0, x, f, .7, fk, [(0, 0)]) for x in (-4.4, -1.47, 1.47, 4.4)]
    sk = (SIL, WHITE, GOLD, GOLD)[t]; z = h + .4; basin(m, hole, z, 1.0, (SIL, WHITE, WHITE, GOLD)[t]); rim(m, ins(hole, -.16), .2, .07, (0, 0, z - .02), (0, 0, 0), bevel=.03, **sk); tap(m, -2.6, 1.2, z, (SIL, ROSE, GOLD, GOLD)[t]); spot(m, "Spout", (-2.6, .35, z + .8)); spot(m, "Basin", (-2.6, -.2, z - .95))
    if t == 3: up(m, [(w / 2, 0), (w / 2, 1.6), (2, 2.0), (0, 2.8), (-2, 2.0), (-w / 2, 1.6), (-w / 2, 0)], .3, (0, d / 2, h + .3), bevel=.08, **VIOL); pawp(m, .7, (0, d / 2 - .3, h + 1.7), h=.12, **GOLD)
    if t == 1: up(m, [(w / 2, 0)] + [(a, .9 + .45 * abs(math.sin(a * 1.06))) for a in np.linspace(w / 2, -w / 2, 34)] + [(-w / 2, 0)], .25, (0, d / 2, h + .3), bevel=.06, **BLUSH)
    return top(m, h + (.44 if t == 3 else .4), 3.15, 1.35, 2.4, -.1)
def stove(t):
    m = M_("Stove", t); w = d = 3.8; h = 4.0; f = -d / 2; b = (WHITE, PINK, WHITE, DEEP)[t]; mk = (SIL, ROSE, GOLD, GOLD)[t]; z0, z1 = .75, 2.95
    m.box((w - .3, d - .4, .5), (0, .1, 0), bevel=.05, **(GREY, ROSE, GOLD, GOLD)[t]); o = rect(-w / 2, w / 2, .4, h + .05); hole = sh(rr(2.7, z1 - z0 - .25, .3, 3), 0, z0 + .1); holed(m, o, hole, d - .5, (0, d / 2 - .4, 0), bevel=.1, **b); m.box((w, .5, h - .35), (0, d / 2 - .25, .4), bevel=.1, **b); up(m, ins(hole, -.05), .05, (0, d / 2 - .42, 0), bevel=0, **DARK); m.box((w + .1, d + .1, .3), (0, 0, h), bevel=.1, **(K("5C6B94"), CREAM, GOLD, GOLD)[t])
    [m.tube([(-1.32, y, 1.55), (1.32, y, 1.55)], .045, 5, **SIL) for y in (-1.3, -.9, -.5, -.1, .3, .7)]; m.lathe([(.7, 0), (.85, .3), (.8, .3), (0, .3)], (0, -.5, 1.6), n=16, **SIL); m.lathe([(.78, .26), (.7, .42), (.4, .52), (0, .55)], (0, -.5, 1.6), n=16, **K("EBB26A")); [m.box((.1, 1.3, .06), (x, -.5, 2.06), bevel=0, **K("D8944E")) for x in (-.3, 0, .3)]
    glow(m); [m.tube([(-1.2, y, 2.66), (1.2, y, 2.66)], .06, 6, col="FF9A5A", hi="FFC98A", lo="FF7A4A") for y in (-.9, -.2, .5)]; m.on("Main")
    m.on("Door", thin=True); oo = sh(rr(3.2, z1 - z0, .4, 4), 0, z0 - .02) if t != 2 else sh(archline(3.2, 0, .95, 8), 0, z0 - .02); oh = ins(oo, .5); holed(m, oo, oh, .22, (0, f + .06, 0), bevel=.07, **(SKYB, BLUSH, LILA, VIOL)[t]); rim(m, ins(oo, .42), .12, .06, (0, f - .13, 0), bevel=.02, **mk); m.tube([(-1.15, f - .1, z1 - .16), (-1.15, f - .4, z1 - .13), (1.15, f - .4, z1 - .13), (1.15, f - .1, z1 - .16)], .11, 7, **mk); m.on("Main"); move(m, "Door", (0, f + .1, z0), (1, 0, 0), 82)
    [knob(m, t, x, f - .0, 3.5, .2) for x in (-1.2, -.4, .4, 1.2)]
    for x in (-.88, .88):
        for y in (-.85, .85): m.lathe([(.68, 0), (.68, .08), (.6, .1), (.58, .03), (0, .03)], (x, y, h + .28), n=16, **(INK, ROSE, LILA, DEEP)[t]); [m.lathe([(r, 0), (r, .1), (r - .09, .1), (r - .09, 0)], (x, y, h + .3), n=16, **DARK) for r in (.5, .32)]; [m.box((1.16, .08, .1), (x, y, h + .32), (0, 0, a), bevel=0, **(SIL, WHITE, GOLD, GOLD)[t]) for a in (PI / 4, -PI / 4)]
    if t == 0: up(m, rr(w, 1.5, .3), .35, (0, d / 2, h + .2), bevel=.1, **WHITE); up(m, oval(.45, .45, 14), .1, (0, d / 2 - .35, h + 1.0), bevel=.03, **BUT); m.tube([(0, d / 2 - .47, h + 1.0), (.0, d / 2 - .47, h + 1.3)], .04, 4, **INK); m.tube([(0, d / 2 - .47, h + 1.0), (.2, d / 2 - .47, h + .92)], .04, 4, **INK)
    if t == 1: up(m, rr(w, 1.6, .7, 4), .4, (0, d / 2, h + .2), bevel=.12, **PINK); ears2(m, w, h + 1.65, d / 2 - .2, 1.0, PINK, spread=.32, d=.4); face(m, d / 2 - .42, h + 1.15, .7)
    if t == 2: up(m, shellout(w, 2.2, 7), .35, (0, d / 2, h + .2), bevel=.1, **LILA)
    if t == 3: up(m, archout(w, 2.2, 9, .4), .35, (0, d / 2, h + .2), bevel=.1, **VIOL); crown(m, (0, d / 2 - .2, h + 2.3), .5)
    pk = (REDK, WHITE, PINK, GOLD)[t]; m.lathe([(.6, 0), (.66, .1), (.68, .7), (.62, .76), (.6, .7), (0, .7)], (.88, .8, h + .42), n=16, **pk); [m.tube([(.88 + q * .64, .6, h + .95), (.88 + q * .86, .65, h + 1.0), (.88 + q * .86, .95, h + 1.0), (.88 + q * .64, 1.0, h + .95)], .07, 6, **(NUT, ROSE, GOLD, VIOL)[t]) for q in (-1, 1)]; m.lathe([(.64, .74), (.4, .96), (.1, 1.0), (.14, 1.14), (0, 1.2)], (.88, .8, h + .42), n=16, **pk); spot(m, "Pan", (-.88, -.85, h + .42)); return m
# ---- bathroom ----
def toilet(t):
    m = M_("Toilet", t); b = (WHITE, PINK, WHITE, VIOL)[t]; s = (K("BFE0FA"), BLUSH, LILA, GOLD)[t]; mk = (SIL, ROSE, GOLD, GOLD)[t]; y0, sy = -.7, 1.18
    m.lathe([(.98, 0), (1.02, .18), (.72, .85), (1.05, 1.7), (1.28, 2.2), (1.3, 2.42), (.92, 2.42), (.86, 2.1), (.5, 1.6), (0, 1.5)], (0, y0, 0), n=22, sy=sy, **b); m.lathe([(.74, 0), (0, .01)], (0, y0, 1.88), n=18, sy=sy, **WAT); m.lathe([(.9, 0), (1.32, 0), (1.34, .1), (1.26, .2), (.98, .2), (.9, .1), (.9, 0)], (0, y0, 2.42), n=24, sy=sy, **s)
    m.box((1.5, 1.7, 2.4), (0, .95, 0), bevel=.16, **b); [m.cyl(.13, .3, (q * .55, .62, 2.35), n=8, bevel=.03, **mk) for q in (-1, 1)]; ty = 1.43
    if t == 2: up(m, shellout(3.4, 4.0, 6), .68, (0, 1.82, 2.0), bevel=.2, **LILA); m.ball(.3, (0, 1.48, 6.0), sub=2, **GOLD)
    else: H = 3.0 if t < 3 else 3.6; ty = 1.53; m.box((2.8, .8, H), (0, ty, 2.3), bevel=.16, **b); m.box((3.1, .95, .4), (0, ty, 2.2 + H), bevel=.14, **s); ly = ty - .4; lz = 2.3 + H - .55
    if t != 2: m.tube([(-1.36, ty, lz), (-1.56, ty, lz), (-1.58, ty - .1, lz), (-1.56, ty - .5, lz - .1)], [.12, .12, .08, .1], 7, **mk)      # the handle to flush, at its side: the lid opens in front of it
    if t == 0: m.cyl(.34, .1, (0, ty, 5.58), n=14, bevel=.03, **SIL)
    if t == 1: ears2(m, 3.0, 5.5, ty, 1.1, PINK, spread=.33, d=.6); face(m, ly - .02, 4.0, .75, x=.35)
    if t == 3: crown(m, (0, ty, 6.2), .55); pawp(m, .6, (.35, ly, 4.1), h=.14, **GOLD)
    m.on("Lid", thin=True); lay(m, sh(oval(1.3, 1.3 * sy, 24), 0, y0), .2, (0, 0, 2.64), bevel=.08, **s)
    if t in (1, 3): m.paw(.7, (0, y0, 2.83), h=.06, **(PINK if t == 1 else VIOL))
    elif t == 0: block(m, heart(.45), .06, (0, y0, 2.83), (0, 0, 0), bevel=.02, **WHITE)
    else: m.lathe([(.8, 0), (.86, .05), (.74, .05)], (0, y0, 2.83), n=22, sy=sy, **GOLD)
    m.on("Main"); move(m, "Lid", (0, .72, 2.72), (1, 0, 0), -91); spot(m, "Seat", (0, y0, 2.62)); spot(m, "Lid", (0, y0, 2.86)); return m
def sink(t):
    m = M_("Sink", t); w, d = 4.4, 2.8; k = (SIL, ROSE, GOLD, GOLD)[t]; z = 3.85; hole = sh(oval(1.35, .82, 24), 0, -.3); bk = (WHITE, WHITE, WHITE, K("F6E7FF"))[t]
    if t == 0: m.lathe([(.9, 0), (.95, .2), (.5, .6), (.5, 2.3), (1.0, 2.95)], (0, .1, 0), n=14, **WHITE); o = rr(w - .2, d, .9, 5, -d / 2); lay(m, ins(o, .25), .3, (0, 0, 2.7), bevel=.12, **WHITE); holed(m, o, hole, .9, (0, 0, 2.95), (0, 0, 0), bevel=.16, **WHITE); fz = 5.4; up(m, rr(3.4, 4.2, .4), .3, (0, d / 2, fz), bevel=.1, **OAK); up(m, rr(2.8, 3.6, .3), .06, (0, d / 2 - .28, 5.7), bevel=0, **MIR)
    elif t == 1: m.box((w, d - .1, 2.6), (0, 0, .3), bevel=.2, **CREAM); holed(m, rect(-w / 2, w / 2, -d / 2 + .05, d / 2 - .05), ins(hole, -.12), .8, (0, 0, 2.7), (0, 0, 0), bevel=0, **flatk(CREAM)); [up(m, sh(rr(1.7, 2.3, .7, 4), q * 1.0), .2, (0, -d / 2 + .05, .6), bevel=.06, **BLUSH) or knob(m, 1, q * .5, -d / 2 - .15, 1.8) for q in (-1, 1)]; holed(m, rr(w + .1, d, .8, 5, -d / 2), hole, .45, (0, 0, 3.4), (0, 0, 0), bevel=.14, **PINK); up(m, rr(3.8, 3.8, 1.6, 6), .35, (0, d / 2, 5.4), bevel=.1, **PINK); ears2(m, 3.8, 8.75, d / 2 - .18, 1.3, PINK, spread=.33, d=.35); up(m, rr(3.1, 3.1, 1.3, 6), .06, (0, d / 2 - .33, 5.75), bevel=0, **MIR)
    elif t == 2: legs(m, 2, w - 1, d - .9, 2.8, .28); o = [(a * 2.3, b_ * 1.4) for a, b_ in flowerout(1, 8, .1)]; lay(m, ins(o, .2), .3, (0, 0, 2.6), bevel=.1, **GOLD); holed(m, o, hole, 1.0, (0, 0, 2.85), (0, 0, 0), bevel=.14, **WHITE); up(m, shellout(4.2, 4.6, 7), .3, (0, d / 2, 5.2), bevel=.1, **GOLD); up(m, shellout(3.4, 3.8, 7), .06, (0, d / 2 - .28, 5.6), bevel=0, **MIR)
    else: m.box((w, d, 2.5), (0, 0, .2), bevel=.1, **DEEP); holed(m, rect(-w / 2, w / 2, -d / 2, d / 2), ins(hole, -.12), .9, (0, 0, 2.6), (0, 0, 0), bevel=0, **flatk(DEEP)); [fr(m, 3, 1.8, 2.4, q * 1.05, -d / 2, .5, VIOL, [(-q * .5, 0)]) for q in (-1, 1)]; holed(m, rect(-w / 2 - .15, w / 2 + .15, -d / 2 - .1, d / 2 + .1), hole, .45, (0, 0, 3.4), (0, 0, 0), bevel=.1, **GOLD); up(m, archout(4.0, 5.0, 11, .6), .35, (0, d / 2, 5.2), bevel=.1, **GOLD); up(m, archout(3.2, 4.2, 11, .6), .06, (0, d / 2 - .33, 5.55), bevel=0, **MIR); crown(m, (0, d / 2 - .2, 10.0), .55)
    basin(m, hole, z, .76, bk); rim(m, ins(hole, -.12), .16, .06, (0, 0, z - .02), (0, 0, 0), bevel=.02, **k); tap(m, 0, .9, z, k, .85); spot(m, "Spout", (0, .18, z + .7)); spot(m, "Basin", (0, -.3, z - .72)); m.box((.26, .26, 1.6), (0, d / 2 - .15, z), bevel=.05, **(OAK, PINK, GOLD, GOLD)[t]); [m.lathe([(.2, 0), (.24, .5), (.2, .5), (0, .3)], (1.55, .75, z), n=10, **BLUSH)]; [m.tube([(1.55, .75, z + .3), (1.55 + a, .75, z + .95)], .04, 5, **q) or m.box((.1, .13, .24), (1.55 + a, .75, z + .9), bevel=.03, **WHITE) for a, q in ((-.14, CORAL), (.14, BLUE))]; m.lathe([(.2, 0), (.22, .45), (.08, .55), (.07, .7)], (-1.6, .75, z), n=10, **AQUA); m.tube([(-1.6, .75, z + .72), (-1.6, .5, z + .74)], .05, 5, **WHITE); return m
def washer():
    m = N("Washer"); f = -1.9; o = rect(-2.1, 2.1, .2, 4.8); hole = sh(oval(1.3, 1.3, 24), 0, 2.2); holed(m, o, hole, 3.3, (0, 1.4, 0), bevel=.16, **WHITE); m.box((4.2, .55, 4.6), (0, 1.62, .2), bevel=.14, **WHITE); m.box((3.6, 3.2, .3), (0, 0, 0), bevel=0, **GREY); m.on("Drum", thin=True)
    with moved(m, mat((0, 0, 2.2))): strip(m, oval(1.3, 1.3, 24), oval(1.22, 1.22, 24), 2.4, (0, 1.25, 0), FRONT, bevel=0, closed=True, **SIL); up(m, oval(1.24, 1.24, 20), .1, (0, 1.3, 0), bevel=0, **SIL); [m.box((.22, 2.1, .3), (1.05 * math.cos(a), .1, 1.05 * math.sin(a) - .15), bevel=.05, **SKYB) for a in (PI / 2, PI * 7 / 6, -PI / 6)]; [soft(m, s_, p, (.3 * i, .5, .4 * i), e=.7, nu=10, nv=6, **k) for i, (s_, p, k) in enumerate((((1.1, 1.0, .6), (-.35, -.3, -1.0), ROSE), ((1.0, .9, .6), (.5, .0, -.95), BUT), ((.8, 1.0, .5), (.05, .5, -.75), BLUE)))]
    m.on("Main"); move(m, "Drum", (0, 0, 2.2), (0, 1, 0), 360, "Spin"); m.on("Door", thin=True); rim(m, sh(oval(1.62, 1.62, 26), 0, 2.2), .38, .26, (0, f + .06, 0), bevel=.09, **SKYB); m.box((.2, .16, .7), (-1.36, f - .22, 1.85), bevel=.05, **WHITE); m.on("Main"); move(m, "Door", (1.62, f, 2.2), (0, 0, 1), 110)
    up(m, rr(3.8, .62, .25), .1, (0, f + .02, 4.02), bevel=.04, **SKYB); m.cyl(.24, .14, (1.3, f - .06, 4.33), FRONT, n=14, bevel=.04, **WHITE); m.box((.06, .05, .2), (1.3, f - .22, 4.36), bevel=0, **ROSE); [m.cyl(.13, .1, (x, f - .06, 4.33), FRONT, n=10, bevel=.03, **k) for x, k in ((-1.5, CORAL), (-1.1, BUT), (-.7, MINTK))]; glo(m, up, m, rr(.9, .3, .1), .04, (.2, f - .06, 4.18), bevel=0, col="9FF0E0", hi="D8FFF6", lo="7FD8D0"); ears2(m, 3.8, 4.75, 1.0, 1.0, SKYB, spread=.35, d=.5); return top(m, 4.8, 1.8, 1.0, 0, -.7)
# ---- cats ----
def bowls(t):
    m = M_("Bowls", t); KIB = K("B9754A"); r_ = random.Random(5)
    def bowl(x, r, k, water_, z=0):
        m.lathe([(r * .75, 0), (r * 1.0, .1), (r * .88, .78), (r * .8, .84), (r * .72, .78), (r * .62, .4), (0, .36)], (x, 0, z), n=20, **k)
        if water_: m.lathe([(r * .7, .66), (0, .68)], (x, 0, z), n=18, **WAT); m.lathe([(r * .4, .69), (r * .44, .7), (r * .36, .7)], (x, 0, z), n=16, **WHITE)
        else:
            m.lathe([(r * .7, .6), (r * .45, .78), (0, .86)], (x, 0, z), n=14, **KIB)
            for i in range(15): a = i * 2.4; q = r * .6 * math.sqrt((i + .5) / 15); (m.ball((.13, .13, .08), (x + q * math.cos(a), q * math.sin(a), z + .9 - .22 * (q / r) ** 2), (r_.uniform(-.4, .4), r_.uniform(-.4, .4), 0), sub=1, **(K("D99A5E") if i % 3 else K("C96A5A"))))
    if t == 0: m.box((4.6, 2.4, .3), (0, 0, 0), bevel=.1, **OAKL); bowl(-1.15, 1.0, BLUE, 0, .28); bowl(1.15, 1.0, CORAL, 1, .28)
    elif t == 1: lay(m, [(a, b * .62) for a, b in rr(5.0, 4.4, 1.7, 6, -2.2)], .3, (0, 0, 0), bevel=.1, **BLUSH); bowl(-1.15, 1.05, PINK, 0, .28); bowl(1.15, 1.05, PINK, 1, .28); [ear(m, (x + q * .55, .75, .95), .6, .65, .35, (0, q * .2, 0), inner="blossom", **PINK) for x in (-1.15, 1.15) for q in (-1, 1)]
    elif t == 2: m.box((4.8, 2.2, 1.0), (0, .1, .5), bevel=.2, **WHITE); legs(m, 2, 3.8, 1.4, .6, .2); bowl(-1.15, .95, GOLD, 0, 1.45); bowl(1.15, .95, GOLD, 1, 1.45); up(m, shellout(2.6, 1.8, 7), .25, (0, 1.2, 1.4), bevel=.07, **LILA); fish(m, (-.1, .85, 2.3), .4, GOLD)
    else: m.box((5.0, 2.8, .7), (0, 0, 0), bevel=.16, **VIOL); m.box((4.6, 2.4, .14), (0, 0, .66), bevel=.04, **GOLD); bowl(-1.2, 1.0, GOLD, 0, .78); bowl(1.2, 1.0, GOLD, 1, .78); m.cyl(.24, 2.2, (0, .95, .7), n=8, **GOLD); crown(m, (0, .95, 2.8), .45); [pawp(m, .3, (x, -1.42, .36), h=.1, **GOLD) for x in (-1.5, 0, 1.5)]
    z = (.28, .28, 1.45, .78)[t]; x = 1.15 if t < 3 else 1.2; spot(m, "Food", (-x, 0, z + .8)); spot(m, "Water", (x, 0, z + .66)); return m
def cathouse():
    m = N("CatHouse"); m.box((5.0, 4.4, .5), (0, 0, 0), bevel=.16, **OAK); hole = sh(archline(2.3, 0, 1.35, 9), 0, .75); holed(m, rect(-2.2, 2.2, .45, 3.65), hole, .3, (0, -1.6, 0), bevel=.03, **BLUE); [m.box((.3, 3.5, 3.2), (q * 2.05, .15, .45), bevel=.05, **BLUE) for q in (-1, 1)]; m.box((4.3, .3, 3.2), (0, 1.75, .45), bevel=.05, **BLUE); rim(m, ins(hole, -.28), .32, .24, (0, -1.86, 0), **CREAM); soft(m, (3.6, 3.1, .6), (0, .1, .4), e=.55, **BLUSH)
    [m.box((3.6, 5.0, .4), (q * 1.3, 0, 4.35), (0, q * .62, 0), bevel=.14, **ROSE) for q in (-1, 1)]; [up(m, [(2.1, 0), (0, 1.55), (-2.1, 0)], .3, (0, y, 3.55), bevel=.03, **BLUE) for y in (-1.63, 1.87)]; m.box((.6, 5.1, .5), (0, 0, 5.0), bevel=.14, **PINK); pawp(m, .45, (0, -1.88, 4.1), h=.14, **CREAM); ears2(m, 3.0, 4.6, -1.2, 1.2, ROSE, spread=.42, d=.5); spot(m, "In", (0, .1, .95)); return m
_tree = cattree
def cattree(t):
    if t != 1: return _tree(t)
    m = M_("CatTree", 1); m.box((5.4, 3.8, .5), (0, 0, 0), bevel=.18, **PINK); rope(m, .42, 4.4, (-1.5, .2, .5)); rope(m, .42, 4.4, (1.5, .2, .5)); m.box((5.2, 3.4, .4), (0, 0, 4.8), bevel=.14, **BLUSH)
    o = sh(rr(3.6, 3.4, 1.0, 5), -.6, 5.1); hole = sh(oval(1.12, 1.15, 20), -.6, 6.72); rim(m, o, .3, 2.75, (0, 1.4, 0), bevel=.05, **CREAM); up(m, o, .3, (0, 1.5, 0), bevel=.12, **CREAM); holed(m, o, hole, .3, (0, -1.25, 0), bevel=.1, **CREAM); rim(m, ins(hole, -.2), .24, .2, (0, -1.5, 0), **PINK); soft(m, (2.7, 2.4, .45), (-.6, .1, 5.35), e=.55, **BLUSH)
    with moved(m, mat((-.6, 0, 0))): ears2(m, 3.6, 8.3, 0, 1.6, PINK, spread=.33, d=.9)
    rope(m, .3, 2.0, (1.9, .6, 5.2)); m.cyl(1.05, .35, (1.8, .4, 7.2), n=16, bevel=.1, smooth=False, **PINK); m.tube([(1.7, -1.4, 4.9), (1.7, -1.4, 3.4)], .05, 4, **CREAM); m.ball(.4, (1.7, -1.4, 3.1), sub=2, **BLUE); soft(m, (2.2, 2.0, .9), (0, -.3, .4), e=.7, **CREAM); spot(m, "In", (-.6, .1, 5.75)); return m
# ---- living things and music ----
def aquarium():
    m = N("Aquarium"); m.box((8.0, 3.4, 3.0), (0, 0, .4), bevel=.22, **WHITE); legs(m, 2, 6.8, 2.4, .5, .28); [fr(m, 2, 2.3, 2.2, x, -1.7, .8, SKYB, [(0, 0)]) for x in (-2.55, 0, 2.55)]; m.box((8.2, 3.6, .4), (0, 0, 3.4), bevel=.12, **GOLD); m.box((8.0, 3.4, .4), (0, 0, 7.9), bevel=.14, **BLUE); ears2(m, 7.4, 8.2, 0, 1.4, BLUE, spread=.38, d=.8); [m.box((.22, .22, 4.2), (x, y, 3.75), bevel=.04, **GOLD) for x in (-3.86, 3.86) for y in (-1.56, 1.56)]
    m.box((7.5, 2.9, .5), (0, 0, 3.75), bevel=.1, **SAND); [m.ball((r * 1.2, r, r * .7), (x, y, 4.25), sub=1, **k) for x, y, r, k in ((-1.9, -.9, .3, GREY), (-1.4, -1.0, .2, LILA), (1.2, -1.0, .24, GREY), (3.1, -.9, .32, BLUSH))]
    for x, y, h, k in ((-3.0, .5, 2.8, MINTK), (-2.6, .2, 2.0, GREEN), (-3.3, .1, 1.6, GREEN), (2.9, .6, 2.5, MINTK), (3.3, .2, 1.7, GREEN)): m.tube([(x, y, 4.1), (x + .22, y, 4.1 + h * .35), (x - .12, y, 4.1 + h * .7), (x + .1, y, 4.1 + h)], [.2, .19, .14, .04], 6, **k)
    [m.tube([(2.0, .4, 4.1), (2.0 + a, .4 + b, 4.8), (2.0 + a * 1.5, .4 + b, 5.4)], [.2, .16, .13], 6, **CORAL) for a, b in ((-.5, 0), (0, .2), (.5, -.1))]; m.box((2.4, 1.0, 1.3), (-.6, .7, 4.2), bevel=.14, **LILA); [m.box((.7, 1.1, 1.9), (-.6 + q * 1.05, .7, 4.2), bevel=.1, **LILA) or cone(m, .52, .8, (-.6 + q * 1.05, .7, 6.05), 8, **ROSE) for q in (-1, 1)]; up(m, archline(.8, 0, .4, 7), .08, (-.6, .22, 4.2), bevel=0, **DEEP)
    for i, (p, s, k, a) in enumerate((((-1.6, -.5, 6.6), .55, CORAL, 0), ((1.4, -.1, 7.1), .45, BUT, PI), ((.3, -.8, 5.6), .4, PINK, 0))): m.on("Fish%d" % (i + 1), thin=True); fish(m, p, s, k, a, CREAM); m.on("Main"); move(m, "Fish%d" % (i + 1), p, (0, 0, 1), 3.0 if a else -3.0, "Swim")
    m.on("Water", transparency=.55, ao=False); m.box((7.7, 3.1, 4.2), (0, 0, 3.78), bevel=.1, col="A9E6FA", hi="E4FAFF", lo="7FCBF0"); return m.on("Main")
def fishbowl():
    m = N("FishBowl"); m.lathe([(.5, 0), (.55, .06), (0, .1)], n=14, **SAND); m.ball((.8, .8, .3), (0, 0, .28), sub=2, **SAND); m.tube([(.45, .2, .35), (.55, .2, .8), (.42, .2, 1.2)], [.08, .07, .03], 5, **GREEN); m.tube([(-.4, .35, .35), (-.45, .35, 1.0)], [.07, .03], 5, **MINTK); m.ball((.2, .16, .13), (-.3, -.35, .55), sub=1, **LILA); m.on("Fish1", thin=True); fish(m, (0, -.05, 1.0), .36, K("FFA04E"), 0, CREAM); m.on("Main"); move(m, "Fish1", (0, -.05, 1.0), (0, 0, 1), .35, "Round")
    m.on("Water", transparency=.5, ao=False); m.lathe([(.55, 0), (.95, .4), (1.02, .9), (.8, 1.5), (0, 1.5)], (0, 0, .04), n=18, col="9FE3FA", hi="E4FAFF", lo="7FCBF0"); m.on("Main"); m.lathe([(.78, 1.52), (.86, 1.58), (.82, 1.68), (.72, 1.62)], n=18, **WHITE); return note(m, Small=True)
def recordplayer():
    m = N("RecordPlayer"); m.box((2.4, 2.0, .6), (0, 0, .08), bevel=.14, **K("E8A070")); [m.ball(.12, (x, y, .08), sub=1, **NUT) for x in (-.95, .95) for y in (-.75, .75)]; m.cyl(.9, .06, (-.2, 0, .66), n=22, bevel=.02, smooth=False, **CREAM); m.on("Disc", thin=True); m.cyl(.84, .07, (-.2, 0, .73), n=24, bevel=.02, smooth=False, **INK); [m.lathe([(r, 0), (r - .05, .015)], (-.2, 0, .8), n=24, smooth=False, **DARK) for r in (.7, .55)]; m.cyl(.3, .03, (-.2, 0, .79), n=14, bevel=0, **PINK); m.box((.12, .3, .03), (-.2, .12, .815), bevel=0, **WHITE); m.on("Main"); move(m, "Disc", (-.2, 0, .73), (0, 0, 1), 200, "Spin")
    m.cyl(.16, .3, (.95, .6, .66), n=10, bevel=.03, **GOLD); m.tube([(.95, .6, .98), (.85, .1, 1.0), (.4, -.25, .9)], .06, 5, **GOLD); m.box((.14, .22, .12), (.36, -.3, .82), bevel=.02, **INK); [m.ball(.11, (.95, y, .7), sub=1, **k) for y, k in ((-.7, CORAL), (-.4, CREAM))]; return note(m, Small=True)
def musicbox():
    m = N("MusicBox"); m.box((1.5, 1.1, .7), (0, 0, 0), bevel=.1, **LILA); m.box((1.5, .12, 1.0), (0, .55, .66), (-.2, 0, 0), bevel=.05, **LILA); m.box((1.2, .05, .75), (0, .46, .75), (-.2, 0, 0), bevel=0, **MIR); m.box((1.2, .8, .05), (0, 0, .68), bevel=0, **REDK); m.on("Disc", thin=True); m.cyl(.3, .06, (0, -.05, .72), n=14, bevel=.02, **GOLD); kitty(m, (0, -.05, .77), .3, WHITE); m.on("Main"); move(m, "Disc", (0, -.05, .75), (0, 0, 1), 90, "Spin"); m.tube([(.75, 0, .35), (1.0, 0, .35), (1.0, 0, .6)], .06, 5, **GOLD); m.ball(.1, (.96, 0, .66), sub=1, **ROSE); up(m, heart(.2), .06, (0, -.54, .38), bevel=.02, **GOLD); return note(m, Small=True)
def piano():
    m = N("Piano"); o = [(4.0, -1.6), (4.0, 1.0), (3.4, 2.4), (2.0, 3.0), (.6, 2.6), (-.6, 1.8), (-2.0, 1.6), (-3.4, 1.2), (-4.0, .4), (-4.0, -1.6)]; o = [(a, b + .4) for a, b in o]
    lay(m, o, 1.3, (0, 0, 3.1), bevel=.18, **PINK); lay(m, ins(o, .25), .12, (0, 0, 4.36), bevel=.04, **BLUSH); m.box((8.0, 1.5, .5), (0, -1.75, 3.1), bevel=.12, **ROSE); [m.box((.54, 1.64, .75), (q * 3.76, -1.75, 3.3), bevel=.12, **PINK) for q in (-1, 1)]; m.box((7.0, .14, .5), (0, -1.12, 3.6), bevel=.03, **REDK); n = 14; kw = 6.9 / n
    [m.box((kw * .93, 1.15, .18), (-3.45 + kw * (i + .5), -1.8, 3.56), bevel=.03, **WHITE) for i in range(n)]; [m.box((.24, .66, .16), (-3.45 + kw * (i + 1), -1.5, 3.72), bevel=.03, **INK) for i in range(n - 1) if i % 7 not in (2, 6)]
    for x, y in ((-3.2, -.8), (3.2, -.8), (2.0, 2.4)): m.lathe([(.4, 0), (.45, .3), (.25, .6), (.35, 2.4), (.5, 3.15)], (x, y, 0), n=10, **GOLD)
    m.box((.9, .3, 2.7), (0, -.6, .5), bevel=.08, **ROSE); [m.box((.2, .7, .1), (x, -.95, .3), bevel=.03, **GOLD) for x in (-.3, 0, .3)]
    m.box((3.4, .16, 1.5), (0, -.5, 4.5), (-.25, 0, 0), bevel=.05, **ROSE); [m.box((1.25, .05, 1.2), (q * .66, -.62, 4.6), (-.25, 0, 0), bevel=0, **WHITE) for q in (-1, 1)]; [m.box((.95, .03, .05), (q * .66, -.66 + .08 * i, 4.9 + .28 * i), (-.25, 0, 0), bevel=0, **LILA) for q in (-1, 1) for i in range(3)]; ears2(m, 6.4, 4.3, 1.6, 1.4, PINK, spread=.4, d=.8)
    m.lathe([(.9, 0), (.95, .2), (.3, .5), (.3, 1.6), (.9, 1.9)], (0, -3.9, 0), n=14, **GOLD); soft(m, (2.4, 1.9, .7), (0, -3.9, 1.8), e=.6, **ROSE); spot(m, "Seat", (0, -3.8, 2.5)); return top(m, 4.5, 2.6, .8, 0, .9)
_clock = clock
def clock():      # the pendulum swings
    m = N("CatClock"); m.box((3.0, 2.2, 1.2), (0, 0, 0), bevel=.18, **OAK); holed(m, rect(-1.1, 1.1, 1.1, 6.1), sh(rr(1.4, 3.7, .7, 5), 0, 1.75), 1.4, (0, .55, 0), bevel=.06, **OAKL); m.box((2.2, .32, 5.0), (0, .7, 1.1), bevel=.04, **OAKL); m.box((1.7, .06, 4.2), (0, .5, 1.5), bevel=0, **K("6E4A4E")); rim(m, sh(rr(1.7, 4.0, .8, 5), 0, 1.6), .18, .16, (0, -.82, 0), **GOLD); m.on("Swing", thin=True); m.tube([(0, -.2, 5.3), (0, -.2, 2.9)], .06, 5, **GOLD); up(m, sh(oval(.44, .44, 16), 0, 2.75), .16, (0, -.12, 0), bevel=.05, **GOLD); pawp(m, .24, (0, -.28, 2.75), h=.05, **CREAM); m.on("Main"); move(m, "Swing", (0, -.2, 5.4), (0, 1, 0), 9, "Swing")
    m.box((3.2, 2.3, 3.2), (0, 0, 6.0), bevel=.3, **OAK); ears2(m, 3.2, 9.1, 0, 1.3, OAK, spread=.33, d=.9); up(m, oval(1.25, 1.25, 22), .16, (0, -1.15, 7.6), bevel=.05, **CREAM); rim(m, oval(1.42, 1.42, 22), .22, .28, (0, -1.14, 7.6), **GOLD); m.tube([(0, -1.36, 7.6), (0, -1.36, 8.4)], .07, 5, **INK); m.tube([(0, -1.36, 7.6), (.5, -1.36, 7.3)], .08, 5, **INK); [m.ball(.08, (.95 * math.sin(a), -1.3, 7.6 + .95 * math.cos(a)), sub=1, **ROSE) for a in np.linspace(0, 2 * PI, 13)[:-1]]; return m
# ---- for the hand: the middle of the grip is the zero point ----
FD = {}
def food(f): FD["Food" + f.__name__[2:]] = lambda: f(N("Food" + f.__name__[2:])); return f
@food
def h_Cookie(m): m.cyl(.5, .16, (0, .08, .3), FRONT, n=16, bevel=.06, **K("E0A468")); [m.ball(.09, (.27 * math.cos(a), -.1, .3 + .27 * math.sin(a)), sub=1, **K("7A4A38")) for a in (0, 1.3, 2.5, 3.8, 5.1)]; m.ball(.09, (0, -.1, .3), sub=1, **K("7A4A38")); return m
@food
def h_Milk(m): m.lathe([(.26, -.4), (.3, -.36), (.36, .5), (.32, .5), (.28, .3), (0, .3)], n=14, **GLASS); m.lathe([(.3, .32), (0, .36)], n=14, **WHITE); m.lathe([(.29, -.3), (.335, .3)], n=14, **WHITE); m.tube([(.1, 0, .3), (.2, 0, .8), (.38, 0, .95)], .045, 6, **CORAL); return m
@food
def h_Apple(m): f_apple(m, 0, 0, -.1, 1.15); return m
@food
def h_Sandwich(m): [m.slab([(.55, -.3), (0, .55), (-.55, -.3)], h, (0, 0, z), bevel=.04, **k) for z, h, k in ((-.05, .16, K("F3C98B")), (.1, .07, K("FFD95A")), (.16, .08, GREEN), (.23, .07, CORAL), (.29, .16, K("F3C98B")))]; return m
@food
def h_Cupcake(m): m.lathe([(.26, -.3), (.38, .12)], n=12, smooth=False, **BUT); m.lathe([(.43, .1), (.45, .22), (.3, .42), (.33, .48), (.16, .68), (0, .8)], n=14, **PINK); m.ball(.12, (0, 0, .84), sub=1, **REDK); return m
@food
def h_Toast(m): up(m, sh(rr(.95, .9, .25), 0, -.15), .17, (0, .085, 0), bevel=.04, **K("DBA264")); up(m, sh(rr(.75, .7, .2), 0, -.05), .05, (0, -.07, 0), bevel=.02, **K("FFE79A")); return m
@food
def h_Pancakes(m): lay(m, oval(.75, .75, 20), .06, (0, 0, -.05), bevel=.02, **SKYB); [m.cyl(.52, .13, (.02 * (i % 2), 0, .01 + .13 * i), n=16, bevel=.05, **K("EDB56E")) for i in range(4)]; m.lathe([(.4, 0), (.3, .04), (0, .05)], (0, 0, .53), n=14, **K("C9793C")); m.box((.2, .2, .1), (0, 0, .57), bevel=.02, **BUT); return m
@food
def h_Cocoa(m): m.lathe([(.3, -.35), (.36, -.3), (.38, .35), (.31, .35), (.29, .2), (0, .2)], n=14, **BLUE); m.lathe([(.3, .22), (0, .24)], n=12, **K("9A5F48")); [m.ball(.1, (x, y, .28), sub=1, **WHITE) for x, y in ((.09, .07), (-.1, .02), (.03, -.12))]; m.tube([(.36, 0, .22), (.62, 0, .18), (.6, 0, -.14), (.36, 0, -.16)], .06, 6, **BLUE); return m
@food
def h_IceCream(m): m.lathe([(.02, -.6), (.3, .12), (0, .12)], n=12, smooth=False, **K("E9B06C")); m.ball(.35, (0, 0, .28), sub=2, **PINK); m.ball(.28, (.03, 0, .68), sub=2, **MINTK); m.ball(.1, (.03, 0, .97), sub=1, **REDK); return m
@food
def h_FishStick(m): fish(m, (0, 0, .5), .45, K("F2B25E")); m.tube([(.05, 0, -.45), (.05, 0, .4)], .05, 5, **OAK); return m
@food
def h_Sponge(m): m.box((.8, .5, .34), (0, 0, -.17), bevel=.1, **BUT); m.box((.82, .52, .12), (0, 0, -.22), bevel=.04, **ROSE); [m.ball(r, p, sub=1, **WHITE) for r, p in ((.13, (-.2, -.05, .2)), (.1, (.05, .1, .2)), (.12, (.22, -.08, .18)))]; return m
@food
def h_Spatula(m): m.tube([(0, 0, -.2), (0, 0, .9)], .06, 6, **OAK); m.box((.5, .08, .5), (0, 0, .85), bevel=.03, **SIL); return m
@food
def h_Wand(m): m.tube([(0, 0, -.2), (0, -.2, 1.0), (0, -.6, 1.9)], [.07, .06, .04], 6, **OAK); m.tube([(0, -.6, 1.9), (0, -.8, 1.3)], .025, 4, **CREAM); [m.ball((.09, .09, .32), (.12 * q, -.82, 1.05), (0, .35 * q, 0), sub=1, **k) for q, k in ((-1, CORAL), (0, BUT), (1, AQUA))]; return m
D4 = dict(Tv=tv, Tub=tub, Fridge=fridge, Counter=counter, Stove=stove, Toilet=toilet, Sink=sink, Bowls=bowls)
MD = {k + n: (lambda f=f, i=i: f(i)) for k, f in D4.items() for i, n in enumerate(("Basic", "Cozy", "Fancy", "Royal"))}
@food
def h_Juice(m): m.lathe([(.26, -.4), (.3, -.36), (.36, .5), (.32, .5), (.28, .3), (0, .3)], n=14, **GLASS); m.lathe([(.3, .3), (0, .34)], n=14, **K("FFB45A")); m.lathe([(.29, -.3), (.335, .3)], n=14, **K("FFA648")); m.tube([(-.1, 0, .3), (-.2, 0, .85), (-.4, 0, .98)], .045, 6, **GREEN); m.cyl(.2, .07, (.33, 0, .5), FRONT, n=12, bevel=.02, **BUT); return m
@food
def h_Smoothie(m): m.lathe([(.2, -.45), (.22, -.38), (.1, -.3), (.28, -.1), (.38, .45), (.33, .45), (0, .4)], n=14, **PINK); m.ball((.34, .34, .2), (0, 0, .45), sub=2, **CREAM); m.ball(.12, (.05, 0, .7), sub=1, **REDK); m.tube([(-.12, 0, .4), (-.24, 0, 1.0)], .045, 6, **AQUA); return m
@food
def h_Donut(m): R = lambda r, k, y: m.tube([(.33 * math.cos(a), y, .3 + .33 * math.sin(a)) for a in np.linspace(0, 2 * PI, 19)], r, 8, **k); R(.19, K("E5AE6C"), .03); R(.185, PINK, -.05); [m.box((.05, .05, .13), (.33 * math.cos(a), -.24, .24 + .33 * math.sin(a)), (0, a * 2, 0), bevel=0, **k) for a, k in zip((.2, 1.0, 1.9, 2.8, 3.6, 4.4, 5.4), (BLUE, CREAM, BUT, MINTK, CREAM, BLUE, BUT))]; return m
@food
def h_Pizza(m): m.slab([(0, -.75), (.5, .4), (-.5, .4)], .1, (0, 0, 0), bevel=.03, **K("F3C064")); m.slab([(0, -.62), (.4, .34), (-.4, .34)], .05, (0, 0, .09), bevel=.01, **K("FFDD7A")); m.tube([(-.52, .42, .07), (0, .47, .07), (.52, .42, .07)], .12, 7, **K("DDA05A")); [m.cyl(.11, .05, (x, y, .13), n=10, bevel=.015, **REDK) for x, y in ((-.15, .18), (.17, .1), (0, -.2))]; m.ball((.09, .05, .03), (.02, .04, .15), sub=1, **GREEN); return m
@food
def h_Egg(m): m.lathe([(.3, -.06), (.72, .02), (.7, .06), (.42, 0), (0, 0)], n=20, **SKYB); up_ = [(.5 * math.cos(a) * (1 + .1 * math.sin(3 * a)), .5 * math.sin(a) * (1 + .1 * math.cos(2 * a))) for a in np.linspace(0, 2 * PI, 19)[:-1]]; lay(m, up_, .07, (0, 0, .02), bevel=.03, **WHITE); m.ball((.19, .19, .13), (.04, 0, .1), sub=2, **K("FFC23C")); return m
# for the cooking show: seen, not eaten
@food
def h_Pan(m): m.lathe([(.44, 0), (.6, .2), (.55, .2), (.42, .05), (0, .05)], n=20, **INK); m.tube([(0, -.52, .15), (0, -.8, .22), (0, -1.45, .26)], [.06, .07, .09], 8, **OAK); return m
@food
def h_Flap(m): m.cyl(.38, .08, (0, 0, 0), n=18, bevel=.03, col="FFFFFF", hi="FFFFFF", lo="E8E0D8"); return m
@food
def h_Fry(m): o = [(.36 * math.cos(a) * (1 + .1 * math.sin(3 * a)), .36 * math.sin(a) * (1 + .1 * math.cos(2 * a))) for a in np.linspace(0, 2 * PI, 19)[:-1]]; lay(m, o, .06, (0, 0, 0), bevel=.025, **WHITE); m.ball((.14, .14, .1), (.03, 0, .06), sub=2, **K("FFC23C")); return m
@food
def h_Plate(m): m.lathe([(.4, 0), (.78, .1), (.76, .14), (.44, .06), (0, .06)], n=22, **SKYB); return m
@food
def h_Bowl(m): m.lathe([(.26, 0), (.3, .06), (.52, .5), (.47, .5), (.42, .36), (0, .36)], n=18, **PINK); m.lathe([(.43, .38), (0, .42)], n=16, col="FFF0C4", hi="FFF6DA", lo="F6E0A8"); return m
@food
def h_Tray(m): m.box((2.1, 1.3, .06), (0, 0, 0), bevel=.02, **SIL); rim(m, rr(2.16, 1.36, .15, 3, -.68), .1, .12, (0, 0, 0), (0, 0, 0), bevel=.03, **SIL); return m
MD.update(CatTreeCozy=lambda: cattree(1), Washer=washer, CatHouse=cathouse, Aquarium=aquarium, FishBowl=fishbowl, RecordPlayer=recordplayer, MusicBox=musicbox, Piano=piano, CatClock=clock, **FD)
def opened(f):
    """for a picture with everything open (OPEN=1): water layers left out"""
    def g():
        m = f(); mv = homekit.META.get(m.name, {}).get("Moves", {}); m.L.pop("Water", None)
        for n, q in mv.items():
            if q["Kind"] == "Turn": M = Matrix.Translation(V(q["At"])) @ Matrix.Rotation(rad(q["Deg"]), 4, V(q["Axis"])) @ Matrix.Translation(-V(q["At"])); m.L[n]["v"] = [tuple(M @ V(p)) for p in m.L[n]["v"]]
        return m
    return g
MK = MD
if os.environ.get("OPEN"): MD = {k: opened(f) for k, f in MD.items() if not k.startswith("Food")}
if __name__ == "__main__": homemain("home_d", MD, cols=8, px=250, views=((28, 24),))
