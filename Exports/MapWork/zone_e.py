# Volcanic, Sky and Galaxy (2026-12-22 expansion): volcano, basalt, lava, charred trees; clouds, floating islands, rainbow, temple; planets, portal, star trees.
# Run: blender -b -t 3 --factory-startup -P zone_e.py -- [Names] --sheet
import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "newkit.py"), encoding="utf-8").read(), "newkit.py", "exec"))
LV = (P["lava_lo"], mix(P["lava_lo"], P["lava"], .6), P["lava"], P["lava_hi"]); XL, XO = xp("lava"), xp("obs")
CH = ("char_lo", mix(P["char_lo"], P["char"], .7), "char", "char_hi")
def lavarun(m, prof, a, w, wob=.2, off=.30, z0=0):
    """a stream of lava lying on a lathe surface: prof (radius, height) from bottom to top"""
    vs, cs = [], []; K = len(prof)
    for i, (r, z) in enumerate(prof):
        aa = a + wob * sin(i * 1.7 + a * 3); ww = w * (1.5 - .8 * i / (K - 1)) / max(r, 1); k = ramp(LV, .25 + .75 * i / (K - 1))
        for t in (-1, 0, 1): b = aa + ww * t; q = r + off * (1.6 if t == 0 else .2); vs.append((q * cos(b), q * sin(b), z0 + z + (.10 if t == 0 else 0))); cs.append(k if t == 0 else mix(k, P["lava_lo"], .45))
    raw(m, vs, [[3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3] for i in range(K - 1) for j in (0, 1)], cs)
def volcano(name="VolcanoBig", seed=3):
    """a small round volcano with cat ears at the crater"""
    m = Model(name, seed); pf = [(15.5, -.5), (14.6, .8), (12.2, 3.0), (9.8, 6.6), (7.9, 10.6), (6.6, 14.2), (5.9, 16.6), (5.2, 17.3), (4.4, 16.6), (3.9, 15.2), (0, 15.0)]; rd = lambda a, i: 1 + (.055 * sin(5 * a + i * .5) + .035 * sin(9 * a + i)) * (1 if i < 7 else .5)
    wlathe(m, pf, n=28, rad=rd, cols=("basalt_lo", mix(P["basalt_lo"], P["basalt"], .7), "basalt", mix(P["basalt"], P["basalt_hi"], .55), "basalt_hi"), smooth=False)
    for s in (-1, 1): m.rock((4.2, 3.0, 6.4), (s * 4.6, -.4, 15.0), (0, s * .30, 0), col="basalt", cuts=1, taper=.22, skew=.02, seed=11)
    for i in range(13): a = TAU * i / 13 + .2; k = m.rng.uniform(2.2, 3.9); m.rock((k * 1.2, k, k * .8), (cos(a) * 14.4, sin(a) * 14.4, -.6), (0, 0, a), col="basalt", cuts=3, seed=30 + i)
    glow(m); pr = pf[:8]
    for a, w in ((-2.35, .9), (-.62, .85), (.75, .95), (1.9, .8), (3.1, .85)): lavarun(m, [(r * rd(a, i), z) for i, (r, z) in enumerate(pr)], a, w)
    m.lathe([(4.5, 15.9), (3.2, 16.3), (0, 16.5)], n=14, col="lava_hi", hi="lava_hi", lo="lava"); [m.ball(.5 + .3 * (i % 2), (cos(i * 2.1) * 2.4, sin(i * 2.1) * 2.4, 16.5 + (i % 3) * .5), sub=1, col="lava_hi", hi="star_hi", lo="lava") for i in range(5)]
    for s in (-1, 1): m.tube([(x, -math.sqrt((9.45 - (z - 7) * .46) ** 2 - x * x) - .12, z) for x, z in ((s * (2.3 + 1.0 * cos(a)), 8.2 + .9 * sin(a)) for a in (PI * k / 6 for k in range(7)))], .30, 5, "lava_hi", hi="lava_hi", lo="lava_hi")
    m.ball((.5, .34, .36), (0, -9.75, 7.0), sub=1, col="lava_hi", hi="lava_hi", lo="lava_hi"); m.on("Main"); return m
def basalt(name, seed, spec, lava=True):
    m = Model(name, seed); g = m.rng
    for x, y, h, r in spec: m.cyl(r, h + .5, (x, y, -.5), (g.uniform(-.03, .03), g.uniform(-.03, .03), g.uniform(-.08, .08)), r * .97, 6, "basalt", bevel=.24, smooth=False, hi="basalt_hi", lo="basalt_lo")
    if lava: glow(m); x0 = min(s[1] for s in spec) - 1.6; [m.ball((k * 1.3, k, .22), (x, x0 + dy, .06), sub=1, col="lava", hi="lava_hi", lo="lava") for x, dy, k in ((-1.8, .3, .9), (.2, 0, 1.2), (2.1, .5, .8))]
    return m
BA = [(0, 0, 13, 1.7), (2.9, .3, 10.5, 1.65), (-2.9, .2, 9.4, 1.7), (1.4, 2.5, 15.5, 1.7), (-1.5, 2.6, 12, 1.65), (1.5, -2.5, 7.2, 1.6), (-1.4, -2.5, 5.4, 1.6), (4.3, 2.8, 7.6, 1.6), (-4.4, 2.7, 6.6, 1.6), (4.4, -2.1, 4.2, 1.5), (-4.3, -2.2, 2.8, 1.5)]
BB = [(0, .3, 5.4, 1.2), (2.05, .4, 3.8, 1.15), (-2.05, .5, 4.4, 1.2), (1.0, -1.5, 2.6, 1.1), (-1.1, -1.4, 1.7, 1.1), (3.0, -1.4, 1.2, 1.0)]
def shards(name, seed, cols, gl=None, k=1.0):
    m = Model(name, seed); cluster(m, [(1.2, .3, .08, 13.5 * k, 1.75 * k), (.0, 2.0 * k, .36, 9.6 * k, 1.35 * k), (2.8, 2.1 * k, .34, 10.4 * k, 1.4 * k), (-1.4, 2.2 * k, .42, 7.0 * k, 1.15 * k), (1.6, 2.4 * k, .4, 6.6 * k, 1.1 * k), (-2.4, 2.8 * k, .6, 4.6 * k, .85 * k, None, 0)], (0, 0, .2), cols)
    for i, a in enumerate((-1.3, .5, 2.2, 3.6)): m.rock((3.4 * k, 3.1 * k, 1.8 * k), (cos(a) * 3.0 * k, sin(a) * 3.0 * k, -.6), (0, 0, a), col="basalt", cuts=3, seed=seed + i)
    if gl: glow(m); [crystal(m, tilt((cos(a) * 4.2 * k, sin(a) * 4.2 * k, 0), a, .5, .3), h * k, .5 * k, xp(gl), bevel=0) for a, h in ((-2.0, 2.6), (-.9, 2.0), (.8, 2.3), (2.7, 2.2))]
    return m
def flame(m, at, h, r, n=7):
    x, y, z = at; m.lathe([(r * .55, 0), (r, h * .22), (r * .82, h * .45), (r * .40, h * .72), (0, h)], at, n=n, col="lava", hi="lava_hi", lo="lava_lo"); [m.lathe([(r * .3, 0), (r * .52, h * .16), (r * .24, h * .42), (0, h * .62)], (x + cos(a) * r * .75, y + sin(a) * r * .75, z), (0, .2 * cos(a), 0), n=5, col="lava_hi", hi="star_hi", lo="lava") for a in (-1.2, .9, 3.0)]
