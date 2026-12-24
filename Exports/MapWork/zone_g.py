# More diversity for the five newest zones (owner request 2026-12-23): rainforest giants and a closed canopy, a mining cave without crystals,
# burnt bare trees, clouds with shapes of their own, moon dust with aliens. Run: blender -b -t 3 --factory-startup -P zone_g.py -- [Names] --sheet
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "zone_f.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nmain(")], "zone_f.py", "exec"))
rr = lambda m, a, b: m.rng.uniform(a, b)
def ball2(m, r, at, n, sub=1, rot=(0, 0, 0)): m.ball(r, at, rot, sub=sub, **KW(n))
def rocks_(m, spec, col): [m.rock((k * 1.25, k, k * .75), (x, y, -.4), (0, 0, x), col=col, cuts=3, seed=int(abs(x * 7 + y * 3)) + i) for i, (x, y, k) in enumerate(spec)]
# ================================================================== JUNGLE
def giant(name, seed, H=62, lean=1.5):
    """a rainforest giant: a mighty stump on tall buttress roots, a long bare trunk and a wide flat crown"""
    m = Model(name, seed); limb(m, spl([(0, 0, -.8, 5.6), (.3, 0, 6, 4.0), (-.4, .1, 18, 3.0), (lean * .4, 0, 34, 2.5), (lean, 0, H * .78, 1.7)], 2), JB, 11, end="point")
    for i in range(7): a = -1.35 + TAU * i / 7 + rr(m, -.12, .12); fin(m, a, 4.4, (21, 15, 19, 14, 20, 15, 18)[i], (3.7, 3.0, 3.5, 2.9, 3.6, 3.1, 3.4)[i], (2.1, 1.7, 2.0, 1.6, 2.1, 1.7, 1.9)[i])
    T = H * .78; B = ((-.5, 15), (.7, 14), (1.9, 15), (3.1, 14), (4.4, 14.5)); P0 = V((lean * .8, 0, T * .80))
    for i, (a, L) in enumerate(B): z = T * (.74 + .05 * (i % 3)); limb(m, spl([(lean * .7, 0, z, 1.5), (lean + cos(a) * L * .5, sin(a) * L * .5, z + 5, 1.1), (lean + cos(a) * L, sin(a) * L, z + 8.5, .6)], 2), JB, 6, (.4, 1), "point")
    m.on("Leaves"); z = H * .83; crown(m, [((lean + cos(a) * L * .98, sin(a) * L * .98, z + (i % 2) * 2.4), (10.5, 9.8, 3.7), ("jleaf", "jteal", "jleaf", "jlime", "jteal")[i]) for i, (a, L) in enumerate(B)] + [((lean, 0, H * .93), (13, 12.4, 4.6), "jleaf"), ((lean - 3, 2, H * 1.0), (7.4, 6.8, 3.2), "jlime")], 420, 6.4)
    for i, (x, y, L) in enumerate(((9, -11, 20), (16, -4, 13), (-9, -11, 24), (-16, 0, 15), (2, -15, 14), (-4, 14, 18), (12, 10, 15))): hang(m, (lean + x, y, z - 1.5), L, max(5, int(L * .45)), w=1.9)
    m.on("Main"); moss(m, (-.1, -.2, 22), 3.2, 3.1, .7, 1.2, 11, 2, "jlime"); [m.lathe([(1.9, 0), (2.3, .3), (1.6, .8), (0, 1.0)], (cos(a) * 3.3, sin(a) * 3.3, h), (0, 0, a), 8, "torange", smooth=False, hi="torange_hi", lo="torange_lo") for a, h in ((-1.9, 12), (-1.6, 14.4), (-2.2, 9.8))]; return m
def tree(name, seed, H=40, big=1):
    m = Model(name, seed); limb(m, spl([(0, 0, -.6, 3.1), (.7, 0, 4.5, 2.0), (-.3, .2, H * .4, 1.5), (.9, 0, H * .78, .9)], 2), JB, 9, end="point"); [fin(m, a, 2.6, h, r, 1.4) for a, h, r in ((-1.3, 12, 3.4), (.1, 9, 2.9), (1.4, 11, 3.3), (2.8, 9.5, 3.0), (4.0, 11.5, 3.2))]
    for a, z in ((-.4, .60), (2.6, .56), (4.4, .64)): limb(m, spl([(.3, 0, H * z, .9), (cos(a) * 4.4, sin(a) * 4.4, H * z + 3, .66), (cos(a) * 8, sin(a) * 8, H * z + 5.6, .35)], 2), JB, 5, (.4, 1), "point")
    m.on("Leaves"); crown(m, [((cos(a) * 8, sin(a) * 8, H * z + 6.2), (6.8, 6.4, 2.7), c_) for a, z, c_ in ((-.4, .60, "jteal"), (2.6, .56, "jlime"), (4.4, .64, "jleaf"))] + [((1, 0, H * .90), (8.8, 8.2, 3.6), "jleaf"), ((0, 3, H * .78), (6.8, 6, 2.8), "jteal")], 300, 4.6); [hang(m, p, L, 6, w=1.5) for p, L in (((-9, -3, H * .68), 11), ((9, -5, H * .72), 13), ((1, -9, H * .76), 10))]; return m
def fig():
    """a strangler fig: a cage of roots round nothing, with roots hanging from its crown"""
    m = Model("JungleFig", 205); H = 44
    for i in range(9):
        a = TAU * i / 9; e = 1 if i % 2 else -1; pr = [(cos(a + e * t * 1.5) * r, sin(a + e * t * 1.5) * r, H * .74 * t - .5 * (t == 0), k) for t, r, k in ((0, 7.0, .8), (.07, 5.0, 1.15), (.25, 3.6, 1.05), (.5, 3.0, .95), (.75, 2.6, .9), (1, 2.2, .8))]; limb(m, spl(pr, 2), JB, 6, end="point")
    [limb(m, spl([(cos(a) * 2, sin(a) * 2, H * .64, 1.2), (cos(a) * 7, sin(a) * 7, H * .72, .9), (cos(a) * 12, sin(a) * 12, H * .76, .5)], 2), JB, 5, (.4, 1), "point") for a in (.3, 1.7, 3.0, 4.3, 5.4)]
    [m.tube([(cos(a) * r, sin(a) * r, H * .75), (cos(a) * r * 1.03, sin(a) * r, H * .4), (cos(a + .06) * r, sin(a + .06) * r, -.4)], [.32, .26, .5], 5, "jbark", hi="jbark_hi", lo="jbark_lo") for a, r in ((.35, 9.5), (1.8, 10), (3.0, 9.2), (4.2, 10), (4.6, 8.2), (5.5, 9.4))]
    m.on("Leaves"); crown(m, [((cos(a) * 11, sin(a) * 11, H * .80), (8.6, 8.2, 3.2), c_) for a, c_ in ((.3, "jleaf"), (1.7, "jteal"), (3.0, "jleaf"), (4.3, "jlime"), (5.4, "jteal"))] + [((0, 0, H * .93), (11, 10.4, 4.2), "jleaf")], 360, 5.4); return m
def canopy(name, seed, spec):
    """a piece of the leaf roof high over the valley (its height is set in the zone); seen mostly from below"""
    m = Model(name, seed); [limb(m, spl([(x0, y0, 1.5, 1.2), ((x0 + x1) / 2, (y0 + y1) / 2 + 2, 3.0, .9), (x1, y1, 2.0, .45)], 2), JB, 5, (.4, 1), "point") for x0, y0, x1, y1 in ((-26, -6, 24, 4), (-6, -20, 4, 22), (4, 2, 22, -16))]
    m.on("Leaves"); crown(m, [((x, y, z), (r, r * .93, r * .30), c_) for x, y, z, r, c_ in spec], 420, 6.6); g = m.rng
    for i in range(9): x, y, z, r, _ = spec[i % len(spec)]; a = g.uniform(0, TAU); L = g.uniform(7, 19); hang(m, (x + cos(a) * r * .6, y + sin(a) * r * .6, z - 1.6), L, max(4, int(L * .42)), w=1.9)
    return m
CA = [(-18, -7, 3, 12.5, "jleaf"), (-5, 9, 4, 13, "jteal"), (12, 8, 3.2, 12.5, "jleaf"), (20, -7, 4, 11, "jlime"), (4, -10, 3, 12.5, "jteal"), (-14, 14, 5.6, 9, "jlime")]
CB = [(-14, 5, 3, 13, "jteal"), (2, -7, 4, 12.5, "jleaf"), (16, 5, 3.4, 13, "jlime"), (2, 14, 3, 10.5, "jleaf"), (-20, -10, 4.4, 9.5, "jleaf")]
def pond():
    m = Model("JunglePond", 207); pool(m, 12.5, "water", "Water", "jstone", 1.1, 20); m.on("Leaves")
    for i, (x, y, r) in enumerate(((-4, -2, 2.1), (1.2, -4.4, 1.7), (4.8, .6, 2.3), (-.6, 3.0, 1.9), (-7.4, 1.6, 1.5), (7.2, -3.0, 1.4), (-3.0, -5.8, 1.2))): a0 = i * 1.3; m.slab([(0, 0)] + [(r * cos(a0 + t), r * sin(a0 + t)) for t in np.linspace(.22, TAU - .22, 13)], .22, (x, y, .2), col="jlime" if i % 3 else "jteal", bevel=.07, hi=("jlime_hi" if i % 3 else "jteal_hi"), lo="jleaf_lo")
    for x, y, k, col in ((-4, -2, 1.05, "tpink"), (4.8, .6, 1.2, "petal_white"), (-.6, 3.0, .9, "tpink")):
        for n, r, u in ((7, 1.0, .35), (5, .7, .9)): [N.spade(m, (x + cos(a) * .2, y + sin(a) * .2, .42), (-sin(a) * .1 - cos(a) * u, -sin(a) * u, .9), (cos(a), sin(a), u), r * k, .62, .2, tr(col) if col + "_lo" in P else (P["tpink_hi"], P[col], P["white"])) for a in (TAU * q / n + r for q in range(n))]
        m.ball(.25 * k, (x, y, .75), sub=1, **KW("tyel"))
    for x, y, h in ((-10.6, 4.4, 6), (-9.6, 5.6, 7.2), (-11.4, 5.4, 5), (9.6, 5.0, 6.6), (10.6, 4.0, 5.2)): limb(m, [(x, y, -.3, .13), (x + .2, y, h, .09)], ("jleaf_lo", "jleaf", "jlime"), 4, end="point"); m.cyl(.36, 1.7, (x + .2, y, h - 1.0), n=7, bevel=.14, **KW("jbark"))
    [palmleaf(m, (x, y, 0), a, 4.0, .5, 1.5, "jleaf", .9, 3) for x, y in ((-10.4, 5, ), (10, 4.6)) for a in (.4, 1.7, 3.1, 4.6)]
    m.on("Main"); x, y, z = 4.6, -.4, .5; m.ball((.85, .95, .62), (x, y, z + .4), sub=2, **KW("jlime")); [(m.ball((.3, .3, .34), (x + s * .42, y - .5, z + 1.0), sub=1, **KW("jlime")), m.ball((.17, .1, .2), (x + s * .42, y - .75, z + 1.04), sub=1, col="jbark_lo"), m.ball((.42, .5, .24), (x + s * .8, y + .1, z + .12), sub=1, **KW("jleaf")),) for s in (-1, 1)]; return m
def stump():
    """what is left of a giant: a hollow stump you can look into, full of moss and mushrooms"""
    m = Model("JungleStump", 209); n = 16; jag = lambda a: 1 + .22 * sin(3 * a + 1) + .12 * sin(7 * a); wlathe(m, [(6.8, -.5), (5.6, 1.4), (4.9, 4.4), (4.9, 7.4), (4.2, 7.7), (3.8, 5.0), (3.4, 3.4), (0, 3.2)], n=n, rad=lambda a, i: 1 + .07 * sin(5 * a), dz=lambda a, i: 1.9 * (jag(a) - 1) * 2 if i in (3, 4) else 0, cols=("jbark_lo", "jbark", "jbark_hi", "wood_hi", "wood", "jbark_lo", "jbark_lo"), smooth=False)
    [fin(m, a, 4.6, h, 2.1, 1.7) for a, h in ((-1.2, 5), (.1, 6.4), (1.3, 5), (2.6, 6.2), (3.9, 5.4))]; moss(m, (0, 0, 3.4), 3.5, 3.4, .7, .1, 12, 3, "jlime"); [m.cyl(.34, 1.5, (x, y, 3.4), n=6, **KW("bone")) and m.lathe([(1.25, 0), (1.05, .5), (.5, .95), (0, 1.05)], (x, y, 4.7), n=10, **KW(c_)) for x, y, c_ in ((-1.2, -.6, "tred"), (1.0, .4, "torange"))]
    [m.lathe([(1.7, 0), (2.0, .25), (1.4, .7), (0, .85)], (cos(a) * 4.9, sin(a) * 4.9, h), n=9, smooth=False, **KW("torange")) for a, h in ((-1.75, 3.6), (-2.0, 5.2), (-.6, 4.4))]; m.on("Leaves"); [palmleaf(m, (1.6, 1.8, 3.6), a, 4.4, .8, 1.5, "jleaf", 1.0, 4) for a in (.2, 1.3, 2.3, 3.4, 5.2)]; hang(m, (-3.4, -3.9, 7.2), 5, 5, w=1.2); return m
