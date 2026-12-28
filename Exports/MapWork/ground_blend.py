# The painted ground of the spawn and all six zones, with every border blended (owner request 2026-12-22): grass, paths and paving run into
# each other over about 90 studs, from the same world-space functions on both sides, so the two meshes meet in exactly the same colour.
# Replaces ground.py + ground_zones.py for these meshes (their helpers are still used). Positions are ROBLOX x, z.
# Run: blender -b -t 3 -P ground_blend.py -- [names]     -> out/ground_blend.glb ; -- look  -> renders/ground_blend.png
import sys, os; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_); LOOK = "look" in sys.argv; sys.argv = [a for a in sys.argv if a != "look"]
src = open(os.path.join(HERE_, "ground.py"), encoding="utf-8").read(); exec(compile(src[:src.index("def SpawnGround")], "ground.py", "exec"))
Z = [("Meadow", 240, 400), ("Desert", 400, 672), ("Snow", 672, 976), ("Coral", 976, 1328), ("Crystal", 1328, 1712), ("Castle", 1712, 2240)]; HALF = 46
G = dict(   # ground, hi, lo, path, path hi, path lo, stones, stones hi, share of stones, tint of the grass, of the path (both used to be the parts' colours)
    Meadow=("6CCB52", "A6E667", "3E9E4C", "F2DFC4", "FFF3DF", "D3B79C", "F2DFC4", "FFF3DF", .6, (1, 1, 1), (1, 1, 1)),
    Desert=("F6CC8E", "FFE6B0", "DE9F69", "FFE9C2", "FFF4DA", "E9BC86", "E9A878", "FFD3A6", .55, (1, 1, 1), (1, 1, 1)),
    Snow=("E8F0FF", "FFFFFF", "BACBEF", "CBD6F0", "E2EAFB", "A5B4DD", "AEB6D8", "DCE4F8", .5, (1, 1, 1), (1, 1, 1)),
    Coral=("FBE6C6", "FFF6E2", "E9C2A6", "BDEDE4", "E3FBF3", "8ACFD2", "8ED8D2", "D6F7EC", .75, (1, .933333, .839216), (1, 1, 1)),
    Crystal=("A892E0", "D9C6FA", "7D68C2", "DCD0F6", "F4ECFF", "A795DA", "C4B2EE", "F1E6FF", .7, (.807843, .745098, .941176), (.894118, .854902, .972549)),
    Castle=("A994D6", "B7A5DF", "9C87CC", "D6C7F0", "EFE8FA", "B09DDC", "FFFFFF", "FFFFFF", 0, (1, 1, 1), (1, 1, 1)))
G = {k: tuple(hx(x) if isinstance(x, str) else np.array(x, float) if isinstance(x, tuple) else x for x in v) for k, v in G.items()}
for k, g in G.items(): G[k] = tuple(x * g[9] for x in g[:3]) + tuple(x * g[10] for x in g[3:6]) + g[6:]
SPAWN_TINT, SPAWN_STONE = np.array((.941176, .886275, .839216)), np.array((.96470, .92549, .886275)); IX = {n: i for i, (n, a, b) in enumerate(Z)}
ss = lambda t: (lambda q: q * q * (3 - 2 * q))(np.clip(t, 0, 1)); hsh = lambda *k: random.Random(repr(k)).random()
def px_(n, z):
    _, a, b = Z[IX[n]]; amp = 15 if n == "Meadow" else 20; return amp * np.sin((z - a) / (b - a) * 6.28318 * (1 if n in ("Meadow", "Desert") else 2)) * np.clip((z - a) / 30, 0, 1) * np.clip((b - z) / 24, 0, 1)
def base_(x, z, x0=0): return np.abs(x - x0) * .94 - 8.5 - 1.1 * np.sin(z * .21) - .8 * np.sin(z * .47 + 1)
def path_(n):
    _, a, b = Z[IX[n]]
    if n == "Castle": return lambda x, z: base_(x, z) + 5.5 * ss((z - a) / 34)      # narrows until it is hidden under the carpet
    return lambda x, z: base_(x, z, px_(n, z)) if n == "Meadow" else smin(base_(x, z, px_(n, z)), np.hypot(x, z - (a + b) / 2) - 19.5, 9)
def spawn_(x, z):
    d = np.hypot(x - HUB[0], z - HUB[1]) - 33; t = ss((z - 178) / 58); d = smin(d, seg(x, z, (0, -96), (0, 262), 11.5) * (1 - t) + base_(x, z) * t); d = smin(d, np.hypot(x * .86, z + 100) - 29, 10); d = smin(d, seg(x, z, (-30, -127), (30, -127), 9), 8)
    for p in PLOTS: d = smin(d, seg(x, z, HUB, bed_end(p), 6.8), 9)
    d = smin(d, terrace(x, z), 6)      # (the paving reaches the shop's front, benches and pots stand on it; owner request 2026-12-27)
    return smin(d, seg(x, z, (-24, -118), (-194, -107), 6), 9)
