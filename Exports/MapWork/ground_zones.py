# The painted ground and paths of Cat Meadow to Cat Castle; the colours of two neighbours run into each other at their border.
# Positions are ROBLOX x, z. Run: blender -b -t 3 -P ground_zones.py -- [names] [--sheet]
import sys, os; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
src = open(os.path.join(HERE_, "ground.py"), encoding="utf-8").read(); exec(compile(src[:src.index("def SpawnGround")], "ground.py", "exec"))
Z = [("Meadow", 240, 400), ("Desert", 400, 672), ("Snow", 672, 976), ("Coral", 976, 1328), ("Crystal", 1328, 1712), ("Castle", 1712, 2240)]
G = dict(   # ground, hi, lo, path, path hi, path lo, stones, stones hi, share of stones
    Meadow=("6CCB52", "A6E667", "3E9E4C", "F2DFC4", "FFF3DF", "D3B79C", "F2DFC4", "FFF3DF", .6),
    Desert=("F6CC8E", "FFE6B0", "DE9F69", "FFE9C2", "FFF4DA", "E9BC86", "E9A878", "FFD3A6", .55),
    Snow=("E8F0FF", "FFFFFF", "BACBEF", "CBD6F0", "E2EAFB", "A5B4DD", "AEB6D8", "DCE4F8", .5),
    Coral=("FBE6C6", "FFF6E2", "E9C2A6", "BDEDE4", "E3FBF3", "8ACFD2", "8ED8D2", "D6F7EC", .75),
    Crystal=("A892E0", "D9C6FA", "7D68C2", "DCD0F6", "F4ECFF", "A795DA", "C4B2EE", "F1E6FF", .7),
    Castle=("D9CDEF", "EFE8FA", "B5A3DC", "D9CDEF", "EFE8FA", "B5A3DC", "FFFFFF", "FFFFFF", 0))
G = {k: tuple(hx(x) if isinstance(x, str) else x for x in v) for k, v in G.items()}; IX = {n: i for i, (n, a, b) in enumerate(Z)}
def px_(n, z):
    _, a, b = Z[IX[n]]; amp = 15 if n == "Meadow" else 20; return amp * np.sin((z - a) / (b - a) * 6.28318 * (1 if n in ("Meadow", "Desert") else 2)) * np.clip((z - a) / 30, 0, 1) * np.clip((b - z) / 24, 0, 1)
def path_(n):
    _, a, b = Z[IX[n]]
    def f(x, z):
        d = np.abs(x - px_(n, z)) * .94 - 8.5 - 1.1 * np.sin(z * .21) - .8 * np.sin(z * .47 + 1)
        return d if n == "Meadow" else smin(d, np.hypot(x, z - (a + b) / 2) - 19.5, 9)
    return f
def edge_mix(n, z, x, get):
    """the colour of zone n, running into the next zone over about 40 studs"""
    i = IX[n]; k = get(n); q = (nz(x, z, 17) * .8 + nz(x, z, 6) * .35) * 15
    for j, zb in ((i - 1, Z[i][1]), (i + 1, Z[i][2])):
        if j < 0 or j >= len(Z) or "Castle" in (Z[j][0], n): continue
        s = (z - zb) * (1 if j > i else -1) + q * max(0, 1 - abs(z - zb) / 34) * min(abs(z - zb) / 8, 1); w = min(max(.5 + s / 34, 0), 1); w = w * w * (3 - 2 * w); k = mix(k, get(Z[j][0]), w)
    return k
