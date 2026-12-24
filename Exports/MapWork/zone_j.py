# Wonders for the older zones 1 (owner request 2026-12-23): Cat Meadow and Sunny Desert. Placed by ServerStorage.ZoneWonders.
# Run: blender -b -t 3 --factory-startup -P zone_j.py -- [Names] --sheet
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "wild.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "wild.py", "exec"))
def pal(**k):
    for n, v in k.items(): a, b, d = v.split(); P[n], P[n + "_hi"], P[n + "_lo"] = hx(a), hx(b), hx(d)
pal(hay="F2C65A FFEBA0 C88A3C", straw="E8B24A FFE08A B0762E", honey="FFB52E FFE48A D87A1C", hive="F6CF7A FFEDB8 C8924A", plank="C08A58 E8BC86 7E5238", yarnp="FF8FB8 FFC8DC D8588E", yarnb="78B8F2 BEE2FF 3E78C8", yarnt="58CDB0 B4F2DC 2A8E86", rust="D8684A FFA880 9C3C34",
    sand="F0CE94 FFEBC2 CE9A64", dune="F6D8A2 FFF0CC E0AC72", sstone="E2B27C FFDDAE A8704E", sdark="A8684C D89A70 6E3E38", tealt="2FA8A6 86E6D8 176A78", lapis="3C6ED8 86B4FF 24409A", goldx="FFC73C FFF0A0 D8861E", rug1="D8415A FF8E8E 9A2444", rug2="6A4AB8 A88AF0 40287C", canvas="FFF0D8 FFFFFF E0BE98", ink="3A3450 6E668C 221E34", leafg="58B84E A3E063 2F7F4C")
def stripes(m, W, D, H, at, c1, c2, n=8, over=.6, y=0):
    """a ridge tent roof with coloured stripes"""
    x0, y0, z0 = at; w = W / 2 + over
    for s in (-1, 1):
        for i in range(n):
            a, b = -D / 2 + D * i / n, -D / 2 + D * (i + 1) / n; k = c1 if i % 2 else c2; v = [(x0 + s * w, y0 + a, z0), (x0 + s * w, y0 + b, z0), (x0 + s * w * .45, y0 + b, z0 + H * .46), (x0 + s * w * .45, y0 + a, z0 + H * .46), (x0, y0 + b, z0 + H), (x0, y0 + a, z0 + H)]
            f = [[0, 1, 2, 3], [3, 2, 4, 5]]; f = f if s > 0 else [q[::-1] for q in f]; cs = [P[k + "_lo"], P[k + "_lo"], P[k], P[k], P[k + "_hi"], P[k + "_hi"]]; raw(m, v, f, cs); raw(m, [(p[0] - s * .12, p[1], p[2] - .15) for p in v], [q[::-1] for q in f], [q * .72 for q in cs])
def pot(m, at, r, col="rust", h=1.0): m.lathe([(r * .55, 0), (r, r * .7 * h), (r * .9, r * 1.4 * h), (r * .55, r * 1.75 * h), (r * .7, r * 2.0 * h), (r * .5, r * 2.0 * h), (r * .4, r * 1.7 * h)], at, n=10, **KW(col))
def rug(m, at, w, d, col, trim, yaw=0):
    with moved(m, mat(at, (0, 0, yaw))): m.box((w, d, .16), (0, 0, 0), bevel=.05, **KW(col)); m.box((w * .82, d * .74, .06), (0, 0, .14), bevel=0, **KW(trim)); m.box((w * .66, d * .52, .06), (0, 0, .18), bevel=0, **KW(col)); pawp(m, min(w, d) * .16, (0, 0, .23), (0, 0, 0), .05, trim); [m.box((.14, .5, .1), (s * (w / 2 + .05) , -d / 2 + d * (i + .5) / 6, .02), (0, 0, PI / 2), bevel=0, **KW(trim)) for s in (-1, 1) for i in range(6)]
def cushion(m, at, r, col): m.ball((r, r, r * .42), (at[0], at[1], at[2] + r * .38), sub=2, **KW(col)); m.ball((r * .12, r * .12, r * .1), (at[0], at[1], at[2] + r * .78), sub=1, **KW("goldx"))
# ---- the meadow -------------------------------------------------------------------------------------------------------------------------
def mtree():
    """a big old oak with a cat house on its branch, a ladder, a swing and bunting"""
    m = Model("MeadowTreehouse", 701); B = ("bark_lo", "bark", "bark_hi"); limb(m, spl([(0, 1, -.7, 3.4), (.3, 1, 5, 2.5), (-.2, 1.3, 13, 2.1), (.4, 1.5, 21, 1.4), (0, 1.6, 27, .8)], 2), B, 9, end="point"); [fin(m, a, 2.6, h, 2.9, 1.3, "bark", cy=1) for a, h in ((-1.1, 5), (.5, 5.5), (1.9, 6), (3.3, 5), (4.5, 5.5))]
    limb(m, spl([(1.4, 1, 13.5, 1.3), (6.5, .6, 15.6, 1.0), (12.5, 0, 16.4, .7), (15, 0, 17.4, .4)], 2), B, 7, end="point"); [m.tube([(x, 0, 16.0), (x, -.2, 3.0)], .13, 4, "hive") for x in (9.2, 11.8)]; m.box((3.6, 1.4, .34), (10.5, -.2, 2.8), bevel=.1, **KW("yarnp"))
    m.lathe([(0, 0), (6.6, 0), (6.8, .25), (6.8, .7), (0, .8)], (0, .6, 10.0), n=14, smooth=False, **KW("plank")); [m.tube([(cos(a) * 2, 1 + sin(a) * 2, 5.8), (cos(a) * 5.6, .6 + sin(a) * 5.6, 10.1)], .36, 5, "bark") for a in (TAU * k / 6 + .3 for k in range(6))]
    m.box((7.4, 6.2, 5.4), (0, .8, 10.7), bevel=.35, taper=.95, wob=.05, **KW("canvas")); [m.box((.7, .7, 5.5), (x, y, 10.7), bevel=.12, **KW("plank")) for x in (-3.6, 3.6) for y in (-2.2, 3.8)]
    m.cyl(1.7, .4, (-1.4, -2.15, 13.0), FRONT, n=16, bevel=.1, **KW("yarnt")); m.cyl(1.35, .5, (-1.4, -2.15, 13.0), FRONT, n=16, bevel=0, **KW("ink")); glow(m); m.cyl(.95, .3, (1.9, -2.2, 13.6), FRONT, n=12, bevel=.05, col="star_hi", hi="star_hi", lo="star"); m.on("Main"); [m.box((.16, .4, 1.9), (1.9 + (0 if i else 0), -2.45, 12.65), (0, i * PI / 2, 0) if not i else (0, 0, 0), bevel=0, **KW("plank")) for i in (0,)]; m.box((2.0, .16, .16), (1.9, -2.5, 13.5), bevel=0, **KW("plank"))
    for i, (r, h) in enumerate(((6.3, 2.5), (5.0, 2.4), (3.4, 2.7))): wlathe(m, [(r, 0), (r * .98, .4), (r * .60, h)], (0, .8, 15.8 + i * 1.85), n=16, rad=lambda a, j: 1 + (.04 * sin(8 * a + i) if j < 2 else 0), cols=("rust_lo", "rust", "rust_hi"), smooth=False)
    [ear(m, (s * 2.7, -1.6, 18.4), 2.2, 2.6, 1.3, (-.1, s * .34, 0), "rust", inner="pink_hi") for s in (-1, 1)]
    for a in [TAU * k / 13 + .3 for k in range(13)]:
        if abs(((a + PI / 2 + PI) % TAU) - PI) > .42: m.box((.38, .38, 2.0), (cos(a) * 6.3, .6 + sin(a) * 6.3, 10.7), bevel=.08, **KW("plank"))
    m.tube([(cos(a) * 6.3, .6 + sin(a) * 6.3, 12.6) for a in np.linspace(-PI / 2 + .42, 1.5 * PI - .42, 21)], .19, 5, "canvas")
    for s in (-1, 1): m.tube([(s * .9, -9.2, -.4), (s * .8, -6.6, 11.4)], .22, 5, "plank")
    [m.box((2.0, .36, .32), (0, -9.05 + 2.4 * t, 10.4 * t + .3), bevel=.08, **KW("plank")) for t in np.linspace(.03, .97, 9)]
    m.on("Leaves"); crown(m, [((7.6, 2.2, 24), (6.4, 5.6, 3.2), "leafg"), ((-7.4, 2.8, 24.6), (6.6, 6, 3.4), "leafg"), ((0, 7.6, 24.4), (6.8, 5.4, 3.4), "leafg"), ((0, .8, 28.6), (8.0, 7.2, 4.2), "leafg"), ((13.6, .4, 19.4), (3.6, 3.2, 2.2), "leafg")], 330, 3.0, .62); return m