def wave(x, z): return (nz(x, z, 21) * .8 + nz(x, z, 8) * .45) * 30
def zones(x, z, sharp=1.0):
    """how much of each zone's colours is seen here: [(zone, weight)]"""
    q = wave(x, z); o = []
    for i, (n, a, b) in enumerate(Z):
        lo = 1 if i == 0 else ss(.5 + (z - a + q) / (2 * HALF) * sharp); hi = 1 if i == len(Z) - 1 else 1 - ss(.5 + (z - b + q) / (2 * HALF) * sharp)
        if lo * hi > .002: o.append((n, float(lo * hi)))
    s = sum(w for _, w in o); return [(n, w / s) for n, w in o]
def grass_at(x, z, d, edge):
    n1 = nz(x, z, 38) * .8 + nz(x, z, 13) * .45; near = .38 * math.exp(-max(d, 0) / 5); e = .55 * math.exp(-max(edge, 0) / 13); r = 0
    for n, w in zones(x, z): g = G[n]; k = mix(g[0], g[1], np.clip(.30 + n1 * .7, 0, .75)); k = mix(k, g[2], np.clip(-n1 * .7 - .08, 0, .45)); r = r + w * mix(mix(k, g[2], near), g[2], e)
    return r
def path_at(x, z, d): t = np.clip(.5 + nz(x, z, 9) - .35 * math.exp(min(d, 0) / 2.5), 0, .9); return sum(w * mix(G[n][5], G[n][3], t) for n, w in zones(x, z))
def lines(a, b, step, fine, at):
    """grid lines from a to b: fine ones near the borders"""
    o = [a]
    while o[-1] < b - .01: s = fine if any(abs(o[-1] - q) < HALF + 18 for q in at) else step; o.append(min(o[-1] + s, b))
    if len(o) > 2 and o[-1] - o[-2] < fine * .5: o.pop(-2)
    return np.array(o)
def grid2(f, xs, zs):
    out = []; X, Z_ = np.meshgrid(xs, zs, indexing="ij"); F = f(X, Z_)
    for i in range(len(xs) - 1):
        for j in range(len(zs) - 1):
            c4 = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; q = []
            for a, b in zip(c4, c4[1:] + c4[:1]):
                fa, fb = F[a], F[b]; pa, pb = (xs[a[0]], zs[a[1]]), (xs[b[0]], zs[b[1]])
                if fa < 0: q.append(pa)
                if (fa < 0) != (fb < 0): t = fa / (fa - fb); q.append((pa[0] + (pb[0] - pa[0]) * t, pa[1] + (pb[1] - pa[1]) * t))
            if len(q) > 2: out.append(q)
    return out