def chartree(name, seed, leafy):
    m = Model(name, seed); limb(m, spl([(0, 0, -.5, 1.55), (.6, 0, 2.6, 1.05), (-.2, .1, 6.4, .85), (.5, 0, 10.4, .55), (.2, 0, 14.4, .22)], 2), CH, 7, end="point"); [limb(m, spl([(cos(a) * .4, sin(a) * .4, 1.2, .6), (cos(a) * 1.6, sin(a) * 1.6, .5, .42), (cos(a) * 3.0, sin(a) * 3.0, -.35, .15)], 1), CH, 5, (.4, .1), "point") for a in (-1.3, .3, 1.9, 3.5)]
    E = [((.1, 0, 6.0, .5), (-3.2, -.4, 8.4, .36), (-5.0, .2, 12.2, .14)), ((.2, .1, 7.8, .46), (3.2, -.5, 9.6, .34), (4.6, -.2, 13.4, .12)), ((.4, .2, 9.4, .36), (.8, 2.8, 11, .26), (.4, 3.8, 13.6, .1)), ((-2.0, -.3, 7.6, .28), (-3.6, -2.0, 9.4, .2), (-3.4, -2.8, 11.4, .08)), ((2.4, -.4, 9.1, .26), (4.4, -1.8, 10.0, .18), (6.0, -2.0, 11.6, .07))]; [limb(m, spl(e, 2), CH, 5, (.4, 1), "point") for e in E]
    if leafy:
        m.on("Leaves"); crown(m, [((-4.8, 0, 12.4), (3.0, 2.8, 1.7), "ember"), ((4.6, -.6, 13.2), (3.1, 2.8, 1.7), "ember"), ((.3, 0, 15.4), (3.6, 3.3, 2.1), "torange"), ((.4, 3.6, 13.4), (2.8, 2.4, 1.6), "ember")], 150, 2.4)
    else: glow(m); [m.ball((.36, .36, .46), e[-1][:3], sub=1, col="lava", hi="lava_hi", lo="lava") for e in E]; m.ball((.36, .36, .5), (.2, 0, 14.6), sub=1, col="lava", hi="lava_hi", lo="lava"); [m.tube([(.6 + .75 * sin(a * 2), -.98 + .12 * abs(z - 3), z) for a, z in ((0, 1.4), (.6, 2.6), (1.3, 3.8), (.9, 5.0))], [.13, .16, .12, .05], 4, "lava", hi="lava_hi", lo="lava")]
    return m
def vflower():
    m = Model("VolcanicLily", 9).on("Leaves"); blades(m, 9, 1.9, .5, .55, 1.0, cols=("ember_lo", "ember", "ember_hi"))
    for x, y, h, k in ((0, .1, 3.3, 1), (1.1, -.3, 2.4, .8), (-1.1, -.2, 2.6, .85)): limb(m, [(x * .3, y, -.1, .13), (x, y, h, .09)], ("char_lo", "char", "ember"), 4, end="point"); wlathe(m, [(.10, -.1), (.42, .25), (.62, .8), (.95, 1.25)], (x, y, h), (0, 0, x), 10, lambda a, i: (k * (1 + (.25 * cos(5 * a) if i == 3 else 0))), lambda a, i: .35 * cos(5 * a) if i == 3 else 0, ("lava_lo", "lava", "lava_hi", "star_hi")); m.flags["Leaves"]["two"] = True
    glow(m); [m.ball(.22 * k, (x, y, h + .75), sub=1, col="star", hi="star_hi", lo="lava_hi") for x, y, h, k in ((0, .1, 3.3, 1), (1.1, -.3, 2.4, .8), (-1.1, -.2, 2.6, .85))]; return m
def vgrass(): m = Model("VolcanicGrass", 11).on("Leaves"); blades(m, 11, 2.1, .46, .55, .9, cols=("ember_lo", "ember", "ember_hi")); blades(m, 5, 1.5, .42, .4, .8, cols=("char_lo", "char", "torange")); return m
def vsucc():
    m = Model("VolcanicSucculent", 13).on("Leaves")
    for r, n, L, u, col in ((0, 9, 2.6, .35, "char"), (.2, 8, 2.1, .8, "ember"), (.5, 6, 1.5, 1.5, "torange")): [limb(m, [(cos(a) * .2, sin(a) * .2, .1 + r, .34), (cos(a) * L * .55, sin(a) * L * .55, .2 + r + L * u * .4, .40), (cos(a) * L, sin(a) * L, .2 + r + L * u * .8, .06)], (col + "_lo", col, col + "_hi"), 4, end="point") for a in (TAU * i / n + r for i in range(n))]
    return m
def vpool():
    m = Model("VolcanicPool", 15); pool(m, 8.2, "lava", "Glow", "basalt", .8, 14); [m.slab(poolpts(k, 7, q, .2), .3, (x, y, .08), (0, 0, q), "basalt", bevel=.1, hi="basalt_hi", lo="basalt_lo") for x, y, k, q in ((-2.6, .8, 1.5, .3), (2.2, -1.2, 1.3, 1.2), (1.4, 2.4, .9, 2.4), (-1.0, -2.6, .8, 3.0))]; glow(m); [m.ball((k, k, k * .7), (x, y, .2), sub=2, col="lava_hi", hi="star_hi", lo="lava") for x, y, k in ((-4.6, -.6, .7), (4.4, 1.2, .8), (.2, .4, .55))]; return m
def vvent():
    m = Model("VolcanicVent", 17); pf = [(3.4, -.4), (2.9, .5), (2.1, 1.9), (1.5, 3.2), (1.15, 3.5), (.8, 3.1), (0, 2.9)]; wlathe(m, pf, n=12, rad=lambda a, i: 1 + .09 * sin(3 * a + i), cols=("basalt_lo", "basalt", "basalt_hi"), smooth=False); glow(m); m.lathe([(.98, 3.1), (0, 3.35)], n=8, col="lava_hi", hi="lava_hi", lo="lava"); [lavarun(m, pf[:5], a, .42, .15, .16) for a in (-1.4, 1.2)]; return m
def vbrazier():
    m = Model("VolcanicLamp", 19); K = dict(col="basalt", hi="basalt_hi", lo="basalt_lo"); m.box((2.8, 2.8, 1.0), (0, 0, -.3), bevel=.22, wob=.06, **K); m.cyl(.85, 5.4, (0, 0, .6), (0, 0, .5), .62, 6, "basalt", bevel=.14, smooth=False, hi="basalt_hi", lo="basalt_lo"); m.lathe([(.6, 5.8), (1.5, 6.5), (1.75, 7.3), (1.5, 7.35), (1.2, 6.9), (0, 6.8)], n=8, smooth=False, **K); [ear(m, (s * 1.35, 0, 7.1), 1.0, 1.3, .6, (0, s * .34, 0), "basalt") for s in (-1, 1)]; glow(m); flame(m, (0, 0, 6.9), 2.9, 1.0); [m.box((.16, 1.75, 1.6), (0, 0, 2.2 + 1.0 * i), (0, .7 * (-1) ** i, .5), "lava", bevel=0, hi="lava_hi", lo="lava") for i in ()]; return m
