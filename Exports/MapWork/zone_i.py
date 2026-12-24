# Neon Tokyo (owner request 2026-12-23): buildings full of neon as the zone's walls, lanterns, stalls, a red neon gate, a giant lucky cat.
# Run: blender -b -t 3 --factory-startup -P zone_i.py -- [Names] --sheet   (SET=B|S|A: buildings, street, air). Words on the signs are plain ones: cat, ramen, sushi, cafe, meow, fish.
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "wild.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "wild.py", "exec"))
def pal(**k):
    for n, v in k.items(): a, b, d = v.split(); P[n], P[n + "_hi"], P[n + "_lo"] = hx(a), hx(b), hx(d)
pal(tnavy="454A8C 7E86CE 2A2C5C", tplum="6E4280 A878BA 422654", tteal="2F6478 62A6B4 1C3E52", tbrick="8C4A5C C67E86 562C40", tslate="565A78 8C92B4 363A54", tink="2C2744 565078 1A162C", twood="7C4A3C B67C58 4A2A2C", tpaper="FFE9C0 FFF8E4 F4C880", troof="3A4468 6C7AA6 242A48", tkerb="8A86A8 BEBAD6 5E5A7E",
    lred="FF4A38 FF9A60 D82434", lcream="FFE2A6 FFF6DA FFC46A", lpink="FF8AB8 FFD0E2 E85A98", nred="FF3A48 FF8A80 E01E3C", npink="FF58C4 FFB0E6 E030A4", ncyan="38E0FF B4F6FF 18B4E8", nyel="FFDE40 FFF4A4 FFBE20", ngrn="54EC8C B8FFC8 28C46C", nvio="9E70FF D2BCFF 7844E8", nora="FF943C FFCC8C F46C1C", nblu="4C86FF A6C6FF 2A5CE8", nwht="FFF4E4 FFFFFF FFE0C0", winw="FFCF7A FFE6AC F0A850", winc="8AD4F0 C4F0FF 5CA8D8", wino="3E4470 5A629A 2C3056", tred="E8383C FF8268 A81E34", tgold="FFC93C FFF0A0 D88A24", skin="FF9A78 FFC8A8 E86E54")
GL = {"ネ": [[(.5, 1), (.5, .86)], [(.15, .78), (.85, .78), (.12, .28)], [(.5, .55), (.5, 0)], [(.6, .42), (.92, .2)]], "コ": [[(.12, .86), (.88, .86), (.88, .1)], [(.1, .1), (.88, .1)]], "ラ": [[(.2, .93), (.8, .93)], [(.1, .64), (.9, .64), (.74, .28), (.34, 0)]], "|": [[(.5, .95), (.5, .05)]], "ー": [[(.06, .5), (.94, .5)]], "メ": [[(.82, .96), (.55, .4), (.1, .02)], [(.24, .66), (.86, .14)]], "ン": [[(.12, .86), (.40, .68)], [(.12, .05), (.6, .24), (.92, .8)]], "ス": [[(.15, .88), (.82, .88), (.5, .4), (.08, .02)], [(.52, .42), (.92, .05)]], "シ": [[(.15, .93), (.42, .78)], [(.08, .63), (.34, .48)], [(.12, .04), (.6, .2), (.92, .76)]], "カ": [[(.1, .7), (.88, .7), (.8, .06), (.62, .12)], [(.45, 1), (.4, .5), (.1, .02)]], "フ": [[(.1, .9), (.88, .9), (.7, .35), (.25, 0)]], "ェ": [[(.2, .62), (.8, .62)], [(.5, .62), (.5, .1)], [(.1, .1), (.9, .1)]], "ニ": [[(.2, .8), (.8, .8)], [(.06, .14), (.94, .14)]], "ャ": [[(.1, .5), (.9, .62), (.7, .3)], [(.35, .8), (.55, 0)]], "サ": [[(.06, .7), (.94, .7)], [(.3, .95), (.3, .4)], [(.7, .95), (.7, .4), (.4, 0)]], "ナ": [[(.06, .65), (.94, .65)], [(.55, 1), (.5, .45), (.2, 0)]]}
CAT, RAMEN, SUSHI, CAFE, MEOW, FISH = "ネコ", "ラ|メン", "スシ", "カフェ", "ニャ|", "サカナ"
def neon(m, pts, r, col, n=4): m.tube(pts, r, n, col, hi=col, lo=col, smooth=False)
def word(m, w, o, s, col, u=(1, 0, 0), n=(0, -1, 0), across=False, r=.085, gap=1.22, box=True):
    """glowing letters: o = middle of the first letter; u = to the reader's right; n = toward the reader; across: side by side instead of below each other"""
    l = m.layer; glow(m); U, Q, N_, Z_ = V(u), V(o), V(n), V((0, 0, 1))
    for i, g in enumerate(w):
        g = "ー" if g == "|" and across else g; q = Q + (U * i if across else Z_ * -i) * s * gap
        for st in GL[g]: neon(m, [tuple(q + U * (x - .5) * s + Z_ * (y - .5) * s + N_ * .12) for x, y in st], s * r, col)
    m.on(l)
def frame(m, pts, r, col): glow(m); neon(m, pts + pts[:1], r, col); m.on("Main")
def blade(m, x, y, z, w, col, back="tink", edge=None, s=2.6, th=1.1):
    """an upright sign standing out from the wall, to be read from both ways along the street; z = its top"""
    n = len(w); H = n * s * 1.22 + s * .7; d = s * 1.55; m.box((th, d, H), (x, y - d / 2 - .7, z - H), bevel=.14, **KW(back)); [m.box((.5, .9, .4), (x, y - .4, q), bevel=0, **KW("tslate")) for q in (z - H * .2, z - H * .8)]
    for sx in (-1, 1): X = x + sx * th / 2; yy = y - d / 2 - .7; word(m, w, (X, yy, z - s * .95), s, col, (0, sx, 0), (sx, 0, 0)); e = d / 2 - .22; frame(m, [(X + sx * .08, yy - e, z - H + .22), (X + sx * .08, yy + e, z - H + .22), (X + sx * .08, yy + e, z - .22), (X + sx * .08, yy - e, z - .22)], .13, edge or col)
def catface(m, at, R, c1, c2, c3, u=(1, 0, 0), n=(0, -1, 0), r=.055, ring=True):
    l = m.layer; glow(m); U, Q, N_, Z_ = V(u), V(at), V(n), V((0, 0, 1)); L = lambda p, c_, k=1: neon(m, [tuple(Q + (U * x + Z_ * y) * R + N_ * .15) for x, y in p], R * r * k, c_)
    if ring: L([(1.42 * cos(TAU * i / 20), 1.42 * sin(TAU * i / 20)) for i in range(21)], c1, 1.2)
    L([(-.92, .1), (-.95, .98), (-.42, .60), (0, .66), (.42, .60), (.95, .98), (.92, .1), (.76, -.42), (.32, -.72), (-.32, -.72), (-.76, -.42), (-.92, .1)], c2)
    for s in (-1, 1): L([(s * .58, .06), (s * .40, .24), (s * .22, .06)], c3); L([(0, -.24), (s * .14, -.38), (s * .32, -.26)], c3, .8); L([(s * .62, -.14), (s * 1.16, -.04)], c2, .6); L([(s * .60, -.26), (s * 1.12, -.34)], c2, .6)
    m.on(l)
def pawsign(m, r, at, col, rot=FRONT): l = m.layer; glow(m); pawp(m, r, at, rot, .18, col, hi=col + "_hi", lo=col); m.on(l)
def chochin(m, at, r, col="lred", H=1.25, n=9, cap="tink", tassel=True, band=None):
    """a paper lantern hanging from at (its top)"""
    x, y, z = at; q = z - .5 * r; h = 2 * H * r; l = m.layer; m.on("Main"); m.cyl(.55 * r, .22 * r, (x, y, q - .02 * r), n=n, bevel=0, **KW(cap)); m.cyl(.52 * r, .22 * r, (x, y, q - h - .20 * r), n=n, bevel=0, **KW(cap)); m.tube([(x, y, q + .1 * r), (x, y, z + .02)], .07 * r, 3, cap)
    if tassel: m.lathe([(.05 * r, 0), (.2 * r, -.9 * r), (0, -.95 * r)], (x, y, q - h - .2 * r), n=5, smooth=False, **KW("tgold"))
    glow(m); pr = [(r * math.sqrt(max(.12, 1 - (.90 * t) ** 2)) * (1 if i % 2 else .93), t * h / 2) for i, t in enumerate(np.linspace(-1, 1, 9))]; m.lathe(pr, (x, y, q - h / 2), n=n, smooth=False, col=col, hi=col + "_hi", lo=col + "_lo")
    if band: m.lathe([(r * 1.02, -.16 * r), (r * 1.05, 0), (r * 1.02, .16 * r)], (x, y, q - h / 2), n=n, smooth=False, **KW(band))
    m.on(l)
def strand(m, p0, p1, sag, n, r, cols=("lred",), wire="tink", **k):
    f = lambda t: V(p0) * (1 - t) + V(p1) * t - V((0, 0, sag * 4 * t * (1 - t))); m.tube([tuple(f(i / 8)) for i in range(9)], .10, 3, wire); [chochin(m, tuple(f((i + .5) / n)), r * (1 if i % 2 else .86), cols[i % len(cols)], **k) for i in range(n)]
def noren(m, x0, x1, y, z, h, col, n=4, mark="nwht"):
    """a shop curtain in strips on a pole"""
    m.tube([(x0 - .5, y, z), (x1 + .5, y, z)], .14, 5, "twood_hi"); w = (x1 - x0) / n
    for i in range(n): m.box((w - .14, .14, h * (1 if i % 2 else .94)), (x0 + w * (i + .5), y, z - h * (1 if i % 2 else .94)), (.05 * (1 if i % 2 else -1), 0, 0), bevel=0, **KW(col)); m.cyl(min(w, h) * .27, .06, (x0 + w * (i + .5), y - .1, z - h * .5), FRONT, n=10, bevel=0, col=mark, hi=mark, lo=mark)
def awning(m, x0, x1, y, z, d, c1, c2, n=9, drop=1.2):
    w = (x1 - x0) / n
    for i in range(n): k = KW(c1 if i % 2 == 0 else c2); m.box((w, d * 1.04, .22), (x0 + w * (i + .5), y - d / 2, z - drop / 2), (math.atan2(drop, d), 0, 0), bevel=0, **k); m.cyl(w / 2, .16, (x0 + w * (i + .5), y - d + .02, z - drop - .02), FRONT, n=8, bevel=0, **k)
def win(m, x, z, w, h, kind="winw", y=0, frame_="tkerb", bars=1):
    """a window: frame, and a pane that is lit or dark"""
    m.on("Main"); m.box((w + .5, .5, h + .5), (x, y, z - .25), bevel=0, col=frame_, hi=frame_, lo=frame_ + "_lo"); lit = kind != "wino"
    if lit: m.on("Lit", material="Neon", ao=False)
    m.box((w, .2, h), (x, y - .24, z), bevel=0, **KW(kind)); m.on("Main")
    for i in range(bars): m.box((.16, .16, h), (x - w / 2 + w * (i + 1) / (bars + 1), y - .36, z), bevel=0, **KW(frame_))
def aircon(m, at): x, y, z = at; m.box((2.2, 1.1, 1.6), (x, y - .5, z), bevel=.1, **KW("tkerb")); m.cyl(.6, .1, (x - .3, y - 1.05, z + .8), FRONT, n=9, bevel=0, **KW("tink"))
def shop(m, x0, x1, H, inside="winw", side="twood", y=0):
    """a lit shop front between two posts: a deep warm room with a counter"""
    w = x1 - x0; xm = (x0 + x1) / 2; m.on("Lit", material="Neon", ao=False); m.box((w, .3, H), (xm, y + .1, .2), bevel=0, col=inside, hi=inside + "_hi", lo=inside + "_lo"); m.on("Main"); [m.box((.8, 1.4, H + .5), (x, y - .4, 0), bevel=.12, **KW(side)) for x in (x0, x1)]; m.box((w + 1.8, 1.7, .9), (xm, y - .5, H), bevel=.14, **KW(side)); m.box((w * .94, 1.5, 2.2), (xm, y - .6, 0), bevel=.12, **KW(side)); m.box((w * .97, 2.0, .35), (xm, y - .7, 2.2), bevel=.08, **KW("twood"))
