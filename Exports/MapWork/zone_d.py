# Jungle and Cavern (2026-12-22 expansion): rainforest giants with buttress roots, temple ruins, rivers; glowing mushrooms, crystals, geodes, fossils.
# Run: blender -b -t 3 --factory-startup -P zone_d.py -- [Names] --sheet
import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "newkit.py"), encoding="utf-8").read(), "newkit.py", "exec"))
JB = ("jbark_lo", mix(P["jbark_lo"], P["jbark"], .8), "jbark", mix(P["jbark"], P["jbark_hi"], .6))
def jgiant():
    m = Model("JungleGiant", 3); limb(m, spl([(0, 0, -.6, 2.9), (.3, 0, 5, 2.2), (-.3, .1, 13, 1.8), (.4, 0, 22, 1.5), (0, 0, 28, 1.0)], 2), JB, 9, end="point")
    for i, (a, r, h, th) in enumerate(((-1.3, 3.3, 9.5, 1.25), (-.1, 3.0, 8, 1.1), (1.0, 3.2, 10, 1.2), (2.3, 3.0, 8.6, 1.1), (3.6, 3.4, 10.5, 1.25))): fin(m, a, 2.35, h, r, th)
    for p in (((.2, 0, 17, .95), (5, -1, 20.5, .75), (8.5, -.8, 24.5, .5)), ((-.1, 0, 18.5, .9), (-4.6, -.6, 21.5, .7), (-8.2, .4, 25, .5)), ((.2, .2, 20, .8), (.8, 4.4, 23, .6), (.4, 6.6, 26, .4))): limb(m, spl(p, 2), JB, 6, (.4, 1), "point")
    m.on("Leaves"); crown(m, [((9, -1, 25.6), (6.2, 5.4, 2.6), "jleaf"), ((-9, .3, 26.2), (6.0, 5.6, 2.7), "jleaf"), ((.5, 7.2, 27), (6.2, 5.0, 2.6), "jteal"), ((0, -5.6, 26.4), (6.0, 4.6, 2.5), "jteal"), ((0, .4, 30.6), (8.2, 7.4, 3.4), "jleaf"), ((-3, -.4, 34), (4.6, 4.2, 2.3), "jlime")], 330, 3.5)
    for x, y, z, L in ((7.6, -4.4, 24.4, 9), (11.8, -2.4, 24.6, 6.5), (-7.4, -3.6, 24.8, 11), (-11.4, -1.6, 25, 7), (2.4, -8.2, 25, 7.5)): hang(m, (x, y, z), L, max(4, int(L * .7)), w=1.25)
    m.on("Main"); moss(m, (.1, -.1, 11.4), 2.15, 2.1, .5, .5, 9, 2, "jlime"); return m
def jtree():
    m = Model("JungleTree", 5); limb(m, spl([(0, 0, -.5, 1.6), (.8, 0, 4, 1.05), (.2, 0, 9.5, .85), (1.0, 0, 16, .6)], 2), JB, 8, end="point"); [fin(m, a, 1.35, h, 2.7, .7) for a, h in ((-1.2, 4.6), (.6, 5), (2.2, 4.2), (3.9, 5))]
    limb(m, spl([(.3, 0, 9, .55), (-2.6, -.5, 11, .45), (-4.8, 0, 13, .3)], 2), JB, 5, (.4, 1), "point"); m.on("Leaves")
    crown(m, [((1.2, 0, 18.4), (5.0, 4.6, 2.2), "jleaf"), ((-5.0, 0, 14), (3.6, 3.4, 1.7), "jteal"), ((4.4, -1, 15.6), (3.4, 3.2, 1.6), "jlime"), ((.4, -3.6, 16.2), (3.4, 2.8, 1.6), "jleaf"), ((.4, 3.4, 16.4), (3.6, 2.8, 1.6), "jteal")], 260, 2.6)
    for x, y, z, L in ((-6, -2, 13, 5), (4.6, -3.4, 14.6, 6), (1, -5.4, 15.4, 4)): hang(m, (x, y, z), L, 4, w=1.05)
    return m
def jpalm():
    m = Model("JunglePalm", 7); pr = spl([(0, 0, -.5, 1.0), (.4, 0, 3, .72), (1.7, 0, 8, .58), (3.6, 0, 13.4, .5)], 3); limb(m, pr, ("jbark_lo", "wood", "wood_hi"), 7, end="point")
    for i, p in enumerate(pr[2:-1]): m.lathe([(p[3] * 1.02, 0), (p[3] * 1.22, .22), (p[3] * 1.0, .46)], (p[0], p[1], p[2]), (0, .28, 0), 7, "jbark", lo="jbark_lo", hi="jbark_hi")
    m.on("Leaves"); [palmleaf(m, (3.6, 0, 13.5), TAU * i / 8 + .2, 7.4 - .8 * (i % 2), 1.45, .75 - .3 * (i % 2), ("jleaf", "jlime")[i % 2], .95) for i in range(8)]; palmleaf(m, (3.6, 0, 13.6), .7, 4.5, 1.0, 1.25, "jlime", .5)
    m.on("Main"); [m.ball(.62, (3.6 + cos(a) * .7, sin(a) * .7, 12.9), sub=1, col="wood_lo", hi="wood", lo="jbark_lo") for a in (0, 2.1, 4.2)]; return m