def varch():
    m = Model("VolcanicArch", 21); gate(m, 24, 12.5, "basalt", 4.2); cluster(m, [(-1.6, .2, .12, 7.8, 1.25), (-.3, 1.3, .4, 5.2, .9), (-2.9, 1.3, .42, 4.6, .85)], (-17.6, -1.0, -.2), XO); cluster(m, [(-1.6, .2, .12, 7.8, 1.25), (-.3, 1.3, .4, 5.2, .9), (-2.9, 1.3, .42, 4.6, .85)], (17.6, -1.0, -.2), XO); glow(m); Z0 = 13.25
    for s in (-1, 1): flame(m, (s * 14.1, 0, 13.3) if 0 else (s * 17.0, -2.6, 0) if 0 else (s * 14.1, -2.35, 9.0), .01, .01, 3); m.tube([(s * 14.1 + .5 * sin(i * 2.1), -2.22, 1.6 + 2.0 * i) for i in range(6)], [.05, .2, .26, .22, .18, .05], 4, "lava", hi="lava_hi", lo="lava")
    m.tube([((13.9 + .45 * sin(i * 2.3)) * cos(a), -1.92, Z0 + (13.9 + .45 * sin(i * 2.3)) * sin(a)) for i, a in enumerate(np.linspace(.18, PI - .18, 19))], [.05] + [.2 + .08 * (i % 2) for i in range(17)] + [.05], 4, "lava", hi="lava_hi", lo="lava"); return m
def vbridge():
    m = Model("VolcanicBridge", 23)
    for i in range(4):
        for j, x in enumerate((-7.8, 0, 7.8)): m.box((7.5, 3.9, .75), (x + m.rng.uniform(-.2, .2) + (1.2 if i % 2 else -1.2), -6.3 + 4.2 * i, -.12), (0, 0, m.rng.uniform(-.04, .04)), "ash", bevel=.24, wob=.12, hi="ash_hi", lo="ash_lo")
    for s in (-1, 1):
        for y in (-8, 0, 8): m.cyl(.95, 3.9, (s * 13.4, y, -.6), (0, 0, .3), .8, 6, "basalt", bevel=.18, smooth=False, hi="basalt_hi", lo="basalt_lo"); glow(m); m.ball(.62, (s * 13.4, y, 3.7), sub=1, col="lava", hi="lava_hi", lo="lava"); m.on("Main")
    return m
def vchamber():
    m = cavemouth("VolcanicCave", "basalt", "lava_lo", 25, None); glow(m); raw(m, [(sx * w, y, .12) for y, w in ((-1.8, 3.4), (1.4, 4.4), (4.4, 4.2), (7.4, 3.2)) for sx in (-1, 1)], [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(3)], [c(k) for k in ("lava_lo", "lava_lo", "lava", "lava", "lava", "lava", "lava_hi", "lava_hi")]); [flame(m, (x, 5.4, .1), h, .7, 5) for x, h in ((-2.6, 2.6), (0, 3.6), (2.5, 2.4))]; return m
# ================================================================== SKY
def cloudm(name, seed, spec, col="cloud", alt="cloudp"):
    m = Model(name, seed); [puff(m, (x, y, z), r, .84, alt if i % 3 == 2 else col, 2 if r > 2.4 else 1) for i, (x, y, z, r) in enumerate(spec)]; return m
def cbank(name, seed):
    """a piece of the cloud wall beside the valley, 40 wide, rising to the back"""
    m = Model(name, seed); g = m.rng
    for row, (y, z, r, n) in enumerate(((0, 1.0, 5.4, 6), (6.5, 5.5, 7.2, 5), (14, 12, 8.8, 5), (22, 19, 10.5, 4), (31, 25, 12, 4))):
        for i in range(n): puff(m, ((i + .5) / n * 44 - 22 + g.uniform(-1.6, 1.6), y + g.uniform(-1.2, 1.2), z + g.uniform(-1.6, 1.8)), r * g.uniform(.84, 1.16), .86, "cloudp" if (i * 2 + row * 3 + seed) % 5 == 0 else "cloud", 2)
    return m
def isle(m, R, H, at=(0, 0, 0), grass="sgrs", rock="marble", q=0):
    """a floating island: grassy top, hanging rock below; its top is at z of at"""
    n = 18; w = lambda a, i: 1 + .09 * sin(3 * a + q) + .05 * sin(5 * a + 2 * q); wlathe(m, [(0, -H), (R * .16, -H * .86), (R * .30, -H * .66), (R * .52, -H * .44), (R * .74, -H * .24), (R * .95, -H * .08), (R * .97, .0)], at, (0, 0, 0), 12, lambda a, i: w(a, i) * (1 + .12 * sin(4 * a + i * 1.7 + q)), cols=("lilac_lo", rock + "_lo", mix(P[rock + "_lo"], P[rock], .5), rock, rock + "_hi"), smooth=False)
    wlathe(m, [(R * .90, -R * .13), (R * 1.03, -R * .07), (R * 1.02, .06 * R), (R * .82, R * .10), (0, R * .13)], at, (0, 0, 0), n, w, lambda a, i: -.07 * R * (1 + sin(6 * a + q)) if i < 2 else 0, tr(grass))
def falls(m, x, y, z, w, L, yaw=0):
    """water falling off an edge and thinning into mist"""
    l = m.layer; m.on("Water", ao=False); C = tr("water"); d = V((sin(yaw), -cos(yaw), 0)); s = V((cos(yaw), sin(yaw), 0)); vs, cs = [], []; pr = ((-1.6, .15, 1), (0, .10, 1), (.7, -.12, 1), (1.0, -.5, .85), (1.15, -.8, .6), (1.2, -1, .28)); ln = [p[0] for p in pr]
    for i, (o, t, k) in enumerate(pr):
        zz = z + (t if i < 2 else t * L)
        for u in (-1, 0, 1): p = V((x, y, 0)) + d * (o + (.25 if u == 0 else 0)) + s * u * w * .5 * k; vs.append((p.x, p.y, zz)); cs.append(mix(ramp(C, .55 + .08 * i), P["foam"], .35 if u else .05 + .12 * i))
    raw(m, vs, [[3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3] for i in range(len(pr) - 1) for j in (0, 1)], cs); m.on(l)
SB = dict(vbark="sbark", vleaf="cloudp", mleaf="blossom", pleaf="blossom", tleaf="sgrs")
def skytree(name, seed, teal=False):
    with tint(vbark="sbark", vleaf="lilac", mleaf="blossom", pleaf="cloudp", tleaf="sgrs"):
        VB_ = globals()["VB"]; globals()["VB"] = (P["sbark_lo"], mix(P["sbark_lo"], P["sbark"], .8), P["sbark"], P["sbark_hi"]); m = magic_teal() if teal else magic_tree(); globals()["VB"] = VB_
    m.name = name; return m
def minitree(m, x, y, z, s=1.0, col="blossom"):
    with moved(m, mat((x, y, z)) @ Matrix.Scale(s, 4)):
        m.on("Main"); limb(m, spl([(0, 0, -.3, .7), (.3, 0, 2, .45), (0, 0, 5, .3)], 1), ("sbark_lo", "sbark", "sbark_hi"), 6, end="point"); m.on("Leaves"); crown(m, [((0, 0, 6.6), (2.9, 2.7, 2.0), col), ((1.7, -.7, 5.2), (1.9, 1.7, 1.3), col), ((-1.7, .1, 5.4), (1.9, 1.8, 1.3), "lilac")], 85, 1.9)
    m.on("Main")