def hives():
    """three woven beehives on a bench, honey jars, a dripping dipper"""
    m = Model("MeadowHives", 702); m.box((12, 3.6, .5), (0, 0, 2.2), bevel=.14, wob=.04, **KW("plank")); [m.box((.7, 3.0, 2.3), (x, 0, -.05), bevel=.12, **KW("plank")) for x in (-4.8, 0, 4.8)]
    for x, k, c_ in ((-4.0, 1.0, "hive"), (0, 1.25, "honey"), (4.0, .95, "hive")):
        for i, (r, z) in enumerate(((1.62, 0), (1.72, .8), (1.6, 1.6), (1.28, 2.35), (.8, 3.0))): m.lathe([(r * .86, 0), (r, .22), (r, .6), (r * .86, .84)], (x, 0, 2.7 + z * k), n=14, **{**KW(c_), "col": mix(P[c_], P[c_ + "_hi"], .25 * (i % 2))})
        m.lathe([(.5, 0), (.3, .5), (0, .6)], (x, 0, 2.7 + 3.75 * k), n=8, **KW(c_)); m.ball((.52, .3, .52), (x, -1.45, 3.35), sub=1, **KW("ink")); [ear(m, (x + s * .8, -.2, 2.7 + 3.1 * k), .9, 1.0, .5, (0, s * .4, 0), c_, inner="pink_hi") for s in (-1, 1)]
    for i, (x, y, r) in enumerate(((-6.8, -1.6, .85), (-5.6, -2.6, .7), (6.9, -1.8, .9))): m.lathe([(r, 0), (r * 1.1, .3), (r * 1.1, r * 1.5), (r * .8, r * 1.9)], (x, y, 0), n=10, **KW("honey")); m.lathe([(r * .95, 0), (r * 1.0, .1), (r * .95, .45), (0, .5)], (x, y, r * 1.85), n=10, smooth=False, **KW("canvas")); m.box((r * 1.2, .1, r * .7), (x, y - r * 1.08, r * .5), bevel=.03, **KW("canvas"))
    m.on("Leaves"); [N.head(m, (x, y, z), (0, -.4, 1), .6, c_, 6) for x, y, z, c_ in ((-2.2, -2.4, 1.5, "petal_white"), (2.0, -2.6, 1.3, "blossom"), (3.6, -2.2, 1.7, "petal_violet"), (-7.8, .6, 1.4, "petal_blue"))]; blades(m, 18, 1.8, .4, 3.6, .7, (0, -2.2)); return m
def scarecrow():
    """a cat scarecrow between giant sunflowers and rows of vegetables"""
    m = Model("MeadowScarecrow", 703); [m.box((17, 2.6, .9), (0, y, -.3), bevel=.35, wob=.1, **KW("soil") if "soil_hi" in P else dict(col="soil", hi="wood_hi", lo="soil_lo")) for y in (-5, -1, 3)]
    m.box((.7, .7, 10.4), (0, 1, 0), bevel=.12, **KW("plank")); m.box((9, .6, .6), (0, 1, 7.4), bevel=.12, **KW("plank")); m.lathe([(2.4, 0), (2.0, 1.4), (1.5, 4.2), (.8, 4.6)], (0, 1, 3.9), n=12, **KW("yarnb")); [m.tube([(s * 1.0, 1, 7.7), (s * 4.0, 1, 7.7)], [.85, .75], 8, "rust") for s in (-1, 1)]; [[m.tube([(s * 4.0, 1, 7.7), (s * (4.9 + .2 * k), 1 + .4 * (k - 1), 7.7 + .5 * (k - 1))], [.16, .05], 4, "straw") for k in range(3)] for s in (-1, 1)]
    [m.box((.8, .1, .8), (x, -.95 + abs(x) * .12, z), (0, .2, 0), bevel=.03, **KW(k)) for x, z, k in ((-.8, 5.0, "honey"), (.9, 6.0, "yarnp"))]; catball(m, (0, .8, 10.0), 2.1, "hive", face="ink"); m.lathe([(3.4, 0), (3.3, .22), (1.6, .5), (1.4, 1.9), (0, 2.2)], (0, .9, 11.2), (.06, .12, 0), n=14, smooth=False, **KW("straw")); m.lathe([(1.66, 0), (1.62, .5)], (0, .9, 11.75), (.06, .12, 0), n=14, smooth=False, **KW("rust"))
    m.on("Leaves")
    for i, (x, y, h) in enumerate(((-7.4, 3.4, 11), (-4.6, 3.8, 8.6), (4.9, 3.6, 9.6), (7.6, 3.0, 12), (-7.8, -.8, 7.6), (7.6, -.8, 7.4))):
        limb(m, spl([(x, y, 0, .26), (x + .3, y, h * .6, .22), (x + .1, y - .5, h, .16)], 2), ("grass_lo", "grass", "grass_hi"), 5, end="point"); N.head(m, (x + .1, y - .9, h + .1), (0, -1, .25), 1.9, "petal_yellow", 13, mid="bark", w=1.0, point=.8); [N.bigleaf(m, (x + .2, y, h * t), (s, -.3, .3), 2.0, 1.1) for t, s in ((.35, -1), (.5, 1))]
    for i in range(7): x = -6.6 + i * 2.2; [m.ball((.62, .62, .5), (x, -5, .9), sub=1, col="vine", hi="vine_hi", lo="leaf_lo"), blades(m, 5, 1.0, .5, .3, .6, (x, -5))] if i % 2 else [m.lathe([(.05, -.2), (.5, .5), (.35, .9), (0, 1.0)], (x, -5, .3), n=7, **KW("torange")), blades(m, 6, 1.4, .25, .15, .5, (x, -5))]
    for i in range(4): x = -4.8 + i * 3.2; m.ball((1.1, 1.1, .85), (x, -1.3, 1.1), sub=2, **KW("torange")); m.tube([(x, -1.3, 1.8), (x + .2, -1.4, 2.4)], .14, 4, "leaf_lo")
    return m