def tank(m, x, y, z): m.cyl(2.2, 3.4, (x, y, z + 1.6), n=11, bevel=.2, **KW("tkerb")); m.lathe([(2.4, 0), (0, 1.3)], (x, y, z + 5.0), n=11, smooth=False, **KW("tslate")); [m.box((.3, .3, 1.7), (x + a, y + b, z), bevel=0, **KW("tslate")) for a in (-1.4, 1.4) for b in (-1.2, 1.2)]
def mast(m, x, y, z, h, c_="nred"): m.tube([(x, y, z), (x, y, z + h)], [.22, .08], 4, "tslate"); [m.tube([(x - w, y, z + h * t), (x + w, y, z + h * t)], .07, 3, "tslate") for t, w in ((.6, 1.4), (.75, 1.0), (.88, .6))]; glow(m); m.ball(.32, (x, y, z + h), sub=1, col=c_, hi=c_, lo=c_); m.on("Main")
def tiles(m, W, D, at, h, col="troof", up=1.1, top=.34, th=.5, ends="tgold", over=0):
    """a curved Japanese roof: the eaves swing up at the corners"""
    x0, y0, z0 = at; n = 4; ring = []
    for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))): ring += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    N_ = len(ring); lev = []
    for t, k, dz in ((0, 1, 0), (.0, 1, th), (.45, .66, None), (1, top, None)):
        q = []
        for x, y in ring: cr = (abs(x) * abs(y)) ** 3 * up * (1 - t) ** 2; q.append((x0 + x * W / 2 * k, y0 + y * (D / 2) * (k if t < 1 else k * .55), z0 + (dz if dz is not None else th + (h - th) * (t ** 1.45)) + cr))
        lev.append(q)
    vs = sum(lev, []) + [(x0, y0, z0 + h), (x0, y0, z0 + .1)]; A = tr(col); cs = [A[0]] * N_ + [mix(A[1], A[2], .35 if i % 2 else 0) for i in range(N_)] + [mix(A[0], A[1], .9 if i % 2 else .45) for i in range(N_)] + [A[2]] * N_ + [A[2], A[0]]; fs = [[j * N_ + i, j * N_ + (i + 1) % N_, (j + 1) * N_ + (i + 1) % N_, (j + 1) * N_ + i] for j in range(3) for i in range(N_)] + [[3 * N_ + i, 3 * N_ + (i + 1) % N_, 4 * N_] for i in range(N_)] + [[(i + 1) % N_, i, 4 * N_ + 1] for i in range(N_)]
    raw(m, vs, fs, cs); [m.tube([lev[1][i], lev[2][i], lev[3][i]], [.34, .30, .26], 5, col, hi=col + "_hi", lo=col) for i in range(0, N_, n)]
    if ends: [m.ball(.42, tuple(V(lev[1][i]) + V((0, 0, .15))), sub=1, **KW(ends)) for i in range(0, N_, n)]
    m.tube([(x0 - W / 2 * top, y0, z0 + h + .1), (x0 + W / 2 * top, y0, z0 + h + .1)], .42, 6, col, hi=col + "_hi", lo=col)
def body(m, W, D, H, col, floors=0, z0=9.5, posts=True, x=0, y=0):
    m.box((W, D, H), (x, y + D / 2, -.5), bevel=.35, **KW(col))
    if posts: [m.box((1.3, 1.0, H - .6), (x + s * (W / 2 - .9), y - .15, -.5), bevel=.18, **KW(col)) for s in (-1, 1)]
    for i in range(floors): z = z0 + (H - z0) * i / floors; m.box((W + .5, 1.3, .7), (x, y + .1, z - .4), bevel=.14, **KW("tkerb"))
    m.box((W + 1.0, D + 1, 1.2), (x, y + D / 2, H - .7), bevel=.25, **KW("tslate"))
def windows(m, W, floors, cols, z0, H, w=3.0, h=3.4, seed=1, kinds=("winw", "winw", "wino", "winc", "wino"), skip=(), x=0, y=0):
    g = random.Random(seed)
    for i in range(floors):
        for j in range(cols):
            if (i, j) in skip: continue
            win(m, x + (j - (cols - 1) / 2) * W / cols, z0 + (H - z0) * i / floors + 1.4, w, h, g.choice(kinds), y)
# ================================================================== the buildings (front at y 0, looking along -Y; about 40 wide)
def ramenhouse():
    m = Model("TokyoRamenHouse", 601); body(m, 37, 18, 44, "tbrick", 4); windows(m, 34, 4, 5, 9.5, 44, seed=2, skip={(0, 1), (0, 2), (0, 3), (1, 2)}); shop(m, -15, 9, 7.2, side="tred"); noren(m, -14, 8, -1.7, 7.0, 2.4, "tred", 6); m.box((4.6, .5, 7), (13, 0, 0), bevel=.1, **KW("twood")); win(m, 13, 3.2, 2.4, 2.2, "winw", -.3)
    # the huge bowl over the door
    x, z = -3, 11.2; m.lathe([(2.2, 0), (2.5, .5), (4.6, 1.8), (6.4, 4.4), (6.9, 6.6), (6.3, 6.6), (5.9, 5.6)], (x, -2.0, z), n=18, smooth=False, **KW("tred")); m.lathe([(6.75, 5.2), (6.98, 5.5), (6.95, 6.1), (6.9, 6.3)], (x, -2.0, z), n=18, smooth=False, **KW("nwht")); m.on("Lit", material="Neon", ao=False); m.cyl(6.2, .3, (x, -2, z + 5.6), n=18, bevel=0, **KW("nora")); m.on("Main")
    for i in range(4): m.tube([(x - 3 + i * 1.5 + sin(t * 2.2 + i) * 1.1, -4.6 + t * .9, z + 6.2 + .5 * sin(t * 3 + i)) for t in np.linspace(0, 6, 9)], .34, 5, "tpaper", hi="tpaper_hi", lo="tpaper_lo")
    for sx, y in ((2.6, -4.2), (3.8, -1.6)): m.ball((1.5, 1.2, .9), (x + sx, y, z + 6.3), sub=2, **KW("nwht")); m.ball((.75, .6, .5), (x + sx, y - .3, z + 6.95), sub=1, **KW("nora"))
    [m.tube([(x - 1.5 + i, -3, z + 6), (x + 6 + i * 1.2, 1.0 - i, z + 13.5)], [.26, .34], 5, "twood_hi") for i in (0, 1)]; [m.box((2.0, .2, 3.0), (x - 4.2 + i * .9, -1.0 + i * .7, z + 5.6), (.1, 0, .3), bevel=0, col="2A5244", hi="4A7A60", lo="1C3830") for i in (0, 1)]
    word(m, "ラーメン", (7.3, -.5, 14.2), 2.7, "nyel", across=True); frame(m, [(5.4, -.6, 12.2), (18, -.6, 12.2), (18, -.6, 16.4), (5.4, -.6, 16.4)], .15, "nred"); blade(m, 16.2, 0, 42, RAMEN, "nwht", "tred", "nyel", 3.6); blade(m, -16.4, 0, 33, CAT, "npink", "tink", "ncyan", 2.9); [chochin(m, (-15 + i * 4.8, -2.3, 10.8), 1.0, "lred") for i in (0, 4.6, 5.0)]
    [chochin(m, (q, -2.0, 7.4), .95, "lred", band=None) for q in (-16.4, 10.6)]; [aircon(m, p) for p in ((9, -.2, 18.6), (-9.6, -.2, 27.4), (3, -.2, 36))]; tank(m, -10, 8, 43.4); mast(m, 12, 9, 43.4, 11); m.box((7, 6, 4.4), (4, 9, 43), bevel=.2, **KW("tbrick")); return m
def arcade():
    m = Model("TokyoArcade", 603); body(m, 38, 18, 57, "tplum", 5, 11); windows(m, 34, 5, 4, 11, 57, 3.6, 3.6, seed=7, kinds=("winc", "wino", "npink", "wino"), skip={(i, j) for i in (1, 2) for j in (0, 1, 2, 3)} | {(0, 1), (0, 2)})
    m.box((21, 1.2, 21), (0, -.4, 19.5), bevel=.4, **KW("tink")); catface(m, (0, -1.1, 30), 6.2, "npink", "ncyan", "nyel"); frame(m, [(-9.8, -1.1, 20.2), (9.8, -1.1, 20.2), (9.8, -1.1, 39.8), (-9.8, -1.1, 39.8)], .22, "nvio")
    m.on("Lit", material="Neon", ao=False); m.box((32, .3, 8), (0, .1, .4), bevel=0, col="nvio", hi="npink", lo="nblu_lo"); m.on("Main"); [m.box((.8, 1.2, 9), (x, -.3, 0), bevel=.1, **KW("tink")) for x in (-16.4, -5.6, 5.6, 16.4)]
    for i, (x, c_) in enumerate(((-13.6, "ncyan"), (-10.9, "npink"), (-8.2, "nyel"), (8.2, "ngrn"), (10.9, "nora"), (13.6, "ncyan"))):      # arcade cabinets
        m.box((2.2, 2.0, 2.4), (x, -.9, 0), bevel=.16, **KW("tnavy")); m.box((2.2, 1.3, 2.6), (x, -.5, 2.3), (-.12, 0, 0), bevel=.16, **KW("tnavy")); m.on("Lit"); m.box((1.7, .2, 1.4), (x, -1.2, 3.0), (-.12, 0, 0), bevel=0, col=c_, hi=c_ + "_hi", lo=c_ + "_lo"); m.on("Main"); m.box((2.3, 1.7, .7), (x, -.9, 4.8), bevel=.12, col=c_, hi=c_ + "_hi", lo=c_ + "_lo")
    m.box((38.6, 3.0, 2.2), (0, -1.1, 8.8), bevel=.3, **KW("tink")); word(m, "ニャーニャー", (-10.6, -2.7, 9.95), 1.7, "nyel", across=True, gap=1.75 * 1.0); [frame(m, [(s * 12.4, -2.75, 9.2), (s * 18.6, -2.75, 9.2), (s * 18.6, -2.75, 10.7), (s * 12.4, -2.75, 10.7)], .12, "npink") for s in (-1, 1)]
    for s in (-1, 1): glow(m); [neon(m, [(s * (13 + k * 1.5), -.35, 13), (s * (13 + k * 1.5), -.35, 40 + k * 3), (s * (11 + k * 1.2), -.35, 46 + k * 2)], .17, c_) for k, c_ in enumerate(("npink", "nvio", "ncyan"))]; m.on("Main"); ear(m, (s * 11.5, 8, 56), 11, 11.5, 5, (0, s * .16, 0), "tplum", inner="npink", hi="tplum_hi", lo="tplum_lo")
    pawsign(m, 3.0, (0, -.5, 47.6), "npink"); blade(m, 17.2, 0, 53, MEOW, "ncyan", "tnavy", "npink", 3.4); return m
def screen():
    m = Model("TokyoScreen", 605); body(m, 39, 19, 66, "tnavy", 6, 10); windows(m, 36, 6, 6, 10, 66, 3.2, 3.6, seed=11, kinds=("winc", "wino", "winw", "wino"), skip={(i, j) for i in (1, 2, 3) for j in range(6)}); shop(m, -16, 16, 7.4, "winc", "tslate"); awning(m, -17, 17, -.8, 9.6, 3.4, "nblu", "nwht", 13)
    m.box((34, 1.6, 26.5), (0, -.5, 19), bevel=.5, **KW("tink")); m.on("Lit", material="Neon", ao=False); W, H, z0 = 31, 21.5, 23; n = 16      # the great screen: a sunset with a sleeping cat on a hill
    cs = [P["nblu"], P["nvio"], P["npink"], P["nora"], P["nyel"]]; vs, ks, fs = [], [], []
    for i in range(9):
        for j in range(n + 1): t = i / 8; vs.append((-W / 2 + W * j / n, -1.36, z0 + H * (1 - t))); q = t * 4; a = min(int(q), 3); ks.append(mix(cs[a], cs[a + 1], q - a) * .92)
    fs = [[i * (n + 1) + j + 1, i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1] for i in range(8) for j in range(n)]; raw(m, vs, fs, ks)
    pt = lambda o, y, c_: raw(m, [(x, y, z) for x, z in o] + [(sum(p[0] for p in o) / len(o), y, sum(p[1] for p in o) / len(o))], [[len(o), i, (i + 1) % len(o)] for i in range(len(o))], [c(c_)] * (len(o) + 1))
    pt([(-5 + 4.2 * cos(a), z0 + 11 + 4.2 * sin(a)) for a in (TAU * i / 20 for i in range(20))], -1.42, "nwht"); pt([(-15.5, z0)] + [(x, z0 + 3.6 + 2.2 * sin(x * .22 + 1)) for x in np.linspace(15.5, -15.5, 14)][::-1][:0] + [(15.5, z0)] + [(x, z0 + 3.6 + 2.0 * sin(x * .2 + 1)) for x in np.linspace(15.5, -15.5, 14)], -1.44, "5A2C8A")
    pt([(5 + 5.4 * cos(a), z0 + 7.0 + 3.0 * sin(a)) for a in (TAU * i / 18 for i in range(18))], -1.48, "2C1C4C"); pt([(.6 + 2.5 * cos(a), z0 + 7.2 + 2.2 * sin(a)) for a in (TAU * i / 16 for i in range(16))], -1.50, "2C1C4C"); [pt([(x, z0 + 8.4), (x + 1.7, z0 + 8.6), (x + (.2 if k else 1.4), z0 + 11.0)], -1.52, "2C1C4C") for k, x in ((0, 1.2), (1, -1.6))]; [neon(m, [(.6 + x + .55 * cos(a), -1.62, z0 + 7.2 - .45 * sin(a)) for a in np.linspace(0, PI, 5)], .1, "nyel") for x in (-1, 1)]
    m.on("Main"); frame(m, [(-16.3, -1.4, 19.8), (16.3, -1.4, 19.8), (16.3, -1.4, 45), (-16.3, -1.4, 45)], .2, "ncyan"); word(m, "ネコカフェ", (-8.2, -1.35, 21.35), 1.9, "nyel", across=True, gap=2.1)
    for s in (-1, 1): m.box((9, 12, 7), (s * 13, 9, 65), bevel=.4, **KW("tnavy")); ear(m, (s * 13, 9, 71.8), 9, 9.5, 4.4, (0, s * .14, 0), "tnavy", inner="ncyan"); glow(m); neon(m, [(s * 17.6, -.5, 48), (s * 17.6, -.5, 64)], .2, "ncyan"); m.on("Main")
    mast(m, 0, 9, 65, 15); return m