def hollowlog():
    m = Model("JungleHollowLog", 211); L = 22; n = 14; vs, cs, fs = [], [], []; R = lambda a, t: 1 + .07 * sin(3 * a + t * 4) + .04 * sin(5 * a)
    for ring, (r, inn) in enumerate(((3.9, 0), (3.0, 1))):
        for i in range(7):
            t = i / 6
            for j in range(n): a = TAU * j / n; e = 1.1 * sin(3 * a) * (1 if i == 6 else -1 if i == 0 else 0); vs.append((-L / 2 + L * t + e, r * R(a, t) * cos(a), 3.0 + r * R(a, t) * sin(a))); cs.append(mix(P["jbark_lo"], P["jbark"], .15) if inn else mix(P["jbark_lo"], P["jbark_hi"], .30 + .35 * sin(a) + .1 * (j % 2)))
    for q in (0, 1): fs += [[q * 7 * n + i * n + j, q * 7 * n + i * n + (j + 1) % n, q * 7 * n + (i + 1) * n + (j + 1) % n, q * 7 * n + (i + 1) * n + j][::1 if q else -1] for i in range(6) for j in range(n)]
    for i in (0, 6): fs += [[i * n + j, i * n + (j + 1) % n, (7 + i) * n + (j + 1) % n, (7 + i) * n + j][::1 if i == 0 else -1] for j in range(n)]
    raw(m, vs, fs, cs); moss(m, (-3, 0, 6.6), 5.5, 2.7, .7, 1.5, 14, 2, "jlime"); moss(m, (6.4, .2, 6.6), 2.8, 2.4, .6, 1.2, 11, 5, "jteal"); limb(m, spl([(4, 1, 5.8, .9), (5, 1.4, 8.4, .6), (4.4, 1.6, 10.4, .3)], 1), JB, 6, (.4, 1), "point")
    [m.lathe([(1.2, 0), (1.45, .2), (1.0, .55), (0, .7)], (x, -3.6, z), n=8, smooth=False, **KW("tyel")) for x, z in ((-6.4, 3.0), (-5.0, 4.0), (-7.4, 4.4), (1.6, 3.4))]; m.on("Leaves"); [palmleaf(m, (x, -.4, 7.0), a, 3.6, .7, 1.4, "jleaf", 1.0, 3) for x in (.8,) for a in (.5, 1.8, 3.1, 4.4, 5.6)]; [bloom(m, p, (0, -1, .7), .7, c_) for p, c_ in (((-3.4, -2.6, 6.6), "tpink"), ((-1.8, -2.4, 7.0), "tyel"))]; return m
def pitcher():
    m = Model("JunglePitcher", 213).on("Leaves"); [palmleaf(m, (cos(a) * .3, sin(a) * .3, 0), a, 3.4, .8, 1.0, "jleaf", 1.1, 4) for a in (.2, 1.3, 2.4, 3.5, 4.6, 5.7)]
    for x, y, h, k in ((0, -.4, 4.2, 1), (2.0, .3, 2.9, .8), (-2.0, .1, 3.3, .86)): limb(m, spl([(x * .2, y * .2, -.2, .16), (x * .7, y, h * .35, .14), (x, y, h * .4, .2)], 1), ("jleaf_lo", "jleaf", "jlime"), 4, end="point"); wlathe(m, [(.2, 0), (.75, .5), (.95, 1.4), (.66, 2.4), (.78, 3.0), (1.12, 3.3), (.7, 3.15), (.5, 2.2)], (x, y, h * .32), (.10, 0, 0), 10, lambda a, i: k * (1 + .06 * sin(5 * a)), None, ("jlime_lo", "jlime", "jlime_hi", "tred", "tred_hi", "tred_lo", "tred_lo"), smooth=True); m.slab([(k * .9 * cos(a), k * 1.1 * sin(a)) for a in (TAU * i / 9 for i in range(9))], .14, (x, y + .75 * k, h * .32 + 3.5), (-.9, 0, 0), bevel=.05, **KW("tred"))
    return m
def bird(name, seed, B, W1, W2, W3, beak="tyel"):
    """a flying parrot: Main, WingL, WingR; the wings hinge at x = +-.34, z = .18"""
    m = Model(name, seed); m.ball((.52, 1.0, .5), (0, 0, 0), (-.12, 0, 0), sub=2, **KW(B)); m.ball((.50, .50, .50), (0, -1.05, .30), sub=2, **KW(B)); [(m.ball((.13, .20, .20), (s * .40, -1.24, .38), sub=1, col="white", hi="white", lo="bone"), m.ball((.08, .10, .11), (s * .50, -1.30, .39), sub=1, col="jbark_lo"),) for s in (-1, 1)]
    m.tube([(0, -1.42, .36), (0, -1.72, .26), (0, -1.80, -.04)], [.24, .19, .03], 6, beak, hi=beak + "_hi", lo=beak + "_lo"); [m.slab([(-.13, 0), (.13, 0), (.17, l * .7), (0, l), (-.17, l * .7)], .07, (x, .75, .02), (.10, 0, -x * 1.2), bevel=.02, **KW(c_)) for x, l, c_ in ((0, 2.3, B), (.2, 1.8, W2), (-.2, 1.8, W2))]; [m.tube([(s * .2, .1, -.42), (s * .2, .42, -.5)], .07, 4, "iron") for s in (-1, 1)]
    for s, n in ((1, "WingL"), (-1, "WingR")):
        m.on(n, ao=False, two=True)
        for (y0, y1, x1), col, z in (((-.55, .55, 1.15), W1, .20), ((-.35, 1.0, 1.75), W2, .17), ((-.2, 1.35, 2.45), W3, .14)):
            k = 5; o = [(.34, y0), (x1 * .6, y0 - .16), (x1, y0 + .1)] + [(x1 + (.42 - x1) * i / k + (.10 if i % 2 else 0), y0 + .1 + (y1 - y0) * (.25 + .75 * i / k)) for i in range(1, k + 1)]; vs = [(s * x, y, z) for x, y in o]; fs = [[0, i, i + 1] if s > 0 else [0, i + 1, i] for i in range(1, len(o) - 1)]; ks = [mix(P[col], P[col + "_hi"], .35 if i % 2 else .05) for i in range(len(o))]; raw(m, vs + [(x, y, zz - .025) for x, y, zz in vs], fs + [[q + len(o) for q in f[::-1]] for f in fs], ks + [q * .82 for q in ks])
        m.on("Main")
    return m
# ================================================================== CAVERN
BN = KW("bone"); W_ = KW("wood"); I_ = KW("iron")
def parasol(m, at, H, R, col, tl=(0, 0), n=16, q=0, dots=True):
    """a slender cave mushroom: pointed frilled cap, glowing underside"""
    x, y, z = at; tx, ty = x + tl[0], y + tl[1]; limb(m, spl([(x, y, z - .4, R * .20), (x + tl[0] * .1, y + tl[1] * .1, z + H * .3, R * .12), (x + tl[0] * .7, y + tl[1] * .7, z + H * .75, R * .10), (tx, ty, z + H, R * .12)], 2), ("bone_lo", "bone", "bone_hi"), 7, end="point"); rot = (-tl[1] * .05, tl[0] * .05, 0)
    wlathe(m, [(R * .97, -R * .10), (R * 1.03, 0), (R * .84, R * .20), (R * .46, R * .44), (R * .17, R * .80), (0, R * .98)], (tx, ty, z + H), rot, n, lambda a, i: 1 + .05 * sin(6 * a + q) * (i < 3), lambda a, i: .06 * R * sin(6 * a + q) if i < 2 else 0, tr(col)); l = m.layer; glow(m); wlathe(m, [(0, R * .03), (R * .5, R * .05), (R * .93, -R * .06)], (tx, ty, z + H), rot, n, lambda a, i: 1 + .05 * sin(6 * a + q) * (i > 1), lambda a, i: .06 * R * sin(6 * a + q) if i > 1 else 0, (col + "_lo", col, col + "_hi"))
    if dots: [m.ball((R * .09, R * .09, R * .06), (tx + cos(a) * R * r, ty + sin(a) * R * r, z + H + R * h), sub=1, col=col + "_hi", hi=col + "_hi", lo=col + "_hi") for a, r, h in ((q - 1.6, .70, .32), (q - .5, .52, .44), (q + .8, .72, .31), (q + 2, .5, .45), (q + 3.3, .7, .32), (q - 2.4, .36, .58))]
    m.on(l)
def bell(m, at, H, R, col, bend=(1, 0)):
    """a drooping lantern mushroom"""
    x, y, z = at; bx, by = bend; limb(m, spl([(x, y, z - .4, R * .3), (x + bx * .1, y + by * .1, z + H * .55, R * .20), (x + bx * .5, y + by * .5, z + H, R * .17), (x + bx, y + by, z + H * .90, R * .15)], 2), ("bone_lo", "bone", "bone_hi"), 6, end="point"); wlathe(m, [(R * 1.05, -R * 1.5), (R * .94, -R * 1.15), (R * .74, -R * .5), (R * .45, 0), (0, R * .22)], (x + bx, y + by, z + H * .90), (by * .1, -bx * .1, 0), 12, lambda a, i: 1 + .06 * sin(6 * a), lambda a, i: .14 * R * sin(6 * a) if i == 0 else 0, tr(col)); l = m.layer; glow(m); m.ball((R * .5, R * .5, R * .62), (x + bx, y + by, z + H * .90 - R * 1.15), sub=1, col=col + "_hi", hi=col + "_hi", lo=col); m.on(l)
def cshA(): m = Model("CavernShroomA", 221); parasol(m, (-.6, .3, 0), 20, 7.4, "ghost", (1.4, -.3), 20, .4); parasol(m, (4.6, -1.6, 0), 12, 4.6, "ghost", (1.2, -.6), 16, 1.4); parasol(m, (-4.4, -2.0, 0), 7.5, 3.2, "amber", (-1, -.5), 12, 2.4); rocks_(m, ((2.2, -2.4, 1.8), (-2.2, 2.6, 2.2)), "crock"); moss(m, (0, -.6, .1), 3.4, 2.8, .5, .4, 12, 3, "cmoss"); return m
def cshB():
    m = Model("CavernShroomB", 222); bell(m, (0, .3, 0), 8.4, 2.0, "amber", (1.8, -.8)); bell(m, (-1.4, -.2, 0), 6.0, 1.6, "ghost", (-1.6, -.6)); bell(m, (1.0, -1.0, 0), 4.0, 1.15, "amber", (1.2, -1.0)); moss(m, (0, 0, 0), 2.6, 2.2, .45, .3, 10, 5, "cmoss"); return m
def cshelf():
    m = Model("CavernShelf", 223); m.rock((8.4, 6.0, 13), (0, 1.4, -.6), col="crock", cuts=5, seed=6, taper=.66); m.rock((4.6, 4.0, 6), (-4.2, .4, -.5), col="crock", cuts=4, seed=8)
    for i, (x, z, R, y) in enumerate(((-1.6, 3.2, 2.6, -1.6), (1.8, 4.8, 2.4, -1.4), (-1.0, 6.8, 2.2, -1.1), (1.4, 8.6, 1.8, -.8), (-4.6, 3.0, 1.7, -1.4), (3.6, 2.4, 1.6, -1.2))): c_ = ("amber", "ghost")[i % 2]; wlathe(m, [(R, 0), (R * 1.06, R * .12), (R * .8, R * .34), (0, R * .48)], (x, y, z), (.12, 0, 0), 12, lambda a, i: 1 + .05 * sin(5 * a), None, tr(c_)); glow(m); wlathe(m, [(0, 0), (R * .98, -.02)], (x, y, z), (.12, 0, 0), 12, cols=(c_, c_ + "_hi")); m.on("Main")
    moss(m, (.3, 1.6, 12.2), 2.6, 1.9, .6, .9, 12, 2, "cmoss"); return m
def ccaps():
    m = Model("CavernFlowers", 224); 
    for i, (x, y, h, R) in enumerate(((0, .1, 1.9, .72), (.95, -.3, 1.2, .5), (-.9, -.1, 1.4, .56), (.2, -.95, .8, .42), (-.4, .9, 1.0, .46))): parasol(m, (x, y, 0), h, R, ("ghost", "amber")[i % 2], (x * .2, y * .2), 8, i, False)
    return m
def ctuft(): m = Model("CavernGrass", 225).on("Leaves"); blades(m, 9, 1.7, .40, .6, 1.0, cols=("cmoss_lo", "cmoss", "cmoss_hi")); m.on("Main"); rocks_(m, ((1.1, .5, .8), (-1.0, -.5, .6)), "crock"); return m
def cstal(name, seed, spec):
    m = Model(name, seed); [stal(m, x, y, -.4, h, r, q=i) for i, (x, y, h, r) in enumerate(spec)]; k = spec[0][3]; [m.rock((k * 1.7, k * 1.5, k * .8), (cos(a) * k * 1.5, sin(a) * k * 1.4, -.5), (0, 0, a), col="crock", cuts=3, seed=seed + i) for i, a in enumerate((-1.2, .8, 2.7))]; moss(m, (k * .5, -k * .9, .25), k * .9, k * .7, .4, .3, 9, seed, "cmoss"); parasol(m, (-k * 1.2, -k * .9, 0), k * .9, k * .36, ("ghost", "amber")[seed % 2], (-.2, -.2), 8, 1, False); return m