def jfern():
    m = Model("JungleFern", 9).on("Leaves"); [palmleaf(m, (cos(a) * .2, sin(a) * .2, .1), a, L, W, u, c_, 1.0) for a, L, W, u, c_ in [(TAU * i / 9 + .15 * (i % 2), 4.6 - .7 * (i % 3), .95, 1.15 + .22 * (i % 2), ("jleaf", "jteal", "jlime")[i % 3]) for i in range(9)]]; return m
def jbigleaf():
    m = Model("JungleBigLeaf", 11).on("Leaves")
    for i, (a, L, h, k) in enumerate(((-1.4, 1.9, 3.6, 2.3), (.2, 2.4, 3.0, 2.1), (1.7, 1.7, 4.6, 2.2), (3.1, 2.4, 3.3, 2.2), (4.3, 1.2, 5.4, 2.0), (-.6, .9, 2.2, 1.7))):
        d = V((cos(a), sin(a), 0)); e = d * L + V((0, 0, h)); limb(m, [(0, 0, -.2, .17), (d.x * L * .35, d.y * L * .35, h * .7, .14), (*e, .10)], ("jleaf_lo", "jleaf", "jlime"), 4, end="point"); col = ("jleaf", "jteal", "jlime")[i % 3]; s = V((-d.y, d.x, 0)); u = d * .86 + V((0, 0, -.5)); nn = V((0, 0, 1)) * .86 + d * .5
        o = [(0, 0), (.55, -.25), (.98, .15), (1.0, .55), (.70, .62), (.92, .98), (.62, 1.30), (.42, 1.22), (.30, 1.65), (0, 1.95)]; vs = [e] + [e + (s * x * k * .82 + u * y * k) - nn * (.18 * x * x * k) + nn * (.05 * k) for x, y in o[1:]] + [e - s * x * k * .82 + u * y * k - nn * (.18 * x * x * k) + nn * .05 * k for x, y in o[1:-1]]; C = tr(col); K = len(o); c0 = [ramp(C, .35)] + [ramp(C, .50 + .22 * y) for x, y in o[1:]] + [ramp(C, .44 + .22 * y) for x, y in o[1:-1]]
        mid = [len(vs) + j for j in range(3)]; vs += [e + u * y * k + nn * .02 * k for y in (.5, .95, 1.4)]; c0 += [ramp(C, .15)] * 3; R_ = list(range(1, K)); L_ = list(range(K, 2 * K - 2)) + [K - 1]
        for S in (R_, L_): fs = [[0, S[0], S[1], mid[0]], [mid[0], S[1], S[2], S[3]], [mid[0], S[3], mid[1]], [mid[1], S[3], S[4], S[5]], [mid[1], S[5], S[6], mid[2]], [mid[2], S[6], S[7], S[8]]]; raw(m, [tuple(v) for v in vs], fs if S is R_ else [f[::-1] for f in fs], c0)
    return m
def jflowers():
    m = Model("JungleFlowers", 13).on("Leaves"); [palmleaf(m, (cos(a) * .3, sin(a) * .3, 0), a, 2.4, .62, 1.0, "jleaf", 1.05, 3) for a in (.3, 1.6, 2.9, 4.1, 5.4)]
    for x, y, h, r, col in ((0, .2, 3.0, .92, "tpink"), (1.3, -.3, 2.2, .78, "torange"), (-1.3, -.2, 2.4, .82, "tred"), (.3, -1.1, 1.5, .70, "tyel"), (-.6, 1.0, 2.0, .70, "torange")): N.stem(m, (x * .5, y * .5, 0), (x, y, h), .09, col="jleaf", lo="jleaf_lo"); bloom(m, (x, y, h + .1), (x * .2, -.55, .9), r, col, 6)
    return m
def jheliconia():
    m = Model("JungleHeliconia", 15).on("Leaves"); [palmleaf(m, (cos(a) * .3, sin(a) * .3, 0), a, 4.2, .85, 1.5, ("jleaf", "jlime")[i % 2], 1.1, 4) for i, a in enumerate((.6, 1.9, 3.0, 4.4, 5.5))]
    for x, y, h, tl in ((0, -.2, 6.0, .1), (1.2, .4, 4.6, .3), (-1.1, .3, 5.0, -.3)):
        limb(m, spl([(x * .3, y, -.2, .16), (x * .8, y, h * .55, .13), (x + tl, y, h, .09)], 2), ("jleaf_lo", "jleaf", "tred"), 4, end="point")
        for j in range(5): t = .48 + .11 * j; e = 1 if j % 2 else -1; p = V((x * .8 + tl * t, y, h * t)); d = V((e * 1.0, -.35, .75)); limb(m, [(*p, .20), (*(p + d * .62), .26), (*(p + d * 1.35), .05)], ("tred_lo", "tred", "tyel"), 5, end="point")
    return m
