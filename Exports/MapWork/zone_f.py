# More variety for the five newest zones (owner request 2026-12-23): set pieces that only one zone has, and the three caves again.
# Run: blender -b -t 3 --factory-startup -P zone_f.py -- [Names] --sheet
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = [open(os.path.join(_H, f), encoding="utf-8").read() for f in ("zone_d.py", "zone_e.py")]
exec(compile(_t[0][:_t[0].rindex("\nmain(")], "zone_d.py", "exec")); exec(compile(_t[1][:_t[1].rindex("\nmain(")], "zone_e.py", "exec"))
KW = lambda n: dict(col=n, hi=n + "_hi", lo=n + "_lo")
def eyesmile(m, x, y, z, r, col, up=True):
    """a happy closed eye: a small arc on a flat front"""
    m.tube([(x + r * cos(a), y, z + r * .8 * sin(a) * (1 if up else -1)) for a in (PI * k / 5 for k in range(6))], r * .20, 5, col, hi=col, lo=col)
def totem():
    """three carved cat heads on top of each other"""
    m = Model("JungleTotem", 101); jstones(m, [((7.0, 6.4, 1.4), (0, 0, -.5), 0)]); z = .8
    for i, (col, w, h) in enumerate((("jteal", 5.6, 4.6), ("torange", 5.0, 4.2), ("tpink", 4.4, 3.8))):
        f = -w * .46; m.box((w * 1.06, w * .96, .7), (0, 0, z), bevel=.2, **KW("jbark")); z += .6; m.box((w, w * .9, h), (0, 0, z), bevel=.7, taper=.94, wob=.06, **KW(col)); m.box((w * .46, .9, h * .34), (0, f - .2, z + h * .16), bevel=.25, **KW("bone")); m.ball((w * .09, .22, w * .06), (0, f - .72, z + h * .46), sub=1, **KW("jbark"))
        for s in (-1, 1):
            if i == 1: eyesmile(m, s * w * .27, f + .02, z + h * .58, w * .11, "jbark_lo")
            else: m.ball((w * .13, .30, w * .15), (s * w * .27, f + .12, z + h * .62), sub=2, col="bone_hi", hi="bone_hi", lo="bone"); m.ball((w * .06, .2, w * .11), (s * w * .27, f - .14, z + h * .62), sub=1, col="jbark_lo", hi="jbark_lo", lo="jbark_lo")
            for q in (0, 1): m.box((w * .16, .22, .30), (s * w * .40, f - .05, z + h * (.22 + .14 * q)), (0, s * -.25, 0), bevel=.06, **KW("bone"))
        z += h
    for s in (-1, 1):
        ear(m, (s * 1.35, 0, z - .1), 1.9, 2.2, 1.4, (0, s * .16, 0), "tpink"); m.slab([(0, 0), (4.6, 1.4), (4.9, 2.6), (3.6, 2.4), (3.4, 3.4), (2.2, 2.9), (1.4, 3.4), (0, 2.6)] if s > 0 else [(0, 2.6), (-1.4, 3.4), (-2.2, 2.9), (-3.4, 3.4), (-3.6, 2.4), (-4.9, 2.6), (-4.6, 1.4), (0, 0)], .7, (s * 2.1, .35, 6.6), (PI / 2, 0, 0), bevel=.16, **KW("tyel"))
    moss(m, (0, .3, z - .05), 1.7, 1.6, .5, .6, 10, 3, "jlime"); hang(m, (2.7, -2.4, 6.0), 4.2, 5); hang(m, (-2.3, -2.2, 10.6), 4.6, 5); return m