def haycart():
    """a cart full of hay, bales and a pitchfork"""
    m = Model("MeadowHayCart", 704); m.box((8, 4.6, .4), (0, 0, 2.3), bevel=.1, **KW("plank"))
    for s in (-1, 1): [m.box((8.2, .3, .7), (0, s * 2.35, 2.7 + k * .85), (-s * .12, 0, 0), bevel=.08, **KW("plank")) for k in range(2)]; m.lathe([(1.7, -.2), (2.0, -.2), (2.0, .2), (1.7, .2)], (.4, s * 2.95, 2.0), FRONT, 16, smooth=False, **KW("bark")); [m.box((.26, .2, 3.4), (.4, s * 2.95, 2.0 - 1.7), bevel=.04, **KW("bark")) if k == 0 else m.box((3.4, .2, .26), (.4, s * 2.95, 1.87), bevel=.04, **KW("bark")) for k in range(2)]; m.ball((.45, .35, .45), (.4, s * 3.1, 2.0), sub=1, **KW("honey")); m.tube([(4, s * 1.5, 2.5), (9, s * .8, 1.2)], .2, 5, "plank")
    crown(m, [((-.4, 0, 4.4), (4.0, 2.4, 2.0), "hay"), ((1.4, .2, 5.4), (2.4, 1.9, 1.5), "hay")], 150, 1.3)
    for x, y, z, a in ((-7.6, 1.0, 0, .2), (-7.4, -3.4, 0, -.3), (-7.6, -1.0, 2.6, .1)): m.box((4.2, 2.8, 2.6), (x, y, z), (0, 0, a), bevel=.32, wob=.08, **KW("hay")); [m.box((.24, 2.92, 2.72), (x + cos(a) * d, y + sin(a) * d, z - .05), (0, 0, a), bevel=.03, **KW("rust")) for d in (-1.1, 1.1)]
    m.tube([(5.6, 2.8, -.3), (4.6, 2.9, 7.4)], .16, 5, "plank"); [m.tube([(4.6 + d * .1, 2.9, 7.3), (4.55 + d, 2.9, 7.9), (4.45 + d, 2.9, 9.2)], .09, 4, "iron") for d in (-.6, 0, .6)]; return m
def teaparty():
    """a ring of toadstools with a tea table for cats"""
    m = Model("MeadowTeaParty", 705); m.lathe([(2.9, -.3), (2.6, .3), (2.3, 1.6), (2.7, 2.0), (2.7, 2.35), (0, 2.4)], n=14, smooth=False, **KW("bark")); m.lathe([(2.3, 0), (0, .05)], (0, 0, 2.38), n=14, smooth=False, col="wood_hi", hi="cream", lo="wood"); m.lathe([(.5, 0), (.95, .5), (.9, 1.1), (.45, 1.5), (0, 1.6)], (0, .2, 2.4), n=12, **KW("yarnt")); m.tube([(.8, .2, 3.0), (1.4, .2, 3.3), (1.6, .2, 3.8)], [.2, .16, .12], 6, "yarnt"); m.ball(.18, (0, .2, 4.1), sub=1, **KW("goldx")); [ear(m, (s * .45, .2, 3.75), .5, .6, .3, (0, s * .4, 0), "yarnt", inner="pink_hi") for s in (-1, 1)]
    for i, a in enumerate((.5, 2.2, 3.9, 5.4)): x, y = 1.7 * cos(a), 1.7 * sin(a); m.lathe([(.55, 0), (.6, .1), (0, .12)], (x, y, 2.42), n=10, **KW("canvas")); m.lathe([(.22, 0), (.36, .4), (.3, .4), (0, .3)], (x, y, 2.52), n=8, **KW(("yarnp", "yarnb", "honey", "yarnp")[i]))
    for i in range(7): a = TAU * i / 7 + .25; R = 6.4 + (i % 2) * .8; h = (3.0, 5.2, 2.4, 6.6, 3.4, 4.4, 2.2)[i]; mushroom(m, (R * cos(a), R * sin(a), -.1), h, h * .42 + .5, ("tred", "mpink", "torange")[i % 3], (.2, .1), (.05 * cos(a), .05 * sin(a)), 14, None, 7, seed=i * 1.3); m.on("Main")
    [m.lathe([(1.1, -.2), (.9, .9), (1.35, 1.1), (1.2, 1.6), (0, 1.8)], (4.2 * cos(a), 4.2 * sin(a), 0), n=11, **KW(c_)) for a, c_ in ((.5, "yarnp"), (2.4, "yarnb"), (4.2, "yarnt"), (5.5, "honey"))]
    m.on("Leaves"); [N.head(m, (x, y, .9), (0, -.3, 1), .5, c_, 6) for x, y, c_ in ((8.4, 1, "petal_white"), (-8.2, -2, "blossom"), (2, -8.4, "petal_blue"), (-3, 8.2, "petal_violet"), (5, 7, "petal_white"))]; [blades(m, 7, 1.6, .4, .8, .7, (8 * cos(a), 8 * sin(a))) for a in (.1, 1.2, 2.6, 3.8, 5.0)]; return m