def jbush(): m = Model("JungleBush", 17).on("Leaves"); crown(m, [((0, 0, 1.9), (2.6, 2.4, 1.8), "jleaf"), ((1.9, -.6, 1.2), (1.8, 1.6, 1.3), "jlime"), ((-1.9, -.4, 1.3), (1.8, 1.7, 1.35), "jteal")], 170, 1.7); [bloom(m, p, q, .55, c_) for p, q, c_ in (((.4, -2.3, 2.5), (.1, -1, .5), "tpink"), ((2.2, -2.1, 1.5), (.3, -1, .4), "tyel"), ((-1.7, -2.0, 1.8), (-.2, -1, .5), "torange"))]; return m
def jstones(m, spec):
    for s, at, r in spec: m.box(s, at, (0, 0, r), "jstone", bevel=.28, wob=.16, hi="jstone_hi", lo="jstone_lo")
def glyphcat(m, at, s, d=.18):
    """a cat face cut from flat stone: head, ears, eyes"""
    x, y, z = at; o = [(-1, .1), (-.8, -.7), (0, -1), (.8, -.7), (1, .1), (.95, 1.15), (.42, .62), (-.42, .62), (-.95, 1.15)]; m.slab([(a * s, b * s) for a, b in o], d, (x, y, z), (PI / 2, 0, 0), "gold", bevel=.08, hi="gold_hi", lo="gold_lo")
    for e in (-1, 1): m.ball((.17 * s, .10, .24 * s), (x + e * .40 * s, y - d, z - .05 * s), sub=1, col="jteal_lo", hi="jteal_lo", lo="jteal_lo")
def jarch():
    m = Model("JungleArch", 19); gate(m, 24, 13, "jstone", 4.0); glyphcat(m, (0, -1.95, 27.2), 1.9)
    for x, z, rx in ((-14, 14.0, 2.5), (14, 14.0, 2.5)): moss(m, (x, 0, z), rx, 2.4, .7, .8, 12, x, "jlime")
    with moved(m, mat((0, 0, 29.6))): moss(m, (0, 0, 0), 4.4, 1.9, .7, 1.0, 14, 3, "jlime")
    for x, z, L in ((-10.6, 18, 7), (-7.0, 23, 6), (6.2, 23.6, 8), (10.4, 18.4, 6), (-13, 13, 6), (13.4, 13, 7)): hang(m, (x, -2.0, z), L, max(4, int(L * .8)), w=1.2)
    m.on("Leaves"); [bloom(m, (x, -2.4, z), (0, -1, .3), .8, c_) for x, z, c_ in ((-12.4, 14.8, "tpink"), (12.6, 14.6, "torange"), (3.0, 29.2, "tpink"), (-3.4, 29, "tyel"))]; return m
def jruin():
    m = Model("JungleRuin", 21); jstones(m, [((3.6, 3.6, 1.1), (-4.2, 0, -.3), 0), ((2.7, 2.7, 3.0), (-4.2, 0, .8), .06), ((2.5, 2.5, 2.8), (-4.1, 0, 3.75), -.08), ((3.4, 3.2, 1.0), (-4.1, 0, 6.5), .05), ((3.6, 3.6, 1.1), (3.6, .4, -.3), .1), ((2.7, 2.7, 3.2), (3.6, .4, .8), .02), ((2.7, 2.4, 1.6), (.6, -2.6, -.3), .5)])
    m.box((6.4, 2.6, 2.0), (-1.4, .1, 7.45), (0, .10, 0), "jstone", bevel=.3, wob=.14, hi="jstone_hi", lo="jstone_lo"); moss(m, (-3.8, 0, 9.55), 2.4, 1.6, .6, .7, 11, 1, "jlime"); moss(m, (3.6, .4, 3.95), 1.7, 1.7, .55, .6, 10, 2, "jlime"); hang(m, (-.2, -1.35, 7.8), 4.4, 5); hang(m, (-5.2, -1.4, 7.2), 4.8, 5); glyphcat(m, (-1.6, -1.4, 8.5), .7, .14); return m
def jhead():
    m = Model("JungleIdol", 23); jstones(m, [((7.6, 6.4, 1.5), (0, 0, -.5), 0)]); m.box((6.4, 5.4, 5.2), (0, 0, .9), bevel=.7, taper=.92, wob=.12, col="jstone", hi="jstone_hi", lo="jstone_lo"); [ear(m, (s * 2.1, 0, 5.8), 2.3, 2.6, 1.7, (0, s * .16, 0), "jstone") for s in (-1, 1)]
    m.box((2.7, 1.2, 1.7), (0, -2.8, 1.4), bevel=.4, taper=.9, col="jstone", hi="jstone_hi", lo="jstone_lo"); m.ball((.62, .4, .42), (0, -3.4, 3.0), sub=1, col="jteal_lo", hi="jteal", lo="jteal_lo"); glow(m); [m.ball((.78, .34, .92), (s * 1.6, -2.58, 3.9), sub=2, col="jlime", hi="jlime_hi", lo="jlime") for s in (-1, 1)]; m.on("Main")
    moss(m, (0, .4, 5.95), 2.6, 2.5, .8, 1.0, 13, 4, "jlime"); hang(m, (-2.9, -2.6, 5.9), 4.4, 5); hang(m, (3.0, -2.5, 5.7), 3.2, 4); m.on("Leaves"); bloom(m, (1.2, -2.4, 6.4), (.2, -1, .6), .75, "tpink"); bloom(m, (.2, -2.7, 6.2), (0, -1, .6), .55, "tyel"); return m