def treehouse():
    """a hut in a thick jungle tree, with a ladder"""
    m = Model("JungleTreehouse", 102); limb(m, spl([(0, .8, -.6, 2.8), (.2, .9, 5, 2.1), (-.2, 1.2, 12, 1.8), (.3, 1.6, 20, 1.3), (0, 1.6, 25, .8)], 2), JB, 9, end="point"); [fin(m, a, 2.2, h, 3.0, 1.1, cy=.8) for a, h in ((-1.0, 7), (.6, 6), (2.0, 7.5), (3.5, 6.5), (4.6, 5.5))]
    W = KW("wood"); m.lathe([(0, 0), (6.4, 0), (6.6, .25), (6.6, .7), (0, .8)], (0, .4, 10.0), n=14, smooth=False, **W); [m.tube([(cos(a) * 1.7, .9 + sin(a) * 1.7, 6.2), (cos(a) * 5.4, .4 + sin(a) * 5.4, 10.1)], .34, 5, "jbark", hi="jbark_hi", lo="jbark_lo") for a in (TAU * k / 6 + .3 for k in range(6))]
    m.box((6.6, 5.6, 5.0), (0, .6, 10.7), bevel=.3, taper=.95, wob=.05, **KW("bone")); [m.box((.6, .6, 5.2), (x, y, 10.7), bevel=.12, **KW("jbark")) for x in (-3.2, 3.2) for y in (-2.1, 3.3)]
    m.slab([(-1.1, 0), (1.1, 0), (1.1, 2.4), (.6, 3.1), (-.6, 3.1), (-1.1, 2.4)], .3, (-1.2, -2.1, 10.8), (PI / 2, 0, 0), bevel=.08, **KW("jbark")); m.on("Main"); glow(m); m.cyl(.85, .24, (1.7, -2.08, 13.2), (PI / 2, 0, 0), n=12, bevel=.06, col="star_hi", hi="star_hi", lo="star"); m.on("Main"); m.cyl(1.12, .20, (1.7, -2.04, 13.2), (PI / 2, 0, 0), n=12, bevel=.06, **KW("jbark"))
    for i, (r, h) in enumerate(((5.6, 2.3), (4.5, 2.2), (3.1, 2.4))): wlathe(m, [(r, 0), (r * .98, .4), (r * .60, h)], (0, .6, 15.3 + i * 1.75), n=14, rad=lambda a, j: 1 + (.045 * sin(7 * a + i) if j < 2 else 0), cols=("jlime_lo", "jleaf", "jlime"), smooth=False)
    [ear(m, (s * 2.4, -1.4, 18.0), 1.9, 2.2, 1.2, (-.1, s * .34, 0), "jlime") for s in (-1, 1)]
    for a in [TAU * k / 11 + .3 for k in range(11)]:
        if abs(((a + PI / 2 + PI) % TAU) - PI) > .42: m.box((.36, .36, 2.0), (cos(a) * 6.1, .4 + sin(a) * 6.1, 10.7), bevel=.08, **W)
    rail = [(cos(a) * 6.1, .4 + sin(a) * 6.1, 12.6) for a in np.linspace(-PI / 2 + .42, 1.5 * PI - .42, 19)]; m.tube(rail, .17, 5, "bone", hi="bone_hi", lo="bone_lo")
    for s in (-1, 1): m.tube([(s * .85, -8.6, -.4), (s * .75, -6.3, 11.4)], .2, 5, "wood", hi="wood_hi", lo="wood_lo")
    [m.box((1.9, .34, .30), (0, -8.45 + 2.2 * t, 10.4 * t + .3), bevel=.08, **W) for t in np.linspace(.03, .97, 9)]
    m.on("Leaves"); crown(m, [((6.4, 2.2, 23), (5.2, 4.6, 2.4), "jleaf"), ((-6.4, 2.6, 23.6), (5.2, 4.8, 2.5), "jteal"), ((0, 6.6, 23.4), (5.4, 4.4, 2.5), "jleaf"), ((0, 1.2, 26.6), (6.4, 5.8, 2.9), "jlime")], 210, 3.4); [hang(m, p, L, 6, w=1.2) for p, L in (((9.4, .4, 22.4), 7), ((-9.6, .8, 22.8), 8.5))]; return m