def pillar_(m, H, r0, r1, r2, at=(0, 0, 0), n=16, q=0):
    """a dripstone column from floor to roof, with folds"""
    pr = [(r0 * 1.15, -.6), (r0, .8), (r0 * .82, H * .08), (r0 * .66, H * .2), (r1 * 1.12, H * .34), (r1, H * .5), (r1 * 1.16, H * .64), (r2 * .62, H * .78), (r2 * .84, H * .9), (r2, H)]; wlathe(m, pr, at, n=n, rad=lambda a, i: 1 + .09 * sin(5 * a + q + i * .3) + .05 * sin(9 * a - i * .6), cols=("crock_lo", "crock", "crock_hi", "crock", "crock_hi", "crock", "crock_hi", "crock", "crock_lo"), smooth=False); return pr
def cpillar(): m = Model("CavernPillar", 227); pillar_(m, 58, 6.4, 2.7, 7.4); [stal(m, x, y, -.4, h, r, q=x) for x, y, h, r in ((5.6, -2.0, 7, 1.7), (-5.4, -2.6, 9.6, 2.0), (2.0, -6.0, 4.4, 1.2))]; moss(m, (0, -3.9, 5.2), 2.8, 1.8, .5, 1.2, 11, 4, "cmoss"); return m
def lantern(m, at, k=1.0):
    x, y, z = at; m.box((1.1 * k, 1.1 * k, .22 * k), (x, y, z), bevel=.06, **I_); m.box((.9 * k, .9 * k, .3 * k), (x, y, z + 1.45 * k), bevel=.1, taper=.5, **I_); [m.box((.13 * k, .13 * k, 1.3 * k), (x + a * .42 * k, y + b * .42 * k, z + .2 * k), bevel=0, **I_) for a in (-1, 1) for b in (-1, 1)]; m.tube([(x + .3 * k * cos(a), y, z + 1.7 * k + .32 * k * sin(a)) for a in (PI * i / 5 for i in range(6))], .06 * k, 4, "iron"); l = m.layer; glow(m); m.ball((.38 * k, .38 * k, .52 * k), (x, y, z + .82 * k), sub=1, col="star", hi="star_hi", lo="torange_hi"); m.on(l)
def cheart2():
    """the heart of the mine: a stone column up to the roof with a wooden stair round it, a carved cat face and lanterns"""
    m = Model("CavernHeart", 229); H = 62; z = plinth(m, 14, "crock", 2, .9, 14); pillar_(m, H, 9.6, 5.0, 11, (0, 0, z - .4), 20); K = 34
    with moved(m, mat((0, -7.2, z + 7.4), (-.12, 0, 0))): m.ball((4.4, 2.2, 3.9), (0, .8, 0), sub=3, **KW("bone")); [ear(m, (s * 2.7, .7, 2.5), 2.8, 3.1, 1.6, (0, s * .38, 0), "bone") for s in (-1, 1)]; [m.tube([(s * 1.75 + .85 * cos(a), -1.18 + .25 * abs(cos(a)), .5 + .7 * sin(a)) for a in (PI * k / 5 for k in range(6))], .2, 5, "crock_lo", hi="crock_lo", lo="crock_lo") for s in (-1, 1)]; m.ball((.45, .3, .32), (0, -1.45, -.45), sub=1, **KW("tpink")); [m.tube([(0, -1.42, -.7), (s * .55, -1.36, -1.25), (s * 1.15, -1.22, -.95)], .13, 4, "crock_lo", hi="crock_lo", lo="crock_lo") for s in (-1, 1)]
    for i in range(K):
        t = i / (K - 1); a = -PI / 2 + .95 + t * TAU * 1.72; h = z + 1.0 + t * 33; r = 10.4 - 3.2 * min(1, t * 1.5); m.box((5.4, 2.5, .42), (cos(a) * r, sin(a) * r, h), (0, 0, a), bevel=.09, wob=.04, **W_)
        if i % 4 == 0: R_ = r + 2.3; m.box((.42, .42, 3.2), (cos(a) * R_, sin(a) * R_, h - .2), (0, 0, a), bevel=.08, **KW("jbark")); m.tube([(cos(a) * R_, sin(a) * R_, h), (cos(a) * r * .62, sin(a) * r * .62, h - 4.2)], .26, 5, "jbark", hi="jbark_hi", lo="jbark_lo"); lantern(m, (cos(a) * R_, sin(a) * R_, h + 3.0), .95) if i % 8 == 0 else None
    rail = [(cos(a) * r, sin(a) * r, h) for a, r, h in ((-PI / 2 + .95 + t * TAU * 1.72, 12.7 - 3.2 * min(1, t * 1.5), z + 3.8 + t * 33) for t in np.linspace(0, .98, 30))]; m.tube(rail, .15, 4, "bone", hi="bone_hi", lo="bone_lo"); [parasol(m, (cos(a) * 11.4, sin(a) * 11.4, z - .2), h, R, c_, (cos(a), sin(a)), 12, a) for a, h, R, c_ in ((-2.5, 6.5, 2.8, "ghost"), (1.2, 8, 3.2, "amber"), (3.0, 5, 2.2, "ghost"), (2.0, 4.4, 1.9, "ghost"))]
    m.rock((3.4, 3.0, 2.6), (6.8, -9.2, z - .4), col="crock", cuts=4, seed=4); [ball2(m, (.42, .4, .38), (6.8 + x, -9.8 + y, z + q), "gold") for x, y, q in ((-.6, -.6, 1.7), (.5, -.4, 2.0), (1.1, -.9, 1.0), (-1.2, -.7, .7), (0, .3, 2.3))]; return m
def span2():
    """a rock bridge across the cave with dripstones, roots and glow-worm threads"""
    m = Model("CavernSpan", 41); L = 15; Zt = lambda t: 61 - 30 * abs(t) ** 2.6
    for i in range(L): t = i / (L - 1) * 2 - 1; x = t * 97; h = 13 + 12 * abs(t) ** 2; m.rock((17.5, 17 + 7 * abs(t) + rr(m, -2, 2), h), (x, rr(m, -2, 2), Zt(t) - 1), (0, t * .32, rr(m, -.14, .14)), col="crock", cuts=4, seed=60 + i, bevel=.06)
    for i, (x, y, l, r) in enumerate(((-62, -2, 17, 3.4), (-48, 3, 24, 4.4), (-36, -3, 13, 2.8), (-24, 2, 19, 3.6), (-13, -4, 11, 2.4), (-3, 3, 15, 3.0), (10, -3, 12, 2.6), (20, 2, 21, 3.9), (33, -2, 14, 3.0), (46, 3, 25, 4.5), (60, -3, 16, 3.2), (-72, 3, 13, 3), (72, 2, 14, 3))): stal(m, x, y, Zt(x / 97) + .5, l, r, -1, n=7, q=i)
    g = m.rng; glow(m)
    for i in range(34): x, y, l = g.uniform(-52, 52), g.uniform(-7, 7), g.uniform(4, 13); z = Zt(x / 97); [m.ball((.24, .24, .34), (x, y, z - l * q), sub=1, col="ghost_hi", hi="ghost_hi", lo="ghost") for q in ((.55, 1.0) if i % 2 else (1.0,))]
    m.on("Main"); return m
def batwing(m, s, hinge, k, col="bat", z=0):
    """a webbed bat wing, stretched out to the side s"""
    hx_, hy, hz = hinge; tip = [(3.1, -.5), (2.9, .9), (2.1, 1.35), (1.15, 1.25)]; o = [(0, -.35), (1.35, -.95), *[p for i, t in enumerate(tip) for p in ((t,) if i == len(tip) - 1 else (t, ((t[0] + tip[i + 1][0]) * .47, (t[1] + tip[i + 1][1]) * .42)))], (0, .55)]; vs = [(hx_ + s * x * k, hy + y * k, hz + .05) for x, y in o]; fs = [[1, i, i + 1] for i in range(2, len(o) - 1)] + [[0, 1, len(o) - 1]]; fs = fs if s > 0 else [f[::-1] for f in fs]; ks = [mix(P[col], P["tpink"], .25 if i % 2 else .08) for i in range(len(o))]
    raw(m, vs + [(x, y, q - .04) for x, y, q in vs], fs + [[q + len(o) for q in f[::-1]] for f in fs], ks + [q * .8 for q in ks]); [m.tube([(hx_ + s * 1.35 * k, hy - .95 * k, hz + .05), (hx_ + s * t[0] * k, hy + t[1] * k, hz + .05)], [.07 * k, .03 * k], 4, col, hi=col + "_hi", lo=col) for t in tip]; m.tube([(hx_, hy - .3 * k, hz + .05), (hx_ + s * 1.35 * k, hy - .95 * k, hz + .05)], [.13 * k, .09 * k], 4, col, hi=col + "_hi", lo=col)
def bathead(m, at, r, up=1, col="bat"):
    x, y, z = at; m.ball((r, r * .92, r * .9), at, sub=2, **KW(col)); [m.slab([(-.42 * r, 0), (.42 * r, 0), (.1 * r, 1.25 * r), (-.1 * r, 1.25 * r)], .2 * r, (x + s * .55 * r, y + .1 * r, z + up * .55 * r), (PI / 2 if up > 0 else -PI / 2, 0, 0) if up > 0 else (PI / 2 + PI, 0, 0), bevel=.05, **KW(col)) for s in (-1, 1)]; [(m.ball((.24 * r, .12 * r, .28 * r), (x + s * .38 * r, y - .80 * r, z + .10 * r * up), sub=1, col="star_hi", hi="white", lo="star"), m.ball((.12 * r, .08 * r, .18 * r), (x + s * .36 * r, y - .92 * r, z + .10 * r * up), sub=1, col="bat_lo", hi="bat_lo", lo="bat_lo"),) for s in (-1, 1)]; m.ball((.13 * r, .1 * r, .1 * r), (x, y - .92 * r, z - .14 * r * up), sub=1, **KW("tpink"))
def bat():
    m = Model("CavernBat", 231); m.ball((.52, .72, .55), (0, .1, 0), sub=2, **KW("bat")); bathead(m, (0, -.72, .22), .56)
    for s, n in ((1, "WingL"), (-1, "WingR")): m.on(n, ao=False, two=True); batwing(m, s, (s * .34, 0, .15), .85); m.on("Main")
    return m
def roost():
    """an overhanging rock where bats sleep upside down"""
    m = Model("CavernRoost", 233); m.rock((6.4, 6.0, 10), (-5.0, 1.0, -.6), col="crock", cuts=4, seed=3, taper=.9); m.rock((5.4, 5.6, 7.6), (6.4, 1.2, -.6), col="crock", cuts=4, seed=5, taper=.86); m.rock((17, 6.6, 4.2), (.4, .8, 8.2), (0, -.10, 0), col="crock", cuts=4, seed=9)
    for i, (x, y, k) in enumerate(((-1.4, -1.0, 1.0), (.6, -.4, .82), (2.6, -1.1, .95), (3.9, .2, .75))): z = 8.6 + x * .1 - .3; m.tube([(x, y, z), (x, y, z - .7 * k)], .1, 4, "bat"); m.ball((.62 * k, .55 * k, 1.05 * k), (x, y, z - 1.5 * k), sub=2, **KW("bat")); [m.ball((.30 * k, .55 * k, 1.0 * k), (x + s * .48 * k, y - .10, z - 1.5 * k), (0, s * .10, 0), sub=1, col="bat_lo", hi="bat", lo="bat_lo") for s in (-1, 1)]; bathead(m, (x, y - .1, z - 2.75 * k), .62 * k, -1)
    stal(m, -7.2, -2.6, -.4, 5, 1.4); moss(m, (-3, .6, 12.0), 3.2, 2.2, .6, .8, 12, 1, "cmoss"); parasol(m, (4.4, -2.6, 0), 3.4, 1.4, "ghost", (.3, -.3), 10); return m
def web():
    """a big web between two stones, with a friendly round spider"""
    m = Model("CavernWeb", 235); stal(m, -5.6, 0, -.4, 13.5, 2.6, q=1); stal(m, 5.8, .2, -.4, 11.5, 2.4, q=3); C0 = V((0, -.3, 6.2)); E = [(-4.3, 8.6), (-1.4, 11.2), (2.2, 10.4), (4.5, 7.6), (4.7, 4.4), (2.6, 1.6), (-1.6, 1.2), (-4.2, 4.2)]; E = [V((x, -.3, z)) for x, z in E]; m.on("Web", ao=False); K = dict(col="white", hi="white", lo="hull")
    [m.tube([C0, C0 + (e - C0) * 1.06], .075, 4, **K) for e in E]; [m.tube([C0 + (E[i % 8] - C0) * t + (V((0, 0, 0)) if i % 1 == 0 else 0) for i in range(9)], .06, 4, **K) for t in (.24, .44, .64, .84)]; m.on("Main")
    x, y, z = 1.3, -1.3, 7.2; m.ball((1.25, 1.15, 1.2), (x, y - .1, z + .7), sub=2, **KW("bat")); m.ball((.78, .7, .7), (x, y - .6, z - .75), sub=2, **KW("bat")); [(m.ball((.22, .12, .25), (x + s * .3, y - 1.18, z - .68), sub=1, col="white", hi="white", lo="white"), m.ball((.11, .08, .14), (x + s * .29, y - 1.29, z - .7), sub=1, col="bat_lo"),) for s in (-1, 1)]; [m.ball((.2, .1, .2), (x + dx, y - 1.18, z + dz), sub=1, **KW("amber")) for dx, dz in ((0, 1.3), (-.45, .7), (.45, .7))]
    for s in (-1, 1): [m.tube([(x + s * .5, y - .3, z - .3), (x + s * 1.7, y - .7, z + h * .6 + .5), (x + s * 2.35, y + .4, z + h)], [.14, .12, .05], 5, "bat", hi="bat_hi", lo="bat_lo") for h in (1.7, .5, -.9, -2.1)]
    return m