def jtemple():
    m = Model("JungleTemple", 25); z = -.4; K = dict(col="jstone", hi="jstone_hi", lo="jstone_lo")
    for i, (w, h) in enumerate(((25, 3.6), (20, 3.6), (15, 3.6), (10.4, 3.0))):
        m.box((w, w, h), (0, 0, z), bevel=.5, taper=.95, wob=.10, **K)
        for s in (-1, 1):
            for t in (-1, 1): m.box((2.6, 2.6, h * .7), (s * w * .445, t * w * .445, z + h * .52), (0, 0, m.rng.uniform(-.1, .1)), bevel=.35, wob=.12, **K)
        z += h
    top = z
    for i in range(14): t = i / 14; m.box((6.2, 1.35, 1.1), (0, -12.9 + 8.2 * t, -.4 + t * 13.2 * .98), bevel=.14, wob=.05, **K)
    for s in (-1, 1): m.box((1.5, 11.0, 1.2), (s * 3.9, -8.9, 6.0), (.985, 0, 0), bevel=.25, wob=.05, **K)
    stonecat(m, K, "gold", mat((0, .4, top - .1)) @ Matrix.Scale(1.35, 4))
    for x, y, zz, rx, ry in ((-9, 2, 3.25, 2.8, 5.6), (9.4, -2, 3.25, 2.6, 5.0), (-3, 8.4, 6.85, 5.6, 1.6), (7.6, 4, 6.85, 1.8, 4.0), (-6, -3, 10.4, 1.4, 3), (0, 11, 3.25, 7, 1.7)): moss(m, (x, y, zz), rx, ry, .5, 1.0, 14, x, "jlime")
    m.on("Water", ao=False); C = tr("water")
    for s in (-1, 1):
        xs = s * 8.2; pts = [(-4.6, 10.6), (-7.55, 10.3), (-7.75, 6.9), (-10.0, 6.9), (-10.25, 3.35), (-12.4, 3.3), (-12.75, .2)]; vs, cs = [], []
        for j, (y, zz) in enumerate(pts): vs += [(xs - 1.25, y - .12, zz + .1), (xs, y - .30, zz + .16), (xs + 1.25, y - .12, zz + .1)]; k = ramp(C, .9 if j % 2 else .55); cs += [mix(k, P["foam"], .5), k, mix(k, P["foam"], .5)]
        raw(m, vs, [[3 * j + i, 3 * j + i + 1, 3 * j + i + 4, 3 * j + i + 3] for j in range(len(pts) - 1) for i in (0, 1)], cs); vs = [(xs + 3.1 * cos(a), -14.6 + 2.5 * sin(a), .17) for a in (TAU * i / 14 for i in range(14))]; raw(m, [(xs, -14.6, .2)] + vs, [[0, 1 + i, 1 + (i + 1) % 14] for i in range(14)], [ramp(C, .4)] + [ramp(C, .85)] * 14)
    glow(m); m.on("Main")
    for x, y, zz, L in ((-12.2, -12.3, 3.3, 3), (12.1, -12.2, 3.3, 3.2), (-9.6, -9.8, 6.9, 3.4), (4.8, -7.4, 10.4, 3.6), (-12.4, 5, 3.3, 3), (12.3, 6, 3.3, 3)): hang(m, (x, y, zz), L, 4, w=1.2)
    m.on("Leaves"); [bloom(m, p, q, .85, c_) for p, q, c_ in (((-11.4, -12.6, 3.6), (0, -1, .6), "tpink"), ((11.4, -12.6, 3.6), (0, -1, .6), "torange"), ((-6.6, -7.6, 10.7), (0, -1, .6), "tyel"), ((6.6, -9.9, 7.2), (0, -1, .6), "tpink"))]; return m