def round_():
    """a round tower with rings of light, the kind that stands on a big crossing"""
    m = Model("TokyoRound", 607); R = 15.5; H = 62; K = lambda r, z0, z1, c_, n=26: m.lathe([(r, z0), (r, z1)], (0, 15.5, 0), n=n, **KW(c_)); m.lathe([(R, -.5), (R, H), (R - 1.4, H + 1.4), (0, H + 1.4)], (0, 15.5, 0), n=26, smooth=False, **KW("tteal")); m.box((40, 14, 25), (0, 18, -.5), bevel=.4, **KW("tslate")); m.box((40.6, 14.6, 1), (0, 18, 24.4), bevel=.2, **KW("tkerb"))
    for i in range(7): z = 11 + i * 7; m.lathe([(R + .1, 0), (R + .9, .25), (R + .9, .9), (R + .1, 1.15)], (0, 15.5, z), n=26, smooth=False, **KW("tkerb")); m.on("Lit" if i % 2 else "Glow", material="Neon", ao=False); m.lathe([(R + .25, 0), (R + .30, 3.6)] if i % 2 else [(R + 1.0, -.1), (R + 1.2, .2), (R + 1.0, .5)], (0, 15.5, z + (1.9 if i % 2 else .3)), n=26, smooth=False, **KW("winw" if i % 2 else ("npink", "ncyan", "nvio", "npink")[i // 2])); m.on("Main"); [m.box((.5, .5, 4.4), (cos(a) * (R + .35), 15.5 + sin(a) * (R + .35), z + 1.5), (0, 0, a), bevel=0, **KW("tslate")) for a in (-PI / 2 + (k - 4) * .30 for k in range(9)) if i % 2]
    m.on("Lit", material="Neon", ao=False); m.lathe([(R + .2, .2), (R + .2, 7.8)], (0, 15.5, 0), n=26, smooth=False, **KW("winw")); m.on("Main"); [m.box((1.0, 1.2, 8.6), (cos(a) * (R + .4), 15.5 + sin(a) * (R + .4), 0), (0, 0, a), bevel=.1, **KW("tslate")) for a in (-PI / 2 + (k - 3) * .42 for k in range(7))]; m.lathe([(R + .3, 0), (R + 3.2, .3), (R + 3.2, 1.0), (R + .3, 1.9)], (0, 15.5, 8.4), n=26, smooth=False, **KW("tred"))
    m.lathe([(R - 3, 0), (R - 3, 6), (R - 4, 7), (0, 7)], (0, 15.5, H + 1.2), n=20, smooth=False, **KW("tteal")); [ear(m, (s * 8, 15.5, H + 6.5), 9, 10, 5, (0, s * .3, 0), "tteal", inner="npink") for s in (-1, 1)]; catface(m, (0, 2.6, H + 4.6), 3.0, "nyel", "nyel", "nyel", ring=False)
    word(m, CAT + CAT, (0, -2.0, 55), 4.4, "nwht"); m.box((6.6, 1.6, 23.5), (0, -.8, 34.6), bevel=.4, **KW("tred")); frame(m, [(-2.9, -1.75, 35.2), (2.9, -1.75, 35.2), (2.9, -1.75, 57.4), (-2.9, -1.75, 57.4)], .18, "nyel"); [win(m, s * 17.8, 4 + 7 * i, 2.6, 3.2, ("winw", "wino", "winc")[(i + s) % 3], 11) for s in (-1, 1) for i in range(3)]; return m
def izakaya():
    """old wooden houses stacked on each other: tiled roofs, balconies, paper windows and lanterns"""
    m = Model("TokyoIzakaya", 609); z = 0
    for f, (W, D, H, y) in enumerate(((37, 18, 9.5, 0), (33, 16, 8.5, 1.6), (28, 14, 8.5, 3.0), (21, 11, 7.5, 5.0))):
        m.box((W, D, H), (0, y + D / 2, z - (.5 if f == 0 else 0)), bevel=.25, **KW("twood")); [m.box((.9, .9, H), (x, y - .1, z), bevel=.12, **KW("tbrick")) for x in np.linspace(-W / 2 + .6, W / 2 - .6, 5 if f < 2 else 4)]
        if f == 0: shop(m, -16, 2, 7.0, side="twood"); noren(m, -15.4, 1.4, -1.6, 6.9, 2.6, "tnavy", 5)
        cols = (0, 7, 6, 4)[f]
        if f: 
            for j in range(cols): x = (j - (cols - 1) / 2) * (W - 3) / cols; m.on("Lit", material="Neon", ao=False); m.box((3.0, .2, 4.6), (x, y - .1, z + 1.8), bevel=0, **KW("lcream" if (j + f) % 3 else "winw")); m.on("Main"); [m.box((.13, .15, 4.6), (x + q, y - .26, z + 1.8), bevel=0, **KW("twood")) for q in (-.75, .75)]; [m.box((3.0, .15, .13), (x, y - .26, z + q), bevel=0, **KW("twood")) for q in (3.3, 4.8)]
            m.box((W + .6, 1.8, .4), (0, y - 1.0, z + .5), bevel=.1, **KW("twood")); m.tube([(-W / 2, y - 1.8, z + 2.2), (W / 2, y - 1.8, z + 2.2)], .15, 4, "tred"); [m.box((.2, .2, 1.8), (x, y - 1.8, z + .5), bevel=0, **KW("tred")) for x in np.linspace(-W / 2 + .2, W / 2 - .2, 12)]
        z += H; tiles(m, W + 5.5, D + 5, (0, y + D / 2, z - .5), 3.0 if f < 3 else 6.5, up=1.2, top=.80 if f < 3 else .42); strand(m, (-W / 2 - 1.6, y - 2.6, z - .2), (W / 2 + 1.6, y - 2.6, z - .2), 0.25, (7, 6, 5, 4)[f], .82 if f else 1.0, ("lred", "lcream") if f % 2 else ("lred",)); z += 1.2
    m.on("Lit"); m.box((6.0, .3, 6.4), (10.5, -.1, .2), bevel=0, **KW("lcream")); m.on("Main"); [m.box((.2, .2, 6.4), (10.5 + q, -.35, .2), bevel=0, **KW("twood")) for q in (-3, -1.5, 0, 1.5, 3)]; blade(m, 17.0, 0, 28, SUSHI, "nwht", "tred", "nyel", 2.8); return m
def capsule():
    """stacked capsule flats with round windows"""
    m = Model("TokyoCapsule", 611); g = random.Random(5); m.box((36, 15, 53), (0, 9.5, -.5), bevel=.3, **KW("tslate")); m.box((37, 17, 1), (0, 9.5, 52.4), bevel=.2, **KW("tkerb"))
    for i in range(6):
        for j in range(5):
            x, z, o = (j - 2) * 7.1 + g.uniform(-.2, .2), 9.4 + i * 7.1, g.uniform(0, 1.6)
            if j == 2 and i in (1, 2, 3): continue
            k = ("tkerb", "tslate", "tteal", "tkerb", "tplum")[(i * 2 + j) % 5]; m.box((6.6, 4.4, 6.5), (x, 1.2 - o, z), bevel=.5, **KW(k)); m.lathe([(2.35, 0), (2.35, .3), (1.9, .35), (1.9, .1)], (x, -1.0 - o, z + 3.3), FRONT, 14, smooth=False, **KW("tslate")); lit = g.choice(("winw", "winw", "winc", "wino", "npink"))
            if lit != "wino": m.on("Lit", material="Neon", ao=False)
            m.cyl(1.92, .16, (x, -1.0 - o, z + 3.3), FRONT, n=14, bevel=0, **KW(lit)); m.on("Main")
            if (i + j) % 4 == 0: [m.slab([(-.55, 0), (.55, 0), (0, 1.2)], .1, (x + s * .62, -1.24 - o, z + 3.6), FRONT, bevel=0, **KW("tink")) for s in (-1, 1)]; m.cyl(1.05, .1, (x, -1.22 - o, z + 2.95), FRONT, n=12, bevel=0, **KW("tink"))      # someone's cat at the window
    m.box((9, 2.2, 21), (0, -.4, 16.2), bevel=.4, **KW("tink")); catface(m, (0, -1.6, 32.6), 2.6, "ncyan", "nwht", "npink"); word(m, CAFE, (0, -1.6, 26.6), 3.0, "nyel"); frame(m, [(-4.1, -1.6, 16.8), (4.1, -1.6, 16.8), (4.1, -1.6, 36.7), (-4.1, -1.6, 36.7)], .17, "npink")
    shop(m, -14, 14, 6.8, "winc", "tteal"); awning(m, -15, 15, -.6, 9.0, 3.2, "npink", "nwht", 11); tank(m, 10, 9, 53); mast(m, -11, 9, 53, 12, "ncyan"); [m.tube([(x, .6, 9), (x, .4, 52)], .32, 5, "tkerb") for x in (-18.2, 18.2)]; return m
def signtower():
    """a narrow house that has vanished behind its signs"""
    m = Model("TokyoSignTower", 613); body(m, 30, 17, 74, "tink", 8, 9.5); windows(m, 27, 8, 4, 9.5, 74, 2.6, 3.4, seed=4, skip={(i, j) for i in range(1, 8) for j in (1, 2)})
    for i, (w, c_, b_, e_) in enumerate(((SUSHI, "nwht", "tred", "nyel"), (RAMEN, "nyel", "tnavy", "npink"), (CAT, "npink", "tink", "ncyan"), (CAFE, "ncyan", "tplum", "nwht"), (FISH, "nora", "tteal", "nyel"), (MEOW, "ngrn", "tink", "npink"))): blade(m, (-15.6, 15.6)[i % 2], 0, 72 - (i // 2) * 21 - (i % 2) * 4, w, c_, b_, e_, 3.3)
    for i, (c_, b_) in enumerate((("npink", "tnavy"), ("nyel", "tred"), ("ncyan", "tplum"), ("nora", "tteal"), ("ngrn", "tnavy"), ("nwht", "nred"), ("nvio", "tink"))):
        z = 17 + i * 7.9; m.box((13.4, 1.3, 6.0), (0, -.4, z), bevel=.3, **KW(b_)); frame(m, [(-6.2, -1.1, z + .5), (6.2, -1.1, z + .5), (6.2, -1.1, z + 5.5), (-6.2, -1.1, z + 5.5)], .15, c_)
        if i % 3 == 0: pawsign(m, 1.7, (-3.6, -1.1, z + 3.0), c_); word(m, CAT, (.6, -1.1, z + 3), 2.6, "nwht", across=True)
        elif i % 3 == 1: word(m, ("ラーメン", "スシスシ")[i // 3 % 2], (-4.4, -1.1, z + 3), 2.4, c_, across=True)
        else: catface(m, (0, -1.1, z + 3.0), 1.9, c_, c_, "nwht", ring=False); [pawsign(m, .9, (s * 4.4, -1.1, z + 3), "nwht") for s in (-1, 1)]
    shop(m, -11, 11, 7.0, side="tplum"); noren(m, -10.4, 10.4, -1.6, 6.9, 2.2, "nred", 6); chochin(m, (-13, -2, 9.0), 1.5, "lred"); chochin(m, (13, -2, 9.0), 1.5, "lred"); mast(m, 0, 8, 74, 12); return m
def sushi():
    m = Model("TokyoSushi", 615); body(m, 38, 18, 41, "tteal", 3, 13); windows(m, 34, 3, 4, 13, 41, 4.2, 4.6, seed=8, skip={(1, 1), (1, 2), (0, 1), (0, 2)}); shop(m, -16, 16, 9.4, side="twood"); noren(m, -15, 15, -1.7, 9.2, 2.6, "tteal", 7)
    x, z = 0, 18.5      # a giant salmon sushi with a sleeping face
    m.ball((9.4, 3.4, 3.4), (x, -2.4, z + 1.4), sub=3, **KW("nwht")); m.ball((10.6, 4.1, 2.5), (x, -2.6, z + 4.4), (0, 0, 0), sub=3, **KW("skin")); [m.tube([(x + q + .9 * t, -2.6 - 4.02 * cos(t * 1.1), z + 4.5 + 2.45 * sin(t * 1.1)) for t in np.linspace(-.1, 1.35, 6)], .22, 4, "nwht") for q in (-7, -4, -1, 2, 5)]; m.box((3.0, 7.6, 7.2), (x + 7.4 - 11, -2.5, z - 1.6), bevel=.5, col="24483C", hi="3E6C58", lo="162E28") if False else None
    [ear(m, (x + s * 6.2, -2.6, z + 5.6), 3.6, 4.0, 2.0, (0, s * .28, 0), "skin", inner="nwht") for s in (-1, 1)]; [m.tube([(x + s * 2.4 + cos(a), -5.62, z + 1.6 - .55 * sin(a)) for a in np.linspace(0, PI, 6)], .2, 5, "tink") for s in (-1, 1)]; [m.tube([(x + s * .7 * t, -5.8, z + .75 - .4 * sin(PI * t)) for t in (0, .5, 1)], .14, 4, "tink") for s in (-1, 1)]; [m.ball((.9, .2, .5), (x + s * 4.3, -5.05, z + .9), sub=1, **KW("lpink")) for s in (-1, 1)]
    m.box((25, 5.4, 1.0), (x, -2.4, z - 2.6), bevel=.2, **KW("twood")); [m.box((2.4, 4.6, 1.2), (x + s * 7, -2.4, z - 3.8), bevel=.16, **KW("twood")) for s in (-1, 1)]
    word(m, SUSHI + SUSHI, (-6.4, -.9, 30.6), 3.6, "nwht", across=True, gap=1.18); m.box((20, 1.2, 6), (0, -.2, 27.6), bevel=.3, **KW("tred")); frame(m, [(-9.4, -.9, 28.1), (9.4, -.9, 28.1), (9.4, -.9, 33.1), (-9.4, -.9, 33.1)], .16, "nyel"); blade(m, -17.4, 0, 39, FISH, "ncyan", "tnavy", "nwht", 3.0); blade(m, 17.4, 0, 39, CAT, "nyel", "tred", "nora", 3.2)
    for s in (-1, 1): m.on("Lit", material="Neon", ao=False); m.box((6, .3, 3.4), (s * 9, -.45, 3.6), bevel=0, **KW("winc")); m.on("Main"); [m.ball((.7, .16, .36), (s * 9 + q, -.72, 4.6 + (q + 2) * .3), sub=1, **KW(c_)) for q, c_ in ((-1.6, "nora"), (.3, "nred"), (1.8, "nyel"))]
    strand(m, (-18, -3.4, 13.0), (18, -3.4, 13.0), 1.0, 7, .95, ("lcream", "lred")); tiles(m, 42, 22, (0, 9, 40.6), 6.5, "tteal", 1.6, .7); return m
def alley():
    """a gap between two old houses: a lantern lane that runs back into the dark"""
    m = Model("TokyoAlley", 617); g = random.Random(3)
    for s in (-1, 1):
        m.box((13.4, 34, 25 + s * 3), (s * 12.9, 17, -.5), bevel=.3, **KW("twood")); m.box((14.4, 3.6, .9), (s * 12.9, -.4, 9.2), bevel=.16, **KW("tkerb")); tiles(m, 17, 38, (s * 12.9, 16, 24.2 + s * 3), 5.5, up=1.0, top=.4); [win(m, s * 12.9 + q, 13.4, 3.4, 4.2, ("winw", "wino", "lcream")[(int(q) + s) % 3], 0, "twood", 2) for q in (-3, 3)]; shop(m, s * 12.9 - 5.4, s * 12.9 + 5.4, 6.8, side="tbrick"); noren(m, s * 12.9 - 5, s * 12.9 + 5, -1.6, 6.7, 2.2, ("tred", "tnavy")[s > 0], 4)
        for k in range(4): y = 4.5 + k * 7.4; m.on("Lit", material="Neon", ao=False); m.box((.2, 4.2, 4.4), (s * 6.15, y, 1.4), bevel=0, **KW(("winw", "lcream", "nora", "winw")[k])); m.on("Main"); m.box((.5, 5.0, .4), (s * 6.1, y, 6.0), bevel=0, **KW("tbrick")); chochin(m, (s * 5.0, y - 3.4, 9.6), 1.0, ("lred", "lcream")[(k + s) % 2]); m.box((1.0, .3, 4.2), (s * 5.4, y + 3.2, 7.6), bevel=.08, **KW(("nyel", "npink", "ncyan", "nred")[(k * 2 + s) % 4])) if k < 3 else None
    m.box((13, 1, 30), (0, 34, -.5), bevel=0, **KW("tink")); m.on("Lit"); m.cyl(4.4, .3, (0, 33.4, 16.5), FRONT, n=20, bevel=0, **KW("lcream")); m.on("Main"); raw(m, [(-6.2, 0, .12), (6.2, 0, .12), (6.2, 34, .12), (-6.2, 34, .12)], [[0, 1, 2, 3]], [P["tkerb"], P["tkerb"], P["tink"], P["tink"]]); [m.box((3.6, 2.2, .12), (g.uniform(-2, 2), 3 + i * 3.4, .1), bevel=0, col=mix(P["tkerb"], P["tink"], i / 10)) for i in range(9)]
    for k in range(4): strand(m, (-6.2, 3 + k * 8, 15.5), (6.2, 3 + k * 8, 15.5), 1.6, 3, .85, ("lred",) if k % 2 else ("lcream", "lred"))
    m.box((15.5, 1.2, 4.0), (0, -.6, 18.2), bevel=.3, **KW("tred")); word(m, "ネコ", (-2.0, -1.2, 20.2), 2.5, "nyel", across=True, gap=1.6); [pawsign(m, 1.0, (s * 5.6, -1.2, 20.2), "nwht") for s in (-1, 1)]; frame(m, [(-7.3, -1.25, 18.6), (7.3, -1.25, 18.6), (7.3, -1.25, 21.8), (-7.3, -1.25, 21.8)], .13, "nwht"); return m
def skytower():
    """a red lattice tower with cat ears, far behind the houses"""
    m = Model("TokyoTower", 619); H = 130; q = lambda z: 17 * (1 - z / H) ** 1.7 + 1.1; lv = [0, 14, 27, 39, 50, 60, 69, 78, 88, 100, 114]
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): m.tube([(a * q(z), b * q(z), z) for z in lv], [1.5 - z / 110 for z in lv], 4, "tred", hi="tred_hi", lo="tred_lo", smooth=False)
    for z0, z1 in zip(lv, lv[1:]):
        for (a, b), (c0, d0) in zip(((-1, -1), (1, -1), (1, 1), (-1, 1)), ((1, -1), (1, 1), (-1, 1), (-1, -1))): m.tube([(a * q(z0), b * q(z0), z0), (c0 * q(z1), d0 * q(z1), z1)], .42, 3, "nwht"); m.tube([(c0 * q(z0), d0 * q(z0), z0), (a * q(z1), b * q(z1), z1)], .42, 3, "tred"); m.tube([(a * q(z1), b * q(z1), z1), (c0 * q(z1), d0 * q(z1), z1)], .5, 3, "tred")
    for z, w, h in ((50, 15, 7), (88, 8, 5)): m.box((w, w, h), (0, 0, z), bevel=.6, **KW("nwht")); m.on("Lit", material="Neon", ao=False); m.box((w + .3, w + .3, h * .36), (0, 0, z + h * .32), bevel=0, **KW("winw")); m.on("Main")
    [ear(m, (s * 4.6, 0, 56.6), 6.5, 7.5, 3.6, (0, s * .22, 0), "tred", inner="lpink") for s in (-1, 1)]; m.tube([(0, 0, 112), (0, 0, 134)], [.7, .2], 5, "nwht"); glow(m); m.ball(1.0, (0, 0, 134), sub=1, **KW("nred")); [neon(m, [(a * (q(z) + .9), b * (q(z) + .9), z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .4, "nora") for z in (14, 39, 69, 100)]; return m
def skyline(name, seed):
    """far houses, only shapes with lights"""
    m = Model(name, seed); g = random.Random(seed); x = -46
    while x < 46:
        w = g.uniform(9, 16); h = g.uniform(46, 96); y = g.uniform(0, 14); k = g.choice(("tnavy", "tplum", "tink", "tslate")); m.box((w, 10, h), (x + w / 2, y, -2), bevel=0, **KW(k)); m.on("Lit", material="Neon", ao=False); nx = int(w / 2.6)
        for i in range(int(h / 6) - 1):
            for j in range(nx):
                if g.random() < .30: m.box((1.1, .2, 1.8), (x + (j + .5) * w / nx, y - 5.05, 5 + i * 6), bevel=0, **KW(g.choice(("winw", "winw", "winc", "npink", "lcream"))))
        glow(m)
        if g.random() < .6: neon(m, [(x + .3, y - 5.2, h - 2.4), (x + w - .3, y - 5.2, h - 2.4)], .3, g.choice(("npink", "ncyan", "nvio", "nred")))
        m.ball(.6, (x + w / 2, y, h - 1), sub=1, **KW("nred")); m.on("Main")
        if g.random() < .5: [m.slab([(-2, 0), (2, 0), (0, 4.4)], 2, (x + w / 2 + s * w * .3, y + 1, h - 2.3), FRONT, bevel=0, **KW(k)) for s in (-1, 1)]
        x += w + g.uniform(-1, 2.5)
    return m
def railway():
    """the end of the street: a night train on its viaduct, with a tunnel of light below (one piece, 184 wide)"""
    m = Model("TokyoRailway", 623)
    for x in (-78, -46, -16, 16, 46, 78): m.box((7, 12, 20), (x, 8, -.5), bevel=.5, **KW("tslate")); m.box((9, 14, 1.6), (x, 8, 18.6), bevel=.3, **KW("tkerb")); glow(m); neon(m, [(x - 3.0, 1.7, 2), (x - 3.0, 1.7, 17), (x + 3.0, 1.7, 17), (x + 3.0, 1.7, 2)], .2, ("npink", "ncyan")[int(x) % 32 > 15]); m.on("Main")
    m.box((186, 14, 4), (0, 8, 20), bevel=.4, **KW("tslate")); m.box((186, 1.2, 2.4), (0, 1.4, 24), bevel=.2, **KW("tkerb")); glow(m); neon(m, [(-92, .7, 22), (92, .7, 22)], .28, "ncyan"); m.on("Main"); [m.box((.5, .5, 14), (x, 14, 24), bevel=0, **KW("tkerb")) for x in range(-80, 81, 32)]; m.tube([(-92, 13, 37.4), (92, 13, 37.4)], .12, 3, "tink")
    for i in range(5):      # the train: a cat-faced first car
        x = -58 + i * 24.6; m.box((23.6, 8.4, 9), (x, 8, 25.2), bevel=.9, **KW("nwht")); m.box((23.8, 8.6, 1.3), (x, 8, 27.2), bevel=.1, **KW("ngrn")); m.on("Lit", material="Neon", ao=False); [m.box((3.2, .2, 2.7), (x + q, 3.7, 29.4), bevel=0, **KW("winw")) for q in (-9, -4.8, 0, 4.8, 9)]; m.on("Main"); m.box((20, 6, .8), (x, 8, 34.2), bevel=.2, **KW("tkerb"))
    x = 58 - .2; m.ball((5.0, 4.3, 4.6), (52.4 , 8, 29.6), sub=2, **KW("nwht")); [ear(m, (51.6, 8 + s * 2.6, 33.2), 2.8, 3.2, 1.6, (-s * .3, 0, PI / 2), "nwht", inner="lpink") for s in (-1, 1)]; glow(m); [m.ball((.4, .7, .7), (57.0, 8 + s * 1.6, 29.0), sub=1, **KW("nyel")) for s in (-1, 1)]; m.on("Main")
    for x, k in ((-62, "TokyoA"), (-31, "B"), (31, "C"), (62, "D")): m.box((23 if abs(x) > 40 else 22, 2, 19), (x, 12, -.5), bevel=.1, **KW("tink")); shop(m, x - 9, x + 9, 7.4, ("winw", "lcream")[abs(x) > 40], "twood", 11); noren(m, x - 8.6, x + 8.6, 9.3, 7.2, 2.4, ("tred", "tnavy", "tteal", "tplum")[(x + 62) // 31 % 4], 5); [chochin(m, (x + q, 9.6, 11.8), 1.1, "lred") for q in (-6, 0, 6)]; word(m, {-62: "ラーメン", -31: "スシスシ", 31: "カフェ", 62: "サカナ"}[x], (x - (3.9 if x < 0 else 2.6), 10.9, 14.6), 2.2, ("nyel", "ncyan", "npink", "nora")[(x + 62) // 31 % 4], across=True)
    m.box((25, 2, 21), (0, 13, -.5), bevel=.1, **KW("tink")); m.on("Lit"); m.cyl(7.6, .3, (0, 11.9, 9.0), FRONT, n=24, bevel=0, **KW("nvio")); m.on("Main"); catface(m, (0, 11.6, 9.4), 4.6, "npink", "ncyan", "nyel"); return m
B_ = dict(TokyoRamenHouse=ramenhouse, TokyoArcade=arcade, TokyoScreen=screen, TokyoRound=round_, TokyoIzakaya=izakaya, TokyoCapsule=capsule, TokyoSignTower=signtower, TokyoSushi=sushi, TokyoAlley=alley, TokyoTower=skytower, TokyoSkylineA=lambda: skyline("TokyoSkylineA", 41), TokyoSkylineB=lambda: skyline("TokyoSkylineB", 58), TokyoRailway=railway)
# ================================================================== the street
def luckycat():
    """the zone's middle: a giant lucky cat on a red stand, its paw raised, with a gold coin, round it lanterns"""
    m = Model("TokyoLuckyCat", 631); m.lathe([(0, -.4), (12.8, -.4), (13, .5), (12.7, 1.0), (0, 1.0)], n=20, smooth=False, **KW("tslate")); m.lathe([(0, 1), (11, 1), (11.2, 1.6), (10.9, 2.1), (0, 2.1)], n=20, smooth=False, **KW("tkerb")); m.lathe([(8.8, 2.1), (9.2, 2.6), (8.4, 3.2), (8.4, 6.2), (9.2, 6.7), (9.2, 7.6), (8.6, 8.0), (0, 8.0)], n=20, smooth=False, **KW("tred")); glow(m); [m.lathe([(r, 0), (r + .22, .2), (r, .4)], (0, 0, z), n=24, **KW(c_)) for r, z, c_ in ((9.2, 6.95, "nyel"), (13.0, .3, "npink"), (11.2, 1.45, "ncyan"))]; m.on("Main")
    for i in range(10): a = TAU * i / 10; pawp(m, 1.15, (8.42 * cos(a), 8.42 * sin(a), 4.7), (PI / 2, 0, a + PI / 2), .22, "tgold", hi="tgold_hi")
    W_ = KW("nwht"); m.ball((7.4, 6.6, 7.6), (0, .4, 14.2), sub=3, **W_); [m.ball((3.0, 3.6, 2.2), (s * 4.0, -4.2, 9.6), sub=2, **W_) for s in (-1, 1)]; m.ball((6.9, 6.2, 5.9), (0, -.4, 24.6), sub=3, **W_)
    [ear(m, (s * 4.2, .2, 28.2), 5.2, 5.6, 3.0, (0, s * .34, 0), "nwht", inner="lpink") for s in (-1, 1)]; [m.ball((2.6, .7, 2.0), (s * 3.9, -5.0, 27.9), (0, 0, s * .55), sub=2, **KW("nora")) for s in (1,)]; m.ball((3.0, 3.0, 4.4), (5.4, 2.6, 15), sub=2, **KW("nora")); m.ball((2.4, 2.6, 3.6), (-5.2, 3.4, 16.4), sub=2, **KW("tink"))
    for s in (-1, 1): m.tube([(s * 2.8 + 1.25 * cos(a), -6.05 + .10 * abs(cos(a)) + .22, 25.0 + .95 * sin(a)) for a in np.linspace(.1, PI - .1, 7)], [.12, .26, .32, .34, .32, .26, .12], 6, "tink"); m.ball((1.0, .3, .62), (s * 4.5, -4.95, 22.9), sub=1, **KW("lpink")); [m.tube([(s * 3.6, -5.2, 23.9 - k * .8), (s * 7.6, -4.6, 24.4 - k * 1.2)], [.13, .05], 4, "tink") for k in (0, 1)]; m.tube([(s * .95 * t, -6.62 + .12 * t, 22.7 - .55 * sin(PI * t)) for t in (0, .35, .7, 1)], .14, 5, "tink")
    m.ball((.62, .4, .42), (0, -6.62, 23.3), sub=1, **KW("nred"))
    m.lathe([(5.7, 0), (6.3, .5), (6.3, 1.1), (5.7, 1.6)], (0, 0, 19.0), n=22, sy=.92, **KW("tred")); m.ball(1.45, (0, -6.0, 18.4), sub=2, **KW("tgold")); m.box((1.7, .4, .3), (0, -7.2, 18.0), bevel=.05, **KW("tink"))
    m.tube([(6.0, -1.2, 17.8), (8.4, -2.6, 20.4), (8.7, -3.4, 24.6), (8.2, -4.4, 27.2)], [2.1, 2.0, 1.9, 1.9], 11, "nwht"); m.ball((2.3, 2.1, 2.4), (8.1, -4.7, 28.0), sub=2, **W_); [m.ball((.55, .3, .6), (8.1 + q, -6.55, 28.9 - abs(q) * .3), sub=1, **KW("lpink")) for q in (-1, 0, 1)]; m.ball((.95, .3, .75), (8.1, -6.65, 27.5), sub=1, **KW("lpink"))
    m.tube([(-5.8, -1.6, 17.0), (-5.6, -5.2, 14.8), (-2.8, -7.0, 13.8)], [2.0, 1.9, 1.8], 10, "nwht")
    with moved(m, mat((0, -7.2, 13.2), (0, -.12, 0))): o = [(3.1 * cos(a), 4.6 * sin(a)) for a in (TAU * i / 24 for i in range(24))]; m.slab(o, .8, (0, 0, 0), FRONT, bevel=.22, **KW("tgold")); m.slab([(x * .84, y * .88) for x, y in o], .18, (0, -.8, 0), FRONT, bevel=.06, **KW("tgold_hi" if False else "nyel")); [m.box((.34, .3, L), (x, -1.1, z), (0, r, 0), bevel=.05, **KW("tgold_lo" if False else "tbrick")) for x, z, L, r in ((0, -2.6, 5.0, 0),)]; [m.box((L, .3, .34), (0, -1.1, z), bevel=.05, **KW("tbrick")) for L, z in ((2.6, 1.6), (3.4, .2), (2.6, -1.4))]
    m.tube([(5.0, 5.4, 9.4), (8.4, 5.2, 10.4), (9.4, 2.0, 12.4), (8.8, .6, 14.0)], [1.5, 1.5, 1.4, 1.0], 9, "nora")
    for i in range(6): a = PI / 6 + TAU * i / 6; x, y = 11.9 * cos(a), 11.9 * sin(a); m.on("Main"); m.box((.7, .7, 8.4), (x, y, .8), bevel=.1, **KW("tink")); m.tube([(x, y, 8.8), (x * 1.06, y * 1.06, 9.6), (x * 1.17, y * 1.17, 9.3)], .22, 5, "tink"); chochin(m, (x * 1.17, y * 1.17, 9.3), 1.35, ("lred", "lcream")[i % 2], band=None)
    return m
def neongate():
    """the red neon archway over the main street, with cat ears; hollow frame full of light"""
    m = Model("TokyoGate", 633); W = 17
    for s in (-1, 1):
        m.box((5.0, 4.6, 2.4), (s * W, 0, -.5), bevel=.4, **KW("tslate")); m.box((3.4, 3.2, 27), (s * W, 0, 1), bevel=.35, **KW("tnavy")); m.on("Lit", material="Neon", ao=False); [m.box((2.4, .2, 5.4), (s * W, f * 1.65, 4 + k * 6.4), bevel=0, **KW(("nred", "npink", "nvio")[k])) for k in range(3) for f in (-1, 1)]; m.on("Main"); [m.box((3.8, 3.6, .6), (s * W, 0, 3.0 + k * 6.4), bevel=.12, **KW("tgold")) for k in range(4)]; chochin(m, (s * (W - 3.2), -1.2, 20.5), 1.7, "lred", band="tgold"); m.tube([(s * (W - 1.6), -1.2, 21.4), (s * (W - 3.3), -1.2, 20.5)], .18, 4, "tgold")
    m.box((44, 4.0, 8.4), (0, 0, 23.4), bevel=.7, **KW("tnavy")); m.box((47, 5.0, 1.6), (0, 0, 31.4), bevel=.35, taper=.96, **KW("tred")); m.box((46, 4.6, 1.2), (0, 0, 22.6), bevel=.25, **KW("tred")); [ear(m, (s * 15.5, 0, 32.6), 9, 8.6, 3.8, (0, s * .16, 0), "tnavy", inner="npink") for s in (-1, 1)]; ear(m, (15.5, 0, 32.6), .1, .1, .1) if False else None
    for f in (-1, 1):
        with moved(m, mat((0, 0, 0), (0, 0, 0 if f < 0 else PI))): word(m, "ネコネコ", (-9.6, -2.1, 27.6), 4.6, "nwht", across=True, gap=1.24, r=.095); [pawsign(m, 2.4, (s * 17.0, -2.1, 27.7), "nyel") for s in (-1, 1)]; frame(m, [(-21.2, -2.15, 24.3), (21.2, -2.15, 24.3), (21.2, -2.15, 31.0), (-21.2, -2.15, 31.0)], .26, "nred"); frame(m, [(-20.4, -2.15, 24.9), (20.4, -2.15, 24.9), (20.4, -2.15, 30.4), (-20.4, -2.15, 30.4)], .14, "npink")
    glow(m); [neon(m, [(s * (W + 1.4), 0, 33), (s * (W + 4.4), 0, 40), (s * (W + 4.4 - 6), 0, 34)], .24, "npink") for s in ()]; m.on("Main"); return m
def torii(name="TokyoTorii", k=1.0):
    m = Model(name, 635)
    for s in (-1, 1): m.lathe([(1.5, -.5), (1.5, 1.4), (1.25, 1.6), (1.05, 15.6)], (s * 7.6, 0, 0), (0, -s * .035, 0), 12, smooth=True, **KW("tred")); m.lathe([(1.62, -.5), (1.62, 1.2), (1.45, 1.5)], (s * 7.6, 0, 0), n=12, smooth=False, **KW("tink"))
    m.box((19.4, 1.3, 1.5), (0, 0, 11.6), bevel=.2, **KW("tred")); o = [(-12.4, 1.3), (-11.6, -.2), (-6, -.7), (0, -.85), (6, -.7), (11.6, -.2), (12.4, 1.3), (6, .75), (0, .6), (-6, .75)]; m.slab(o, 1.9, (0, .95, 16.0), FRONT, bevel=.18, **KW("tred")); m.slab([(x * 1.03, y * .9 + 1.25) for x, y in o], 2.5, (0, 1.25, 16.0), FRONT, bevel=.18, **KW("tink")); m.box((2.6, 1.5, 3.2), (0, 0, 12.8), bevel=.2, **KW("tgold")); pawsign(m, .85, (0, -.8, 14.4), "nyel"); pawsign(m, .85, (0, .8, 14.4), "nyel", (PI / 2, 0, PI))
    with moved(m, mat()):      # the sacred rope with paper streamers
        for q in (0, PI): m.tube([(x, .26 * cos(x * 1.8 + q) - .1, 10.9 - 1.5 * (1 - (x / 6.6) ** 2) + .26 * sin(x * 1.8 + q)) for x in np.linspace(-6.6, 6.6, 27)], .34, 5, "tpaper", hi="tpaper_hi", lo="tpaper_lo")
        for x in (-4, -1.4, 1.4, 4): z = 10.4 - 1.5 * (1 - (x / 6.6) ** 2); [m.box((.75, .1, .95), (x + (.22 if j % 2 else -.22), -.1, z - .85 * (j + 1)), bevel=0, **KW("nwht")) for j in range(3)]
    return m
def shrine():
    """a small fox shrine: stone steps, a red hall with a tiled roof, two fox-cats with lanterns"""
    m = Model("TokyoShrine", 637); [m.box((24 - i * 2.2, 20 - i * 1.6, 1.0), (0, .8 * i, -.3 + i * .9), bevel=.18, **KW("tkerb")) for i in range(3)]; z = 2.4; m.box((14, 10, 1), (0, 3, z), bevel=.15, **KW("tred")); m.box((11.4, 7.6, 7.6), (0, 3.4, z + 1), bevel=.2, **KW("nwht")); [m.box((1, 1, 8), (a * 5.9, 3 + b * 4.3, z + 1), bevel=.12, **KW("tred")) for a in (-1, -.36, .36, 1) for b in (-1, 1)]
    [m.box((12.6, .7, .8), (0, 3 - 4.3, z + q), bevel=.12, **KW("tred")) for q in (3.4, 8.2)] and None; m.on("Lit", material="Neon", ao=False); [m.box((3.2, .2, 4.4), (q, -.5, z + 1.6), bevel=0, **KW("lcream")) for q in (-4, 4)]; m.box((3.4, .2, 6), (0, -.5, z + 1), bevel=0, **KW("winw")); m.on("Main"); [m.box((.14, .15, 4.4), (q + d, -.68, z + 1.6), bevel=0, **KW("twood")) for q in (-4, 4) for d in (-.8, 0, .8)]
    tiles(m, 21, 17, (0, 3, z + 8.8), 6.6, up=1.7, top=.36); [m.tube([(s * 3.4, 3, z + 15.2), (s * 4.7, 3, z + 17.6)], [.5, .3], 6, "tgold") for s in (-1, 1)]; m.box((5.4, .9, 1.8), (0, -4.2, z + 9.0), bevel=.2, **KW("tgold")); pawsign(m, .7, (0, -4.7, z + 9.9), "nred")
    for q in (0, PI): m.tube([(x, -2.4 + .22 * cos(x * 2 + q), z + 7.4 - .9 * (1 - (x / 5.6) ** 2) + .22 * sin(x * 2 + q)) for x in np.linspace(-5.6, 5.6, 23)], .28, 5, "tpaper", hi="tpaper_hi", lo="tpaper_lo")
    for s in (-1, 1):
        x, y = s * 9.2, -5.6; m.box((3.0, 3.4, 3), (x, y, .2), bevel=.25, **KW("tkerb")); m.ball((1.05, 1.3, 1.6), (x, y + .3, 4.6), sub=2, **KW("nwht")); m.ball((1.05, 1.0, .95), (x, y - .4, 6.7), sub=2, **KW("nwht")); m.lathe([(.5, 0), (.12, .9), (0, 1.0)], (x, y - 1.1, 6.5), FRONT, 8, **KW("nwht")); [ear(m, (x + q * .6, y - .3, 7.3), 1.0, 1.7, .6, (0, q * .16, 0), "nwht", inner="nred") for q in (-1, 1)]; m.tube([(x, y + 1.3, 3.6), (x, y + 2.3, 4.8), (x, y + 2.1, 6.8), (x, y + 1.7, 7.8)], [.5, .8, .7, .1], 8, "nwht"); m.box((1.7, .5, 1.1), (x, y - 1.05, 4.7), bevel=.12, **KW("tred")); [m.tube([(x + q * .4 - .2, y - 1.28, 6.95), (x + q * .4, y - 1.34, 7.08), (x + q * .4 + .2, y - 1.28, 6.95)], .07, 4, "nred") for q in (-1, 1)]; chochin(m, (s * 7.4, -4.6, z + 8.6), 1.15, "lred", band="tgold")
    return m
def pagoda():
    m = Model("TokyoPagoda", 639); m.box((19, 19, 1.6), (0, 0, -.5), bevel=.3, **KW("tkerb")); m.box((16.5, 16.5, 1.2), (0, 0, 1.0), bevel=.2, **KW("tslate")); z = 2.2
    for i in range(5):
        w = 12.4 - i * 1.5; m.box((w, w, 6.2), (0, 0, z), bevel=.2, **KW("tred")); m.on("Lit", material="Neon", ao=False)
        for r in range(4):
            M = mat((0, 0, 0), (0, 0, r * PI / 2))
            with moved(m, M): m.on("Lit"); [m.box((w * .24, .2, 3.2), (q * w * .31, -w / 2 - .05, z + 1.6), bevel=0, **KW("lcream" if q else "winw")) for q in (-1, 0, 1)]; m.on("Main"); m.box((w + 1.2, .3, .3), (0, -w / 2 - .6, z + 1.4), bevel=0, **KW("tgold"))
        z += 5.6; tiles(m, w + 8.2, w + 8.2, (0, 0, z), 2.7, up=1.5, top=.55 if i < 4 else .14)
        if i % 2 == 0: [chochin(m, (a * (w + 6.0) / 2, b * (w + 6.0) / 2, z + .9), .8, "lred", n=7) for a in (-1, 1) for b in (-1, 1)]
        z += 1.9
    m.tube([(0, 0, z), (0, 0, z + 10)], [.4, .15], 6, "tgold"); [m.lathe([(.3, 0), (1.5 - i * .22, .25), (.3, .5)], (0, 0, z + 1.4 + i * 1.5), n=12, **KW("tgold")) for i in range(5)]; glow(m); m.ball(.7, (0, 0, z + 10), sub=2, **KW("nyel")); m.on("Main"); return m
def yatai(name, seed, roof2, cloth, words, what):
    """a night food stall on wheels"""
    m = Model(name, seed); m.box((9.4, 4.6, 2.9), (0, 0, 1.0), bevel=.16, **KW("twood")); m.box((10.4, 6.2, .5), (0, -.5, 3.9), bevel=.12, **KW("tpaper")); [m.box((.45, .45, 9.4), (a * 4.7, b * 2.3, .6), bevel=.06, **KW("twood")) for a in (-1, 1) for b in (-1, 1)]; [m.lathe([(.95, 0), (1.35, 0), (1.35, .4), (.95, .4)], (s * 4.2, -2.6, 1.35), FRONT, 14, smooth=False, **KW("tink")) for s in (-1, 1)]; [m.tube([(s * 4.2 + cos(a) * 1.1, -2.85, 1.35 + sin(a) * 1.1), (s * 4.2 - cos(a) * 1.1, -2.85, 1.35 - sin(a) * 1.1)], .1, 4, "twood_hi") for s in (-1, 1) for a in (0, PI / 3, 2 * PI / 3)]; [m.cyl(.45, .3, (s * 4.2, -2.8, 1.35), FRONT, n=8, bevel=0, **KW("tgold")) for s in (-1, 1)]
    tiles(m, 13.6, 9.4, (0, -.2, 9.8), 3.4, roof2, .8, .55); noren(m, -4.6, 4.6, -2.7, 9.7, 2.3, cloth, 4); word(m, words, (-1.24 * (len(words) - 1) * 1.7 / 2 , -3.1, 11.0), 0.01, "nwht", across=True) if False else None; m.on("Lit", material="Neon", ao=False); m.box((8.8, .2, 5.2), (0, 2.2, 4.4), bevel=0, **KW("winw")); m.on("Main"); [chochin(m, (s * 6.1, -3.6, 10.3), 1.05, "lred") for s in (-1, 1)]; [(m.cyl(.95, .4, (x, -5.2, 2.3), n=10, bevel=.08, **KW(cloth)), m.cyl(.22, 2.4, (x, -5.2, 0), n=6, bevel=0, **KW("tslate"))) for x in (-2.8, 0, 2.8)]
    if what == "ramen": [(m.lathe([(.5, 0), (1.15, .7), (1.2, .85), (0, .8)], (x, -1.7, 4.4), n=12, smooth=False, **KW("tred")), m.ball((.5, .45, .3), (x + .2, -1.8, 5.2), sub=1, **KW("nora"))) for x in (-2.6, 1.2)]; m.lathe([(1.2, 0), (1.3, 1.9), (0, 2.0)], (3.4, .6, 4.4), n=12, smooth=False, **KW("tkerb"))
    if what == "taiyaki":
        for i, x in enumerate((-3.2, -.6, 2.0)): with_ = moved(m, mat((x, -1.9, 5.0), (-.5, 0, 0))); with_.__enter__(); m.ball((1.05, .42, .72), (0, 0, 0), sub=2, **KW("nora")); m.slab([(0, 0), (.9, -.6), (.75, 0), (.9, .6)], .3, (.85, .15, 0), FRONT, bevel=.05, **KW("nora")); m.ball(.12, (-.55, -.36, .16), sub=0, **KW("tink")); with_.__exit__(None, None, None)
        m.ball((2.9, 1.1, 1.8), (0, -3.2, 14.0), sub=2, **KW("nora")); m.slab([(0, 0), (2.4, -1.6), (1.9, 0), (2.4, 1.6)], .9, (2.3, -2.8, 14.0), FRONT, bevel=.14, **KW("nora")); [m.ball((.3, .2, .34), (-1.7, -4.05, 14.5), sub=1, **KW("tink"))]; [ear(m, (-1.4 + q, -3.2, 15.2), 1.2, 1.4, .7, (0, q * .3, 0), "nora", inner="tpaper") for q in (-.7, .7)]
    if what == "dango": [(m.tube([(x, -1.8, 4.5), (x, -1.8, 7.4)], .07, 3, "twood_hi"), [m.ball(.46, (x, -1.8, 5.1 + .85 * j), sub=1, **KW(c_)) for j, c_ in enumerate(("ngrn", "nwht", "lpink"))]) for x in (-3.4, -2.2, -1.0)]; [m.ball((.7, .7, .55), (x, y, z), sub=2, **KW("nwht")) for x, y, z in ((1.6, -1.8, 4.9), (2.9, -1.8, 4.9), (2.25, -1.8, 5.8))]
    return m
def vending():
    m = Model("TokyoVending", 645); g = random.Random(4)
    for i, (x, c_, w) in enumerate(((-3.3, "nblu", "nwht"), (0, "nred", "nwht"), (3.3, "nwht", "npink"))):
        m.box((3.1, 2.8, 7.2), (x, 0, 0), bevel=.2, **KW(c_)); m.on("Lit", material="Neon", ao=False); m.box((2.5, .2, 3.5), (x, -1.42, 3.1), bevel=0, **KW("winc")); m.on("Main")
        for r in range(3): m.box((2.4, .3, .1), (x, -1.55, 3.2 + r * 1.15), bevel=0, **KW("tkerb")); [m.cyl(.2, .72, (x - .85 + q * .57, -1.62, 3.3 + r * 1.15), n=6, bevel=0, **KW(g.choice(("nora", "ngrn", "npink", "nyel", "nvio", "tred")))) for q in range(4)]
        m.box((1.9, .2, .8), (x, -1.45, .8), bevel=.05, **KW("tink")); m.box((.4, .15, 1.0), (x + .95, -1.45, 1.9), bevel=0, **KW("tink")); glow(m); m.box((2.5, .14, .22), (x, -1.45, 6.75), bevel=0, **KW(w)); m.on("Main"); [ear(m, (x + s * .9, 0, 7.1), 1.1, 1.1, .7, (0, s * .2, 0), c_, inner="lpink") for s in (-1, 1)]
    m.cyl(.8, 2.2, (5.9, -.2, 0), n=10, bevel=.1, **KW("tteal")); return m
def gacha():
    m = Model("TokyoGacha", 647); g = random.Random(9); m.box((10, 3, .8), (0, 0, 0), bevel=.12, **KW("tink"))
    for r in range(2):
        for i, c_ in enumerate(("npink", "nyel", "ncyan", "ngrn")): x, z = -3.6 + i * 2.4, .8 + r * 3.7; m.box((2.2, 2.4, 1.6), (x, 0, z), bevel=.14, **KW(c_)); m.lathe([(.5, 0), (.5, .15), (0, .2)], (x, -1.2, z + .8), FRONT, 9, smooth=False, **KW("nwht")); [m.ball(.40, (x + g.uniform(-.55, .55), g.uniform(-.6, .3), z + 1.9 + g.uniform(0, .9)), sub=1, **KW(g.choice(("nred", "nblu", "nora", "nvio", "nwht")))) for _ in range(7)]; m.box((2.2, 2.4, .35), (x, 0, z + 3.3), bevel=.08, **KW(c_)); [m.box((.14, .14, 1.8), (x + a, b, z + 1.55), bevel=0, **KW("nwht")) for a in (-1, 1) for b in (-1.1, 1.1)]
    m.box((10, 1, 1.6), (0, .3, 8.2), bevel=.2, **KW("tplum")); word(m, "ニャーニャー", (-3.6, -.25, 9.0), .95, "nyel", across=True, gap=1.5, r=.1); return m
def lamp(): 
    """a street lamp: a dark post with a cat-eared hood and a big paper lantern"""
    m = Model("TokyoLamp", 649); m.lathe([(1.2, -.4), (1.2, .5), (.75, .9), (.42, 1.5), (.36, 12.5), (0, 12.6)], n=10, smooth=False, **KW("tink")); m.lathe([(.38, 0), (.8, .2), (.38, .4)], (0, 0, 3), n=10, smooth=False, **KW("tgold"))
    for s in (-1, 1): m.tube([(0, 0, 12), (s * 1.6, 0, 13.3), (s * 3.2, 0, 13.0), (s * 3.4, 0, 12.4)], [.3, .26, .22, .2], 6, "tink"); chochin(m, (s * 3.4, 0, 12.4), 1.3, "lred" if s < 0 else "lcream", band="tgold" if s < 0 else None)
    m.ball((.7, .7, .7), (0, 0, 13.0), sub=2, **KW("tgold")); [ear(m, (s * .4, 0, 13.4), .7, .9, .4, (0, s * .3, 0), "tgold") for s in (-1, 1)]; return m
def toro():
    """a stone lantern"""
    m = Model("TokyoToro", 651); K = KW("tkerb"); m.lathe([(2.2, -.4), (2.2, .4), (1.5, .8), (.8, 1.2), (.75, 4.0), (1.7, 4.6), (1.7, 5.0)], n=6, smooth=False, **K); [m.box((.4, .4, 2.0), (1.2 * cos(a), 1.2 * sin(a), 5), (0, 0, a), bevel=.05, **K) for a in (TAU * i / 6 for i in range(6))]; glow(m); m.lathe([(1.0, 0), (1.0, 1.9)], (0, 0, 5.05), n=6, smooth=False, **KW("lcream")); m.on("Main"); m.lathe([(1.6, 0), (2.7, .1), (2.8, .5), (1.3, 1.3), (.5, 1.7), (.6, 2.2), (0, 2.8)], (0, 0, 6.9), n=6, smooth=False, **K); moss(m, (0, 0, 7.7), 1.2, 1.2, .3, .5, 8, 3, "jlime"); return m
def sakura(name, seed, H=17):
    """a cherry tree in full bloom, lit from below"""
    m = Model(name, seed); limb(m, spl([(0, 0, -.5, 1.9), (.8, .2, 3.2, 1.3), (-.4, -.2, H * .42, 1.05), (.6, 0, H * .62, .75)], 2), ("tink", "tbrick", "twood_hi"), 8, end="point"); B = ((.3, 6.6, .74), (2.0, 6.0, .66), (3.5, 7.0, .78), (5.1, 6.2, .70)); [limb(m, spl([(.2, 0, H * .46, .8), (cos(a) * L * .5, sin(a) * L * .5, H * (z - .10), .5), (cos(a) * L, sin(a) * L, H * z, .25)], 2), ("tink", "tbrick", "twood_hi"), 6, (.4, 1), "point") for a, L, z in B]
    m.on("Leaves"); crown(m, [((cos(a) * L, sin(a) * L, H * z + .8), (4.6, 4.3, 2.9), ("lpink", "npink", "lpink", "lpink")[i]) for i, (a, L, z) in enumerate(B)] + [((.4, 0, H * .95), (5.4, 5.0, 3.4), "lpink")], 260, 1.9); m.on("Main"); [chochin(m, (cos(a) * L, sin(a) * L, H * z - 2.6), .85, "lcream" if i % 2 else "lred", n=8) for i, (a, L, z) in enumerate(B)]; [m.tube([(cos(a) * L, sin(a) * L, H * z - 2.7), (cos(a) * L, sin(a) * L, H * z + .2)], .07, 3, "tink") for a, L, z in B]; m.lathe([(3.6, -.3), (3.8, .3), (3.4, .7), (0, .8)], n=10, smooth=False, **KW("tkerb")); return m
def bamboo():
    m = Model("TokyoBamboo", 655); g = m.rng; m.box((8, 3.4, 1.8), (0, 0, -.3), bevel=.2, **KW("twood"))
    for i in range(9):
        x, y, h = -3.4 + i * .85, g.uniform(-.9, .9), g.uniform(9, 14); lx = g.uniform(-.8, .8); m.tube([(x, y, 1), (x + lx * .4, y, h * .6), (x + lx, y, h)], [.30, .27, .16], 6, "jlime", hi="jlime_hi", lo="jleaf"); [m.lathe([(.32, 0), (.38, .1), (.32, .2)], (x + lx * .5 * t, y, h * t), n=6, smooth=False, **KW("jleaf")) for t in (.25, .5, .75)]; l = m.layer; m.on("Leaves"); [N.spade(m, (x + lx * t, y, h * t), (0, -.6, .6), (cos(a), sin(a), -.35), 1.7, .30, .2, tr("jlime" if k % 2 else "jleaf")) for t in (.62, .8, .97) for k, a in enumerate(g.uniform(0, TAU) + TAU * j / 4 for j in range(4))]; m.on(l)
    return m
def parasol():
    """red paper umbrellas over a bench"""
    m = Model("TokyoParasol", 657)
    for x, y, R, H, c_, c2 in ((0, 0, 5.4, 9.4, "tred", "nwht"), (6.6, 2.6, 3.8, 7.0, "lpink", "nwht")):
        m.tube([(x, y, 0), (x, y, H + 1.3)], .22, 6, "twood"); n = 16; vs = [(x, y, H + 1.2)] + [(x + R * k * cos(TAU * i / n), y + R * k * sin(TAU * i / n), H + dz) for k, dz in ((.55, .72), (.62, .60), (1, -.5)) for i in range(n)]; ks = [P[c_ + "_hi"]] + [mix(P[c_], P[c_ + "_hi"], .4 * (i % 2)) for i in range(n)] + [P[c2] * (1 if i % 2 else .94) for i in range(n)] + [mix(P[c_], P[c_ + "_lo"], .5 * (i % 2)) for i in range(n)]
        fs = [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n] for j in range(2) for i in range(n)]; raw(m, vs, fs, ks); raw(m, [(a, b, z - .12) for a, b, z in vs], [f[::-1] for f in fs], [k * .72 for k in ks]); m.ball((.4, .4, .5), (x, y, H + 1.5), sub=1, **KW("tgold")); m.lathe([(1.3, 0), (1.3, .5), (.4, .9)], (x, y, -.1), n=9, smooth=False, **KW("tkerb"))
    m.box((7.4, 2.6, .5), (0, -2.2, 1.7), bevel=.1, **KW("tred")); [m.box((.5, 2.2, 1.9), (s * 3, -2.2, 0), bevel=.08, **KW("twood")) for s in (-1, 1)]; m.lathe([(.3, 0), (.42, .5), (.38, .7)], (1.4, -2.2, 2.2), n=8, **KW("jlime")); m.ball((.5, .5, .4), (-1.0, -2.2, 2.5), sub=1, **KW("lpink")); return m
def taxi():
    """a cat taxi"""
    m = Model("TokyoTaxi", 659); m.box((12.4, 6.0, 2.7), (0, 0, 1.0), bevel=.6, **KW("nyel")); m.box((7.0, 5.4, 2.6), (.6, 0, 3.5), bevel=.6, taper=.82, **KW("nyel")); m.on("Lit", material="Neon", ao=False); [m.box((2.5, .15, 1.5), (x, s * 2.62, 3.95), (s * .17, 0, 0), bevel=0, **KW("winc")) for x in (-.9, 2.0) for s in (-1, 1)]; m.box((.15, 4.0, 1.6), (-2.66, 0, 3.85), (0, .24, 0), bevel=0, **KW("winc")); m.box((.15, 4.0, 1.6), (3.86, 0, 3.85), (0, -.24, 0), bevel=0, **KW("winc")); m.on("Main")
    for x in (-3.9, 3.9):
        for s in (-1, 1): m.cyl(1.35, .8, (x, s * 2.6 + (.4 if s < 0 else -.4) + (0 if s < 0 else .8), 1.2), FRONT, n=14, bevel=.12, **KW("tink")); m.cyl(.7, .1, (x, s * 3.02 + (0 if s < 0 else .1), 1.2), FRONT, n=10, bevel=0, **KW("tkerb"))
    [ear(m, (-1.0, s * 1.7, 5.8), 1.5, 1.6, 1.0, (-s * .22, 0, PI / 2 * -1), "nyel", inner="lpink") for s in (-1, 1)]; m.box((1.2, 2.4, .9), (.8, 0, 5.95), bevel=.15, **KW("tink")); glow(m); [m.ball((.3, .62, .55), (-6.15, s * 2.0, 2.6), sub=1, **KW("nwht")) for s in (-1, 1)]; [m.box((.2, 1.1, .5), (6.2, s * 2.0, 2.4), bevel=0, **KW("nred")) for s in (-1, 1)]; m.box((.12, 1.8, .5), (.14, 0, 6.15), bevel=0, **KW("nora")); m.on("Main")
    m.box((.3, 3.0, .7), (-6.2, 0, 1.5), bevel=.08, **KW("tink")); [m.box((9.6, .12, .55), (0, s * 3.02, 2.2), bevel=0, **KW("ngrn")) for s in (-1, 1)]; [pawp(m, .7, (.5, s * 3.05, 2.9), (PI / 2, 0, 0 if s < 0 else PI), .1, "tink") for s in (-1, 1)]; [m.tube([(-6.3, s * .4, 2.6), (-6.4, s * 1.7, 2.3 - k * .3)], .05, 3, "tink") for s in (-1, 1) for k in (0, 1)]; return m
def scooter():
    m = Model("TokyoScooter", 661); [m.lathe([(.55, -.25), (1.0, -.25), (1.1, 0), (1.0, .25), (.55, .25)], (x, 0, 1.0), FRONT, 14, smooth=False, **KW("tink")) for x in (-2.5, 2.5)]; m.box((3.4, 1.5, .5), (0, 0, 1.0), bevel=.14, **KW("lpink")); m.box((2.6, 1.6, 1.9), (1.8, 0, 1.4), bevel=.4, **KW("lpink")); m.box((2.6, 1.4, .45), (1.7, 0, 3.3), bevel=.18, **KW("tink")); m.box((.5, 1.7, 3.1), (-1.8, 0, 1.2), (0, -.22, 0), bevel=.18, **KW("lpink")); m.tube([(-2.5, 0, 1.0), (-2.2, 0, 4.4)], .2, 6, "tkerb"); m.tube([(-1.9, -1.3, 4.6), (-2.3, 0, 4.4), (-1.9, 1.3, 4.6)], .16, 5, "tink"); glow(m); m.ball((.35, .5, .5), (-2.5, 0, 3.9), sub=1, **KW("nyel")); m.on("Main"); m.box((1.8, 1.9, 1.7), (3.6, 0, 3.0), bevel=.2, **KW("tred")); [pawp(m, .6, (3.6, s * .97, 3.9), (PI / 2, 0, 0 if s < 0 else PI), .08, "nwht") for s in (-1, 1)]; [ear(m, (-2.2, s * .8, 4.6), .7, .8, .5, (0, 0, -PI / 2), "lpink") for s in ()]; return m
def pole():
    """a power pole with a tangle of wires, a transformer and a lamp: no street here without one"""
    m = Model("TokyoPole", 663); m.tube([(0, 0, -.5), (0, 0, 30)], [.75, .5], 8, "tkerb"); [m.box((8.4, .5, .5), (0, 0, z), bevel=.06, **KW("tslate")) for z in (24, 26.6)]; [m.lathe([(.2, 0), (.34, .2), (.2, .5), (.3, .7), (0, .9)], (x, 0, z + .5), n=6, smooth=False, **KW("nwht")) for z in (24, 26.6) for x in (-3.8, -2, 2, 3.8)]; m.cyl(1.35, 3.0, (1.9, 0, 19.4), n=10, bevel=.2, **KW("tslate")); m.box((1.6, 1.0, 2.2), (-.2, -1.0, 6), bevel=.12, **KW("tslate")); m.tube([(0, 0, 17), (-1.8, 0, 18), (-3.6, 0, 17.6)], .18, 5, "tslate"); m.lathe([(.5, 0), (1.2, -.5), (1.25, -.8)], (-3.8, 0, 17.8), n=10, **KW("tslate")); glow(m); m.ball((.8, .8, .5), (-3.8, 0, 17.0), sub=1, **KW("winw")); m.on("Main")
    for x, z in ((-3.8, 27.5), (3.8, 27.5), (-2, 24.9), (2, 24.9)): m.tube([(x, 20 * (t * 2 - 1), z - 2.6 * (1 - (1 - 2 * t) ** 2) * 0 - 1.8 * abs(2 * t - 1) ** 1.5) for t in np.linspace(0, 1, 9)], .08, 3, "tink")
    for i, (z, c_) in enumerate(((12.4, "npink"), (9.4, "ncyan"))): m.box((2.8, .6, 2.4), (1.7, -.2, z), bevel=.14, **KW("tink")); (pawsign(m, .85, (1.7, -.5, z + 1.2), c_) if i else catface(m, (1.7, -.5, z + 1.2), .8, c_, c_, "nwht", ring=False))
    return m
def signlight(name, seed, w, c_, b_):
    """a light box standing on the pavement"""
    m = Model(name, seed); H = len(w) * 2.0 + 1.6; m.box((3.0, 1.5, .6), (0, 0, 0), bevel=.1, **KW("tink")); m.box((2.8, 1.3, H), (0, 0, .5), bevel=.2, **KW(b_)); [word(m, w, (0, f * .66, H - .9), 1.7, c_, (-f, 0, 0), (0, f, 0), gap=1.18) for f in (-1, 1)]; [frame(m, [(-1.2, f * .7, .8), (1.2, f * .7, .8), (1.2, f * .7, H + .2), (-1.2, f * .7, H + .2)], .1, c_) for f in (-1, 1)]; return m
def crossing():
    m = Model("TokyoSignal", 669); m.tube([(0, 0, -.4), (0, 0, 15)], [.45, .32], 8, "tslate"); m.tube([(0, 0, 14), (-5, 0, 15), (-8.6, 0, 15)], .25, 6, "tslate"); m.box((5.4, 1.2, 1.9), (-7.4, -.2, 13.6), bevel=.3, **KW("tink")); glow(m); [m.cyl(.62, .2, (-9 + i * 1.6, -.8, 14.55), FRONT, n=12, bevel=0, **KW(c_)) for i, c_ in enumerate(("ngrn", "nora", "nred"))]; m.on("Main"); m.box((1.6, 1.2, 3.4), (-1.0, -.4, 6.4), bevel=.2, **KW("tink")); glow(m); m.box((1.1, .12, 1.2), (-1.0, -1.05, 6.8), bevel=0, **KW("ngrn")); m.box((1.1, .12, 1.2), (-1.0, -1.05, 8.3), bevel=0, col="7A2A3A", hi="7A2A3A", lo="7A2A3A"); m.on("Main"); [ear(m, (-8.9 + q, -.2, 15.3), .9, 1.0, .6, (0, s * .2, 0), "tink") for s, q in ((-1, 0), (1, 3))]; return m
def drums():
    m = Model("TokyoDrums", 671)
    for x, y, r, z in ((0, 0, 3.4, 5.4), (6.0, .6, 2.2, 3.6)): m.lathe([(r * .86, -r * .8), (r * .98, -r * .4), (r * 1.06, 0), (r * .98, r * .4), (r * .86, r * .8)], (x, y, z), FRONT, 18, **KW("tred")); [(m.cyl(r * .88, .2, (x, y + f * r * .8 + (.2 if f > 0 else 0), z), FRONT, n=18, bevel=.05, **KW("tpaper")), [m.ball(.17 * r / 2.5, (x + cos(a) * r * .9, y + f * r * .74, z + sin(a) * r * .9), sub=0, **KW("tgold")) for a in (TAU * i / 14 for i in range(14))]) for f in (-1, 1)]; pawp(m, r * .5, (x, y - r * .8 - .22, z), FRONT, .1, "tink"); [m.box((.6, r * 1.7, .7), (x + s * r * .6, y, z - r - .6), bevel=.1, **KW("twood")) for s in (-1, 1)]; [m.box((.6, .6, z - r + .6), (x + s * r * .6, y + f * r * .7, -.2), bevel=.08, **KW("twood")) for s in (-1, 1) for f in (-1, 1)]
    [m.tube([(1.0 + i, -4.2, 2.6), (3.2 + i, -4.6, 3.4)], [.16, .22], 5, "tpaper") for i in (0, .8)]; return m
def koipond():
    m = Model("TokyoKoiPond", 673); pool(m, 11, "water", "Water", "tkerb", .6, 18); g = m.rng
    for i, (x, y, a, c1, c2) in enumerate(((-3, -1.5, .4, "nora", "nwht"), (3.4, 1.4, 2.6, "nwht", "nred"), (.4, -4.0, -.5, "nyel", "nwht"), (-1.4, 3.6, 3.4, "nwht", "nora"))):
        with moved(m, mat((x, y, .34), (0, 0, a))): m.ball((1.5, .55, .22), (0, 0, 0), sub=2, **KW(c1)); m.ball((.55, .42, .22), (.3, .05, .05), sub=1, **KW(c2)); raw(m, [(-1.3, 0, .05), (-2.5, .7, .05), (-2.1, 0, .05), (-2.5, -.7, .05)], [[0, 1, 2], [0, 2, 3], [2, 1, 0], [3, 2, 0]], [P[c1], P[c2 + "_hi"], P[c1], P[c2 + "_hi"]]); [raw(m, [(.5, s * .4, .05), (-.2, s * 1.1, .05), (-.1, s * .4, .05)], [[0, 1, 2], [2, 1, 0]], [P[c1]] * 3) for s in (-1, 1)]
    m.on("Leaves"); [m.slab([(0, 0)] + [(r * cos(i + t), r * sin(i + t)) for t in np.linspace(.22, TAU - .22, 12)], .16, (x, y, .24), col="jteal" if i % 2 else "jlime", bevel=.05, hi="jlime_hi", lo="jleaf_lo") for i, (x, y, r) in enumerate(((-6, 1.6, 1.6), (6.4, -2.2, 1.7), (1.0, 6.0, 1.4), (-5, -4.4, 1.3)))]; bloom(m, (-6, 1.6, .6), (0, -.2, 1), 1.0, "lpink", 7, "nyel"); bloom(m, (6.4, -2.2, .6), (0, -.2, 1), 1.1, "lpink", 7, "nyel"); m.on("Main"); x, y = 9.6, 6.4; toro_ = moved(m, mat((x, y, 0), (0, 0, 0), .8)); toro_.__enter__(); t = toro(); [m.L.setdefault(k, dict(v=[], f=[], c=[], s=[])) for k in t.L]; 
    for k, L in t.L.items(): D = m.L[k]; b = len(D["v"]); D["v"] += L["v"]; D["f"] += [[b + i for i in f] for f in L["f"]]; D["c"] += L["c"]; D["s"] += L["s"]; m.flags.setdefault(k, {}).update(t.flags.get(k, {}))
    toro_.__exit__(None, None, None); return m
def crates():
    m = Model("TokyoCrates", 675); [(m.box((2.8, 2.0, 1.6), (x, y, z), (0, 0, r), bevel=.1, **KW(c_)), m.box((2.4, 1.6, .2), (x, y, z + 1.5), (0, 0, r), bevel=0, **KW("tink"))) for x, y, z, r, c_ in ((0, 0, 0, .1, "nyel"), (0, 0, 1.6, -.1, "nred"), (3.0, .4, 0, -.2, "nblu"))]; [m.cyl(.24, 1.1, (3.0 + (i % 3 - 1) * .7, .2 + (i // 3) * .6, 1.5), n=6, bevel=0, **KW("ngrn")) for i in range(6)]; m.cyl(.9, 2.6, (-2.6, .2, 0), n=10, bevel=.12, **KW("tteal")); m.lathe([(1.3, 0), (1.5, 1.5), (1.2, 1.6), (0, 1.5)], (.6, -2.4, 0), n=10, smooth=False, **KW("tbrick")); m.leaves((.6, -2.4, 2.6), (1.4, 1.4, 1.2), n=70, size=.8, col="jleaf", hi="jleaf_hi", lo="jleaf_lo"); return m
def flags():
    """shop banners on bamboo poles"""
    m = Model("TokyoBanners", 677)
    for i, (x, c_, w, k) in enumerate(((-3, "tred", RAMEN, "nwht"), (0, "tnavy", CAT + CAT, "nyel"), (3, "lpink", CAFE + "", "nwht"))): m.tube([(x - 1.2, 0, -.3), (x - 1.2, 0, 12.6)], .16, 5, "jlime"); m.box((2.6, .16, 9), (x + .2, 0, 3), (0, 0, 0), bevel=0, **KW(c_)); m.tube([(x - 1.3, 0, 12.1), (x + 1.5, 0, 12.1)], .1, 4, "jlime"); [word(m, w, (x + .2, f * .08, 10.7), 1.55, k, (-f, 0, 0), (0, f, 0), gap=1.3) for f in (-1, 1)]; m.lathe([(.9, -.1), (.9, .5), (.3, .8)], (x - 1.2, 0, 0), n=8, smooth=False, **KW("tkerb"))
    return m
def puddle(name, seed, c1, c2):
    """a puddle that mirrors the signs"""
    m = Model(name, seed); o = poolpts(5.2, 20, seed); m.on("Glass", ao=False, transparency=.25); vs = [(0, 0, .2)] + [(x * .6, y * .6, .2) for x, y in o] + [(x, y, .19) for x, y in o]; n = len(o); cs = [mix(P[c1], P["tink"], .25)] + [mix(P[c1 if sin(x * 1.1) > 0 else c2], P["tink"], .35 + .2 * sin(y * 2)) for x, y in o] + [mix(P[c2 if i % 5 < 2 else c1], P["tink"], .55) for i in range(n)]; raw(m, vs, [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + i, 1 + n + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n] for i in range(n)], cs); return m
S_ = dict(TokyoLuckyCat=luckycat, TokyoGate=neongate, TokyoTorii=torii, TokyoShrine=shrine, TokyoPagoda=pagoda, TokyoStallRamen=lambda: yatai("TokyoStallRamen", 641, "troof", "tred", RAMEN, "ramen"), TokyoStallTaiyaki=lambda: yatai("TokyoStallTaiyaki", 642, "tteal", "nora", FISH, "taiyaki"), TokyoStallDango=lambda: yatai("TokyoStallDango", 643, "tplum", "lpink", CAFE, "dango"), TokyoVending=vending, TokyoGacha=gacha, TokyoLamp=lamp, TokyoToro=toro, TokyoSakuraA=lambda: sakura("TokyoSakuraA", 653), TokyoSakuraB=lambda: sakura("TokyoSakuraB", 654, 13), TokyoBamboo=bamboo, TokyoParasol=parasol, TokyoTaxi=taxi, TokyoScooter=scooter, TokyoPole=pole, TokyoSignA=lambda: signlight("TokyoSignA", 665, RAMEN, "nyel", "tred"), TokyoSignB=lambda: signlight("TokyoSignB", 666, CAT, "ncyan", "tplum"), TokyoSignal=crossing, TokyoDrums=drums, TokyoKoiPond=koipond, TokyoCrates=crates, TokyoBanners=flags, TokyoPuddleA=lambda: puddle("TokyoPuddleA", 5, "npink", "nblu"), TokyoPuddleB=lambda: puddle("TokyoPuddleB", 9, "ncyan", "nred"))
# ================================================================== the air
def lanternrow(name, seed, L, cols, r=1.5, n=9):
    """a string of lanterns right across the street"""
    m = Model(name, seed); strand(m, (-L / 2, 0, 0), (L / 2, 0, 0), 5.5, n, r, cols, band=None); return m
def flag_row(): 
    m = Model("TokyoFlagRow", 683); L = 130; f = lambda t: V((-L / 2 + L * t, 0, -20 * t * (1 - t))); m.tube([tuple(f(i / 10)) for i in range(11)], .1, 3, "tink"); cols = ("nred", "nyel", "ncyan", "npink", "ngrn", "nwht")
    for i in range(26): p = f((i + .5) / 26); raw(m, [(p.x - 1.5, 0, p.z), (p.x + 1.5, 0, p.z), (p.x, .1, p.z - 3.4)], [[0, 2, 1], [0, 1, 2]], [P[cols[i % 6]]] * 2 + [P[cols[i % 6] + "_hi"]])
    return m
def skylantern():
    """a paper lantern let go into the night, with a cat's face (drifts, Assets.Flyers)"""
    m = Model("SkyLantern", 685); glow(m); m.lathe([(1.5, 0), (1.75, 1.4), (1.8, 2.8), (1.45, 3.8), (.7, 4.3), (0, 4.4)], n=12, col="lcream", hi="lcream_hi", lo="nora"); m.on("Main"); m.lathe([(1.45, 0), (1.62, .12), (1.45, .24)], (0, 0, -.12), n=12, **KW("tred")); [m.slab([(-.55, 0), (.55, 0), (0, 1.2)], .2, (s * .8, .1, 3.8), (PI / 2, 0, 0), bevel=.03, **KW("nora")) for s in (-1, 1)]; [m.tube([(s * .65 + .26 * cos(a), -1.82, 2.3 + .2 * sin(a)) for a in np.linspace(0, PI, 5)], .07, 4, "tbrick") for s in (-1, 1)]; m.ball((.12, .1, .09), (0, -1.86, 1.95), sub=0, **KW("tbrick")); return m
def koi(name, seed, c1, c2, c3):
    """a dream koi that swims through the air (looks along -Y; its side fins are the wings)"""
    m = Model(name, seed); m.ball((.72, 1.9, .82), (0, 0, 0), sub=3, **KW(c1)); m.ball((.60, 1.6, .5), (0, -.1, -.36), sub=2, **KW("nwht")); [m.ball((a, b, .17), (x, y, z + .06), sub=2, **KW(c_)) for a, b, x, y, z, c_ in ((.42, .5, .1, -.9, .60, c2), (.5, .55, -.12, .5, .56, c2), (.26, .3, .35, -.2, .58, c3))]; eyes(m, .44, -1.45, .22, .17); [m.tube([(s * .25, -1.8, -.12), (s * .6, -2.2, -.25), (s * .55, -2.5, -.55)], [.06, .05, .02], 4, "tgold") for s in (-1, 1)]
    raw(m, [(0, -.6, .75), (0, -.2, 1.5), (0, .5, 1.45), (0, 1.0, .62)], [[0, 1, 2, 3], [3, 2, 1, 0]], [P[c2], P[c2 + "_hi"], P[c2 + "_hi"], P[c2]]); t = [(0, 1.7, 0), (.1, 3.0, 1.35), (0, 2.6, .1), (-.1, 3.1, -1.2)]; raw(m, t, [[0, 1, 2], [0, 2, 3], [2, 1, 0], [3, 2, 0]], [P[c1], P[c2 + "_hi"], P[c2], P[c2 + "_hi"]])
    for s, n in ((1, "WingL"), (-1, "WingR")): m.on(n, ao=False, two=True); o = [(s * .55, -.9, -.1), (s * 1.5, -.7, -.1), (s * 1.9, .1, -.1), (s * 1.2, .1, -.1), (s * .6, -.3, -.1)]; f = list(range(5)) if s > 0 else list(range(5))[::-1]; raw(m, o + [(a, b, z - .04) for a, b, z in o], [f, [i + 5 for i in f[::-1]]], [P[c2], P[c2 + "_hi"], P[c2 + "_hi"], P[c2 + "_hi"], P[c2]] * 2); m.on("Main")
    return m
def papercrane():
    m = Model("PaperCrane", 689); C = ("crane", "crane_hi", "crane_lo"); q = lambda vs, fs, k: raw(m, vs, fs + [f[::-1] for f in fs], [P[C[i % 3]] if isinstance(i, int) else i for i in k]); q([(0, -.8, 0), (.32, 0, .42), (0, .9, 0), (-.32, 0, .42), (0, 0, -.45)], [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [0, 3, 2, 1]], [0, 1, 0, 1, 2]); q([(.09, -.6, 0), (-.09, -.6, 0), (0, -1.6, 1.2), (0, -.5, .3)], [[0, 2, 3], [1, 3, 2], [0, 1, 2]], [0, 2, 1, 0]); q([(0, -1.6, 1.2), (.07, -1.58, 1.02), (-.07, -1.58, 1.02), (0, -2.15, .92)], [[0, 1, 3], [0, 3, 2]], [P["nred"], P["nred"], P["nred"], P["nred_hi"]]); q([(.1, .6, 0), (-.1, .6, 0), (0, 2.0, 1.1)], [[0, 1, 2]], [0, 2, 1])
    for s, n in ((1, "WingL"), (-1, "WingR")): m.on(n, ao=False, two=True); o = [(s * .1, -.7, .25), (s * 2.4, .1, .55), (s * .1, .7, .25), (s * 1.1, -.05, .48)]; F_ = [[0, 1, 3], [3, 1, 2], [0, 3, 2]]; F_ = F_ if s > 0 else [f[::-1] for f in F_]; raw(m, o + [(a, b, z - .05) for a, b, z in o], F_ + [[i + 4 for i in f[::-1]] for f in F_], [P["crane"], P["lpink"], P["crane_hi"], P["crane_lo"]] * 2); m.on("Main")
    return m
def hologram():
    """a great cat of light over the roofs"""
    m = Model("TokyoHoloCat", 691); m.on("Holo", material="Neon", ao=False, transparency=.45); K = lambda c_: dict(col=c_, hi=c_ + "_hi", lo=c_)
    f = lambda pts, r, c_: m.tube(pts, r, 5, c_, hi=c_ + "_hi", lo=c_, smooth=False)
    for y in (0,): f([(-9.2, y, 1), (-9.5, y, 10), (-4.2, y, 6.1), (0, y, 6.7), (4.2, y, 6.1), (9.5, y, 10), (9.2, y, 1), (7.6, y, -4.2), (3.2, y, -7.2), (-3.2, y, -7.2), (-7.6, y, -4.2), (-9.2, y, 1)], .42, "ncyan"); [f([(s * 5.8, y, .6), (s * 4.0, y, 2.6), (s * 2.2, y, .6)], .36, "nyel") for s in (-1, 1)]; [f([(0, y, -2.2), (s * 1.4, y, -3.6), (s * 3.1, y, -2.6)], .32, "npink") for s in (-1, 1)]; [f([(s * 6.4, y, -1.2 - k * 1.4), (s * 12.4, y, -.3 - k * 2.3)], .22, "ncyan") for s in (-1, 1) for k in (0, 1)]; [f([(s * 6.6, y, 6.2), (s * 8.4, y, 8.2), (s * 8.2, y, 4.4)], .26, "npink") for s in (-1, 1)]
    return m
def carpstreamers():
    """koi streamers on a pole"""
    m = Model("TokyoKoinobori", 693); m.tube([(0, 0, -.5), (0, 0, 25)], [.45, .25], 7, "tpaper"); m.ball(.8, (0, 0, 25.4), sub=2, **KW("tgold")); m.lathe([(1.9, -.4), (1.9, .5), (.6, 1.1)], n=9, smooth=False, **KW("tkerb"))
    for i, (z, L, c_) in enumerate(((21.6, 11, "tink"), (17.6, 9.4, "nred"), (14.0, 8, "nblu"), (10.8, 6.6, "lpink"))):
        n = 7; r = [L * k for k in (.115, .14, .145, .13, .105, .07)]; P_ = [(.8 + L * t, .5 * sin(t * 5 + i), z - .9 * t * t + .35 * sin(t * 7 + i)) for t in (0, .14, .34, .56, .78, .92)]; m.tube(P_, r, 9, c_, hi=c_ + "_hi", lo=c_ + "_lo"); m.lathe([(r[0] * 1.02, 0), (r[0] * 1.12, .2), (r[0] * 1.02, .4)], (P_[0][0] - .2, P_[0][1], z), (0, PI / 2, 0), 9, **KW("nwht")); [m.ball((L * .045, L * .02, L * .05), (P_[1][0], P_[1][1] + s * r[1] * .95, P_[1][2] + r[1] * .25), sub=1, **KW("nwht")) for s in (-1, 1)]; [m.ball((L * .022, L * .022, L * .026), (P_[1][0], P_[1][1] + s * r[1] * 1.08, P_[1][2] + r[1] * .25), sub=0, **KW("tink_lo" if False else "tink")) for s in (-1, 1)]
        e = P_[-1]; raw(m, [(e[0], e[1], e[2]), (e[0] + L * .22, e[1] + .3, e[2] + L * .15), (e[0] + L * .14, e[1], e[2]), (e[0] + L * .22, e[1] + .3, e[2] - L * .15)], [[0, 1, 2], [0, 2, 3], [2, 1, 0], [3, 2, 0]], [P[c_], P[c_ + "_hi"], P[c_], P[c_ + "_hi"]]); [m.lathe([(r[j] * 1.03, -.12), (r[j] * 1.07, 0), (r[j] * 1.03, .12)], P_[j], (0, PI / 2, 0), 9, **KW("nwht")) for j in (2, 3)]; m.tube([(0, 0, z + .2), (P_[0][0], P_[0][1], z)], .07, 3, "tpaper")
    return m
A_ = dict(TokyoLanternRowA=lambda: lanternrow("TokyoLanternRowA", 681, 150, ("lred", "lcream")), TokyoLanternRowB=lambda: lanternrow("TokyoLanternRowB", 682, 150, ("lred",), 1.3, 12), TokyoLanternRowC=lambda: lanternrow("TokyoLanternRowC", 684, 150, ("lpink", "lcream", "nvio"), 1.4, 10), TokyoFlagRow=flag_row, TokyoHoloCat=hologram, TokyoKoinobori=carpstreamers, SkyLantern=skylantern, DreamKoiA=lambda: koi("DreamKoiA", 686, "nwht", "nred", "tink"), DreamKoiB=lambda: koi("DreamKoiB", 687, "nora", "nwht", "nyel"), DreamKoiC=lambda: koi("DreamKoiC", 688, "nvio", "ncyan", "npink"), PaperCrane=papercrane)
SETS = dict(B=("zone_i", B_), S=("zone_i2", S_), A=("zone_i3", A_))
if __name__ == "__main__": f_, d_ = SETS[os.environ.get("SET", "B")]; main(os.environ.get("SHEET", f_), d_, px=440, cols=4, views=eval(os.environ.get("VIEWS", "((-24, 12),)")))