def yarnhill():
    """huge balls of yarn with knitting needles and a half-knitted scarf"""
    m = Model("MeadowYarn", 706)
    for (x, y, r, c_, t) in ((0, 1, 4.6, "yarnp", .3), (6.2, -.6, 3.0, "yarnb", 1.1), (-5.4, -1.6, 2.5, "yarnt", 2.2)):
        m.ball((r, r, r), (x, y, r - .3), sub=3, **KW(c_)); M = mat((x, y, r - .3), (t, .5 * t, 0))
        for g, (ax, n) in enumerate((((0, 0, 0), 5), ((PI / 2, .3, 0), 5), ((.9, PI / 2, .4), 4))):
            for k in range(n): d = (k - (n - 1) / 2) / n * 1.25; q = math.sqrt(1 - d * d); m.tube([tuple(M @ (Matrix.Rotation(ax[0], 4, "X") @ Matrix.Rotation(ax[1], 4, "Y") @ V((r * 1.0 * q * cos(a), r * 1.0 * q * sin(a), r * d)))) for a in np.linspace(0, TAU, 19)], r * .065, 4, c_, hi=c_ + "_hi", lo=c_)
    for a, b, c_ in (((-3.0, 2.8, 1), (4.6, -1.8, 13.4), "honey"), ((3.6, 3.0, 1), (-4.4, .4, 13.0), "plank")): m.tube([a, b], [.42, .36], 8, c_); m.ball((.95, .95, .95), b, sub=2, **KW("tred"))
    n = 16; vs, cs = [], []
    for i in range(n + 1): t = i / n; z = max(.18, 5.0 * (1 - t * 2.4)) + .10 * sin(i * 1.7); y = -3.6 - 6 * t; x = 1.2 + 1.6 * sin(t * 4); vs += [(x - 1.7, y, z), (x + 1.7, y, z)]; k = "yarnp" if (i // 2) % 2 else "canvas"; cs += [P[k], P[k + "_hi"]]
    raw(m, vs, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n)], cs); raw(m, [(x, y, z - .16) for x, y, z in vs], [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(n)], [k * .7 for k in cs]); m.tube(spl([(6.2, -3, .5, 0), (8, -6, .15, 0), (4.8, -8.4, .15, 0), (1.5, -7.2, .15, 0), (-3, -9, .15, 0), (-6.4, -7.0, .15, 0)], 4) if False else [(6.4, -3.2, .7), (7.8, -5.2, .15), (6.6, -7.8, .15), (3.8, -8.2, .15), (-2.0, -8.8, .15), (-5.0, -7.4, .15), (-6.6, -8.6, .15)], .2, 5, "yarnb"); return m
def well():
    """a wishing well with a shingle roof and a bucket"""
    m = Model("MeadowWell", 707); ringstones(m, 2.3, 3.4, -.3, 2.6, 12, col="stone", hi="stone_hi", lo="stone_lo"); m.lathe([(2.35, 0), (0, .02)], (0, 0, 1.5), n=16, smooth=False, col="water_lo", hi="water", lo="water_lo"); [m.box((.6, .6, 8.2), (s * 2.9, 0, 0), bevel=.12, **KW("plank")) for s in (-1, 1)]; m.tube([(-3.2, 0, 6.2), (3.7, 0, 6.2)], .3, 7, "plank"); m.tube([(3.7, 0, 6.2), (3.7, -1.2, 6.2), (4.5, -1.2, 6.2)], .16, 5, "iron"); m.tube([(.2, 0, 6.2), (.2, 0, 3.6)], .1, 4, "hive"); m.lathe([(.7, 0), (.95, 1.3), (.8, 1.3), (.6, .5), (0, .4)], (.2, 0, 2.3), n=10, smooth=False, **KW("yarnb"))
    stripes(m, 6.4, 7.0, 3.2, (0, 0, 7.6), "rust", "rust", 5); [m.slab([(-3.4, 0), (3.4, 0), (0, 3.2)], .3, (0, y, 7.6), FRONT, bevel=.06, **KW("canvas")) for y in (-2.6, 2.9)]; pawp(m, .9, (0, -3.0, 8.6), FRONT, .14, "rust"); [ear(m, (s * 1.5, 0, 9.4), 1.5, 1.7, 1.0, (0, s * .5, 0), "rust", inner="pink_hi") for s in (-1, 1)]; m.on("Leaves"); [N.head(m, (x, -3.6, 1 + .3 * (i % 2)), (0, -.6, 1), .55, c_, 6) for i, (x, c_) in enumerate(((-2.6, "blossom"), (-1.2, "petal_white"), (.6, "petal_violet"), (2.4, "blossom")))]; blades(m, 14, 1.6, .4, 2.8, .7, (0, -3.4)); return m
def bunting():
    """fair flags across the path on two striped poles (52 wide along X)"""
    m = Model("MeadowBunting", 708)
    for s in (-1, 1): [m.lathe([(.55, 0), (.55, 2.02)], (s * 26, 0, -.4 + 2 * i), n=9, smooth=False, **KW("canvas" if i % 2 else "yarnp")) for i in range(8)]; m.lathe([(1.3, -.3), (1.1, .5), (.6, .8)], (s * 26, 0, 0), n=9, **KW("stone") if "stone_lo" in P else {}); m.ball((1.05, 1.0, 1.0), (s * 26, 0, 16.4), sub=2, **KW("honey")); [ear(m, (s * 26 + d * .6, 0, 17.1), .8, 1.0, .5, (0, d * .3, 0), "honey", inner="pink_hi") for d in (-1, 1)]
    for y, sag, z0 in ((0, 3.6, 15.4),):
        at = lambda t: (-26 + 52 * t, y, z0 - sag * 4 * t * (1 - t)); m.tube([at(i / 20) for i in range(21)], .11, 4, "canvas"); C = ("yarnp", "honey", "yarnb", "yarnt")
        for i in range(17):
            x, yy, z = at((i + .5) / 17); k = C[i % 4]; v = [(x - 1.15, yy, z), (x + 1.15, yy, z), (x, yy + .25, z - 2.5)]; cs = [P[k + "_hi"], P[k + "_hi"], P[k]]; raw(m, v, [[0, 2, 1]], cs); raw(m, [(a, b + .05, c_) for a, b, c_ in v], [[0, 1, 2]], cs)
    return m