def jbridge():
    m = Model("JungleBridge", 27); [m.box((23, 1.55, .42), (m.rng.uniform(-.3, .3), -8 + 1.68 * i, .12), (0, 0, m.rng.uniform(-.02, .02)), bevel=.12, wob=.05, **{**WOOD, "col": ("wood", "wood_hi")[i % 2]}) for i in range(10)]
    for s in (-1, 1):
        ys = (-8.6, -2.9, 2.9, 8.6); [m.box((1.0, 1.0, 5.2), (s * 11.8, y, -.6), bevel=.18, taper=.86, wob=.05, col="jbark", hi="jbark_hi", lo="jbark_lo") for y in ys]
        for z in (4.0, 2.4): [m.tube([(s * 11.8, a, z), (s * 11.8, (a + b) / 2, z - .75), (s * 11.8, b, z)], .19, 5, "bone", hi="bone_hi", lo="bone_lo") for a, b in zip(ys, ys[1:])]
        [m.ball((.62, .62, .5), (s * 11.8, y, 4.75), sub=1, col="jlime", hi="jlime_hi", lo="jlime_lo") for y in ys]
    return m
def jcave():
    m = cavemouth("JungleCave", "jstone", hx("1F3A3E"), eyes="jlime_hi"); [hang(m, (x, -3.4, z), L, 5, w=1.2) for x, z, L in ((-5.4, 9.6, 5), (-1.8, 11, 4.4), (2.6, 11, 5.4), (6, 9.2, 4.6))]; return m
def jlog(): m = N.log(); m.name = "JungleLog"; return m
# ================================================================== CAVERN
XC, XV, XPK = xp("cyanx"), xp("violx"), (P["cpink_lo"], P["xpink"], P["cpink"], P["cpink_hi"], c("white")); CR = dict(vrock="crock")
def glowbits(m, spec, col):
    glow(m); [crystal(m, tilt((cos(a) * d, sin(a) * d, 0), a, t, .3), h, r, xp(col), bevel=0) for a, d, t, h, r in spec]; m.on("Main")
def ccrystal(name, cols, col, seed, big):
    with tint(**CR): m = (crystal_big if big else crystal_mid)(name, cols, seed)
    glowbits(m, [(a, 4.6 if big else 2.5, .5, (3.2 if big else 1.9) * k, .55 if big else .36) for a, k in ((-1.9, 1), (-.9, .7), (.9, .85), (2.6, .9))], col); return m
def csmall(name, cols, seed):
    with tint(**CR): return crystal_small(name, cols, seed)
def cshroom(name, cols, seed, big):
    GLOWSPOTS[0] = True
    with tint(mstem="crock" if 0 else "bone", gill="cyanx_hi" if 0 else "gill"):
        m = Model(name, seed)
        if big: mushroom(m, (-.6, .2, 0), 21, 8.6, cols[0], (1.3, -.2), (.08, .05), 20, 1.6, 13, seed=.6); mushroom(m, (4.2, -2.0, 0), 10.5, 4.2, cols[1], (.7, -.4), (.16, .1), 14, .8, 8, seed=2.4); mushroom(m, (-4.0, -2.4, 0), 6.4, 2.7, cols[2], (-.4, -.3), (-.18, .1), 10, .55, 6, False, seed=1.3)
        else: mushroom(m, (-.3, .6, 0), 7.9, 2.9, cols[0], (.1, .1), (.05, .06), 14, .62, 8, seed=.4); mushroom(m, (2.0, -.5, 0), 5.2, 2.0, cols[1], (.35, -.25), (.16, .10), 10, .5, 6, False, seed=1.7); mushroom(m, (-1.9, -.7, 0), 3.7, 1.6, cols[2], (-.3, -.25), (-.2, .12), 10, .42, 5, False, seed=3.1)
    GLOWSPOTS[0] = False; return m
def stal(m, x, y, z, H, R, up=1, col="crock", n=8, q=0):
    """a dripstone: swollen rings that get thinner; up = -1 hangs from z"""
    pr = [(1.0, -.04), (.80, .10), (.74, .22), (.56, .36), (.54, .50), (.36, .66), (.30, .80), (.10, .95), (0, 1.0)]; wlathe(m, [(r * R, t * H) for r, t in pr], (x, y, z), (0 if up > 0 else PI, 0, q), n, lambda a, i: 1 + .09 * sin(3 * a + q + i), cols=(col + "_lo", col, mix(P[col], P[col + "_hi"], .8)), smooth=False)
def cstalag(name, seed, spec):
    m = Model(name, seed); [stal(m, x, y, -.4, h, r, q=i) for i, (x, y, h, r) in enumerate(spec)]; k = spec[0][3]; [m.rock((k * 1.7, k * 1.5, k * .8), (cos(a) * k * 1.5, sin(a) * k * 1.4, -.5), (0, 0, a), col="crock", cuts=3, seed=seed + i) for i, a in enumerate((-1.2, .8, 2.7))]; moss(m, (k * .5, -k * .9, .25), k * .9, k * .7, .4, .3, 9, seed, "cmoss"); glowbits(m, [(-1.9, k * 1.35, .4, k * 1.1, k * .2), (-1.4, k * 1.5, .7, k * .8, k * .16), (.1, k * 1.4, .5, k * 1.0, k * .18)], "cyanx" if seed % 2 else "violx"); return m