def isleA(): m = Model("SkyIsleA", 31); isle(m, 13, 19, q=.6); minitree(m, -3.6, 2.4, 1.4, 1.5); minitree(m, 5.4, 3.6, 1.2, 1.05, "cloudp"); m.rock((4, 3.4, 3), (5.4, -3.2, .8), col="marble", cuts=3, seed=3); falls(m, -.4, -12.2, 1.2, 4.4, 17); falls(m, 11.6, 3.0, 1.0, 3.0, 13, 1.35); [puff(m, p, r) for p, r in (((-9, -4, -5), 4.4), ((-5, -7, -7.4), 3.4), ((9, 4, -7), 4.6), ((3, 6, -10), 5), ((-1, -13.6, -17), 3.0), ((2.0, -13, -17.6), 2.4))]; return m
def isleB():
    m = Model("SkyIsleB", 32); isle(m, 9, 14, q=2.2); K = dict(col="marble", hi="marble_hi", lo="marble_lo")
    for i in range(6): a = TAU * i / 6 + .3; m.cyl(.62, 6.2, (cos(a) * 4.2, sin(a) * 4.2, 1.0), n=8, r2=.52, col="marble", bevel=.1, hi="marble_hi", lo="marble_lo")
    m.lathe([(5.3, 7.1), (5.4, 7.7), (5.0, 7.9), (0, 7.9)], n=14, **K); m.lathe([(4.6, 7.9), (4.3, 9.3), (3.0, 10.7), (1.2, 11.5), (0, 11.7)], n=14, col="gold", hi="gold_hi", lo="gold_lo"); star(m, (0, 0, 12.9), 1.15, .5); falls(m, 1.0, -8.6, .9, 3.0, 12); [puff(m, p, r) for p, r in (((6, -3, -4.6), 3.6), ((-6, 2, -5), 4), ((-3, -5, -7), 2.8), ((2, -10, -12), 2.4))]; return m
def isleC(): m = Model("SkyIsleC", 33); isle(m, 5.4, 9, q=4); minitree(m, .2, .6, .7, 1.0, "blossom"); [puff(m, p, r, sub=1) for p, r in (((3.6, -1.6, -2.6), 2.1), ((-3.4, 1, -3), 2.4), ((-1.6, -3, -4), 1.7))]; return m
RB = [hx(x) for x in ("FF9AAE", "FFC48A", "FFEE9A", "B4F0B0", "9AD8FF", "B8B0FF", "E4A8F4")]
def rainbow():
    m = Model("SkyRainbow", 35); n = 30; W = 5.0
    for b in range(7):
        r0, r1 = 37.5 - 1.35 * b, 37.5 - 1.35 * (b + 1); vs, fs, cs = [], [], []
        for i in range(n + 1): a = PI * i / n; vs += [(cos(a) * r, y, sin(a) * r * .86) for r, y in ((r0, -W / 2), (r1, -W / 2), (r1, W / 2), (r0, W / 2))]; cs += [mix(RB[b], [1, 1, 1], .10 + .12 * sin(a))] * 4
        for i in range(n):
            q = 4 * i; fs += [[q, q + 1, q + 5, q + 4][::-1], [q + 3, q + 2, q + 6, q + 7]]
            if b == 0: fs.append([q, q + 3, q + 7, q + 4])
            if b == 6: fs.append([q + 1, q + 2, q + 6, q + 5])
        raw(m, vs, fs, cs)
    m.on("Clouds")
    for s in (-1, 1): [puff(m, (s * 33 + x, y, z), r, .84, "cloudp" if i % 3 == 1 else "cloud") for i, (x, y, z, r) in enumerate(((0, 0, 1.6, 6.6), (5.6, -2.4, .8, 4.8), (-5.8, -1.6, .8, 4.8), (1, -5, .4, 4.4), (-1, 5, .4, 4.6)))]
    return m
def skytemple():
    m = Model("SkyTemple", 37); z = plinth(m, 15, "marble", 3, .9, 20); K = dict(col="marble", hi="marble_hi", lo="marble_lo"); G = dict(col="gold", hi="gold_hi", lo="gold_lo"); [puff(m, (cos(a) * 14.6, sin(a) * 14.6, .4), r, .7) for a, r in ((.4, 3.0), (.75, 2.3), (2.4, 3.2), (2.8, 2.4), (4.0, 2.6), (5.5, 2.8), (3.6, 2.0))]
    for i in range(8):
        a = TAU * i / 8 + PI / 8; x, y = cos(a) * 9.0, sin(a) * 9.0; m.box((2.5, 2.5, .8), (x, y, z - .05), (0, 0, a), bevel=.16, **K); m.cyl(.92, 9.6, (x, y, z + .7), n=10, r2=.76, bevel=.05, **K); m.lathe([(.8, 0), (1.12, .25), (.9, .5)], (x, y, z + 1.0), n=10, **G); m.lathe([(.8, 0), (1.3, .6), (1.4, .95), (0, .95)], (x, y, z + 9.9), n=10, **G)
    T = z + 10.8; m.lathe([(8.0, T), (10.5, T), (10.8, T + .35), (10.8, T + 1.3), (10.4, T + 1.65), (9.4, T + 1.7), (8.0, T + 1.7)], n=24, **K); m.lathe([(10.82, T + .55), (11.0, T + .7), (11.0, T + .95), (10.82, T + 1.1)], n=24, **G)
    m.lathe([(9.3, T + 1.6), (9.1, T + 3.0), (7.8, T + 5.4), (5.4, T + 7.4), (2.6, T + 8.6), (0, T + 9.0)], n=20, **G); [ear(m, (s * 5.4, 0, T + 6.0), 4.2, 5.0, 2.4, (0, s * .40, 0), "gold") for s in (-1, 1)]; m.lathe([(8.0, T + 1.7), (0, T + 1.5)], n=16, **K); star(m, (0, 0, T + 11.3), 2.4, .9, "star")
    stonecat(m, dict(col="marble_hi", hi="white", lo="marble"), "gold", mat((0, .3, z + .8)) @ Matrix.Scale(.98, 4)); m.lathe([(3.2, z), (3.2, z + .5), (2.9, z + .8), (0, z + .8)], n=14, **G); glow(m)
    for i in range(6): a = TAU * i / 6; star(m, (cos(a) * 5.4, sin(a) * 5.4, z + 7.2 + .5 * (i % 2)), .5, .24, "star", a + PI / 2)
    return m
def skyarch():
    m = Model("SkyArch", 39); gate(m, 24, 12.5, "marble", 3.8, wob=.05); Z0 = 13.25; K = dict(col="gold", hi="gold_hi", lo="gold_lo")
    for s in (-1, 1): m.box((4.6, 4.2, .6), (s * 13.9, 0, 8.6), bevel=.16, **K); [puff(m, (s * 14 + x, y, z), r, .8) for x, y, z, r in ((s * 2.6, -1.2, .8, 2.6), (-s * 2.2, -2.0, .5, 1.9), (s * .4, -2.8, .6, 2.1), (s * 1, 2.6, .6, 2.3))]
    star(m, (0, -1.9, 27.1), 1.9, .5); [star(m, (cos(a) * 14, -1.85, Z0 + sin(a) * 14), .7, .3) for a in (.45, .95, 2.19, 2.69)]; return m