# ---- the desert -------------------------------------------------------------------------------------------------------------------------
def sphinx():
    """a huge cat sphinx, half sunk into the sand"""
    m = Model("DesertSphinx", 711); S = KW("sstone")
    for i, (w, h, z) in enumerate(((13, 3.4, -1), (12.4, 3.2, 2.5), (11.4, 3.0, 5.8))): m.box((w, 25 - i * 1.6, h), (0, 9, z), bevel=.5, wob=.12, **S)
    m.ball((6.2, 6.0, 6.2), (0, 19, 5.6), sub=2, **S)
    for s in (-1, 1):
        m.box((4.2, 17, 3.6), (s * 4.8, -9, -1), bevel=.7, wob=.1, **S); m.ball((2.5, 2.6, 2.1), (s * 4.8, -17.4, .9), sub=2, **S); [m.box((.3, 1.6, 1.2), (s * 4.8 + d, -19.0, .5), bevel=.08, **KW("sdark")) for d in (-.8, .8)]; m.box((4.5, 1.2, 3.75), (s * 4.8, -8, -1), bevel=.15, **KW("goldx")); m.box((4.5, 1.0, 3.72), (s * 4.8, -5.4, -1), bevel=.15, **KW("tealt")); m.box((4.4, 8, 7), (s * 5.6, 13, -1), bevel=.8, taper=.85, **S)
    m.box((10, 7, 8.5), (0, -1.2, 4.4), bevel=.8, taper=.86, **S); [m.lathe([(5.6 - i * .28, 0), (5.9 - i * .28, .3), (5.6 - i * .28, .85)], (0, -1.4, 7.6 + i * .9), n=16, smooth=False, sy=.8, **KW(("goldx", "lapis", "goldx", "tealt")[i])) for i in range(4)]
    # head-cloth: striped wings beside the face
    for s in (-1, 1):
        for i in range(8): z = 21.4 - i * 1.55; w = 2.0 + 2.2 * sin(PI * min(1, .18 + i * .105)); m.box((w + 1.8, 4.6 - i * .2, 1.5), (s * (4.4 + w * .32), -.6, z - .8), (0, s * .08, 0), bevel=.2, **KW("lapis" if i % 2 else "goldx"))
    m.ball((6.4, 5.6, 6.2), (0, -1.6, 16.6), sub=3, **S); m.lathe([(6.2, 0), (6.35, .5), (6.0, 1.6), (3.6, 3.2), (0, 3.8)], (0, -.9, 19.6), n=18, sy=.9, **KW("goldx")); m.lathe([(6.5, 0), (6.7, .5), (6.5, 1.1)], (0, -.9, 19.2), n=18, smooth=False, sy=.9, **KW("lapis")); [ear(m, (s * 3.9, -.6, 21.4), 4.0, 4.8, 2.2, (0, s * .34, 0), "sstone", inner="tealt") for s in (-1, 1)]
    m.ball((3.0, 1.6, 2.0), (0, -6.6, 14.8), sub=2, col="sstone_hi", hi="sstone_hi", lo="sstone"); m.ball((.8, .5, .55), (0, -8.1, 15.8), sub=1, **KW("sdark")); [m.tube([(0, -8.15, 15.3), (s * .8, -8.0, 14.6), (s * 1.8, -7.6, 15.0)], .16, 5, "sdark") for s in (-1, 1)]
    for s in (-1, 1): m.ball((1.35, .5, 1.05), (s * 2.7, -6.55, 17.3), (0, 0, s * .32), sub=2, col="canvas", hi="canvas_hi", lo="canvas"); m.ball((.55, .3, .95), (s * 2.65, -7.0, 17.3), sub=1, **KW("tealt")); m.tube([(s * 1.3, -7.0, 17.0), (s * 2.6, -7.05, 18.35), (s * 4.3, -5.9, 17.7), (s * 5.4, -4.6, 16.7)], .2, 5, "ink")
    m.lathe([(.5, 0), (1.0, 1.0), (.7, 2.4), (0, 3.0)], (0, -5.9, 20.4), (.35, 0, 0), n=8, **KW("goldx")); glow(m); m.ball((.55, .3, .7), (0, -7.0, 21.6), sub=1, col="cyanx", hi="cyanx_hi", lo="cyanx"); m.on("Main")
    [m.ball((rx, ry, rz_), p, sub=2, **KW("dune")) for p, rx, ry, rz_ in (((-9, 4, -1.2), 7, 13, 3.4), ((9.5, 9, -1.2), 7, 14, 4.2), ((0, 24, -1.2), 13, 7, 5.4), ((0, -10, -1.0), 3.4, 9, 1.7), ((8.8, -13, -1.1), 4.4, 6, 2.0))]; return m
def camp():
    """a nomad camp: a striped tent, rugs, cushions, a kettle over the fire, a string of lamps"""
    m = Model("DesertCamp", 712)
    for x in (-5.6, 5.6): [m.tube([(x, y, -.3), (x, y, 6.2)], .28, 6, "plank") for y in (-4.5, 5)]; 
    [m.tube([(0, y, 0), (0, y, 11.2)], .32, 6, "plank") for y in (-4.7, 5)]; stripes(m, 12.6, 11.4, 5.2, (0, .2, 5.8), "rug1", "canvas", 9)
    m.box((11.4, .25, 6.4), (0, 5.2, 0), bevel=.05, **KW("canvas")); [m.box((.2, 9.6, 5.4), (s * 5.7, .4, .3), bevel=.04, **KW("canvas" if s > 0 else "rug1")) for s in (-1, 1)]; [m.slab([(-.72, 0), (.72, 0), (0, -1.3)], .12, (s * 6.95, -4.8 + i * 1.44, 5.8), (PI / 2, 0, PI / 2), bevel=.02, **KW("goldx" if i % 2 else "tealt")) for s in (-1, 1) for i in range(8)]
    [ear(m, (s * 2.3, -5.2, 9.2), 2.4, 2.6, .8, (0, s * .44, 0), "rug1", inner="canvas") for s in (-1, 1)]; rug(m, (0, 0, .05), 9.6, 8, "rug2", "goldx"); rug(m, (-1.5, -9.6, .05), 7, 5, "tealt", "canvas", .25)
    for p, r, c_ in (((-3.6, 2.6, .2), 1.5, "rug1"), ((-1, 3.4, .2), 1.4, "tealt"), ((1.8, 3.2, .2), 1.6, "goldx"), ((3.9, 1.2, .2), 1.3, "yarnp"), ((-4.0, -9.8, .2), 1.2, "rug1")): cushion(m, p, r, c_)
    m.lathe([(1.7, 0), (1.8, .3), (1.8, .55), (0, .6)], (.4, .2, .9), n=14, smooth=False, **KW("goldx")); [m.box((.3, .3, .9), (.4 + 1.1 * cos(a), .2 + 1.1 * sin(a), .1), bevel=.05, **KW("plank")) for a in (.5, 2.1, 3.7, 5.2)]; m.lathe([(.3, 0), (.7, .4), (.55, .9), (.2, 1.1), (.24, 1.6), (0, 1.8)], (.2, .3, 1.5), n=9, **KW("honey")); m.tube([(.7, .3, 2.0), (1.2, .3, 2.2), (1.3, .3, 2.8)], [.14, .1, .07], 5, "honey"); [m.lathe([(.16, 0), (.24, .4), (0, .3)], (x, y, 1.5), n=7, **KW("tealt")) for x, y in ((1.2, -.5), (-.6, -.6))]
    fx, fy = 7.4, -9.4; [m.rock((1.3, 1.1, .9), (fx + 1.9 * cos(a), fy + 1.9 * sin(a), -.2), (0, 0, a), col="sstone", cuts=2, seed=int(a * 9)) for a in (TAU * i / 8 for i in range(8))]; [m.tube([(fx + 1.3 * cos(a), fy + 1.3 * sin(a), .1), (fx - .2 * cos(a), fy - .2 * sin(a), 1.0)], .24, 5, "bark") for a in (.3, 1.6, 2.9, 4.1, 5.3)]; glow(m); m.lathe([(.75, 0), (.95, .5), (.5, 1.4), (0, 2.6)], (fx, fy, .4), n=7, smooth=False, col="lava", hi="lava_hi", lo="lava"); m.on("Main")
    [m.tube([(fx + 2.6 * cos(a), fy + 2.6 * sin(a), -.2), (fx, fy, 6.0)], .16, 5, "plank") for a in (.5, 2.6, 4.7)]; m.tube([(fx, fy, 5.8), (fx, fy, 4.6)], .07, 4, "iron"); m.lathe([(.4, 0), (.95, .4), (.9, 1.1), (.4, 1.5), (0, 1.6)], (fx, fy, 3.0), n=10, **KW("iron"))
    pot(m, (-7.6, -5.8, -.05), 1.1); pot(m, (-8.6, -3.4, -.05), .8, "tealt"); m.box((2.6, 1.8, 1.7), (6.9, -2.6, 0), (0, 0, .2), bevel=.12, **KW("plank")); return m