def cspan():
    """a rock bridge right across the cave, hung with dripstones and crystals"""
    m = Model("CavernSpan", 41); L = 15
    for i in range(L):
        t = i / (L - 1) * 2 - 1; x = t * 97; z = 60 - 30 * abs(t) ** 2.6; h = 13 + 12 * abs(t) ** 2; m.rock((17.5, 17 + 7 * abs(t) + m.rng.uniform(-2, 2), h), (x, m.rng.uniform(-2, 2), z), (0, t * .32, m.rng.uniform(-.14, .14)), col="crock", cuts=4, seed=60 + i, bevel=.06)
    for i, (x, y, l, r) in enumerate(((-62, -2, 17, 3.4), (-48, 3, 24, 4.4), (-36, -3, 13, 2.8), (-24, 2, 19, 3.6), (-13, -4, 11, 2.4), (-3, 3, 15, 3.0), (10, -3, 12, 2.6), (20, 2, 21, 3.9), (33, -2, 14, 3.0), (46, 3, 25, 4.5), (60, -3, 16, 3.2), (-72, 3, 13, 3), (72, 2, 14, 3))): t = x / 97; stal(m, x, y, 61.5 - 30 * abs(t) ** 2.6, l, r, -1, n=7, q=i)
    glow(m)
    for i, (x, l) in enumerate(((-55, 8), (-30, 7), (-18, 6), (4, 6), (27, 7.5), (53, 8), (-42, 5), (39, 5.5))): t = x / 97; z = 61 - 30 * abs(t) ** 2.6; [crystal(m, mat((x + dx, -5 + dy, z), (PI + .25 * dy, .3 * dx, 0)), l * k, .95 * k, (XC, XV)[i % 2], bevel=0) for dx, dy, k in ((0, 0, 1), (1.5, .8, .7), (-1.4, 1.0, .6))]
    return m
def ammonite(m, at, R, rot=(0, 0, 0), n=26):
    pr = []
    for i in range(n + 1): t = i / n; a = -.4 + t * TAU * 2.1; r = R * (1 - .86 * t ** .8) * .72; pr.append((cos(a) * r, sin(a) * r, .12 * R * t, R * .27 * (1 - t) ** .8 * (1.09 if i % 2 else .94) + .05 * R))
    with moved(m, mat(at, rot)): limb(m, pr, ("bone_hi", "bone", "bone_lo", "bone"), 7, end="round")
def cfossil():
    m = Model("CavernFossil", 43); m.rock((9.6, 5.0, 8.4), (0, 1.8, -.6), col="crock", cuts=5, seed=4); m.rock((4.6, 3.6, 3.2), (-4.4, -.6, -.5), (0, 0, .4), col="crock", cuts=3, seed=5); ammonite(m, (.3, -.9, 4.1), 3.3, (PI / 2 - .12, 0, .1)); ammonite(m, (-4.4, -2.35, 1.35), 1.0, (PI / 2 - .3, 0, .3), 14); moss(m, (-1.6, 1.6, 7.35), 2.6, 1.8, .6, .7, 11, 1, "cmoss"); return m
def cribs():
    m = Model("CavernRibs", 45); C = ("bone_lo", "bone", "bone_hi")
    for i in range(6):
        y = -6 + 2.5 * i; k = (.72, .95, 1.05, 1.0, .82, .58)[i]
        for s in (-1, 1): limb(m, spl([(s * .5, y, 5.6 * k + .6, .42), (s * 3.2 * k, y - .2, 5.0 * k + .4, .48), (s * 3.9 * k, y - .3, 2.2 * k, .42), (s * 2.7 * k, y - .4, -.3, .26)], 2), C, 6, (.3, .9), "point")
        m.ball((.78, .92, .78), (0, y, 5.9 * k + .7), sub=1, col="bone", hi="bone_hi", lo="bone_lo")
    with moved(m, mat((0, -9.4, 0), (0, 0, .15))): m.ball((2.5, 2.4, 2.0), (0, 0, 2.6), sub=2, col="bone", hi="bone_hi", lo="bone_lo"); m.box((2.2, 1.6, 1.3), (0, -2.0, .7), bevel=.4, taper=.9, col="bone", hi="bone_hi", lo="bone_lo"); [ear(m, (s * 1.35, .1, 4.0), 1.4, 1.5, .8, (0, s * .3, 0), "bone") for s in (-1, 1)]; [m.ball((.62, .4, .72), (s * .95, -2.05, 2.9), sub=1, col="crock_lo", hi="crock_lo", lo="crock_lo") for s in (-1, 1)]; [m.cyl(.22, .8, (s * .6, -2.75, .75), (PI, 0, 0), .03, 5, "bone_hi") for s in (-1, 1)]
    return m