def ground(n, name, seed):
    _, a, b = Z[IX[n]]; f = path_(n); m = Model(name, seed); rg = random.Random(seed)
    def gc(x, z):
        n1 = nz(x, z, 38) * .8 + nz(x, z, 13) * .45; d = math.exp(-max(float(f(np.array(x), np.array(z))), 0) / 5); e = math.exp(-max(92 - abs(x), 0) / 13)
        def get(q): g = G[q]; k = mix(g[0], g[1], np.clip(.30 + n1 * .7, 0, .75)); k = mix(k, g[2], np.clip(-n1 * .7 - .08, 0, .45)); k = mix(k, g[2], .38 * d); return mix(k, g[2], .55 * e)
        return edge_mix(n, z, x, get)
    def pc(x, z):
        t = np.clip(.5 + nz(x, z, 9) - .35 * math.exp(min(float(f(np.array(x), np.array(z))), 0) / 2.5), 0, .9); return edge_mix(n, z, x, lambda q: mix(G[q][5], G[q][3], t))
    raw(m, "Grass", grid(lambda x, z: -np.ones_like(x), -92, 92, a, b, 8), .03, gc); raw(m, "Path", grid(f, -48, 48, a, b, 4), .07, pc)
    P["st_"], P["st_h"] = G[n][6], G[n][7]; flags(m, lambda x, z: np.maximum(np.maximum(f(x, z), z - (b - 1)), a + 1 - z), -46, 46, a, b, 5.6 if n != "Coral" else 4.6, 1.1 if n != "Coral" else .6, .15, rg, ("st_", "st_h"), G[n][8]); return m
def castle():
    m = Model("CastleGround", 9); _, a, b = Z[5]; rg = random.Random(5); T = 12; W, L_ = hx("FBF7FF"), hx("C9B8EC"); raw(m, "Tiles", [[(-92, a), (92, a), (92, b), (-92, b)]], .02, lambda x, z: hx("A994D6")); L = m.L["Tiles"]
    for i in range(16):
        for j in range(int((b - a) / T)):
            x, z = -96 + (i + .5) * T, a + (j + .5) * T; k = mix(W if (i + j) % 2 else L_, hx("E7DDF7"), rg.uniform(0, .28)); q = len(L["v"]); x0, x1 = max(x - 5.85, -92), min(x + 5.85, 92)
            if abs(x) < 6.5: continue
            for g, h in ((0, .05), (.35, .15)): L["v"] += [(x0 + g, -(z - 5.85 + g), h), (x1 - g, -(z - 5.85 + g), h), (x1 - g, -(z + 5.85 - g), h), (x0 + g, -(z + 5.85 - g), h)]
            e = min(1, math.exp(-(92 - abs(x)) / 10) * .8); k = mix(k, hx("9C87CC"), e * .5); L["f"].append([q + 7, q + 6, q + 5, q + 4]); L["c"].append([k * rg.uniform(.97, 1) for _ in range(4)]); L["s"].append(False)
            for t in range(4): L["f"].append([q + (t + 1) % 4, q + t, q + 4 + t, q + 4 + (t + 1) % 4]); L["c"].append([mix(k, [1, 1, 1], .4)] * 4); L["s"].append(False)
    R = hx("E94F86"); m.on("Carpet", ao=False); C = m.L.setdefault("Carpet", dict(v=[], f=[], c=[], s=[])); mid = (a + b) / 2
    def strip(x0, x1, z0, z1, h, col, n=24):
        for i in range(n):
            za, zb = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; q = len(C["v"]); C["v"] += [(x0, -za, h), (x1, -za, h), (x1, -zb, h), (x0, -zb, h)]; k = col if isinstance(col, np.ndarray) else c(col); C["f"].append([q + 3, q + 2, q + 1, q]); C["c"].append([k * (.94 if i % 2 else 1.0)] * 4); C["s"].append(False)
    strip(-7.6, 7.6, a + 3, b - 34, .19, "gold"); strip(-6.7, 6.7, a + 3.9, b - 34, .23, R); [strip(s * 5.6 - .22, s * 5.6 + .22, a + 5, b - 34, .26, "gold_hi", 1) for s in (-1, 1)]
    for i in range(14):
        z = a + 24 + i * 35
        if abs(z - mid) > 18 and z < b - 40: m.paw(2.0, (0, -z, .24), h=.05, col=hx("F98BB2"))
    return m
MK = dict(MeadowGround2=lambda: ground("Meadow", "MeadowGround2", 3), DesertGround=lambda: ground("Desert", "DesertGround", 11), SnowGround=lambda: ground("Snow", "SnowGround", 12), CoralGround=lambda: ground("Coral", "CoralGround", 13), CrystalGround=lambda: ground("Crystal", "CrystalGround", 14), CastleGround=castle)
main("ground_zones", MK, px=760, cols=3, views=((-90, 60),))