def spider():
    """a small spider on a thread (it bobs up and down); its middle is at 0"""
    m = Model("CavernSpider", 237); m.ball((.95, .9, .95), (0, 0, .5), sub=2, **KW("bat")); m.ball((.6, .55, .55), (0, -.45, -.55), sub=2, **KW("bat")); [(m.ball((.18, .1, .2), (s * .24, -.93, -.5), sub=1, col="white", hi="white", lo="white"), m.ball((.09, .07, .11), (s * .23, -1.02, -.52), sub=1, col="bat_lo"),) for s in (-1, 1)]; [m.tube([(s * .4, -.2, -.1), (s * 1.3, -.4, h * .6 + .4), (s * 1.75, .2, h)], [.11, .09, .04], 4, "bat", hi="bat_hi", lo="bat_lo") for s in (-1, 1) for h in (1.2, .3, -.7, -1.6)]; m.on("Web", ao=False); m.tube([(0, 0, 1.2), (0, 0, 15)], .05, 4, "white"); m.on("Main"); return m
def timber():
    """a mine frame: two props and a beam, a lantern, boards and a sign with a paw"""
    m = Model("CavernTimber", 239); [m.box((1.3, 1.3, 11), (s * 5, 0, -.5), (0, s * -.05, 0), bevel=.2, wob=.05, **W_) for s in (-1, 1)]; m.box((13.5, 1.5, 1.5), (0, 0, 10.2), bevel=.2, wob=.05, **W_); [m.tube([(s * 4.8, 0, 7.4), (s * 2.4, 0, 10.4)], .42, 6, "wood", hi="wood_hi", lo="wood_lo") for s in (-1, 1)]; [m.box((1.6, 1.6, .5), (s * 4.85, 0, 8.4), bevel=.08, **I_) for s in (-1, 1)]; m.tube([(0, 0, 10.2), (0, 0, 9.0)], .07, 4, "iron"); lantern(m, (0, 0, 7.3), 1.05)
    m.box((3.6, .4, 2.2), (-3.4, -1.0, 8.9), (0, .08, 0), bevel=.12, **KW("bone")); m.paw(.8, (-3.4, -1.25, 10.0), (PI / 2, 0, 0), .12, "jbark"); rocks_(m, ((5.8, -1.6, 2.4), (-6.2, -1.2, 2.0), (6.6, 1.4, 1.8)), "crock"); return m
def ore():
    m = Model("CavernOre", 241); m.rock((7.6, 6.4, 6.6), (0, .4, -.6), col="crock", cuts=6, seed=12); m.rock((4.2, 3.8, 3.2), (-4.0, -1.6, -.5), col="crock", cuts=4, seed=14); T = BVHTree.FromPolygons([V(v) for v in m.L["Main"]["v"]], m.L["Main"]["f"]); g = m.rng
    for i in range(26):
        a, h = g.uniform(-2.9, -.2), g.uniform(.6, 5.4); o = V((cos(a) * 14, sin(a) * 14, h)); q = T.ray_cast(o, (V((-.6 * (i % 3 == 0) * 3, 0, h)) - o).normalized())
        if q[0]: k = g.uniform(.28, .62); m.rock((k * 1.5, k * 1.2, k), tuple(q[0] + q[1] * -.1 + V((0, 0, -k * .5))), (g.uniform(-.5, .5), 0, g.uniform(0, 3)), col=("gold", "gold", "torange")[i % 3], cuts=2, seed=i, bevel=.12)
    m.tube([(3.0, -3.4, -.1), (3.6, -2.5, 3.9)], .17, 6, "wood", hi="wood_hi", lo="wood_lo"); m.tube([(2.2, -2.7, 3.5), (3.0, -2.6, 4.2), (3.7, -2.5, 4.3), (4.4, -2.4, 3.9), (5.0, -2.3, 3.1)], [.05, .24, .3, .24, .05], 5, "iron", hi="iron_hi", lo="iron_lo", smooth=False); return m
def orecart():
    """the mine cart of zone_b with lumps of gold ore instead of crystals, without its own track"""
    t = _t2 = open(os.path.join(_H, "zone_b.py"), encoding="utf-8").read(); f = t[t.index("def mine_cart():"):t.index("CAT = (")]; k = f.rindex("    cluster(m"); ns = dict(globals()); exec("".join(l + "\n" for l in f[:k].split("\n") if not l.startswith(("    for i in range(6): m.box((1.0, 6.2", "    for y in (-1.75, 1.75): m.box((12"))).replace('"MineCart"', '"CavernCart"').replace('col="vrock"', 'col="crock"') + "    return m, zc\n", ns); m, z = ns["mine_cart"]()
    for i, (x, y, k, c) in enumerate(((-1.7, -.7, 1.0, "gold"), (0, -.9, 1.15, "crock"), (1.6, -.6, 1.0, "gold"), (-1.0, .7, 1.1, "crock"), (.8, .8, 1.05, "gold"), (2.1, .8, .8, "crock"), (-2.2, .6, .75, "gold"), (-.5, -.1, 1.15, "gold"), (.9, .0, 1.0, "torange"))): m.rock((k * 1.6, k * 1.4, k * 1.25), (x, y, z - .1 + (.75 if i > 6 else 0)), (.2 * (i % 3 - 1), 0, i), col=c, cuts=3, seed=i + 5, bevel=.1)
    for L in m.L.values(): L["v"][:] = [(v[0] * cos(.05) - v[1] * sin(.05), v[1] * cos(.05) + v[0] * sin(.05) + 1.355, v[2]) for v in L["v"]]      # onto the bend of CavernRails
    return m
def barrels():
    m = Model("CavernBarrels", 243); brl = lambda x, y, z, rot=(0, 0, 0): (m.lathe([(0, 0), (1.35, 0), (1.62, .9), (1.68, 1.6), (1.62, 2.3), (1.35, 3.2), (0, 3.2)], (x, y, z), rot, 12, "wood", smooth=False, hi="wood_hi", lo="wood_lo"), [m.lathe([(r, h - .18), (r + .12, h - .14), (r + .12, h + .14), (r, h + .18)], (x, y, z), rot, 12, "iron", smooth=False, hi="iron_hi", lo="iron_lo") for r, h in ((1.58, .7), (1.58, 2.5))])
    brl(-1.9, .6, -.1); brl(1.6, 1.0, -.1); brl(3.2, -1.6, 1.55, (0, PI / 2, .5)); m.box((3.0, 2.8, 2.4), (-2.2, -2.4, -.1), (0, 0, .3), bevel=.18, wob=.04, **W_); m.box((3.2, .3, .4), (-2.2 + .42, -2.4 - 1.36, 1.7), (0, 0, .3), bevel=.05, **I_); wlathe(m, [(1.35, 0), (1.3, .2), (1.0, .28), (.95, .9), (.55, 1.35), (0, 1.5)], (-1.9, .6, 3.1), n=12, cols=("amber_lo", "amber", "amber_hi")); glow(m); m.ball((.36, .24, .36), (-1.9, -.42, 3.9), sub=1, col="star_hi", hi="white", lo="star"); m.on("Main"); lantern(m, (1.6, 1.0, 3.1), 1.0); m.tube([(4.4, .6, 0), (3.0, 1.3, 5.4)], .16, 5, "wood", hi="wood_hi", lo="wood_lo"); m.slab([(-.7, 0), (.7, 0), (.75, 1.3), (0, 2.0), (-.75, 1.3)], .16, (2.95, 1.35, 5.0), (PI / 2 - .12, .25, 0), bevel=.05, **I_); return m
def drill():
    """a little mining drill on tracks, with cat ears"""
    m = Model("CavernDrill", 245)
    for s in (-1, 1): m.slab([(3.8 * cos(a) + (1.6 if cos(a) > 0 else -1.6), 1.35 * sin(a)) for a in (TAU * i / 14 for i in range(14))], 1.5, (s * 2.9 + (.75), 0, 1.3), (PI / 2, 0, PI / 2), bevel=.25, **I_); [m.cyl(.85, 1.7, (s * 2.9 - .85, y, 1.3), (0, PI / 2, 0), n=9, bevel=.12, **KW("gold")) for y in (-3.2, 0, 3.2)]
    m.box((4.8, 8.4, 2.6), (0, .4, 1.6), bevel=.5, **KW("amber")); m.box((4.2, 4.2, 3.2), (0, 2.0, 4.1), bevel=.5, taper=.9, **KW("amber")); [ear(m, (s * 1.3, 2.0, 7.1), 1.5, 1.7, 1.0, (0, s * .2, 0), "amber") for s in (-1, 1)]; m.box((3.0, .3, 1.6), (0, -.15, 5.0), bevel=.1, col="gblue", hi="gblue_hi", lo="gblue_lo"); m.lathe([(2.3, 0), (2.5, .3), (2.3, .7)], (0, -3.6, 3.0), (PI / 2, 0, 0), 12, "iron", smooth=False)
    wlathe(m, [(2.2, 0), (1.95, 1.0), (1.4, 2.6), (.75, 4.2), (0, 5.6)], (0, -4.2, 3.0), (PI / 2, 0, 0), 14, lambda a, i: 1 + .12 * sin(2 * a + i * 1.6), cols=("iron", "iron_hi", "hull"), smooth=False); [m.cyl(.34, 2.4, (s * 1.5, 4.2, 5.2), n=7, bevel=.08, **I_) for s in (-1, 1)]; glow(m); [m.ball((.42, .24, .42), (s * 1.7, -3.9, 4.6), sub=1, col="star_hi", hi="white", lo="star") for s in (-1, 1)]; m.on("Main"); rocks_(m, ((1.6, -8.0, 2.2), (-1.8, -8.6, 1.8), (0, -9.6, 2.6)), "crock"); return m
def snail():
    m = Model("CavernSnail", 247); wlathe(m, [(0, -3.4), (.9, -3.0), (1.3, -1.4), (1.35, .8), (1.0, 2.4), (.35, 3.4), (0, 3.6)], (0, 0, .75), (PI / 2, 0, 0), 10, cols=("cmoss_lo", "cmoss", "cmoss_hi"), sy=.62); limb(m, spl([(0, -1.6, .8, 1.0), (0, -2.9, 1.4, .95), (0, -3.6, 2.6, .85)], 1), ("cmoss", "cmoss_hi", "cmoss_hi"), 8, end="round"); [(m.tube([(s * .4, -3.7, 3.2), (s * .75, -4.1, 4.6)], .13, 5, "cmoss_hi"), m.ball(.36, (s * .77, -4.15, 4.75), sub=1, col="white", hi="white", lo="bone"), m.ball((.17, .1, .2), (s * .79, -4.46, 4.8), sub=1, col="bat_lo"),) for s in (-1, 1)]; [m.tube([(s * .1, -4.35, 2.4), (s * .3, -4.3, 2.2), (s * .5, -4.2, 2.35)], .06, 4, "bat_lo") for s in (-1, 1)]
    pr = [];
    for i in range(27): t = i / 26; a = -.5 + t * TAU * 2.0; r = 3.0 * (1 - .84 * t ** .8) * .72; pr.append((.0 + .9 * t * (1), cos(a) * r + .6, 3.3 + sin(a) * r, 1.18 * (1 - t) ** .75 + .18))
    limb(m, pr, ("amber_lo", "amber", "amber_hi", "ghost"), 9, end="round"); limb(m, [(-x, y, z, r) for x, y, z, r in pr], ("amber_lo", "amber", "amber_hi", "ghost"), 9, end="round"); return m
def clamp2(): m = Model("CavernLamp", 53); rocks_(m, ((0, .2, 2.4), (1.4, -.6, 1.2)), "crock"); m.box((.8, .8, 9.4), (0, 0, -.4), (0, .04, 0), bevel=.14, wob=.05, **W_); m.tube([(-.2, 0, 8.6), (-2.6, 0, 8.6)], .3, 6, "wood", hi="wood_hi", lo="wood_lo"); m.tube([(-.1, 0, 6.6), (-1.6, 0, 8.4)], .22, 5, "wood", hi="wood_hi", lo="wood_lo"); m.tube([(-2.4, 0, 8.4), (-2.4, 0, 7.8)], .07, 4, "iron"); lantern(m, (-2.4, 0, 5.8), 1.15); parasol(m, (1.0, -1.0, 0), 1.6, .7, "ghost", (.2, -.1), 8, 0, False); return m
def cpool2():
    m = Model("CavernPool", 55); pool(m, 9, "ghost", "Water", "crock", .4, 15); [stal(m, x, y, -.4, h, r, q=x) for x, y, h, r in ((-8.2, 3.6, 7.5, 1.8), (-6.0, 5.6, 4.4, 1.2), (8.4, 3.0, 5.6, 1.5), (1.8, 1.0, 2.4, .7))]; parasol(m, (7.2, 4.8, 0), 5.5, 2.4, "ghost", (.4, -.4), 12); parasol(m, (-8.8, -1.6, 0), 3, 1.4, "amber", (-.3, -.2), 10); return m