def cgeode():
    m = Model("CavernGeode", 47); n = 12
    for i in range(n): a = TAU * i / n; k = m.rng.uniform(2.5, 3.1); m.rock((k * 1.15, 5.0, k * 1.1), (cos(a) * 4.3, .6, 4.4 + sin(a) * 4.1 - k * .55), (0, 0, m.rng.uniform(-.15, .15)), col="crock", cuts=3, seed=80 + i)
    m.rock((8.6, 3.4, 8.4), (0, 2.6, .2), col="crock", cuts=4, seed=95); raw(m, [(0, .5, 4.4)] + [(3.7 * cos(a), .1, 4.4 + 3.6 * sin(a)) for a in (TAU * i / 12 for i in range(12))], [[0, 1 + i, 1 + (i + 1) % 12] for i in range(12)], [c("violx_hi")] + [c("violx")] * 12)
    for i in range(12): a = TAU * i / 12 + .2; r = 3.4; crystal(m, Matrix.Translation(V((cos(a) * r, .3, 4.4 + sin(a) * r))) @ V((-cos(a) * .8, -1.0, -sin(a) * .8)).to_track_quat("Z", "Y").to_matrix().to_4x4(), 2.7 + .9 * (i % 3), .62, (XV, XPK, XC)[i % 3], bevel=0)
    glow(m); crystal(m, mat((0, .4, 4.4), (PI / 2, 0, 0)), 4.2, 1.0, XV, bevel=0); return m
def cheart():
    """the heart of the cavern: a giant cat-eared geode, open to both sides, with a floating crystal"""
    m = Model("CavernHeart", 49); z0 = plinth(m, 13, "crock", 2, 1.0, 14); n = 16; R = 8.4; Z0 = 10.6
    for i in range(n): a = TAU * i / n + .1; k = m.rng.uniform(4.0, 4.7); m.rock((k * 1.1, 6.2, k), (cos(a) * R, 0, Z0 + sin(a) * R - k * .5), (0, 0, m.rng.uniform(-.12, .12)), col="crock", cuts=3, seed=110 + i)
    for s in (-1, 1): m.rock((5.6, 4.6, 8.2), (s * 6.4, 0, Z0 + 6.6), (0, s * .42, 0), col="crock", cuts=1, taper=.24, skew=.02, seed=7)
    for f in (-1, 1):
        for i in range(14): a = TAU * i / 14 + .2 * f; r = 6.9; crystal(m, Matrix.Translation(V((cos(a) * r, f * 1.6, Z0 + sin(a) * r))) @ V((-cos(a), f * .55, -sin(a))).to_track_quat("Z", "Y").to_matrix().to_4x4(), 2.6 + 1.1 * (i % 3), .78, (XV, XC, XPK)[i % 3], bevel=0)
    for a, d in ((-2.2, 9.5), (-.9, 9.8), (.9, 9.6), (2.3, 9.4)): cluster(m, [(a, .2, .12, 5.6, .95), (a + 1.6, .9, .4, 3.8, .7), (a - 1.6, .9, .42, 3.2, .65)], (cos(a) * d, sin(a) * d, z0 - .3), (XC, XV)[a > 0])
    glow(m); crystal(m, mat((0, 0, Z0 - .6)), 5.0, 1.9, XC, both=False, bevel=.05); crystal(m, mat((0, 0, Z0 - .4), (PI, 0, 0)), 3.8, 1.9, XC, bevel=.05); [star(m, (cos(a) * 4.0, 0, Z0 + sin(a) * 4.0), .55, .3, "star") for a in (.5, 1.57, 2.64, 3.9, 5.5)]; return m
def carch():
    m = Model("CavernArch", 51); gate(m, 24, 12, "crock", 4.2); 
    for s in (-1, 1): cluster(m, [(-1.6, .2, .15, 7.4, 1.15), (-.4, 1.2, .4, 5.0, .85), (-2.8, 1.2, .42, 4.4, .8)], (s * 17.4, -1.2, -.2), (XC, XV)[s > 0])
    for i, (x, l) in enumerate(((-6.5, 3.4), (-3.2, 2.6), (0, 3.8), (3.2, 2.6), (6.5, 3.4))): z = 12.75 + math.sqrt(12 ** 2 - x * x); stal(m, x, 0, z + .3, l, .85, -1, n=6, q=i)
    glow(m); [crystal(m, tilt((cos(a) * 15.4, 0, 12.75 + sin(a) * 15.4), 0, 0) @ Matrix.Rotation(PI / 2 - a, 4, "Y"), 2.6 + .8 * (i % 2), .7, (XC, XV)[i % 2], bevel=0) for i, a in enumerate((.35, 1.2, 1.57, 1.94, 2.79))]; return m
def clamp_():
    m = Model("CavernLamp", 53); m.rock((3.4, 3.2, 1.6), (0, 0, -.5), col="crock", cuts=3, seed=3); limb(m, spl([(0, 0, .5, .62), (.5, 0, 3.5, .42), (0, 0, 6.6, .38), (-1.3, 0, 8.4, .30), (-2.6, 0, 8.3, .24)], 2), ("crock_lo", "crock", "crock_hi"), 6, end="round"); m.tube([(-2.5, 0, 8.3), (-2.5, 0, 7.4)], .08, 4, "iron"); glow(m); crystal(m, mat((-2.5, 0, 6.2)), 1.5, .72, XC, bevel=0); crystal(m, mat((-2.5, 0, 6.25), (PI, 0, 0)), 1.5, .72, XC, bevel=0); m.on("Main"); cluster(m, [(-1.4, .9, .5, 2.2, .4, None, 0), (.6, 1.0, .5, 1.7, .36, None, 0)], (0, 0, .2), XV); return m