def skylamp():
    m = Model("SkyLamp", 41); K = dict(col="marble", hi="marble_hi", lo="marble_lo"); G = dict(col="gold", hi="gold_hi", lo="gold_lo"); m.lathe([(1.5, -.4), (1.5, .4), (1.2, .7), (0, .7)], n=10, **K); m.cyl(.36, 7.2, (0, 0, .6), n=8, r2=.28, **G); m.tube([(cos(a) * 1.75, 0, 9.4 + sin(a) * 1.75) for a in np.linspace(-PI / 2 + .75, 1.5 * PI - .75, 13)[::-1]], [.08] + [.24] * 11 + [.08], 6, "gold", hi="gold_hi", lo="gold_lo"); m.lathe([(.3, 7.5), (.75, 7.75), (.3, 8.0)], n=8, **G); glow(m); star(m, (0, 0, 9.5), 1.15, .6, "star"); return m
def skycolumn():
    m = Model("SkyColumn", 43); K = dict(col="marble", hi="marble_hi", lo="marble_lo"); G = dict(col="gold", hi="gold_hi", lo="gold_lo"); fl = lambda a, i: 1 + .05 * cos(8 * a)
    m.box((4.2, 4.2, 1.0), (-1.4, 0, -.4), bevel=.2, wob=.05, **K); wlathe(m, [(1.6, .6), (1.45, 1.2), (1.4, 7.6), (1.5, 8.2), (0, 8.4)], (-1.4, 0, 0), n=16, rad=fl, cols=tr("marble")); m.lathe([(1.5, .9), (1.75, 1.15), (1.5, 1.4)], (-1.4, 0, 0), n=14, **G); m.lathe([(1.5, 7.4), (1.72, 7.6), (1.5, 7.85)], (-1.4, 0, 0), n=14, **G)
    wlathe(m, [(0, -2.4), (1.4, -2.4), (1.4, 2.2), (0, 2.5)], (3.4, -.8, 1.25), (PI / 2, 0, .9), 16, fl, cols=tr("marble")); [puff(m, p, r) for p, r in (((-3.6, -1.6, .5), 1.7), ((.6, -2.2, .3), 1.4), ((5.4, 1.0, .5), 1.9))]; m.on("Leaves"); [bloom(m, p, (0, -1, .8), .6, "blossom") for p in ((-.8, -1.0, 8.7), (-2.0, -.8, 8.6))]; return m
def skyxtal(name, seed, cols, k):
    m = Model(name, seed); cluster(m, [(1.2, .2, .06, 11 * k, 1.5 * k), (.1, 1.6 * k, .34, 7.6 * k, 1.1 * k), (2.9, 1.7 * k, .33, 8.2 * k, 1.15 * k), (-1.4, 1.8 * k, .42, 5.4 * k, .95 * k), (1.6, 2 * k, .44, 5.0 * k, .85 * k)], (0, 0, .5), cols); [puff(m, (cos(a) * 2.9 * k, sin(a) * 2.7 * k, .3), 1.9 * k, .75, "cloudp" if i == 1 else "cloud") for i, a in enumerate((-1.3, .1, 1.5, 2.8, 4.0))]; return m
def skyflowers():
    m = Model("SkyFlowers", 45).on("Leaves"); blades(m, 9, 1.7, .44, .55, .9, cols=("sgrs_lo", "sgrs", "sgrs_hi"))
    for x, y, h, r, col in ((0, .1, 2.7, .72, "petal_white"), (1.0, -.3, 2.0, .62, "blossom"), (-1.0, -.2, 2.2, .66, "lilac"), (.3, -.9, 1.4, .56, "petal_yellow")): N.stem(m, (x * .5, y * .5, 0), (x, y, h), .07, col="sgrs", lo="sgrs_lo"); N.head(m, (x, y, h + .1), (x * .2, -.5, .9), r, col, 6, point=.8)
    return m
def skygrass(): m = Model("SkyGrass", 47).on("Leaves"); blades(m, 11, 2.0, .44, .55, .9, cols=("sgrs_lo", "sgrs", "sgrs_hi")); blades(m, 4, 2.3, .34, .3, .7, cols=("lilac_lo", "lilac", "cloudp")); return m
def skybush(): m = Model("SkyBush", 49).on("Leaves"); crown(m, [((0, 0, 1.8), (2.4, 2.2, 1.7), "sgrs"), ((1.8, -.6, 1.1), (1.7, 1.5, 1.2), "blossom"), ((-1.8, -.3, 1.2), (1.7, 1.6, 1.25), "sgrs")], 150, 1.6); return m
def skybridge():
    m = Model("SkyBridge", 51)
    for i in range(12): y = -8.4 + 1.53 * i; k = RB[i % 7]; m.box((22, 1.42, .5), (0, y, .06), col=mix(k, [1, 1, 1], .15), bevel=.14, hi=mix(k, [1, 1, 1], .55), lo=k * .93)
    for s in (-1, 1):
        for y in (-8.4, 0, 8.4): m.cyl(.5, 3.6, (s * 11.7, y, -.4), n=8, r2=.4, col="marble", hi="marble_hi", lo="marble_lo"); star(m, (s * 11.7, y, 4.0), .85, .4)
        [m.tube([(s * 11.7, a, 2.9), (s * 11.7, (a + b) / 2, 2.0), (s * 11.7, b, 2.9)], .17, 5, "gold", hi="gold_hi", lo="gold_lo") for a, b in ((-8.4, 0), (0, 8.4))]
    return m
def moonbig():
    m = Model("SkyMoon", 53); R = 14; glow(m); tree, M = wlathe(m, [(R * sin(PI * i / 12), -R * cos(PI * i / 12)) for i in range(13)], n=20, cols=("lilac_hi", "cream", "star_hi", "white"), ret=True); m.on("Main"); [_spot(m, tree, M, (cos(a) * cos(e) * 2 * R, sin(a) * cos(e) * 2 * R, sin(e) * 2 * R), r, .12, "lilac_hi", "cream", 10, far=R) for a, e, r in ((-1.9, .3, 3.0), (-1.2, -.2, 2.2), (-1.5, .75, 1.6), (-.7, .4, 1.8), (-2.4, -.4, 2.0), (1.2, .1, 2.6))]; return m