def ctunnel2():
    m = cavemouth("CavernTunnel", "crock", hx("1C1418"), 57, "cmoss", "star_hi"); m.on("Main"); [m.box((1.3, 1.4, 8.6), (s * 5.4, -3.9, -.4), (0, s * -.06, 0), bevel=.18, wob=.05, **W_) for s in (-1, 1)]; m.box((13.4, 1.6, 1.5), (0, -3.9, 7.9), bevel=.2, wob=.05, **W_); lantern(m, (3.0, -4.0, 5.6), 1.0); m.tube([(3.0, -4.0, 7.3), (3.0, -4.0, 8.2)], .07, 4, "iron"); [m.box((6.4, .9, .35), (0, y, -.05), bevel=.08, **W_) for y in (-6, -3.8, -1.6, .6, 2.8)]; [m.box((.3, 13, .3), (s * 1.7, -1.0, .32), bevel=.05, **I_) for s in (-1, 1)]; return m
def fossil2(): m = cfossil(); return m
def hoist2():
    global cluster; k_ = globals()["cluster"]; globals()["cluster"] = lambda *a, **k: None
    try: m = hoist()
    finally: globals()["cluster"] = k_
    [ball2(m, (.5, .46, .42), (-1.75 + x, y, 5.0 + z), "gold") for x, y, z in ((0, 0, .4), (-.8, .3, .1), (.8, -.2, .1), (.1, -.8, 0), (-.5, -.6, .1), (.5, .7, .05))]; return m
def fernc(): m = Model("CavernFern", 249).on("Leaves"); [limb(m, spl([(0, 0, 0, .13), (cos(a) * .7, sin(a) * .7, h * .7, .11), (cos(a) * 1.4, sin(a) * 1.4, h, .1), (cos(a) * 1.9, sin(a) * 1.9, h * .8, .12), (cos(a) * 1.6, sin(a) * 1.6, h * .62, .14)], 1), ("cmoss_lo", "cmoss", "cmoss_hi"), 4, end="round") for a, h in ((-1.3, 2.4), (.2, 1.8), (1.5, 2.2), (2.7, 1.7), (3.9, 2.0))]; return m
# ================================================================== VOLCANIC
def burnt(name, seed, H, snap, E, cr):
    """a burnt tree: black bark, bare broken branches, embers still glowing in its cracks. No leaves (owner, 2026-12-23)"""
    m = Model(name, seed); tr_ = spl([(0, 0, -.6, 2.0), (.5, 0, 3.0, 1.25), (-.4, .1, H * .4, 1.0), (.6, 0, H * .72, .72), (.2, 0, H, .5 if snap else .16)], 2); limb(m, tr_, CH, 8, end="point"); [limb(m, spl([(cos(a) * .5, sin(a) * .5, 1.6, .8), (cos(a) * 2.2, sin(a) * 2.2, .7, .5), (cos(a) * 4.0, sin(a) * 4.0, -.35, .16)], 1), CH, 5, (.4, .1), "point") for a in (-1.3, -.1, 1.2, 2.5, 3.8)]
    if snap: [m.cyl(.24, 1.6 + .7 * (i % 2), (.2 + cos(a) * .3, sin(a) * .3, H - .3), (sin(a) * .2, cos(a) * .2, 0), .02, 4, "char", bevel=0, hi="char_hi", lo="char_lo") for i, a in enumerate((0, 1.6, 3.1, 4.7))]
    for z, a, L, up, r in E:
        d = V((cos(a), sin(a), 0)); s = V((-d.y, d.x, 0)); p = V((0, 0, z)); e = p + d * L * .5 + V((0, 0, L * up * .35)); f = p + d * L + V((0, 0, L * up)) + s * L * .12; limb(m, spl([(*p, r), (*e, r * .72), (*f, r * .16)], 2), CH, 5, (.4, 1), "point")
        for t, k, w in ((.45, .5, 1), (.72, .38, -1)): q = p.lerp(f, t) + V((0, 0, -L * up * .06)); g = q + d * L * k * .55 + s * w * L * k * .75 + V((0, 0, L * k * .55)); limb(m, [(*q, r * .42), (*(q.lerp(g, .55) - V((0, 0, .2))), r * .28), (*g, r * .06)], CH, 4, (.5, 1), "point")
    glow(m); T = BVHTree.FromPolygons([V(v) for v in m.L["Main"]["v"]], m.L["Main"]["f"])
    for a, z0, z1 in cr:
        pts = []
        for i in range(6):
            z = z0 + (z1 - z0) * i / 5; b = a + .32 * (1 if i % 2 else -1); q = T.ray_cast(V((cos(b) * 9, sin(b) * 9, z)), V((-cos(b), -sin(b), 0)))
            if q[0]: pts.append(q[0])
        if len(pts) > 2: m.tube(pts, [.05] + [.17] * (len(pts) - 2) + [.05], 4, "lava", hi="lava_hi", lo="lava_lo")
    m.on("Main"); return m
def stumpv():
    m = Model("CharStump", 253); wlathe(m, [(3.0, -.5), (2.3, .8), (1.9, 2.4), (1.9, 3.6), (1.3, 3.5), (1.1, 2.4), (0, 2.2)], n=12, rad=lambda a, i: 1 + .08 * sin(4 * a), dz=lambda a, i: 1.0 * sin(3 * a) if i in (3, 4) else 0, cols=("char_lo", "char", "char_hi", "char_lo", "char_lo"), smooth=False); [limb(m, spl([(cos(a) * 1.4, sin(a) * 1.4, 1.0, .7), (cos(a) * 3.0, sin(a) * 3.0, .3, .4), (cos(a) * 4.4, sin(a) * 4.4, -.4, .14)], 1), CH, 5, (.4, .1), "point") for a in (-1.4, 0, 1.6, 3.2)]; glow(m); m.lathe([(1.15, 2.42), (.6, 2.6), (0, 2.65)], n=8, **KW("lava")); m.on("Main"); return m
def logv():
    m = Model("CharLog", 255); limb(m, spl([(-6, 0, 1.0, 1.35), (-2, .4, 1.2, 1.25), (2.6, -.1, 1.3, 1.05), (6.4, .3, 1.5, .8)], 2), CH, 8, end="point"); limb(m, spl([(1, .1, 1.6, .5), (2.2, 1.2, 3.4, .35), (2.0, 1.8, 5.0, .08)], 1), CH, 5, (.4, 1), "point"); limb(m, spl([(-2.4, .2, 1.8, .4), (-3.4, -.9, 3.2, .25), (-4.2, -1.0, 4.2, .06)], 1), CH, 4, (.4, 1), "point"); glow(m); [m.tube([(x - 5 + 1.35 * i, -1.22 + .035 * i + .1 * abs(z - 1.4), z) for i, z in enumerate((1.2, 1.7, 1.2, 1.55, 1.0, 1.6, 1.3))], [.04, .13, .16, .14, .16, .12, .04], 4, "lava", hi="lava_hi", lo="lava_lo") for x in (0,)]; m.on("Main"); rocks_(m, ((-7.0, .6, 1.8), (4.2, 1.8, 1.4)), "basalt"); return m
def eggs():
    """a dragon's nest: ring of rock and embers with three speckled eggs"""
    m = Model("VolcanicNest", 257); [m.rock((2.6, 2.0, 1.7), (cos(a) * 3.9, sin(a) * 3.9, -.4), (0, 0, a + PI / 2), col="basalt", cuts=3, seed=i) for i, a in enumerate(TAU * k / 9 for k in range(9))]; [m.tube([(cos(a) * 2.6, sin(a) * 2.6, .7), (cos(a + .5) * 3.9, sin(a + .5) * 3.9, 1.7), (cos(a + .9) * 4.6, sin(a + .9) * 4.6, 1.5)], [.2, .22, .06], 4, "char", hi="char_hi", lo="char_lo") for a in (TAU * k / 8 for k in range(8))]; glow(m); m.lathe([(3.2, .5), (0, .9)], n=12, **KW("lava")); m.on("Main")
    for x, y, k, col, d in ((-1.1, .2, 1.0, "tred", "tyel"), (1.2, .4, .92, "gviol", "gpink"), (.1, -1.2, .84, "jteal", "jlime")):
        M = mat((x, y, .5 + 1.55 * k), (0, x * .12, 0)); tree_, _ = wlathe(m, [(0, -1.6 * k), (.8 * k, -1.3 * k), (1.2 * k, -.4 * k), (1.05 * k, .6 * k), (.6 * k, 1.4 * k), (0, 1.75 * k)], M=M, n=12, cols=tr(col), ret=True); [_spot(m, tree_, M, (cos(a) * 3, sin(a) * 3, h), r, .06, d, d + "_hi", 7, far=2) for a, h, r in ((-1.9, .4, .3), (-1.1, -.9, .26), (-.7, .9, .2), (-2.6, -.6, .22), (1.2, .3, .3), (2.4, .8, .2))]
    return m
def spout():
    """a frozen fountain of lava: a crooked chimney of black glass with drops still running"""
    m = Model("VolcanicSpout", 259); wlathe(m, [(4.4, -.5), (3.4, 1.0), (2.3, 3.6), (1.9, 7.0), (2.4, 9.8), (3.1, 10.6), (2.2, 10.9), (1.4, 9.4), (0, 9.2)], n=14, rad=lambda a, i: 1 + .13 * sin(4 * a + i * .7), dz=lambda a, i: 1.1 * sin(3 * a) if i in (4, 5, 6) else 0, cols=("basalt_lo", "basalt", "basalt_hi", "basalt", "basalt_lo"), smooth=False); [stal(m, x, y, -.4, h, r, col="basalt", q=x) for x, y, h, r in ((4.6, -1.4, 5.2, 1.5), (-4.4, -.8, 6.8, 1.7), (1.4, 4.4, 4.6, 1.4))]; glow(m); m.lathe([(1.6, 9.6), (0, 10.4)], n=10, **KW("lava")); [lavarun(m, [(3.9, .3), (3.1, 1.4), (2.3, 3.6), (1.95, 7.0), (2.4, 9.6), (2.6, 11.0)], a, .75, .2, .28) for a in (-1.9, -.6, 1.6, 3.4)]; [m.ball((k, k, k * 1.3), (x, y, z), sub=1, **KW("lava")) for x, y, z, k in ((1.4, -.6, 12.4, .5), (-1.2, .2, 13.4, .4), (.2, .4, 14.6, .3))]; m.on("Main"); return m
def ropes():
    """a pillow of cooled lava ropes"""
    m = Model("VolcanicRopes", 261)
    for i, (r, z) in enumerate(((4.6, .2), (3.8, .9), (2.9, 1.5), (2.0, 2.0), (1.1, 2.4))): m.tube([(cos(a) * r * (1 + .10 * sin(3 * a + i)), sin(a) * r * .8 * (1 + .1 * cos(2 * a + i)), z + .12 * sin(4 * a)) for a in (TAU * k / 16 for k in range(17))], .50, 6, "basalt" if i % 2 else "char", hi="basalt_hi" if i % 2 else "char_hi", lo="basalt_lo")
    glow(m); m.lathe([(4.5, .1), (3.6, .8), (2.5, 1.45), (1.4, 2.0), (0, 2.3)], n=14, sy=.8, **KW("lava")); m.on("Main"); return m
def varch2():
    m = Model("VolcanicArch", 21); gate(m, 24, 12.5, "basalt", 4.2); glow(m); Z0 = 13.25; [m.tube([(s * 14.1 + .5 * sin(i * 2.1), -2.22, 1.6 + 2.0 * i) for i in range(6)], [.05, .2, .26, .22, .18, .05], 4, "lava", hi="lava_hi", lo="lava") for s in (-1, 1)]; m.tube([((13.9 + .45 * sin(i * 2.3)) * cos(a), -1.92, Z0 + (13.9 + .45 * sin(i * 2.3)) * sin(a)) for i, a in enumerate(np.linspace(.18, PI - .18, 19))], [.05] + [.2 + .08 * (i % 2) for i in range(17)] + [.05], 4, "lava", hi="lava_hi", lo="lava"); m.on("Main")
    for s in (-1, 1): [m.cyl(r, h + .5, (s * x, y, -.5), (0, 0, x), r * .97, 6, "basalt", bevel=.2, smooth=False, hi="basalt_hi", lo="basalt_lo") for x, y, h, r in ((17.8, -.6, 8, 1.4), (20.2, .2, 5.6, 1.35), (18.8, -2.9, 4, 1.3), (21.2, -2.0, 2.4, 1.2))]
    return m
# ================================================================== SKY
def puffs(m, spec, a="cloud", b="cloudp"): [puff(m, (x, y, z), r, .84, b if i % 3 == 2 else a, 2 if r > 1.7 else 1) for i, (x, y, z, r) in enumerate(spec)]
FOOT = [(-3.6, .3, .6, 2.6), (3.6, .2, .6, 2.7), (0, -2.0, .3, 2.4), (-1.6, 2.2, .5, 2.5), (1.8, 2.1, .5, 2.4), (5.6, -.4, .2, 1.5), (-5.6, -.3, .2, 1.6)]
def ccat(): m = Model("SkyCloudCat", 271); puffs(m, FOOT); catball(m, (0, 0, 5.4), 4.6, "cloud", face="storm_lo", n=18); [m.ball((.8, .3, .5), (s * 2.9, -3.3, 4.6), sub=1, **KW("blossom")) for s in (-1, 1)]; [puff(m, p, r) for p, r in (((4.4, .8, 5), 1.7), ((-4.4, .8, 4.6), 1.9), ((0, 3.4, 5.4), 2.8))]; return m
def cnap():
    m = Model("SkyCloudNap", 272); puffs(m, [(x * 1.3, y * 1.2, z - .2, r) for x, y, z, r in FOOT]); m.ball((5.0, 3.7, 3.1), (.8, .5, 3.4), sub=3, **KW("cloud")); m.ball((2.7, 2.5, 2.2), (-3.4, -1.9, 3.0), sub=3, **KW("cloud")); [ear(m, (-3.4 + s * 1.5, -1.8, 4.4), 1.7, 1.9, 1.0, (0, s * .34, 0), "cloud", inner=None) for s in (-1, 1)]; [m.tube([(-3.4 + s * .95 + .5 * cos(a), -4.25 + .16 * abs(s * .95 + .5 * cos(a)) , 3.1 - .34 * sin(a)) for a in (PI * k / 5 for k in range(6))], .11, 5, "storm_lo", hi="storm_lo", lo="storm_lo") for s in (-1, 1)]; m.ball((.28, .2, .2), (-3.4, -4.36, 2.6), sub=1, **KW("blossom"))
    limb(m, spl([(5.0, .8, 2.6, 1.3), (5.2, -2.0, 2.0, 1.25), (2.6, -3.9, 1.8, 1.15), (-.4, -4.2, 1.8, .9)], 2), ("cloud_lo", "cloudp", "cloud_hi"), 8, end="round"); return m