def cpool(): m = Model("CavernPool", 55); pool(m, 8.5, "cyanx", "Water", "crock", .4, 13); cluster(m, [(-2.4, .3, .15, 5.0, .85), (-1.4, 1.1, .45, 3.4, .62), (2.9, 1.0, .45, 3.0, .6)], (-7.6, 3.4, -.2), XC); cluster(m, [(.4, .3, .15, 4.2, .75), (1.6, 1.0, .45, 2.8, .55)], (7.4, 3.0, -.2), XV); return m
def cfern():
    with tint(vfern="cmoss", pleaf="cyanx", sgrass="cmoss"): m = curl_fern(); m.name = "CavernFern"; return m
def cflowers():
    with tint(vfern="cmoss", mpink="violx", xblue="cyanx"): m = glow_flowers(); m.name = "CavernFlowers"; return m
def cbush():
    with tint(vfern="cmoss", sgrass="cyanx"): m = crystal_grass(); m.name = "CavernGrass"; return m
def ctunnel(): m = cavemouth("CavernTunnel", "crock", hx("141030"), 57, "cmoss", "cyanx_hi"); glowbits(m, [(-2.4, 9.6, .3, 4.6, .8), (-2.0, 9.0, .6, 3.0, .6), (-.7, 9.6, .35, 4.2, .75), (-1.0, 8.8, .6, 2.6, .55)], "violx"); return m
def cgems():
    m = Model("CavernGems", 59); m.rock((4.4, 3.8, 1.9), (0, 0, -.5), col="crock", cuts=4, seed=9)
    for i, (x, y, z, r, cc) in enumerate(((0, -.4, 1.5, .85, XC), (-1.3, -.8, 1.1, .62, XPK), (1.3, -.6, 1.2, .66, XV), (.3, .8, 1.5, .6, (P["gold_lo"], P["gold"], P["gold_hi"], c("white"))))): crystal(m, mat((x, y, z), (.3 * (i - 1), .25 * i - .3, i)), r * 1.5, r, cc, bevel=0); crystal(m, mat((x, y, z), (.3 * (i - 1) + PI, .25 * i - .3, i)), r * 1.0, r, cc, bevel=0)
    return m
MK = dict(JungleGiant=jgiant, JungleTree=jtree, JunglePalm=jpalm, JungleFern=jfern, JungleBigLeaf=jbigleaf, JungleFlowers=jflowers, JungleHeliconia=jheliconia, JungleBush=jbush, JungleArch=jarch, JungleRuin=jruin, JungleIdol=jhead, JungleTemple=jtemple, JungleBridge=jbridge, JungleCave=jcave,
    JungleRiver=lambda: river("JungleRiver", 3, 13, "water", bank="jstone"), JungleLamp=lambda: (lambda m: (lampost(m, "jstone", "torange"), moss(m, (0, 0, 9.55), .9, .9, .35, .3, 9, 1, "jlime"), hang(m, (1.2, -1.3, 8.6), 3, 4, w=.7), m)[-1])(Model("JungleLamp", 31)),
    CavernCrystalA=lambda: ccrystal("CavernCrystalA", XC, "cyanx", 1, True), CavernCrystalB=lambda: ccrystal("CavernCrystalB", XV, "violx", 2, True), CavernCrystalC=lambda: ccrystal("CavernCrystalC", XPK, "violx", 3, False), CavernCrystalD=lambda: ccrystal("CavernCrystalD", XC, "cyanx", 4, False), CavernCrystalE=lambda: csmall("CavernCrystalE", XV, 5),
    CavernShroomA=lambda: cshroom("CavernShroomA", ("cyanx", "violx", "cteal"), 61, True), CavernShroomB=lambda: cshroom("CavernShroomB", ("violx", "cyanx", "mpink"), 62, False), CavernStalagA=lambda: cstalag("CavernStalagA", 63, [(0, 0, 17, 3.4), (3.4, -.8, 9, 2.1), (-3.0, -.9, 7, 1.8)]), CavernStalagB=lambda: cstalag("CavernStalagB", 64, [(0, 0, 9.5, 2.1), (-2.0, -.6, 5.5, 1.3), (1.9, -.5, 4.2, 1.1)]),
    CavernSpan=cspan, CavernFossil=cfossil, CavernRibs=cribs, CavernGeode=cgeode, CavernHeart=cheart, CavernArch=carch, CavernLamp=clamp_, CavernPool=cpool, CavernFern=cfern, CavernFlowers=cflowers, CavernGrass=cbush, CavernTunnel=ctunnel, CavernGems=cgems, CavernRiver=lambda: river("CavernRiver", 5, 14, "cyanx", bank="crock"))
main(os.environ.get("SHEET", "zone_d"), MK, px=330, cols=6, views=((-28, 22),))