# ================================================================== GALAXY
def planet(m, at, R, cols, ring=None, spots=0, n=22, tl=.35, q=0, glowring=False):
    """a striped planet; cols from the south to the north pole; ring: colour of its ring"""
    M = mat(at, (tl, .25, q)); K = 14; B = len(cols); bm = bmesh.new(); G = [[bm.verts.new((R * sin(PI * i / K) * cos(TAU * j / n), R * sin(PI * i / K) * sin(TAU * j / n), -R * cos(PI * i / K))) for j in range(n)] if 0 < i < K else [bm.verts.new((0, 0, -R if i == 0 else R))] for i in range(K + 1)]
    for a, b in zip(G, G[1:]):
        for j in range(n): v = list(dict.fromkeys([a[j % len(a)], a[(j + 1) % len(a)], b[(j + 1) % len(b)], b[j % len(b)]])); bm.faces.new(v)
    def fn(co, f): z = f.calc_center_median().z / R; k = c(cols[min(B - 1, int((z * .5 + .5) * B))]); return mix(k * .78, mix(k, [1, 1, 1], .25), np.clip(.5 + .5 * co.z / R, 0, 1))
    bm.normal_update(); tree = BVHTree.FromBMesh(bm) if spots else None; put(m, bm, fn, M, True)
    for i in range(spots): a = i * 2.4 + q; e = -.6 + 1.2 * ((i * .37) % 1); _spot(m, tree, M, (cos(a) * cos(e) * 2 * R, sin(a) * cos(e) * 2 * R, sin(e) * 2 * R), R * (.22, .15, .28)[i % 3], R * .02, mix(c(cols[0]), c(cols[-1]), .3) * .8, mix(c(cols[0]), c(cols[-1]), .3) * .92, 8, far=R)
    if ring:
        l = m.layer; glow(m) if glowring else None
        for r0, r1, k in ((1.38, 1.66, 0), (1.72, 2.05, .35)):
            vs = [M @ V((R * r * cos(TAU * j / 28), R * r * sin(TAU * j / 28), h)) for r, h in ((r0, 0), ((r0 + r1) / 2, R * .035), (r1, 0), ((r0 + r1) / 2, -R * .035)) for j in range(28)]; C = [mix(P[ring], P[ring + "_hi"], k + x) for x in (0, .5, .1, .2)]
            raw(m, [tuple(v) for v in vs], [[28 * a + j, 28 * a + (j + 1) % 28, 28 * ((a + 1) % 4) + (j + 1) % 28, 28 * ((a + 1) % 4) + j] for a in range(4) for j in range(28)], [C[i // 28] for i in range(112)]); m.flags[m.layer]["two"] = False
        m.on(l)
PA = ("gviol_lo", "gviol", "gpink", "gpink_hi", "gpink", "gviol", "gviol_hi"); PB_ = ("gblue_lo", "gblue", "cyanx", "gblue_hi", "gblue", "cyanx", "gblue_hi"); PC = ("lava_lo", "torange", "star", "torange_hi", "torange", "star_hi", "torange"); PD = ("cteal_lo", "cteal", "sgrs", "cteal_hi", "cteal", "sgrs_hi")
def gplanet(name, cols, ring, R=12, spots=0, q=0): m = Model(name, 3); planet(m, (0, 0, 0), R, cols, ring, spots, 26, q=q); return m
def asteroid(name, seed, spec, gl="gviol"):
    m = Model(name, seed); g = m.rng
    for i, (x, y, z, r) in enumerate(spec): m.rock((r * 2.1, r * 1.9, r * 1.6), (x, y, z), (g.uniform(-.4, .4), g.uniform(-.4, .4), g.uniform(0, 6)), col="grock", cuts=5, seed=seed + i, bevel=.10)
    x, y, z, r = spec[0]; glow(m); [crystal(m, tilt((x + cos(a) * r * .6, y + sin(a) * r * .6, z + r * 1.1), a, .5, .2), r * k, r * .17, xp(gl), bevel=0) for a, k in ((-1.6, 1.0), (-.6, .7), (1.8, .8))]; return m
def spiraldisc(m, M, R, cols, arms=3, turn=.9, h=.12, w=.24):
    """glowing spiral arms lying in x-y of M"""
    K = 14; C = [c(x) for x in cols]
    for a0 in range(arms):
        vs, cs = [], []
        for i in range(K + 1): t = i / K; a = TAU * (a0 / arms + turn * t); r = R * (.12 + .88 * t); q = R * w * sin(PI * min(1, .2 + .8 * t)) ** .8 + .02; e = V((cos(a), sin(a), 0)); k = ramp(C, t); vs += [tuple(M @ (e * (r - q))), tuple(M @ (e * r + V((0, 0, h * R)) * (1 - t))), tuple(M @ (e * (r + q * .9)))]; cs += [k * .82, mix(k, [1, 1, 1], .3), k * .92]
        raw(m, vs, [[3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3] for i in range(K) for j in (0, 1)], cs)
GX = ("star_hi", "gpink", "gviol", "gblue")
def gportal():
    m = Model("GalaxyPortal", 61); K = dict(col="grock", hi="grock_hi", lo="grock_lo"); m.box((15, 6, 1.4), (0, 0, -.5), bevel=.3, wob=.08, **K); m.box((11, 5, .9), (0, 0, .8), bevel=.25, wob=.06, **K); archring(m, (0, 0, 8.8), 6.1, 8.0, 2.6, 16, "grock", 0, TAU * .9999, bevel=.24, wob=.08); [ear(m, (s * 4.9, 0, 14.6), 3.0, 3.6, 1.8, (0, s * .5, 0), "grock") for s in (-1, 1)]
    glow(m); raw(m, [(0, .1, 8.8)] + [(6.2 * cos(a), .1, 8.8 + 6.2 * sin(a)) for a in (TAU * i / 24 for i in range(24))], [[0, 1 + i, 1 + (i + 1) % 24] for i in range(24)], [c("gpink")] + [mix(P["gviol_lo"], P["gviol"], .3)] * 24); [spiraldisc(m, mat((0, y, 8.8), (r, 0, 0)), 5.7, GX, 3, .8, .05, .2) for y, r in ((-.25, PI / 2), (.45, -PI / 2))]; [star(m, (cos(a) * 7.05, -1.42, 8.8 + sin(a) * 7.05), .55, .22) for a in (TAU * i / 8 + .2 for i in range(8))]; return m
def startree(name, seed, cols, H=15):
    m = Model(name, seed); tb = ("grock_lo", mix(P["grock_lo"], P["grock"], .8), "grock", "grock_hi"); limb(m, spl([(0, 0, -.5, 1.4), (-.7, 0, H * .18, .92), (.5, 0, H * .42, .74), (0, 0, H * .72, .42)], 2), tb, 7, end="point"); [limb(m, spl([(cos(a) * .4, sin(a) * .4, 1.0, .5), (cos(a) * 1.5, sin(a) * 1.5, .4, .36), (cos(a) * 2.7, sin(a) * 2.7, -.35, .13)], 1), tb, 5, (.4, .1), "point") for a in (-1.2, .4, 2, 3.6)]
    limb(m, spl([(.3, 0, H * .36, .42), (2.2, -.3, H * .46, .32), (3.6, 0, H * .58, .2)], 2), tb, 5, (.4, 1), "point"); limb(m, spl([(.2, 0, H * .48, .4), (-2.0, -.2, H * .54, .3), (-3.4, .2, H * .64, .2)], 2), tb, 5, (.4, 1), "point"); m.on("Leaves")
    crown(m, [((3.8, 0, H * .64), (2.8, 2.6, 1.9), cols[0]), ((-3.6, .2, H * .70), (2.8, 2.7, 1.9), cols[1]), ((0, 0, H * .86), (3.7, 3.4, 2.7), cols[2]), ((.4, -2.6, H * .68), (2.5, 2.0, 1.6), cols[1]), ((0, 2.7, H * .70), (2.6, 2.1, 1.7), cols[0])], 190, 2.3)
    glow(m); [star(m, p, .62, .3, "star", yaw) for p, yaw in (((3.2, -2.9, H * .72), .2), ((-3.6, -2.7, H * .78), -.3), ((.4, -3.7, H * .92), 0), ((-1.2, 3.6, H * .90), PI), ((4.0, 2.6, H * .70), 2.6))]; star(m, (0, 0, H * 1.08), 1.2, .5, "star"); return m
def gcrystal(name, seed, cols, k):
    with tint(basalt="grock"): m = shards(name, seed, cols, "gpink", k)
    return m
def gflowers():
    m = Model("GalaxyFlowers", 63).on("Leaves"); blades(m, 9, 1.6, .42, .55, .9, cols=("gviol_lo", "gviol", "gpink"))
    for x, y, h, col in ((0, .1, 3.1, "star"), (1.1, -.3, 2.2, "gpink"), (-1.1, -.2, 2.5, "gblue"), (.2, -.9, 1.5, "star")): m.on("Leaves"); N.stem(m, (x * .5, y * .5, 0), (x, y, h), .08, col="gviol", lo="gviol_lo"); glow(m); star(m, (x, y - .05, h + .35), .66, .3, col, x * .3, k=.5)
    return m
def ggrass(): m = Model("GalaxyGrass", 65).on("Leaves"); blades(m, 11, 2.0, .44, .55, .9, cols=("gviol_lo", "gviol", "gpink")); blades(m, 5, 1.6, .4, .4, .8, cols=("gblue_lo", "gblue", "gblue_hi")); return m
def glamp():
    m = Model("GalaxyLamp", 67); K = dict(col="grock", hi="grock_hi", lo="grock_lo"); m.lathe([(1.6, -.4), (1.6, .35), (1.25, .7), (0, .7)], n=8, smooth=False, **K); m.cyl(.5, 6.0, (0, 0, .6), n=6, r2=.32, bevel=.1, smooth=False, **K); m.lathe([(.4, 6.4), (1.0, 6.9), (1.15, 7.3), (0, 7.3)], n=8, smooth=False, **K); planet(m, (0, 0, 8.9), 1.05, ("gpink", "gpink_hi", "gpink"), None, n=12); glow(m); planet(m, (0, 0, 8.9), 1.08, ("star", "star_hi", "gpink_hi", "star_hi", "star"), "gblue", n=12, glowring=True); return m
def garch():
    m = Model("GalaxyArch", 69); gate(m, 24, 12.5, "grock", 4.0); Z0 = 13.25; [gc_(m, s) for s in (-1, 1)]; glow(m); [star(m, (cos(a) * 14, -2.0, Z0 + sin(a) * 14), .85 if i % 2 else .55, .3) for i, a in enumerate(np.linspace(.2, PI - .2, 11)) if i != 5]; star(m, (0, -2.0, 27.3), 1.8, .5); m.tube([(14 * cos(a), -1.95, Z0 + 14 * sin(a)) for a in np.linspace(.2, PI - .2, 21)], .13, 4, "gblue", hi="gblue_hi", lo="gblue"); return m
def gc_(m, s): cluster(m, [(-1.6, .2, .12, 7.6, 1.2), (-.3, 1.3, .4, 5.0, .9), (-2.9, 1.3, .42, 4.4, .8)], (s * 17.4, -1.0, -.2), xp("gpink") if s > 0 else xp("gblue"))
def gorrery():
    """the middle of the universe: a cat planet with ears, its ring and small planets on glowing paths"""
    m = Model("GalaxyOrrery", 71); z = plinth(m, 13.5, "grock", 3, .9, 16); K = dict(col="grock", hi="grock_hi", lo="grock_lo"); m.lathe([(4.2, z - .1), (3.6, z + .7), (1.7, z + 1.8), (1.3, z + 3.2), (2.4, z + 4.4), (3.0, z + 4.8), (0, z + 4.9)], n=12, smooth=False, **K); [star(m, (cos(a) * 11.9, sin(a) * 11.9, z - .35 * 0 - 1.0 + .3), .001, .001) for a in ()]
    C0 = z + 11.6; planet(m, (0, 0, C0), 6.0, PA, "star", 0, 26, .22, 0, glowring=False); [ear(m, (s * 3.7, 0, C0 + 4.2), 3.7, 4.4, 2.2, (0, s * .42, 0), "gviol") for s in (-1, 1)]; F = c("star_hi")
    for s in (-1, 1): m.tube([(s * (2.2 + 1.0 * cos(a)), -5.55 + .10 * (2.2 + cos(a)) ** 2 * .9, C0 + .5 + .85 * sin(a)) for a in (PI * k / 6 for k in range(7))], .24, 5, F, hi=F, lo=F)
    m.ball((.45, .3, .3), (0, -6.05, C0 - .5), sub=1, col=F, hi=F, lo=F)
    for r, tl, q, cols, pr in ((10.6, .16, -.9, PB_, 1.35), (13.0, -.12, 2.3, PC, 1.6), (13.0, -.12, .4, PD, 1.1)): p = mat((0, 0, C0 - 1.5), (tl, 0, 0)) @ V((r * cos(q), r * sin(q), 0)); planet(m, tuple(p), pr, cols, None, 0, 14)
    glow(m)
    for r, tl, col in ((10.6, .16, "gblue"), (13.0, -.12, "gpink")): M = mat((0, 0, C0 - 1.5), (tl, 0, 0)); pts = [M @ V((r * cos(TAU * j / 40), r * sin(TAU * j / 40), 0)) for j in range(41)]; m.tube(pts, .13, 4, col, hi=col + "_hi", lo=col)
    spiraldisc(m, mat((0, 0, z + .08)), 10.0, GX, 4, .7, .006, .15); [star(m, (cos(a) * 12.8, sin(a) * 12.8, 2.0), .62, .3, "star", a + PI / 2) for a in (TAU * i / 8 + .39 for i in range(8))]; return m
def gdisc(): m = Model("GalaxySpiral", 73); glow(m); [spiraldisc(m, mat((0, 0, 0), (r, 0, 0)), 30, GX, 4, .95, .05, .17) for r in (0, PI)]; m.ball((5.2, 5.2, 2.6), (0, 0, 0), sub=2, col="star_hi", hi="white", lo="star_hi"); return m
def meteor(): m = Model("GalaxyMeteor", 75); m.rock((4.4, 4.0, 3.8), (0, 0, -1.9), col="grock", cuts=6, seed=5, bevel=.1); glow(m); [limb(m, [(dx * .5, dy * .5, 1.0, .9 * k), (dx * .8 + 3 * k, dy * .8, 6 * k, .55 * k), (dx + 7 * k, dy, 14 * k, .05)], ("star_hi", "gpink", "gviol"), 5, end="point") for dx, dy, k in ((0, 0, 1.25), (-1.4, .8, .8), (1.3, -1.0, .85))]; return m
CATST = [(-7, 0), (-8, 6.5), (-6.4, 12.5), (-7.6, 18.5), (-3.2, 15.4), (3.2, 15.4), (7.6, 18.5), (6.4, 12.5), (8, 6.5), (7, 0), (0, -2.6), (-7, 0)]
def gconst():
    m = Model("GalaxyConstellation", 77); glow(m); m.tube([(x, 0, z) for x, z in CATST], .16, 4, "gblue_hi", smooth=False, hi="gblue_hi", lo="gblue_hi"); [star(m, (x, -.1, z), 1.0 if i % 2 else .7, .4) for i, (x, z) in enumerate(CATST[:-1])]; [star(m, (s * 3.2, 0, 8.4), 1.15, .4, "gpink") for s in (-1, 1)]; star(m, (0, 0, 4.6), .8, .4, "gpink"); m.tube([(-2.6, 0, 3.0), (-1.2, 0, 2.2), (0, 0, 3.6), (1.2, 0, 2.2), (2.6, 0, 3.0)], .13, 4, "gblue_hi", hi="gblue_hi", lo="gblue_hi"); return m
def gbridge():
    m = Model("GalaxyBridge", 79)
    for i in range(5):
        for j, x in enumerate((-7.6, 0, 7.6)): m.slab([(3.7 * cos(TAU * (t + .5) / 6), 1.86 * sin(TAU * (t + .5) / 6)) for t in range(6)], .55, (x + (3.8 if i % 2 else 0) - 1.9, -7.4 + 3.7 * i, .0), (0, 0, 0), ("gviol", "gblue")[(i + j) % 2], bevel=.18, hi=("gviol_hi", "gblue_hi")[(i + j) % 2], lo=("gviol_lo", "gblue_lo")[(i + j) % 2])
    for s in (-1, 1):
        for y in (-8, 0, 8): m.cyl(.6, 3.4, (s * 13.2, y, -.4), n=6, r2=.45, col="grock", smooth=False, hi="grock_hi", lo="grock_lo"); glow(m); star(m, (s * 13.2, y, 3.7), .8, .4); m.on("Main")
    return m
def gobelisk():
    m = Model("GalaxyObelisk", 81); K = dict(col="grock", hi="grock_hi", lo="grock_lo"); m.box((5.6, 5.6, 1.2), (0, 0, -.4), bevel=.26, wob=.06, **K); m.box((3.4, 3.4, 11.5), (0, 0, .7), bevel=.3, taper=.66, wob=.05, **K); m.lathe([(1.45, 0), (0, 2.4)], (0, 0, 12.1), (0, 0, PI / 4), 4, "star", smooth=False, hi="star_hi", lo="star_lo"); glow(m)
    for f in (0, PI):
        with moved(m, mat((0, 0, 0), (0, 0, f))): [star(m, (0, -1.72 + .055 * (z - .7) + .0, z), r, .16, col) for z, r, col in ((3.2, .75, "gblue"), (5.6, .85, "star"), (7.9, .62, "gpink"), (9.8, .45, "star"))]
    return m
MK = dict(VolcanoBig=volcano, BasaltA=lambda: basalt("BasaltA", 5, BA), BasaltB=lambda: basalt("BasaltB", 6, BB), ObsidianShard=lambda: shards("ObsidianShard", 7, XO, "lava"), MagmaCrystal=lambda: shards("MagmaCrystal", 8, XL, "lava", .72), CharTreeA=lambda: chartree("CharTreeA", 9, False), CharTreeB=lambda: chartree("CharTreeB", 10, True), VolcanicLily=vflower, VolcanicGrass=vgrass, VolcanicSucculent=vsucc, VolcanicPool=vpool, VolcanicVent=vvent, VolcanicLamp=vbrazier, VolcanicArch=varch, VolcanicBridge=vbridge, VolcanicCave=vchamber, VolcanicRiver=lambda: river("VolcanicRiver", 7, 14, "lava", "Glow", "basalt"),
    SkyCloudA=lambda: cloudm("SkyCloudA", 1, [(0, 0, 1.9, 3.4), (3.6, -.4, 1.4, 2.6), (-3.6, -.2, 1.5, 2.7), (1.4, -1.8, .9, 2.2), (-1.8, 1.6, 1.2, 2.5), (6.2, .2, .7, 1.6), (-6.2, .2, .7, 1.7)]), SkyCloudB=lambda: cloudm("SkyCloudB", 2, [(0, 0, 1.2, 2.2), (2.2, -.3, .8, 1.6), (-2.1, -.1, .9, 1.6), (.5, -1.2, .5, 1.4)], alt="cloud"), SkyBankA=lambda: cbank("SkyBankA", 3), SkyBankB=lambda: cbank("SkyBankB", 8),
    SkyIsleA=isleA, SkyIsleB=isleB, SkyIsleC=isleC, SkyRainbow=rainbow, SkyTemple=skytemple, SkyArch=skyarch, SkyLamp=skylamp, SkyColumn=skycolumn, SkyTreePink=lambda: skytree("SkyTreePink", 1), SkyTreeMint=lambda: skytree("SkyTreeMint", 2, True), SkyCrystalA=lambda: skyxtal("SkyCrystalA", 3, xp("gpink")[2:] + (P["white"],) if 0 else (P["lilac_lo"], P["pink"], P["pink_hi"], P["white"]), 1.0), SkyCrystalB=lambda: skyxtal("SkyCrystalB", 4, (P["blue_lo"], P["blue"], P["blue_hi"], P["white"]), .6),
    SkyFlowers=skyflowers, SkyGrass=skygrass, SkyBush=skybush, SkyBridge=skybridge, SkyMoon=moonbig, SkyRiver=lambda: river("SkyRiver", 9, 13, "water", bank="marble"),
    GalaxyPlanetA=lambda: gplanet("GalaxyPlanetA", PA, "star"), GalaxyPlanetB=lambda: gplanet("GalaxyPlanetB", PB_, None, 9, 6, 1), GalaxyPlanetC=lambda: gplanet("GalaxyPlanetC", PC, "gpink", 10, 0, 2), GalaxyMoon=lambda: gplanet("GalaxyMoon", ("lilac_lo", "lilac", "lilac_hi", "cream", "lilac_hi"), None, 6, 8, 3), GalaxyAsteroidA=lambda: asteroid("GalaxyAsteroidA", 5, [(0, 0, 0, 3.4), (5.2, 1, -1.2, 1.4), (-4.8, -.6, 1.4, 1.1)]), GalaxyAsteroidB=lambda: asteroid("GalaxyAsteroidB", 15, [(0, 0, 0, 2.0), (3.0, -.6, 1.2, .9), (-2.7, .8, -.8, 1.0)], "gblue"),
    GalaxyPortal=gportal, GalaxyTreeA=lambda: startree("GalaxyTreeA", 7, ("gpink", "gviol", "gviol")), GalaxyTreeB=lambda: startree("GalaxyTreeB", 8, ("gblue", "gviol", "gblue"), 11.5), GalaxyCrystalA=lambda: gcrystal("GalaxyCrystalA", 9, xp("gpink"), 1.05), GalaxyCrystalB=lambda: gcrystal("GalaxyCrystalB", 10, xp("gblue"), .62), GalaxyFlowers=gflowers, GalaxyGrass=ggrass, GalaxyLamp=glamp, GalaxyArch=garch, GalaxyOrrery=gorrery, GalaxySpiral=gdisc, GalaxyMeteor=meteor, GalaxyConstellation=gconst, GalaxyBridge=gbridge, GalaxyObelisk=gobelisk, GalaxyRiver=lambda: river("GalaxyRiver", 11, 13, "gviol", "Glow", "grock"))
main(os.environ.get("SHEET", "zone_e"), MK, px=330, cols=6, views=((-28, 22),))