def hoist():
    """a miners' lift: a timber frame with a wheel, a rope and a bucket of crystals, lanterns, crates and a pickaxe"""
    m = Model("CavernHoist", 103); W, I = KW("wood"), KW("iron")
    for s in (-1, 1):
        for y in (-2.2, 2.2): m.tube([(s * 4.6, y, -.4), (s * 2.6, y * .55, 10.6)], [.55, .42], 6, "wood", hi="wood_hi", lo="wood_lo", smooth=False)
        m.box((.5, 4.0, .5), (s * 3.9, 0, 3.4), bevel=.1, **W); m.box((.45, 2.9, .45), (s * 3.2, 0, 7.2), bevel=.1, **W)
    for y in (-1.2, 1.2): m.box((7.0, .7, .8), (0, y, 10.3), bevel=.14, wob=.03, **W)
    m.lathe([(1.0, 0), (1.9, 0), (2.0, .25), (1.7, .45), (2.0, .65), (1.9, .9), (1.0, .9)], (0, .45, 11.6), (PI / 2, 0, 0), 14, "iron", smooth=False, hi="iron_hi", lo="iron_lo"); [m.box((3.4, .3, .34), (0, 0, 11.43), (0, a, 0), bevel=.05, **KW("gold")) for a in (.2, .2 + PI / 3, .2 + 2 * PI / 3)]
    m.cyl(.3, 3.0, (0, 1.5, 11.6), (PI / 2, 0, 0), n=6, bevel=0, **KW("gold")); m.tube([(-1.75, 0, 11.6), (-1.75, 0, 6.0)], .13, 5, "bone", hi="bone_hi", lo="bone_lo")
    m.lathe([(0, 0), (1.35, 0), (1.75, 2.3), (1.9, 2.5), (1.6, 2.6), (0, 2.0)], (-1.75, 0, 2.6), n=12, smooth=False, **W); m.lathe([(1.5, 0), (1.66, 0), (1.72, .4), (1.55, .4)], (-1.75, 0, 3.2), n=12, smooth=False, **I); m.tube([(-1.75 + 1.7 * cos(a), 0, 5.1 + 1.2 * sin(a)) for a in (PI * k / 6 for k in range(7))], .13, 5, "iron", hi="iron_hi", lo="iron_lo"); cluster(m, [(.5, .4, .3, 2.0, .5), (2.4, .5, .35, 1.7, .46), (4.2, .5, .35, 2.2, .52)], (-1.75, 0, 4.6), XC)
    m.box((2.6, 2.4, 2.2), (2.3, -1.2, -.05), (0, 0, .25), bevel=.18, wob=.04, **W); m.box((1.9, 1.8, 1.7), (2.2, -1.1, 2.1), (0, 0, -.2), bevel=.15, wob=.04, **W); [m.box((2.8, .26, .34), (2.3 + sin(.25) * 1.25, -1.2 - 1.25, z), (0, 0, .25), bevel=.05, **I) for z in (.25, 1.4)]
    m.tube([(5.6, -2.0, -.2), (4.7, -1.5, 4.4)], .2, 6, "wood", hi="wood_hi", lo="wood_lo"); m.tube([(3.5, -1.9, 3.7), (4.2, -1.6, 4.5), (4.8, -1.5, 4.6), (5.5, -1.4, 4.2), (6.1, -1.3, 3.3)], [.06, .28, .36, .28, .06], 5, "iron", hi="iron_hi", lo="iron_lo", smooth=False)
    m.tube([(3.3, -1.3, 10.3), (3.3, -2.3, 10.2), (3.3, -2.3, 9.5)], .11, 5, "iron"); m.box((1.3, 1.3, .3), (3.3, -2.3, 9.2), bevel=.08, **I); m.box((1.2, 1.2, .25), (3.3, -2.3, 7.7), bevel=.08, **I); glow(m); m.ball((.52, .52, .66), (3.3, -2.3, 8.55), sub=2, col="star", hi="star_hi", lo="star"); m.on("Main")
    m.rock((11.5, 7.0, 1.0), (0, 0, -.72), col="crock", cuts=3, seed=5, taper=.9); cluster(m, [(2.0, .6, .3, 3.2, .7), (3.4, .7, .4, 2.3, .55)], (-4.6, 1.6, -.1), XV); return m
def rails():
    """a curved piece of mine track with a buffer at its end"""
    m = Model("CavernRails", 104); f = lambda t: (-9 + 18 * t, 2.2 * sin(t * PI * .9) - 1); W = KW("wood")
    for i in range(11): t = i / 10; x, y = f(t); m.box((1.0, 5.0, .5), (x, y, -.24), (0, 0, .35 * cos(t * PI * .9) + m.rng.uniform(-.04, .04)), bevel=.1, wob=.03, **W)
    for s in (-1, 1): m.tube([(f(t)[0] - s * .5 * cos(t * PI * .9), f(t)[1] + s * 1.5, .42) for t in np.linspace(.01, .99, 9)], .22, 5, "iron", hi="iron_hi", lo="iron_lo", smooth=False)
    x, y = f(1); [m.box((.7, .7, 2.6), (x + .3, y + s * 1.5, -.3), bevel=.14, **W) for s in (-1, 1)]; m.box((.7, 4.6, .9), (x - .1, y, 1.3), bevel=.16, **KW("tred")); [m.box((.2, .8, .92), (x - .44, y + s, 1.29), (s * .0, 0, 0), bevel=.03, **KW("bone")) for s in (-1.1, 1.1)]; return m