def cswirl():
    """a little whirlwind made of cloud, wide at the top"""
    m = Model("SkyCloudSwirl", 273); n = 64
    for q, cols in ((0, ("cloudp", "cloud", "cloud_hi")), (PI, ("lilac", "cloudp", "cloud"))): limb(m, [(cos(t * TAU * 2.6 + q) * (.6 + 4.6 * t ** 1.3) + .8 * sin(t * 5), sin(t * TAU * 2.6 + q) * (.6 + 4.6 * t ** 1.3), .4 + 13.5 * t, .55 + 1.0 * sin(PI * min(1, t * 1.02)) ** .7) for t in (i / (n // 2 - 1) for i in range(n // 2))], cols, 7, end="round")
    [star(m, (cos(a) * r, sin(a) * r, z), .5, .25) for a, r, z in ((-1.9, 4.6, 5.0), (-.6, 5.6, 8.4), (1.6, 6.4, 11.0), (3.4, 5.2, 7.2))]; puffs(m, [(x * .75, y * .8, z, r * .7) for x, y, z, r in FOOT]); return m
def ctower():
    m = Model("SkyCloudTower", 274); z = 1.4
    for i, r in enumerate((4.6, 3.8, 3.1, 2.3, 1.5)): puff(m, (.5 * sin(i * 2.4), .4 * cos(i * 2), z), r, .74, ("cloud", "cloudp", "cloud", "lilac", "cloud")[i], 2); z += r * 1.12
    star(m, (.4, 0, z + .9), 1.0, .45); puffs(m, FOOT); return m
def cshroomc():
    """a cloud fish leaping out of the clouds"""
    m = Model("SkyCloudFish", 275); puffs(m, FOOT); M = mat((0, 0, 6.6), (0, .5, 0))
    with moved(m, M): m.ball((4.6, 2.3, 2.9), (0, 0, 0), sub=3, col="cloudp", hi="cloud_hi", lo="lilac"); [m.ball((2.3, .55, 1.15), (5.4, 0, s * 1.5), (0, s * -.75, 0), sub=2, col="blossom", hi="cloudp", lo="blossom_lo") for s in (-1, 1)]; m.ball((1.8, .5, 1.2), (.6, 0, 2.9), (0, .4, 0), sub=2, col="blossom", hi="cloudp", lo="blossom_lo"); [(m.ball((1.1, .4, .6), (.4, s * 2.3, -.7), (s * .5, .5, 0), sub=2, col="blossom", hi="cloudp", lo="blossom_lo"), m.ball((.42, .24, .48), (-2.7, s * 1.72, .7), sub=2, col="storm_lo", hi="storm_lo", lo="iron"), m.ball((.16, .12, .18), (-2.85, s * 1.95, .9), sub=1, col="white"), m.ball((.42, .2, .28), (-2.3, s * 1.92, -.3), sub=1, **KW("blossom"))) for s in (-1, 1)]
    [m.lathe([(0, 0), (.42, .3), (.40, .62), (.14, 1.2), (0, 1.5)], (x, y, z), n=7, **KW("water")) for x, y, z in ((3.4, -2.6, 3.4), (5.0, -1.4, 4.6), (4.4, 1.8, 3.6))]; return m
def crain():
    """a small rain cloud that floats; its drops are all colours"""
    m = Model("SkyCloudRain", 276); puffs(m, [(0, 0, 10, 3.6), (3.4, .2, 9.4, 2.7), (-3.4, .1, 9.4, 2.8), (1.4, -1.6, 9.0, 2.3), (-1.6, 1.4, 9.4, 2.5), (5.6, 0, 8.9, 1.6), (-5.7, .2, 8.9, 1.7)], "cloud", "lilac"); [m.tube([(s * 1.2 + .5 * cos(a), -3.2 + .1, 10.0 + .4 * sin(a)) for a in (PI * k / 5 for k in range(6))], .11, 4, "storm_lo", hi="storm_lo", lo="storm_lo") for s in (-1, 1)]; g = m.rng; i = 0
    for x in (-4.4, -2.6, -.9, .9, 2.6, 4.4):
        for z in (6.4, 4.4, 2.4): k = RB[(i * 3) % 7]; m.lathe([(0, 0), (.42, .3), (.40, .62), (.14, 1.2), (0, 1.5)], (x + g.uniform(-.3, .3), g.uniform(-1.2, 1.2), z + g.uniform(-.7, .7)), n=7, col=k, hi=mix(k, [1, 1, 1], .6), lo=k * .9); i += 1
    return m
def cstorm():
    """a grumpy thundercloud with golden bolts"""
    m = Model("SkyCloudStorm", 277); puffs(m, [(0, 0, 13, 4.4), (4.2, .2, 12.2, 3.3), (-4.2, .1, 12.2, 3.4), (1.8, -1.9, 11.6, 2.8), (-2.0, 1.8, 12, 3.0), (7.0, 0, 11.6, 2.0), (-7.0, .2, 11.6, 2.1)], "storm", "lilac"); [(m.box((1.7, .3, .42), (s * 1.6, -4.05, 14.0), (0, s * .38, 0), bevel=.1, **KW("storm_lo" if 0 else "iron")), m.ball((.4, .2, .46), (s * 1.5, -4.1, 13.0), sub=1, col="iron"),) for s in (-1, 1)]; glow(m)
    for x, y, k in ((0, 0, 1.15), (4.6, .8, .8), (-4.4, -.4, .9)): m.slab([(x_ * k, y_ * k) for x_, y_ in ((-.9, 9.0), (-1.5, 4.6), (-.2, 4.9), (-1.0, 0), (1.7, 6.0), (.3, 5.7), (1.2, 9.0))], .6, (x, y, .4), (PI / 2, 0, .3 * x), "star", bevel=.12, hi="star_hi", lo="star_lo")
    m.on("Main"); return m
def carchc(): m = Model("SkyCloudArch", 278); [puff(m, (cos(a) * 9.5, rr(m, -.6, .6), 1.0 + sin(a) * 11), 3.2 - .5 * sin(a) + rr(m, -.3, .3), .9, ("cloud", "cloudp", "cloud", "lilac")[i % 4], 2) for i, a in enumerate(np.linspace(0, PI, 12))]; puffs(m, [(x, y, .3, r) for x, y, r in ((-11.6, -1.6, 2.4), (-7, 1.8, 2.2), (11.4, -1.8, 2.5), (7.2, 1.6, 2.2))]); return m
def cheartc(): m = Model("SkyCloudHeart", 279); puffs(m, FOOT); [puff(m, (x, 0, z + 3.0), r, .95, c_, 2) for x, z, r, c_ in ((0, 0, 1.5, "blossom"), (-1.2, 1.6, 1.9, "cloudp"), (1.2, 1.6, 1.9, "blossom"), (-2.6, 3.8, 2.4, "blossom"), (2.6, 3.8, 2.4, "cloudp"), (0, 3.4, 2.4, "blossom"), (-2.5, 5.6, 2.2, "cloudp"), (2.5, 5.6, 2.2, "blossom"))]; return m
def ccotton():
    m = Model("SkyCotton", 280); g = m.rng
    for x, y, h, k in ((0, .2, 4.6, 1.1), (1.5, -.5, 3.2, .85), (-1.5, -.2, 3.6, .9), (.4, -1.5, 2.2, .7)): m.on("Leaves"); limb(m, spl([(x * .3, y * .3, -.2, .14), (x * .8, y * .8, h * .6, .11), (x, y, h, .09)], 1), ("sgrs_lo", "sgrs", "sgrs_hi"), 4, end="point"); [N.spade(m, (x * .7, y * .7, h * .5), (0, 0, 1), (cos(a), sin(a), .5), 1.0, .6, .15, tr("sgrs")) for a in (x, x + 2.4)]; [ball2(m, (.62 * k, .58 * k, .55 * k), (x + cos(a) * .5 * k, y + sin(a) * .5 * k, h + .15 * (i % 2)), ("cloud", "cloudp")[i % 2]) for i, a in enumerate((0, 2.1, 4.2))]; ball2(m, .62 * k, (x, y, h + .55 * k), "cloud")
    return m
def chimes():
    m = Model("SkyChimes", 281); K, G = KW("marble"), KW("gold"); [m.cyl(.7, 11, (s * 4.4, 0, -.4), n=9, r2=.55, bevel=.1, **K) and m.lathe([(1.2, -.4), (1.2, .5), (.8, .9)], (s * 4.4, 0, 0), n=9, smooth=False, **G) for s in (-1, 1)]; m.box((11.6, 1.1, .9), (0, 0, 10.5), bevel=.2, **G); [ear(m, (s * 4.4, 0, 11.3), 1.6, 1.9, 1.0, (0, s * .2, 0), "gold") for s in (-1, 1)]
    for i, x in enumerate((-3, -1.8, -.6, .6, 1.8, 3)): l = (3.0, 4.2, 5.4, 5.8, 4.6, 3.4)[i]; k = RB[i]; m.tube([(x, 0, 10.6), (x, 0, 9.6)], .05, 4, "gold"); m.cyl(.36, l, (x, 0, 9.7 - l), n=8, bevel=.06, col=k, hi=mix(k, [1, 1, 1], .5), lo=k * .85)
    puffs(m, [(s * 4.4 + x, y, .3, r) for s in (-1, 1) for x, y, r in ((1.2, -.8, 1.5), (-1.3, .6, 1.6))]); return m
def whale():
    """a cloud whale that swims through the air; its middle is at 0"""
    m = Model("SkyWhale", 282); m.ball((5.2, 9.4, 4.4), (0, 0, 0), sub=3, col="gblue_hi", hi="white", lo="lilac"); m.ball((4.3, 7.6, 3.0), (0, -.9, -1.7), sub=2, **KW("cloud")); limb(m, spl([(0, 7, .4, 3.0), (0, 11.4, 1.6, 1.7), (0, 14.4, 3.8, .8)], 2), ("lilac", "gblue_hi", "cloud"), 9, end="round"); [(m.ball((2.9, 1.5, .55), (s * 2.3, 15.2, 4.6), (0, s * -.25, s * .5), sub=2, col="gblue_hi", hi="white", lo="lilac"), m.ball((3.0, 1.7, .5), (s * 5.8, -1.8, -1.6), (0, s * .5, s * -.4), sub=2, col="gblue_hi", hi="white", lo="lilac"), m.ball((.55, .7, .6), (s * 4.25, -5.6, .3), sub=2, col="storm_lo", hi="storm_lo", lo="iron"), m.ball((.2, .24, .22), (s * 4.62, -5.9, .6), sub=1, col="white"), m.ball((.3, .8, .5), (s * 4.3, -5.0, -1.0), sub=1, **KW("blossom")), ear(m, (s * 2.6, -5.6, 3.2), 2.2, 2.4, 1.3, (0, s * .4, 0), "lilac", inner=None),) for s in (-1, 1)]; puffs(m, [(0, -1.4, 5.4, 1.0), (.5, -1.4, 7.0, 1.3), (-.6, -1.2, 8.2, 1.0), (0, 2, -4.2, 2.6), (2.4, -3, -4.0, 2.2), (-2.6, -1, -4.1, 2.4)]); return m
def kite():
    m = Model("SkyKite", 283); [m.slab(o, .25, (0, 0, 0), (PI / 2 - .3, 0, 0), bevel=.06, **KW(c_)) for o, c_ in (([(0, 0), (2.8, 0), (0, 3.4)], "tpink"), ([(0, 0), (0, 3.4), (-2.8, 0)], "tyel"), ([(0, 0), (0, -4.6), (2.8, 0)], "gblue"), ([(0, 0), (-2.8, 0), (0, -4.6)], "jteal"))]; m.tube([(sin(t * 7) * 1.0, 1.4 + t * 2, -4.4 - t * 9) for t in np.linspace(0, 1, 12)], .08, 4, "white"); [m.box((1.3, .16, .6), (sin(t * 7), 1.4 + t * 2, -4.7 - t * 9), (0, t * 5, 0), bevel=.04, **KW(c_)) for t, c_ in ((.2, "tpink"), (.45, "tyel"), (.7, "gblue"), (.95, "jteal"))]; return m
# ================================================================== GALAXY
AL = KW("alien"); AT = KW("alteal"); HU = KW("hull")
def crater(name, seed, R, goo=None):
    m = Model(name, seed); wlathe(m, [(R * 1.55, -.15), (R * 1.32, R * .06), (R * 1.08, R * .24), (R * .94, R * .22), (R * .80, .12), (0, .08)], n=22, rad=lambda a, i: 1 + .05 * sin(5 * a + i) + .03 * sin(9 * a), cols=("grock_lo", "grock", "grock_hi", "grock_hi", "grock", "grock_lo"), smooth=False); [m.rock((k * 1.2, k, k * .7), (cos(a) * R * 1.35, sin(a) * R * 1.35, -.3), col="grock", cuts=3, seed=i) for i, (a, k) in enumerate(((.4, .22 * R), (2.2, .3 * R), (3.6, .2 * R), (5.0, .26 * R)))]
    if goo: glow(m); m.lathe([(R * .72, .16), (0, .24)], n=14, **KW(goo)); [m.ball((k, k, k * .8), (x * R, y * R, .3), sub=1, **KW(goo)) for x, y, k in ((-.3, .1, .5), (.25, -.2, .7), (.1, .35, .4))]; m.on("Main")
    return m
def bulbs():
    m = Model("GalaxyBulb", 291); [palmleaf(m, (cos(a) * .3, sin(a) * .3, 0), a, 3.0, .7, .8, "alteal", 1.0, 3) for a in (.3, 1.6, 2.9, 4.2, 5.4)]
    for i, (x, y, h, r) in enumerate(((0, .2, 9.2, 1.7), (2.4, -.6, 6.4, 1.25), (-2.3, -.2, 7.2, 1.35), (.8, -2.0, 4.0, .95))): limb(m, spl([(x * .2, y * .2, -.3, .5), (x * .4 - .3, y * .5, h * .4, .3), (x, y, h - r, .24)], 2), ("alien_lo", "alien", "alien"), 6, end="point"); [m.lathe([(r * .4, -r * .9), (r * .95, -r * .3), (r * 1.1, r * .1)], (x, y, h), n=8, smooth=False, **AL)]; glow(m); m.ball((r * .86, r * .86, r * 1.05), (x, y, h + r * .2), sub=2, **KW(("alteal", "gpink")[i % 2])); m.on("Main")
    return m
def eyeplant():
    """a curious alien plant: every stalk ends in an eye"""
    m = Model("GalaxyEyes", 293); wlathe(m, [(3.0, -.4), (2.7, .8), (1.7, 1.9), (0, 2.3)], n=12, rad=lambda a, i: 1 + .08 * sin(5 * a), cols=tr("alien"), smooth=False)
    for x, y, h, r in ((0, .4, 8.0, 1.15), (2.6, -.4, 5.8, .95), (-2.6, -.2, 6.4, 1.0), (1.0, -1.8, 3.9, .75), (-1.2, -1.7, 4.6, .7)): limb(m, spl([(x * .3, y * .3, 1.2, .5), (x * .95, y, h * .5, .3), (x, y, h, .28)], 2), ("alien_lo", "alien", "alien_hi"), 6, end="point"); m.ball(r, (x, y, h + r * .6), sub=2, col="white", hi="white", lo="hull"); m.ball((r * .5, r * .2, r * .52), (x, y - r * .86, h + r * .62), sub=1, **KW("gviol")); m.ball((r * .24, r * .14, r * .30), (x, y - r * 1.0, h + r * .62), sub=1, col="iron_lo", hi="iron_lo", lo="iron_lo"); m.lathe([(r * 1.06, 0), (r * 1.0, r * .45), (r * .55, r * .92), (0, r * 1.08)], (x, y + r * .05, h + r * .72), (.35 * -1, 0, 0), 10, **AL)
    return m
def tentacle():
    m = Model("GalaxyTentacle", 295); crater_ = [m.rock((2.2, 1.9, 1.4), (cos(a) * 3.0, sin(a) * 2.8, -.4), (0, 0, a), col="grock", cuts=3, seed=int(a * 9)) for a in (0, 1, 2, 3.1, 4.2, 5.3)]
    for a, H, k in ((-1.9, 11, 1.1), (-.4, 8.4, .9), (1.3, 9.6, 1.0), (2.8, 7.6, .85)):
        d = V((cos(a), sin(a), 0)); pr = [(*(d * r + V((0, 0, h * H))), w * k) for r, h, w in ((.7, -.04, 1.15), (1.3, .28, .95), (1.7, .55, .78), (2.6, .82, .60), (4.0, .97, .46), (5.4, .90, .34), (5.7, .72, .24), (4.9, .66, .12))]; pp = spl(pr, 2); limb(m, pp, ("gviol_lo", "gviol", "gpink"), 8, end="round"); glow(m); [m.ball((q[3] * .34,) * 3, tuple(V(q[:3]) + d * q[3] * .85), sub=1, **KW("alteal")) for q in pp[2:-4:2]]; m.on("Main")
    return m
def dome():
    """a glass dome with a small garden: somebody lives here"""
    m = Model("GalaxyDome", 297); m.lathe([(7.4, -.4), (7.4, .8), (6.8, 1.4), (6.2, 1.4), (6.0, .8), (0, .8)], n=16, smooth=False, **HU); glow(m); [m.ball((.34, .34, .34), (cos(a) * 7.3, sin(a) * 7.3, .5), sub=1, col="alteal_hi") for a in (TAU * i / 8 for i in range(8))]; m.on("Leaves"); crown(m, [((-.8, .6, 5.2), (2.2, 2.0, 1.4), "jleaf"), ((.9, 0, 4.6), (1.6, 1.5, 1.1), "jlime")], 60, 1.5); m.on("Main"); limb(m, [(0, .3, .6, .5), (-.3, .3, 4, .3)], JB, 6, end="point"); moss(m, (0, 0, .8), 5, 5, .5, .1, 12, 4, "jlime"); [m.cyl(.09, 1.1, (x, y, 1.0), n=5, bevel=0, **KW("jleaf")) and ball2(m, .42, (x, y, 2.3), c_) for x, y, c_ in ((2.8, -2.2, "tred"), (3.6, -.8, "tyel"), (-2.8, -2.6, "tpink"))]
    [m.tube([(cos(a) * 6.4 * cos(e), sin(a) * 6.4 * cos(e), 1.3 + 6.4 * sin(e)) for e in np.linspace(0, PI / 2, 7)], .16, 4, "hull", hi="hull_hi", lo="hull_lo") for a in (TAU * i / 8 for i in range(8))]; m.tube([(cos(a) * 5.0, sin(a) * 5.0, 5.3) for a in (TAU * i / 16 for i in range(17))], .14, 4, "hull", hi="hull_hi", lo="hull_lo"); m.on("Glass", transparency=.72, ao=False); m.lathe([(6.3 * cos(e), 1.3 + 6.3 * sin(e)) for e in np.linspace(0, PI / 2 - .001, 7)] , n=16, col="gblue_hi", hi="white", lo="alteal_hi"); m.on("Main"); m.box((3.4, 2.4, 3.4), (0, -7.0, -.2), bevel=.4, **HU); m.cyl(1.2, .2, (0, -8.1, 1.7), (PI / 2, 0, 0), n=12, bevel=.05, **KW("gblue")); return m
def saucer(m, k=1.0, z=0, legs=False):
    """a flying saucer with an open cockpit under its dome: a seat, a dashboard and a joystick. The pilot is a real cat (pilots.py)"""
    with moved(m, mat((0, 0, z)) @ Matrix.Scale(k, 4)):
        m.lathe([(0, -1.5), (2.4, -1.4), (5.2, -.4), (6.6, .15), (6.7, .45), (5.4, .95), (3.6, 1.5), (3.35, 1.78), (3.0, 1.78), (2.85, .8), (0, .8)], n=20, smooth=False, **HU); m.lathe([(6.6, .05), (7.0, .2), (7.0, .42), (6.6, .55)], n=20, smooth=False, **KW("gpink")); m.lathe([(3.3, 1.7), (3.5, 1.82), (3.4, 2.02), (3.1, 2.02), (2.98, 1.7)], n=20, smooth=False, **KW("gpink"))
        m.lathe([(0, .8), (1.75, .8), (1.8, 1.0), (1.55, 1.12), (0, 1.12)], (0, .45, 0), n=12, smooth=False, **KW("gviol")); m.tube([(cos(a) * 1.75, .45 + sin(a) * 1.55, 1.75) for a in (PI * i / 8 for i in range(9))], .34, 6, "gviol", hi="gviol_hi", lo="gviol_lo")
        m.box((3.2, .7, .95), (0, -2.15, .8), (-.35, 0, 0), bevel=.12, **HU); m.tube([(0, -1.55, .9), (0, -1.6, 1.75)], .09, 5, "iron"); m.ball(.2, (0, -1.6, 1.85), sub=1, **KW("tred"))
        glow(m); [m.ball((.15, .15, .10), (x, -2.02, 1.86), sub=1, col=q, hi=q, lo=q) for x, q in ((-1.2, "star_hi"), (-.75, "alteal_hi"), (.75, "gpink_hi"), (1.2, "star_hi"))]; [m.ball((.42, .42, .3), (cos(a) * 5.0, sin(a) * 5.0, 1.15), sub=1, col=("star", "alteal", "gpink")[i % 3] + "_hi", hi="white", lo=("star", "alteal", "gpink")[i % 3]) for i, a in enumerate(TAU * q / 12 for q in range(12))]; m.lathe([(0, -1.62), (2.0, -1.55), (2.3, -1.4)], n=14, **KW("alien")); m.on("Main")
        m.on("Glass", transparency=.78, ao=False); m.lathe([(3.2, 1.9), (3.25, 3.2), (2.85, 4.5), (1.85, 5.5), (0, 5.95)], n=18, col="gblue_hi", hi="white", lo="alteal_hi"); m.on("Main")
        if legs: [(m.tube([(cos(a) * 3.6, sin(a) * 3.6, -.8), (cos(a) * 6.0, sin(a) * 6.0, -5.4)], .3, 6, "hull", hi="hull_hi", lo="hull_lo"), m.lathe([(1.2, 0), (1.0, .4), (0, .6)], (cos(a) * 6.0, sin(a) * 6.0, -5.7), n=9, smooth=False, **HU),) for a in (-PI / 2 + TAU * i / 3 + PI / 3 for i in range(3))]
def ufo(): m = Model("GalaxyUFO", 299); saucer(m, 1.0, 0); return m
def ufoland():
    """a landed saucer with its ramp; its pilot (pilots.py) stands beside it, waving"""
    m = Model("GalaxyUFOLanded", 301); saucer(m, 1.35, 7.4, True); [m.box((3.0, 1.0, .3), (0, -3.4 - 1.05 * i, 5.0 - .75 * i), bevel=.06, **HU) for i in range(7)]; [m.tube([(s * 1.6, -3.2, 5.4), (s * 1.6, -10.4, .2)], .16, 4, "gpink", hi="gpink_hi", lo="gpink_lo") for s in (-1, 1)]; return m
def dish():
    m = Model("GalaxyDish", 303); [m.tube([(0, 0, 6.0), (cos(a) * 4.0, sin(a) * 4.0, -.3)], .34, 6, "hull", hi="hull_hi", lo="hull_lo") for a in (.5, 2.6, 4.7)]; m.cyl(1.1, 1.6, (0, 0, 5.4), n=10, **KW("gpink")); rot = (.62, 0, 0); at = (0, -.4, 7.6); wlathe(m, [(0, 0), (2.6, .35), (4.8, 1.5), (6.2, 3.2), (6.5, 3.3), (5.0, 1.9), (2.6, .75), (0, .4)], at, rot, 18, cols=("hull_lo", "hull", "hull_hi", "gpink", "hull_hi", "hull"), smooth=False); M = mat(at, rot); [m.tube([M @ V((cos(a) * 4.8, sin(a) * 4.8, 1.8)), M @ V((0, 0, 5.4))], .13, 4, "hull") for a in (0, 2.1, 4.2)]; glow(m); m.ball(.62, tuple(M @ V((0, 0, 5.5))), sub=1, **KW("star")); m.on("Main"); m.box((2.6, 1.8, 3.0), (-3.6, -2.4, -.2), (0, 0, .4), bevel=.2, **HU); glow(m); m.box((1.7, .2, 1.1), (-3.2, -3.35, 1.4), (0, 0, .4), bevel=.04, col="alteal_hi"); m.on("Main"); return m
def astrocat():
    """a cat in a space suit who has just planted a flag"""
    m = Model("GalaxyAstronaut", 305); m.lathe([(4.6, -.4), (4.4, .5), (3.6, .9), (0, .95)], n=14, smooth=False, **KW("grock")); z = .9; m.ball((2.0, 1.75, 2.3), (0, 0, z + 3.0), sub=2, **HU); [(m.ball((.95, 1.15, .7), (s * 1.1, -.4, z + .55), sub=2, **HU), m.lathe([(.98, 0), (1.05, .2), (.98, .4)], (s * 1.1, 0, z + 1.1), n=10, smooth=False, **KW("torange")),) for s in (-1, 1)]; m.box((2.8, 1.3, 2.9), (0, 1.7, z + 2.0), bevel=.35, **HU); m.box((1.5, .5, .9), (0, -1.6, z + 2.8), bevel=.12, **KW("gblue")); glow(m); [m.ball(.15, (x, -1.92, z + 3.3), sub=1, col=c_, hi=c_, lo=c_) for x, c_ in ((-.4, "tred"), (0, "star"), (.4, "alien"))]; m.on("Main")
    catball(m, (0, -.2, z + 6.4), 1.85, "torange", face="iron_lo", n=14); m.lathe([(1.9, 0), (2.1, .2), (1.9, .5)], (0, -.1, z + 4.75), n=14, smooth=False, **KW("torange")); m.tube([(1.7, 0, z + 3.9), (2.9, -.6, z + 4.4), (3.7, -.9, z + 5.2)], [.72, .62, .66], 7, "hull", hi="hull_hi", lo="hull_lo"); m.tube([(-1.7, 0, z + 3.7), (-2.6, -.7, z + 2.6)], [.7, .62], 7, "hull", hi="hull_hi", lo="hull_lo"); m.cyl(.16, 12.5, (3.8, -1.0, -.3), n=6, bevel=0, **KW("gold")); m.slab([(0, 0), (4.6, .3), (4.2, 1.6), (4.8, 3.0), (0, 3.1)], .18, (3.9, -1.0, 9.0), (PI / 2, 0, 0), bevel=.05, **KW("tpink")); m.paw(.95, (6.0, -1.22, 10.5), (PI / 2, 0, 0), .08, "white"); limb(m, spl([(0, 2.2, z + 1.2, .4), (-1.6, 3.4, z + 1.8, .38), (-2.2, 3.4, z + 3.6, .3)], 2), ("torange_lo", "torange", "torange_hi"), 6, end="round"); m.on("Glass", transparency=.7, ao=False); m.ball((2.75, 2.65, 2.6), (0, -.2, z + 6.7), sub=3, col="gblue_hi", hi="white", lo="alteal_hi"); m.on("Main"); return m
def rover():
    m = Model("GalaxyRover", 307); [m.cyl(1.25, 1.0, (s * 2.5 + (0 if s > 0 else -1.0), y, 1.1), (0, PI / 2, 0), n=12, bevel=.2, **I_) and m.cyl(.6, 1.15, (s * 2.5 + (-.08 if s > 0 else -1.08), y, 1.1), (0, PI / 2, 0), n=8, bevel=.08, **KW("gold")) for s in (-1, 1) for y in (-3, 0, 3)]; m.box((4.6, 8.0, 1.5), (0, 0, 1.5), bevel=.3, **HU); m.box((3.4, 3.0, 1.6), (0, 2.0, 2.9), bevel=.3, **KW("gpink")); m.slab([(-3.4, -2.2), (3.4, -2.2), (3.4, 2.2), (-3.4, 2.2)], .2, (0, 2.2, 5.4), (.2, 0, 0), bevel=.05, **KW("gblue")); m.cyl(.2, 1.4, (0, 2.0, 4.3), n=6, bevel=0, **I_); m.cyl(.28, 3.4, (0, -2.4, 2.9), n=7, bevel=0, **HU); m.box((2.4, 1.3, 1.5), (0, -2.6, 6.1), bevel=.35, **HU); [(m.cyl(.46, .4, (s * .58, -3.15, 6.85), (PI / 2, 0, 0), n=10, bevel=.05, **I_), ear(m, (s * .8, -2.5, 7.4), .9, 1.0, .5, (0, s * .3, 0), "hull"),) for s in (-1, 1)]; glow(m); [m.ball((.32, .14, .32), (s * .58, -3.55, 6.85), sub=1, col="alteal_hi") for s in (-1, 1)]; m.ball(.3, (1.6, 3.4, 6.2), sub=1, **KW("tred")); m.on("Main"); m.tube([(1.6, 3.4, 4.4), (1.6, 3.4, 6.0)], .07, 4, "iron"); return m
def moonrock(name, seed, R):
    m = Model(name, seed); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1); H = [V((cos(a) * cos(e), sin(a) * cos(e), sin(e))) for a, e in ((-1.6, .3), (-.6, .7), (.5, .2), (1.6, .5), (2.7, .3), (-2.5, .75), (0, 1.3), (-1.0, -.1))]; L_ = {}
    for v in bm.verts: d = v.co.normalized(); q = min((d - h).length / (.42 - .05 * (i % 4)) for i, h in enumerate(H)); k = 1 + .05 * noise.noise(d * 2.2 + V((seed, 0, 0))) - (.17 * (1 - q ** 2) if q < 1 else -.05 * max(0, 1 - (q - 1) * 4)); v.co = V((d.x * R * 1.2 * k, d.y * R * k, max(-.5, d.z * R * .82 * k + R * .5))); L_[v.co.copy().freeze()] = q
    bm.normal_update(); put(m, bm, lambda co, f: mix(P["grock_lo"], mix(P["grock"], P["grock_hi"], min(1, max(0, co.z / R * .8))), min(1, .35 + L_[co.copy().freeze()] * .6)), Matrix(), True); return m
def antgrass(): m = Model("GalaxyGrass", 65).on("Leaves"); blades(m, 7, 1.7, .36, .5, .8, cols=("alteal_lo", "alteal", "alteal_hi")); [(m.tube([(0, 0, 0), (x * .6, y * .6, h * .6), (x, y, h)], .06, 4, "alien", hi="alien_hi", lo="alien_lo"), m.ball(.2, (x, y, h), sub=1, **KW("star")),) for x, y, h in ((.6, -.3, 2.4), (-.7, .1, 2.1), (.1, .7, 2.7))]; return m
def astarfl():
    m = Model("GalaxyFlowers", 63).on("Leaves"); blades(m, 7, 1.2, .5, .5, .9, cols=("alien_lo", "alien", "alien_hi"))
    for x, y, h, col in ((0, .1, 3.0, "star"), (1.1, -.3, 2.1, "gpink"), (-1.1, -.2, 2.5, "alteal"), (.2, -.9, 1.4, "star")): m.on("Leaves"); N.stem(m, (x * .5, y * .5, 0), (x, y, h), .09, col="alien", lo="alien_lo"); glow(m); star(m, (x, y - .05, h + .35), .66, .3, col, x * .3, k=.5)
    m.on("Main"); return m
def blackhole():
    """a black hole with its burning ring; middle at 0, about 40 wide"""
    m = Model("GalaxyBlackHole", 309); m.ball(6.0, (0, 0, 0), sub=3, col=hx("06040C"), hi=hx("120A20"), lo=hx("020104")); glow(m); n = 40
    for r0, r1, a, b, h in ((6.4, 7.1, "star_hi", "star", .1), (8.4, 11.5, "star_hi", "torange_hi", .5), (11.9, 15.5, "torange_hi", "torange", .35), (15.9, 19.5, "torange", "tred", .15)):
        vs = [(cos(TAU * j / n) * r * (1 + .02 * sin(j * 1.7)), sin(TAU * j / n) * r * (1 + .02 * sin(j * 1.7)), z) for r, z in ((r0, 0), ((r0 + r1) / 2, h), (r1, 0), ((r0 + r1) / 2, -h)) for j in range(n)]; K = [mix(P[a], P[b], t) for t in (0, .5, 1, .5)]; raw(m, vs, [[n * q + j, n * q + (j + 1) % n, n * ((q + 1) % 4) + (j + 1) % n, n * ((q + 1) % 4) + j] for q in range(4) for j in range(n)], [K[i // n] * (.82 + .18 * sin(i * .9) ** 2) for i in range(4 * n)])
    m.tube([(cos(a) * 7.6, 0, sin(a) * 7.6) for a in (TAU * i / 32 for i in range(33))], .5, 5, "star_hi", hi="star_hi", lo="star"); m.on("Main"); return m
def comet():
    m = Model("GalaxyComet", 311); m.rock((5, 4.6, 4.4), (0, 0, -2.2), col="grock", cuts=6, seed=3); glow(m); [wlathe(m, [(0, -r * .8), (r * .75, -r * .55), (r, 0), (r * 1.05, 2), (r * .7, L * .45), (0, L)], (x, .5, z), (-PI / 2, 0, 0), 10, cols=c_) for r, L, x, z, c_ in ((2.9, 26, 0, 0, ("white", "alteal_hi", "gblue", "gblue_lo")), (1.6, 19, 2.0, .9, ("alteal_hi", "gblue_hi", "gblue")), (1.5, 21, -1.9, -.8, ("star_hi", "gpink_hi", "gpink")))]; m.on("Main"); return m
def glamp2():
    m = Model("GalaxyLamp", 67); m.lathe([(1.6, -.4), (1.6, .35), (1.25, .7), (0, .7)], n=8, smooth=False, **HU); m.cyl(.42, 6.4, (0, 0, .6), n=8, r2=.3, bevel=.1, **HU); m.lathe([(.4, 6.8), (1.0, 7.2), (1.1, 7.5), (0, 7.5)], n=10, smooth=False, **KW("gpink")); m.lathe([(.7, 9.9), (.4, 10.4), (0, 10.5)], n=10, smooth=False, **KW("gpink")); m.tube([(0, 0, 10.4), (0, 0, 11.6)], .08, 4, "hull"); glow(m); m.ball((1.0, 1.0, 1.3), (0, 0, 8.7), sub=2, **KW("alteal")); m.ball(.25, (0, 0, 11.7), sub=1, **KW("star")); m.on("Main"); return m
def gstone(name, seed): return moonrock(name, seed, 2.6 if name.endswith("A") else 1.7)
O = lambda f, *a: (lambda: f(*a))
JN = dict(JungleGiant=O(giant, "JungleGiant", 201), JungleGiantB=O(giant, "JungleGiantB", 202, 54, -2.2), JungleTree=O(tree, "JungleTree", 203), JungleFig=fig, JungleCanopyA=O(canopy, "JungleCanopyA", 206, CA), JungleCanopyB=O(canopy, "JungleCanopyB", 208, CB), JunglePond=pond, JungleStump=stump, JungleHollowLog=hollowlog, JunglePitcher=pitcher,
    ParrotRed=O(bird, "ParrotRed", 215, "tred", "tred", "tyel", "gblue"), ParrotBlue=O(bird, "ParrotBlue", 216, "gblue", "gblue", "alteal", "tyel", "iron"), ParrotGreen=O(bird, "ParrotGreen", 217, "jlime", "jlime", "tred", "gblue", "torange"))
CV = dict(CavernHeart=cheart2, CavernSpan=span2, CavernPillar=cpillar, CavernShroomA=cshA, CavernShroomB=cshB, CavernShelf=cshelf, CavernFlowers=ccaps, CavernGrass=ctuft, CavernFern=fernc, CavernStalagA=O(cstal, "CavernStalagA", 63, [(0, 0, 19, 3.6), (3.6, -.8, 10, 2.2), (-3.2, -.9, 7, 1.8)]), CavernStalagB=O(cstal, "CavernStalagB", 64, [(0, 0, 9.5, 2.1), (-2.0, -.6, 5.5, 1.3), (1.9, -.5, 4.2, 1.1)]),
    CavernBat=bat, CavernRoost=roost, CavernWeb=web, CavernSpider=spider, CavernTimber=timber, CavernOre=ore, CavernCart=orecart, CavernBarrels=barrels, CavernDrill=drill, CavernSnail=snail, CavernLamp=clamp2, CavernPool=cpool2, CavernTunnel=ctunnel2, CavernFossil=fossil2, CavernHoist=hoist2)
EA = [(6.0, 3.3, 6.6, .75, .62), (8.6, -.3, 6.4, .85, .56), (11.0, 1.6, 5.0, 1.0, .46), (12.6, 4.4, 4.4, 1.1, .4)]; EB = [(7.0, .2, 7.6, .55, .7), (9.4, 2.9, 6.2, .7, .56), (9.0, 4.6, 4.8, .9, .44)]
VO = dict(CharTreeA=O(burnt, "CharTreeA", 251, 18, False, EA, ((-1.5, 1.5, 9), (.6, 4, 12), (2.8, 2, 7))), CharTreeB=O(burnt, "CharTreeB", 252, 12.5, True, EB, ((-1.7, 1.2, 8), (.4, 5, 11.5), (2.6, 2, 9))), CharStump=stumpv, CharLog=logv, VolcanicNest=eggs, VolcanicSpout=spout, VolcanicRopes=ropes, VolcanicArch=varch2)
SK = dict(SkyCloudCat=ccat, SkyCloudNap=cnap, SkyCloudSwirl=cswirl, SkyCloudTower=ctower, SkyCloudFish=cshroomc, SkyCloudRain=crain, SkyCloudStorm=cstorm, SkyCloudArch=carchc, SkyCloudHeart=cheartc, SkyCotton=ccotton, SkyChimes=chimes, SkyWhale=whale, SkyKite=kite)
GA = dict(GalaxyCrater=O(crater, "GalaxyCrater", 289, 6), GalaxyCraterGoo=O(crater, "GalaxyCraterGoo", 290, 5, "alien"), GalaxyBulb=bulbs, GalaxyEyes=eyeplant, GalaxyTentacle=tentacle, GalaxyDome=dome, GalaxyUFO=ufo, GalaxyUFOLanded=ufoland, GalaxyDish=dish, GalaxyAstronaut=astrocat, GalaxyRover=rover, GalaxyMoonRockA=O(moonrock, "GalaxyMoonRockA", 5, 3.4), GalaxyMoonRockB=O(moonrock, "GalaxyMoonRockB", 9, 1.9), GalaxyGrass=antgrass, GalaxyFlowers=astarfl, GalaxyBlackHole=blackhole, GalaxyComet=comet, GalaxyLamp=glamp2,
    GalaxyPortal=gportal, GalaxyOrrery=gorrery, GalaxyRocket=rocket, GalaxyObservatory=telescope)
SET = os.environ.get("SET", "JCVSG"); MG = {}
for k, d in zip("JCVSG", (JN, CV, VO, SK, GA)): MG.update(d if k in SET else {})
main(os.environ.get("SHEET", "zone_g_" + SET), MG, px=400, cols=5, views=eval(os.environ.get("VIEWS", "((-28, 22),)")))