# one field of flagstones from the plaza to the castle: cell 7 in the spawn, 5.6 in the zones
PT = [np.array((-140 + (i + .5 + hsh(1, i, j, 0) * .72 - .36) * 7.0, -64 + (j + .5 + hsh(1, i, j, 1) * .72 - .36) * 7.0)) for i in range(-11, 41) for j in range(-14, 43)]
PT += [np.array((-48 + (i + .5 + hsh(2, i, j, 0) * .72 - .36) * 5.6, 240 + (j + .5 + hsh(2, i, j, 1) * .72 - .36) * 5.6)) for i in range(18) for j in range(270)]; PTA = np.array(PT)
def paving(m, f, z0, z1, h, keep, col, medal=None):
    L = m.on("Stones", ao=False).L.setdefault("Stones", dict(v=[], f=[], c=[], s=[]))
    for id_, p in enumerate(PT):
        if not z0 <= p[1] < z1 or f(p[0], p[1]) > -1.5 or hsh(3, id_) > keep(p[1]): continue
        cell = 7.0 if p[1] < 236 else 5.6; gap = .55 + .55 * ss((p[1] - 150) / 90); poly = [p + np.array(d) * cell * 2 for d in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; ds = np.hypot(*(PTA - p).T)
        for o in np.nonzero((ds < cell * 2.7) & (ds > 1e-6))[0]: n = (PT[o] - p) / ds[o]; poly = clip(poly, p + n * (ds[o] / 2 - gap / 2), n)
        if len(poly) < 3: continue
        ctr = sum(poly) / len(poly); poly = [ctr + (v - ctr) * min(1, .2 + .8 * (1 if f(*v) < -.7 else np.clip(.86 - max(f(*v) + .7, 0) / cell, .2, 1))) for v in poly]
        if any(f(*v) > -.4 for v in poly) or (medal and np.hypot(ctr[0] - medal[0], ctr[1] - medal[1]) < medal[2] + 2): continue
        nn = len(poly); a = sum(poly[t][0] * -poly[(t + 1) % nn][1] + poly[(t + 1) % nn][0] * poly[t][1] for t in range(nn))
        if abs(a) / 2 < cell * cell * .22: continue
        k = col(ctr, hsh(4, id_)); b = len(L["v"]); inn = [ctr + (v - ctr) * (1 - .42 / max(np.linalg.norm(v - ctr), .5)) for v in poly]; L["v"] += [(v[0], -v[1], h * .3) for v in poly] + [(v[0], -v[1], h) for v in inn]
        top = list(range(b + nn, b + 2 * nn)); L["f"].append(top if a > 0 else top[::-1]); L["c"].append([k] * nn); L["s"].append(False); rim = mix(k, [1, 1, 1], .45)
        for t in range(nn): q = [b + t, b + (t + 1) % nn, b + nn + (t + 1) % nn, b + nn + t]; L["f"].append(q if a > 0 else q[::-1]); L["c"].append([rim] * 4); L["s"].append(False)
def stone_col(ctr, r): return sum(w * mix(G[n][6] if G[n][8] else G["Crystal"][6], G[n][7], r ** 1.5) for n, w in zones(ctr[0], ctr[1], 1.4))
def share(z):
    o = [G[n][8] for n, a, b in Z]; zs = [240, 400, 672, 976, 1328, 1712]
    v = o[0]
    for i, q in enumerate(zs[1:], 1): v = v + (o[i] - v) * float(ss(.5 + (z - q) / 80))
    return v
XS = np.arange(-92, 92.1, 184 / 30)
def SpawnGround():
    m = Model("SpawnGround", 4); rg = random.Random(8); ell = lambda x, z: (1 - np.hypot((x - CX) / (A + 6), (z - CZ) / (B + 6))) * 170; W = lambda z: float(ss((z - 165) / 75))
    xs = np.array(sorted(set(np.round(np.r_[np.arange(-250.4, -92.1, 8.8), XS, np.arange(100.8, 251, 8.8)], 4)))); zs = np.r_[np.arange(-210, 160, 10), np.arange(160, 240.1, 5)]
    def gc(x, z): w = W(z); return grass_at(x, z, float(spawn_(np.array(x), np.array(z))), ell(x, z) * (1 - w) + (92 - abs(x)) * w if abs(x) < 92 else ell(x, z))
    raw(m, "Grass", grid2(lambda x, z: np.maximum(np.minimum(-ell(x, z), np.hypot(x + 188, z + 124) - 13), z - 240.001), xs, zs), .03, gc)      # (the round bit: the foot of the rocks by the dock gate)
    pc = lambda x, z: mix(mix(c("path_lo"), c("path"), np.clip(.45 + nz(x, z, 9) * .9, .1, .9)) * SPAWN_TINT, path_at(x, z, float(spawn_(np.array(x), np.array(z)))), W(z))
    raw(m, "Path", grid2(spawn_, np.arange(-208, 140.1, 4), np.arange(-152, 240.1, 4)), .07, pc)
    paving(m, spawn_, -152, 240, .17, lambda z: 1 - .4 * float(ss((z - 170) / 75)), lambda p, r: mix(mix(c("path"), c("path_hi"), r ** 1.5) * SPAWN_STONE, stone_col(p, r), W(p[1])), (*HUB, 15))
    kerb(m, spawn_, -205.37, 143, -151.41, 243, 4.6, rg, lambda x, z: z > 239 or z < -135 and abs(x) < 51.6 or x < -190 or z > 172 and hsh(5, round(x * 3), round(z * 3)) < (z - 172) / 58); return m
def ground(n, name, seed):
    _, a, b = Z[IX[n]]; f = path_(n); m = Model(name, seed); zs = lines(a, b, 8, 4, (a, b)); at = lambda x, z: float(f(np.array(x), np.array(z)))
    raw(m, "Grass", grid2(lambda x, z: -np.ones_like(x), XS, zs), .03, lambda x, z: grass_at(x, z, at(x, z), 92 - abs(x))); raw(m, "Path", grid2(f, np.arange(-48, 48.1, 4), lines(a, b, 4, 4, ())), .07, lambda x, z: path_at(x, z, at(x, z))); paving(m, f, a, b, .15, share, stone_col)
    if n == "Crystal": tiles(m, "Stones", b - 48, b, f)
    return m
def tiles(m, layer, z0, z1, f):
    """the castle's checker floor; toward the crystals its tiles grow fewer and take on their colour"""
    a, b = Z[5][1], Z[5][2]; T = 12; W, L_ = hx("FBF7FF"), hx("C9B8EC"); L = m.L.setdefault(layer, dict(v=[], f=[], c=[], s=[]))
    for i in range(16):
        for j in range(round((z0 - a) / T), int((z1 - a) / T)):
            x, z = -96 + (i + .5) * T, a + (j + .5) * T; r = hsh(6, i, j); s = float(ss((z - a + 46) / 100)); k = mix(W if (i + j) % 2 else L_, hx("E7DDF7"), hsh(7, i, j) * .28); k = mix(k, G["Crystal"][1] if (i + j) % 2 else G["Crystal"][0], .62 * (1 - ss((z - a + 40) / 90)))
            if abs(x) < 6.5 or r > s * 1.02 or (z < a + 34 and f(x - 5.8 * np.sign(x), z) < .5): continue
            tw = (hsh(8, i, j) - .5) * .30 * (1 - s); sh = 1 - .22 * (1 - s) * hsh(9, i, j); q = len(L["v"]); hx0, hz0 = min(5.85, 92 - abs(x) + 0 if abs(x) + 5.85 > 92 else 5.85), 5.85; x0, x1 = max(x - 5.85, -92), min(x + 5.85, 92); cx, cz = (x0 + x1) / 2, z; hw = (x1 - x0) / 2 * sh; hd = 5.85 * sh; co, si = math.cos(tw), math.sin(tw)
            for g, h in ((0, .05), (.35, .15)): L["v"] += [(cx + u * (hw - g) * co - v * (hd - g) * si, -(cz + u * (hw - g) * si + v * (hd - g) * co), h) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            e = min(1, math.exp(-(92 - abs(x)) / 10) * .8); k = mix(k, hx("9C87CC"), e * .5); L["f"].append([q + 7, q + 6, q + 5, q + 4]); L["c"].append([k * (.97 + .03 * hsh(10, i, j, t)) for t in range(4)]); L["s"].append(False)
            for t in range(4): L["f"].append([q + (t + 1) % 4, q + t, q + 4 + t, q + 4 + (t + 1) % 4]); L["c"].append([mix(k, [1, 1, 1], .4)] * 4); L["s"].append(False)
def castle():
    m = Model("CastleGround", 9); _, a, b = Z[5]; f = path_("Castle"); at = lambda x, z: float(f(np.array(x), np.array(z)))
    raw(m, "Tiles", grid2(lambda x, z: -np.ones_like(x), XS, np.r_[np.arange(a, a + 80.1, 4), b]), .02, lambda x, z: mix(grass_at(x, z, at(x, z), 92 - abs(x)), hx("A994D6"), ss((z - a - 20) / 50))); raw(m, "Tiles", grid2(f, np.arange(-12, 12.1, 2), np.arange(a, a + 36.1, 4)), .04, lambda x, z: path_at(x, z, at(x, z)))
    tiles(m, "Tiles", a, b, f); R = hx("E94F86"); m.on("Carpet", ao=False); C = m.L.setdefault("Carpet", dict(v=[], f=[], c=[], s=[])); mid = (a + b) / 2
    def strip(x0, x1, z0, z1, h, col, n=24):
        for i in range(n):
            za, zb = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; q = len(C["v"]); C["v"] += [(x0, -za, h), (x1, -za, h), (x1, -zb, h), (x0, -zb, h)]; k = col if isinstance(col, np.ndarray) else c(col); C["f"].append([q + 3, q + 2, q + 1, q]); C["c"].append([k * (.94 if i % 2 else 1.0)] * 4); C["s"].append(False)
    strip(-7.6, 7.6, a + 3, b - 34, .19, "gold"); strip(-6.7, 6.7, a + 3.9, b - 34, .23, R); [strip(s * 5.6 - .22, s * 5.6 + .22, a + 5, b - 34, .26, "gold_hi", 1) for s in (-1, 1)]
    for i in range(14):
        z = a + 24 + i * 35
        if abs(z - mid) > 18 and z < b - 40: m.paw(2.0, (0, -z, .24), h=.05, col=hx("F98BB2"))
    return m
MK = dict(SpawnGround=SpawnGround, MeadowGround=lambda: ground("Meadow", "MeadowGround", 3), DesertGround=lambda: ground("Desert", "DesertGround", 11), SnowGround=lambda: ground("Snow", "SnowGround", 12), CoralGround=lambda: ground("Coral", "CoralGround", 13), CrystalGround=lambda: ground("Crystal", "CrystalGround", 14), CastleGround=castle)
if LOOK:
    kitmain = main; import kit; kit.main = lambda *a, **k: None; import rocks; bpy.ops.wm.read_factory_settings(use_empty=True); pl = []
    for n, f in MK.items(): m = f(); pl.append((m.objects(), 0, 0, 0)); print("TRIS", n, {k: sum(len(q) - 2 for q in L["f"]) for k, L in m.L.items()}, flush=True)
    rocks.shots("ground_blend", pl, [((-.1, -b + 175, 150), (0, -b - 25, 0), 26) for b in (240, 400, 672, 976, 1328, 1712)], (900, 480))
else: main("ground_blend", MK)