def tiki():
    """a big stone cat face with glowing eyes and lava for a tongue"""
    m = Model("VolcanicTiki", 105); K = KW("basalt"); m.rock((10, 8.4, 1.8), (0, 0, -.8), col="basalt", cuts=4, seed=3, taper=.9); m.box((7.4, 5.8, 11), (0, 0, .4), bevel=1.0, taper=.88, wob=.10, **K); [ear(m, (s * 2.2, 0, 11.0), 2.7, 3.2, 2.0, (0, s * .18, 0), "basalt") for s in (-1, 1)]
    m.box((6.9, 1.5, 1.5), (0, -2.7, 8.0), bevel=.45, wob=.08, **K); m.box((1.7, 1.7, 2.6), (0, -3.0, 5.5), bevel=.45, taper=.7, **K); m.box((5.0, 1.0, .9), (0, -3.0, 1.5), bevel=.3, **K); m.box((5.4, .9, .8), (0, -2.95, 4.4), bevel=.28, **K)
    glow(m); [m.ball((1.05, .34, .72), (s * 1.75, -2.72, 7.0), sub=2, col="lava", hi="lava_hi", lo="lava") for s in (-1, 1)]; m.slab([(-2.0, 0), (2.0, 0), (2.1, 1.5), (-2.1, 1.5)], .3, (0, -2.72, 2.6), (PI / 2, 0, 0), "lava", bevel=.06, hi="lava_hi", lo="lava"); raw(m, [(x * k, y, z) for k, y, z in ((1, -3.05, 2.9), (1.0, -3.72, 2.35), (.95, -3.85, 1.45), (1.2, -4.3, 1.15), (1.7, -5.1, .14)) for x in (-.85, 0, .85)], [[3 * j + i, 3 * j + i + 1, 3 * j + i + 4, 3 * j + i + 3] for j in range(4) for i in (0, 1)], [c(k) for k in ("lava_hi",) * 6 + ("lava",) * 9]); m.on("Main")
    [m.box((.95, .5, .8), (x, -3.25, 3.4), bevel=.12, **KW("bone")) for x in (-1.5, 1.5)]; [m.box((.7, .4, 2.2), (s * 3.0, -2.72, 4.0), (0, s * .1, 0), bevel=.12, **KW("ember")) for s in (-1, 1)]; [m.slab([(-.55, 0), (.55, 0), (0, 1.5)], .35, (x, -2.7, 9.3), (PI / 2, 0, 0), bevel=.1, **KW("ember")) for x in (-1.7, 0, 1.7)]; return m
def hotspring():
    """a warm turquoise spring on pale terraces: a cool spot between the lava"""
    m = Model("VolcanicSpring", 106)
    for i, (x, y, r, z, h) in enumerate(((0, 0, 7.4, -.4, 1.5), (1.6, 2.4, 4.6, 1.0, 1.5), (-.4, 3.8, 2.6, 2.4, 1.5))):
        wob = lambda a, j, q=i: 1 + .07 * sin(4 * a + q) + .04 * sin(7 * a + q * 2); wlathe(m, [(r * 1.08, 0), (r * 1.04, h * .5), (r * 1.06, h - .1), (r, h + .25), (r * .90, h + .1), (r * .86, h - .35)], (x, y, z), n=20, rad=wob, cols=("ash_lo", "bone_lo", "bone", "bone_hi"), smooth=False); m.on("Water", ao=False); pr = [(x, y, z + h - .02)] + [(x + r * .9 * wob(a, 0) * cos(a), y + r * .9 * wob(a, 0) * sin(a), z + h - .04) for a in (TAU * k / 20 for k in range(20))]
        raw(m, pr, [[0, 1 + k, 1 + (k + 1) % 20] for k in range(20)], [ramp(tr("water"), .25)] + [ramp((P["jteal"], P["water"], P["water_hi"]), .7 + .1 * (k % 3)) for k in range(20)]); m.on("Main")
    m.on("Water", ao=False)
    for x, y0, y1, z0, z1, w in ((1.4, -2.0, -3.0, 2.52, 1.12, 1.1), (-.6, 1.4, .6, 3.95, 2.6, .8), (-2.0, -6.9, -8.2, 1.14, .12, 1.2)): raw(m, [(x + w * s, y0 + (y1 - y0) * t, z0 + (z1 - z0) * max(t, 0) ** 1.6 + .06) for t in (-.3, 0, .5, 1, 1.25) for s in (-1, 0, 1)], [[3 * j + i, 3 * j + i + 1, 3 * j + i + 4, 3 * j + i + 3] for j in range(4) for i in (0, 1)], [mix(ramp(tr("water"), .6), P["foam"], .6 if q % 3 != 1 else .15) for q in range(15)])
    m.on("Main"); [m.rock((k * 1.2, k, k * .8), (x, y, -.4), col="basalt", cuts=3, seed=int(k * 10)) for x, y, k in ((-6.6, 4.2, 3.0), (6.9, 3.4, 2.5), (6.0, -5.4, 2.0), (-7.2, -2.6, 1.8))]; return m