def bazaar():
    """a market stall with rugs, fruit, lamps and jars"""
    m = Model("DesertBazaar", 713); [m.tube([(x, y, -.3), (x, y, 9 if y > 0 else 7.2)], .3, 6, "plank") for x in (-6, 6) for y in (-2.6, 3.4)]; m.box((11.4, 2.6, .4), (0, -1.6, 3.2), bevel=.1, **KW("plank")); m.box((11.6, .3, 3.0), (0, -2.75, .4), bevel=.05, **KW("rug2")); [m.slab([(-.72, 0), (.72, 0), (0, -1.2)], .12, (-5 + i * 1.43, -2.95, 3.4), FRONT, bevel=.02, **KW("goldx" if i % 2 else "rug1")) for i in range(8)]
    n = 9; W = 14; vs, cs, fs = [], [], []
    for i in range(n):
        a, b = -W / 2 + W * i / n, -W / 2 + W * (i + 1) / n; k = "tealt" if i % 2 else "canvas"; q = len(vs); vs += [(a, 4.4, 9.4), (b, 4.4, 9.4), (b, 0, 8.9), (a, 0, 8.9), (b, -4.4, 7.2), (a, -4.4, 7.2), (b, -4.6, 6.1), ((a + b) / 2, -4.65, 5.6), (a, -4.6, 6.1)]; cs += [P[k]] * 2 + [P[k + "_hi"]] * 2 + [P[k]] * 2 + [P[k + "_lo"]] * 3; fs += [[q + 3, q + 2, q + 1, q], [q + 5, q + 4, q + 2, q + 3], [q + 8, q + 7, q + 6, q + 4, q + 5]]
    raw(m, vs, fs, cs); raw(m, [(x, y + .1, z - .14) for x, y, z in vs], [f[::-1] for f in fs], [k * .7 for k in cs])
    for i, (x, c_) in enumerate(((-4.6, "torange"), (-2.2, "tred"), (.2, "jlime"))): m.box((2.1, 1.9, .7), (x, -1.6, 3.6), bevel=.08, **KW("hive")); [m.ball((.42, .42, .42), (x - .6 + .6 * (j % 3), -2.1 + .5 * (j // 3), 4.45 + (.3 if j == 4 else 0)), sub=1, **KW(c_)) for j in range(9)]
    for x, c_, h in ((2.6, "goldx", 1), (4.0, "tealt", 1.2), (5.0, "rug1", .8)): pot(m, (x, -1.5, 3.6), .55, c_, h)
    for x, z, c_ in ((-4.4, 6.6, "star"), (0, 6.9, "tpink"), (4.4, 6.6, "cyanx")): m.tube([(x, -2.6, 7.9), (x, -2.6, z + .6)], .06, 4, "iron"); m.lathe([(.3, 0), (.42, .25)], (x, -2.6, z + .45), n=8, smooth=False, **KW("goldx")); glow(m); m.ball((.58, .58, .7), (x, -2.6, z - .1), sub=1, col=c_, hi=c_ + "_hi", lo=c_); m.on("Main"); m.lathe([(.3, 0), (0, -.5)], (x, -2.6, z - .7), n=6, smooth=False, **KW("goldx"))
    for i, (x, c_) in enumerate(((8.0, "rug1"), (9.3, "tealt"), (8.6, "rug2"))): m.tube([(x, -1.4 + i * .5, 0), (x + .3, -.8 + i * .5, 6.0 - i * .6)], .72, 9, c_); m.lathe([(.74, 0), (.78, .2), (.74, .4)], (x + .28, -.85 + i * .5, 5.2 - i * .6), n=9, smooth=False, **KW("goldx"))
    m.box((12, .25, 6.6), (0, 3.3, 1), bevel=.05, **KW("rug1")); pawp(m, 1.9, (0, 3.1, 3.4), FRONT, .12, "goldx"); pot(m, (-8.2, -1.6, -.05), 1.35, "rust"); pot(m, (-8.0, 1.8, -.05), 1.0, "lapis"); return m
def tomb():
    """a rock-cut tomb: two seated cats, painted columns, a glowing doorway"""
    m = Model("DesertTomb", 714); S = KW("sstone"); m.box((30, 9, 1.4), (0, 4, -.5), bevel=.3, wob=.1, **S)
    for i, (w, z, h) in enumerate(((28, .8, 6.4), (26, 7.1, 6.0), (24, 13.0, 4.0))):
        for s in (-1, 1): m.box((w / 2 - 3.6, 7 - i * .3, h), (s * (w / 4 + 1.8), 5.6, z), bevel=.35, wob=.1, **S)
    m.box((26, 8, 3.2), (0, 5.2, 16.8), bevel=.4, **S); m.box((28, 9, 1.4), (0, 5.0, 19.8), bevel=.35, **KW("goldx")); m.box((9, 6, 4.6), (0, 6.6, 12.4), bevel=.2, **S); m.box((8.4, .6, 12), (0, 8.6, .8), bevel=0, col="ink_lo", hi="ink", lo="ink_lo")
    # winged sun with a paw over the door
    m.cyl(1.9, .7, (0, 1.4, 18.4), FRONT, n=18, bevel=.2, **KW("rug1")); pawp(m, 1.05, (0, .7, 18.3), FRONT, .14, "goldx"); [[m.slab([(0, 0), (6.6 - 1.2 * i, .35), (6.0 - 1.2 * i, -.5), (0, -.7)], .35, (s * 1.8, 1.4, 19.1 - .75 * i), (PI / 2, 0, 0) if s > 0 else (PI / 2, 0, PI), bevel=.05, **KW(("goldx", "tealt", "lapis")[i])) for i in range(3)] for s in (-1, 1)]
    for x in (-12.6, -4.9, 4.9, 12.6): wlathe(m, [(1.6, 0), (1.7, .5), (1.25, .9), (1.1, 6.5), (1.25, 11.6), (1.9, 13.0), (1.9, 13.6), (0, 13.7)], (x, .6, .8), n=12, cols=("sstone_lo", "sstone", "sstone_hi"), smooth=False); [m.lathe([(1.3, 0), (1.42, .3), (1.3, .6)], (x, .6, z), n=12, smooth=False, **KW(c_)) for z, c_ in ((2.6, "lapis"), (3.4, "goldx"), (11.2, "goldx"), (10.4, "tealt"))]
    glow(m); [m.box((.35, .3, 10.6), (s * 3.75, 1.9, .9), bevel=0, col="cyanx", hi="cyanx_hi", lo="cyanx") for s in (-1, 1)]; m.box((7.8, .3, .35), (0, 1.9, 11.4), bevel=0, col="cyanx_hi", hi="cyanx_hi", lo="cyanx"); [pawp(m, .62, (s * 8.7, 1.75, z), FRONT, .12, "cyanx") for s in (-1, 1) for z in (10.6, 15)]; [m.ball((.42, .15, .2), (s * 8.7 + d, 1.9, z), sub=1, col="cyanx", hi="cyanx", lo="cyanx") for s in (-1, 1) for z in (9.2,) for d in (-.8, .8)]; m.on("Main")
    for s in (-1, 1):   # seated guardians
        x = s * 8.7; m.box((5.0, 4.8, 1.6), (x, -1.6, .5), bevel=.2, **KW("sdark")); m.ball((2.0, 1.9, 2.5), (x, -1.0, 3.9), sub=2, **S); m.ball((1.6, 1.5, 1.5), (x, -1.6, 7.0), sub=2, **S); [ear(m, (x + d * .85, -1.5, 7.9), 1.1, 1.5, .7, (0, d * .25, 0), "sstone", inner="tealt") for d in (-1, 1)]; [m.tube([(x + d * .75, -2.6, 4.6), (x + d * .75, -3.0, 2.0)], [.55, .5], 7, "sstone") for d in (-1, 1)]; [m.ball((.6, .85, .45), (x + d * .75, -3.3, 2.4), sub=1, **S) for d in (-1, 1)]; m.lathe([(1.35, 0), (1.55, .3), (1.35, .7)], (x, -1.4, 5.5), n=12, smooth=False, **KW("goldx")); glow(m); [m.ball((.26, .14, .22), (x + d * .6, -3.0, 7.2), sub=1, col="cyanx", hi="cyanx_hi", lo="cyanx") for d in (-1, 1)]; m.on("Main"); m.ball((.24, .16, .16), (x, -3.1, 6.7), sub=1, **KW("sdark"))
    [m.ball((rx, ry, 2.2), (x, y, -.8), sub=2, **KW("dune")) for x, y, rx, ry in ((-14, -1, 5, 4), (13.5, 0, 6, 4.6), (3.0, -2.6, 3.4, 2.2))]; return m
def dunes(name, seed, spec):
    """soft dunes with wind ripples"""
    m = Model(name, seed)
    for x, y, L, W, H, a in spec:
        nx, ny = 14, 9; vs, cs, fs = [], [], []
        for i in range(nx + 1):
            for j in range(ny + 1): u, v = i / nx * 2 - 1, j / ny * 2 - 1; e = max(0, 1 - u * u); f = max(0, 1 - abs(v + .25) ** 1.6 / (1.25 if v > -.25 else .75) ** 1.6); z = H * e ** 1.3 * f + (.10 * sin(j * 2.9 + u * 3) * e * f * (1 if v > -.25 else 0)); q = V((u * L, (v + .28 * u * u) * W, z - .12)); q.rotate(Euler((0, 0, a))); vs.append((x + q.x, y + q.y, q.z)); cs.append(mix(mix(P["dune_lo"], P["dune"], min(1, z / H * 1.6 + .5)), P["dune_hi"], (.75 if v > -.25 else .0) * min(1, z / H + .15) * (.6 + .4 * (j % 2))))
        fs = [[i * (ny + 1) + j, (i + 1) * (ny + 1) + j, (i + 1) * (ny + 1) + j + 1, i * (ny + 1) + j + 1] for i in range(nx) for j in range(ny)]; raw(m, vs, fs, cs)
    return m
def colossus():
    """what is left of a giant cat statue: a fallen head, a paw and a broken column"""
    m = Model("DesertColossus", 717); S = KW("sstone")
    with moved(m, mat((0, 1, 3.4), (.12, .42, .25))):
        m.ball((6.0, 5.2, 5.4), (0, 0, 0), sub=3, **S); [ear(m, (s * 3.6, .2, 4.0), 3.6, 4.2 if s > 0 else 2.0, 1.8, (0, s * .34, 0), "sstone", inner="rust") for s in (-1, 1)]; m.ball((2.6, 1.4, 1.8), (0, -4.6, -1.4), sub=2, col="sstone_hi", hi="sstone_hi", lo="sstone"); m.ball((.8, .5, .55), (0, -5.9, -.4), sub=1, **KW("sdark"))
        for s in (-1, 1): m.tube([(s * (2.4 + 1.2 * cos(a)), -4.75 + .10 * abs(sin(a)) + .2 * abs(cos(a)) * (1 if cos(a) > 0 else 0), 1.0 + .85 * sin(a)) for a in (PI * k / 6 for k in range(7))], .24, 5, "sdark"); [m.tube([(s * 2.6, -5.0, -1.2 - .6 * k), (s * 5.4, -3.6, -.8 - .9 * k)], .13, 4, "sdark") for k in range(2)]
        m.lathe([(5.55, 0), (5.8, .5), (5.5, 1.0)], (0, 0, 3.0), n=16, smooth=False, sy=.87, **KW("lapis"))
    m.box((5.4, 7.4, 3.6), (11, -3, -.8), (.1, -.1, -.35), bevel=.9, **S); [m.ball((1.05, 1.5, 1.15), (11 + d * 1.6 - 1.4, -6.8 + abs(d) * .4, .9), (0, 0, -.35), sub=2, **S) for d in (-1, 0, 1)]
    for i, (x, y, h, r) in enumerate(((-10, 3, 6.4, 1.8), (-9.4, -4, 2.2, 1.7))): m.lathe([(0, -.4), (r, -.4), (r, h * .5 - .1), (r * .93, h * .5), (r, h * .5 + .1), (r, h), (0, h + .1)], (x, y, 0), (.05, .06 * (1 - 2 * i), 0), n=11, smooth=False, **S)
    m.lathe([(0, -2.4), (1.6, -2.4), (1.6, 2.4), (0, 2.4)], (-5.8, -6.4, 1.2), (PI / 2, 0, 1.1), n=11, smooth=False, **S); [m.rock((k, k, k * .7), (x, y, -.3), (0, 0, x), col="sstone", cuts=3, seed=int(x * 3 + 40)) for x, y, k in ((6.4, 4.8, 2.2), (4.6, -6.2, 1.6), (-3.6, 6.0, 2.4))]; [m.ball((rx, ry, 2.4), (x, y, -.9), sub=2, **KW("dune")) for x, y, rx, ry in ((0, 6, 9, 4.6), (-5, -1.6, 4, 3.4), (12.8, .8, 5, 4))]; return m
def fcarpet():
    """a flying carpet with a lamp, treasure and cushions (looks along -Y)"""
    m = Model("FlyingCarpet", 718); nx, ny = 8, 14; vs, cs, fs = [], [], []
    for j in range(ny + 1):
        for i in range(nx + 1): u, v = i / nx * 2 - 1, j / ny * 2 - 1; z = .42 * sin(v * 5.2 + .4) + (.9 * max(0, abs(v) - .82) * 3 if v < 0 else 0) + .12 * abs(u); e = max(abs(u), abs(v)); k = "goldx" if .74 < e < .88 else "rug1" if e >= .88 else "rug2" if (abs(u) + abs(v) * 1.0) % .5 > .25 else "rug1"; vs.append((u * 2.9, v * 4.6, z)); cs.append(mix(P[k], P[k + "_hi"], .25 + .25 * sin(v * 5.2 + 1.5)))
    q = nx + 1; fs = [[j * q + i, j * q + i + 1, (j + 1) * q + i + 1, (j + 1) * q + i] for j in range(ny) for i in range(nx)]; raw(m, vs, fs, cs); raw(m, [(x, y, z - .16) for x, y, z in vs], [f[::-1] for f in fs], [k * .7 for k in cs]); [m.tube([(-2.7 + .6 * i, s * 4.6, .42 * sin(s * 5.2 + .4) + (.5 if s < 0 else 0)), (-2.7 + .6 * i, s * 5.3, .42 * sin(s * 5.2 + .4) + (.45 if s < 0 else -.15))], .08, 3, "goldx") for s in (-1, 1) for i in range(10)]
    cushion(m, (-.9, 1.4, -.1), 1.2, "tealt"); cushion(m, (1.1, 2.0, -.1), 1.0, "yarnp"); m.lathe([(.35, 0), (.8, .3), (.75, .7), (.3, 1.0), (.12, 1.4), (0, 1.5)], (.2, -1.6, .1), n=10, sy=1.4, **KW("goldx")); m.tube([(.2, -2.6, .55), (.2, -3.3, .8), (.2, -3.6, 1.2)], [.22, .15, .1], 6, "goldx"); m.tube([(.2, -.5, .5), (.2, .1, .9), (.2, -.4, 1.2)], .1, 5, "goldx"); [m.ball((.3, .3, .22), (-1.6 + .4 * (i % 3), -1.0 + .5 * (i // 3), .2 + .1 * (i % 2)), sub=1, **KW(("goldx", "tred", "cyanx")[i % 3])) for i in range(7)]; return m
def sundial():
    """a golden sundial on a round stone floor"""
    m = Model("DesertSundial", 719); m.lathe([(7.4, -.3), (7.4, .5), (7.0, .8), (0, .85)], n=24, smooth=False, **KW("sstone")); m.lathe([(5.8, 0), (5.8, .3), (5.4, .35), (5.4, .1), (0, .12)], (0, 0, .8), n=24, smooth=False, **KW("goldx")); [m.box((.34, 1.1 if i % 3 else 1.7, .16), (4.4 * sin(a), 4.4 * cos(a), .9), (0, 0, -a), bevel=.03, **KW("lapis" if i % 3 else "rug1")) for i, a in enumerate(TAU * k / 12 for k in range(12))]; m.slab([(-3.4, 0), (3.0, 0), (3.0, .6), (2.2, 6.8), (1.2, 7.0)], .8, (0, .4, .9), (PI / 2, 0, PI / 2), bevel=.14, **KW("goldx")); m.ball((1.05, .9, .9), (0, 1.95, 7.9), sub=2, **KW("goldx")); [ear(m, (d * .58, 1.95, 8.4), .8, 1.0, .5, (0, d * .3, 0), "goldx", inner="rug1") for d in (-1, 1)]
    for i in range(6): a = TAU * i / 6 + .5; m.box((1.6, 1.6, 2.6 if i % 2 else 1.7), (8.6 * cos(a), 8.6 * sin(a), -.4), (0, 0, a), bevel=.2, wob=.1, **KW("sstone")); m.ball((.55, .55, .55), (8.6 * cos(a), 8.6 * sin(a), (2.6 if i % 2 else 1.7)), sub=1, **KW("goldx"))
    return m
def pitcherjar():
    """a huge cracked jar, half in the sand, coins spilling out"""
    m = Model("DesertJar", 720)
    with moved(m, mat((0, 0, 2.2), (1.15, 0, .5))): m.lathe([(1.4, -3.8), (3.0, -1.8), (3.6, .8), (2.8, 3.2), (1.6, 4.2), (1.7, 5.2), (2.3, 5.8), (1.9, 5.8), (1.3, 5.0), (0, 3.0)], n=16, **KW("rust")); [m.lathe([(r, 0), (r + .12, .3), (r, .6)], (0, 0, z), n=16, smooth=False, **KW(c_)) for r, z, c_ in ((3.5, -.4, "goldx"), (3.6, .5, "tealt"), (3.35, 1.4, "goldx"))]
    g = m.rng; [m.cyl(.42, .14, (2.2 + g.uniform(-2.4, 2.4), -5.4 + g.uniform(-1.8, 1.4), .02 + .12 * (i % 3)), (g.uniform(-.2, .2), g.uniform(-.2, .2), 0), n=9, bevel=.03, **KW("goldx")) for i in range(16)]; m.ball((2.4, 1.8, .7), (2.0, -5.0, -.2), sub=2, **KW("goldx")); [m.ball(.36, p, sub=1, **KW(c_)) for p, c_ in (((1.2, -5.6, .55), "tred"), ((3.2, -4.8, .5), "cyanx"), ((2.3, -6.4, .3), "violx"))]; m.ball((4.6, 4.0, 1.6), (-1.4, 2.6, -.5), sub=2, **KW("dune")); return m
MK = dict(MeadowTreehouse=mtree, MeadowHives=hives, MeadowScarecrow=scarecrow, MeadowHayCart=haycart, MeadowTeaParty=teaparty, MeadowYarn=yarnhill, MeadowWell=well, MeadowBunting=bunting, DesertSphinx=sphinx, DesertCamp=camp, DesertBazaar=bazaar, DesertTomb=tomb,
    DesertDuneA=lambda: dunes("DesertDuneA", 715, ((0, 0, 17, 8, 3.4, .2), (12, 7, 11, 6, 2.2, -.1))), DesertDuneB=lambda: dunes("DesertDuneB", 716, ((0, 0, 11, 6, 2.2, -.2),)), DesertColossus=colossus, FlyingCarpet=fcarpet, DesertSundial=sundial, DesertJar=pitcherjar)
if __name__ == "__main__": main(os.environ.get("SHEET", "zone_j"), MK, px=440, cols=4, views=eval(os.environ.get("VIEWS", "((-28, 18),)")))