def balloon():
    """a hot-air balloon with a cat's face; it hangs in the air, its middle at 0"""
    m = Model("SkyBalloon", 107); n = 20; pr = [(1.5, -7.6), (2.6, -6.2), (4.9, -3.6), (6.8, -.4), (7.4, 2.4), (6.8, 5.0), (4.9, 7.2), (2.4, 8.4), (0, 8.8)]; vs, cs, fs = [], [], []; C = ("tpink", "cloud", "tyel", "cloud", "jteal", "cloud", "gviol", "cloud", "torange", "cloud")
    for i in range(n):
        for r, z in pr: 
            for e in (0, 1): a = TAU * (i + e) / n; q = 1 + (.0); vs.append((r * q * cos(a), r * q * sin(a), z)); cs.append(mix(P[C[i // 2] + "_lo"], mix(P[C[i // 2]], P[C[i // 2] + "_hi"], .3), min(1, .45 + (z + 7) / 13)))
        b = i * len(pr) * 2; fs += [[b + 2 * j, b + 2 * j + 1, b + 2 * j + 3, b + 2 * j + 2] for j in range(len(pr) - 1)]
    raw(m, vs, fs, cs); [ear(m, (s * 4.0, 0, 6.6), 3.6, 4.0, 1.8, (0, s * .42, 0), "cloud") for s in (-1, 1)]
    for f in (0, PI):
        with moved(m, mat((0, 0, 0), (0, 0, f))): m.lathe([(0, .55), (1.6, .35), (2.6, 0)], (0, -6.95, 2.3), (PI / 2, 0, 0), 18, "cloud_hi", sx=1.25, sy=.95, hi="cloud_hi", lo="cloud"); [eyesmile(m, s * 1.5, -7.55 + .12, 2.7, .55, "jbark_lo") for s in (-1, 1)]; m.ball((.34, .2, .24), (0, -7.6, 2.0), sub=1, **KW("tpink")); [m.tube([(s * .1, -7.55, 1.75), (s * .4, -7.55, 1.4), (s * .8, -7.5, 1.6)], .09, 4, "jbark_lo", hi="jbark_lo", lo="jbark_lo") for s in (-1, 1)]
    m.lathe([(1.45, 0), (1.75, .1), (1.75, .6), (1.45, .7)], (0, 0, -8.0), n=14, smooth=False, **KW("gold")); [m.tube([(sx * 1.35, sy * 1.35, -7.8), (sx * 1.45, sy * 1.45, -11.4)], .09, 4, "wood_lo") for sx in (-1, 1) for sy in (-1, 1)]
    m.box((3.0, 3.0, 2.6), (0, 0, -13.8), bevel=.35, taper=1.14, **KW("wood")); [m.box((3.0 + .16 * i + .15, 3.0 + .16 * i + .15, .22), (0, 0, -13.4 + .8 * i), bevel=.05, col="wood_lo", hi="wood", lo="wood_lo") for i in range(3)]; m.box((3.75, 3.75, .5), (0, 0, -11.45), bevel=.2, **KW("tpink")); [m.ball((.55, .55, .75), (s * 2.0, y, -12.6), sub=1, **KW("bone")) for s in (-1, 1) for y in (-.8, .8)]
    catball(m, (0, -.4, -10.35), 1.15, "torange", face="jbark_lo"); return m
def windmill():
    """a round marble mill with a cloth sail wheel"""
    m = Model("SkyMill", 108); z = plinth(m, 6.4, "marble", 2, .7, 14); wlathe(m, [(4.2, 0), (4.0, 1.0), (3.5, 5), (3.1, 9.2), (3.3, 9.5), (3.3, 10.0)], (0, 0, z), n=14, cols=("marble_lo", "marble", "marble_hi"), smooth=False); m.lathe([(4.1, 0), (3.9, .5), (2.2, 2.9), (0, 4.4)], (0, 0, z + 9.9), n=14, smooth=False, **KW("tpink")); [ear(m, (s * 2.1, 0, z + 11.4), 1.9, 2.2, 1.2, (0, s * .4, 0), "tpink") for s in (-1, 1)]
    m.slab([(-1.15, 0), (1.15, 0), (1.15, 2.5), (.65, 3.3), (-.65, 3.3), (-1.15, 2.5)], .5, (0, -3.55, z), (PI / 2, 0, 0), bevel=.1, **KW("jteal")); [m.box((1.3, .4, 1.5), (s * 2.0, -2.75, z + 5.0), (0, 0, s * .6), bevel=.12, **KW("gold")) for s in (-1, 1)]; hz = z + 9.0; m.cyl(.55, 2.6, (0, -2.4, hz), (PI / 2, 0, 0), n=8, bevel=.1, **KW("gold")); m.ball((.95, .7, .95), (0, -5.1, hz), sub=2, **KW("star"))
    for i in range(6):
        with moved(m, mat((0, -4.6, hz), (0, TAU * i / 6 + .26, 0))): m.box((.34, .34, 7.0), (0, 0, 0), bevel=.08, **KW("wood")); m.slab([(.2, 1.4), (2.6, 2.4), (2.3, 6.2), (.2, 6.8)], .22, (0, .1, 0), (PI / 2, 0, 0), bevel=.05, **KW(("cloud", "tyel")[i % 2]))
    m.on("Leaves"); [crown(m, [((x, y, 1.6), (1.9, 1.7, 1.3), col)], 40, 1.4) for x, y, col in ((5.2, -3.0, "blossom"), (-5.4, -2.4, "sgrs"))]; return m
def rocket():
    """a cat-eared toy rocket on its pad, ready to go"""
    m = Model("GalaxyRocket", 109); z = plinth(m, 8.0, "grock", 2, .7, 14); glow(m); [m.ball((.3, .3, .3), (cos(a) * 7.0, sin(a) * 7.0, .95), sub=1, col="star_hi", hi="star_hi", lo="star") for a in (TAU * k / 10 for k in range(10))]; m.on("Main"); z += 2.4
    wlathe(m, [(1.6, 0), (2.7, .8), (3.4, 3.6), (3.6, 7.0), (3.3, 10.4)], (0, 0, z), n=16, cols=("lilac", "cloud", "cloud_hi")); wlathe(m, [(3.36, 10.3), (3.4, 10.6), (2.5, 13.2), (1.2, 15.2), (0, 16.2)], (0, 0, z), n=16, cols=("gpink_lo", "gpink", "gpink_hi")); m.lathe([(3.5, 0), (3.75, .1), (3.75, .7), (3.45, .8)], (0, 0, z + 9.9), n=16, smooth=False, **KW("gold")); m.lathe([(2.85, 0), (3.2, .1), (3.3, .7), (3.1, .8)], (0, 0, z + 1.3), n=16, smooth=False, **KW("gold"))
    [ear(m, (s * 2.1, 0, z + 11.7), 2.3, 2.7, 1.3, (0, s * .42, 0), "gpink") for s in (-1, 1)]; m.lathe([(1.15, 0), (1.65, 0), (1.65, .5), (1.15, .6)], (0, -3.35, z + 7.0), (PI / 2, 0, 0), 14, "gold", smooth=False, hi="gold_hi", lo="gold_lo"); glow(m); m.ball((1.25, .35, 1.25), (0, -3.45, z + 7.0), sub=2, col="gblue", hi="gblue_hi", lo="gblue"); m.on("Main"); m.paw(1.0, (0, -3.42, z + 3.7), (PI / 2 - .12, 0, 0), .2, "gpink")
    for i in range(4): a = TAU * i / 4 + PI / 4; q = V((cos(a), sin(a), 0)); m.slab([(2.4, 4.4), (2.6, .4), (5.2, -2.5), (6.0, -2.4), (5.6, .8), (4.2, 3.2)], .8, tuple(V((0, 0, z)) - V((-sin(a), cos(a), 0)) * -.4), (PI / 2, 0, a), bevel=.22, **KW("gviol"))
    m.lathe([(1.0, .5), (1.9, -1.2), (1.5, -1.2), (0, -.4)], (0, 0, z), n=12, smooth=False, **KW("iron")); m.on("Main"); [m.box((.5, .5, 9.4), (6.6, y, .9), bevel=.1, **KW("iron")) for y in (-.9, .9)]; [m.box((.36, 2.0, .36), (6.6, 0, h), (x_, 0, 0), bevel=.06, **KW("star")) for h, x_ in ((2.4, .5), (4.4, -.5), (6.4, .5), (8.4, -.5))]; m.box((3.6, 1.4, .5), (5.0, 0, 9.9), bevel=.12, **KW("iron")); return m
def telescope():
    """a small round observatory with an open dome"""
    m = Model("GalaxyObservatory", 110); z = plinth(m, 8.4, "grock", 2, .7, 16); wlathe(m, [(6.2, 0), (6.0, .8), (5.8, 5.6), (6.2, 5.9), (6.2, 6.6)], (0, 0, z), n=16, cols=("grock_lo", "grock", "grock_hi"), smooth=False); R = 6.0; vs, cs, fs = [], [], []; g = .42   # the dome, with a slit to the front
    for i in range(17):
        a = -PI / 2 + g * .5 + (TAU - g) * i / 16
        for j in range(6): e = PI / 2 * j / 5 * .96; k = max(cos(e), .10); vs.append((R * k * cos(a), R * k * sin(a), z + 6.5 + R * .92 * sin(e))); cs.append(mix(P["gviol_lo"], mix(P["gviol"], P["gviol_hi"], .4), .25 + .75 * j / 5))
    for i in range(16): fs += [[6 * i + j, 6 * (i + 1) + j, 6 * (i + 1) + j + 1, 6 * i + j + 1] for j in range(5)]
    raw(m, vs, fs + [f[::-1] for f in fs], cs); m.ball((1.3, 1.3, .7), (0, 0, z + 6.5 + R * .93), sub=2, **KW("gold")); [ear(m, (s * 3.6, 0, z + 10.4), 2.6, 3.0, 1.4, (0, s * .55, 0), "gviol") for s in (-1, 1)]
    d = V((0, -cos(.75), sin(.75))); o = V((0, -1.0, z + 8.2)); rot = (PI / 2 - .75, 0, 0); at = lambda t: tuple(o + d * t); m.cyl(1.05, 6.0, at(0), rot, r2=1.25, n=12, bevel=.1, **KW("gold")); m.cyl(1.4, 2.6, at(5.4), rot, r2=1.55, n=12, bevel=.14, **KW("cloud")); glow(m); m.cyl(1.2, .16, at(7.95), rot, n=12, bevel=0, col="gblue_hi", hi="gblue_hi", lo="gblue"); m.on("Main")
    m.slab([(-1.25, 0), (1.25, 0), (1.25, 2.7), (.7, 3.6), (-.7, 3.6), (-1.25, 2.7)], .5, (0, -5.7, z), (PI / 2, 0, 0), bevel=.12, **KW("gold")); glow(m); [star(m, (s * 3.3, -5.25, z + 3.0), .8, .4, "star", yaw=s * .58) for s in (-1, 1)]; m.on("Main"); return m
VK = dict(JungleCave=jcave, CavernTunnel=ctunnel, VolcanicCave=vchamber, JungleTotem=totem, JungleTreehouse=treehouse, CavernHoist=hoist, CavernRails=rails, VolcanicTiki=tiki, VolcanicSpring=hotspring, SkyBalloon=balloon, SkyMill=windmill, GalaxyRocket=rocket, GalaxyObservatory=telescope)
main(os.environ.get("SHEET", "zone_f"), VK, px=440, cols=4, views=eval(os.environ.get("VIEWS", "((-28, 22),)")))
