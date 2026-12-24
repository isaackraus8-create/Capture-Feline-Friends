# The painted ground of the five new zones (Jungle to Galaxy), with the same code as ground_blend.py, so their borders blend like the others.
# The castle's end wall and a stone sill hide its border with the jungle. Run: blender -b -t 3 -P ground_new.py -- [names]  -> out/ground_new.glb ; -- look
import sys, os; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
_b = open(os.path.join(HERE_, "ground_blend.py"), encoding="utf-8").read(); exec(compile(_b[:_b.index("MK = dict(SpawnGround")].replace("HERE_ = os.path.dirname(os.path.abspath(__file__)); ", ""), "ground_blend.py", "exec"))
Z = [("Jungle", 2240, 2720), ("Cavern", 2720, 3200), ("Volcanic", 3200, 3680), ("Sky", 3680, 4160), ("Galaxy", 4160, 4640)]; o1 = (1, 1, 1)
G = dict(Jungle=("4FAE4A", "9EDC5A", "1F7A48", "D9BE8C", "F0DCAE", "A98A60", "B9C09C", "E2E6C4", .75, o1, o1), Cavern=("6E5B50", "97806A", "463A3E", "A88E72", "CDB592", "7C6656", "A8957F", "D8C6A6", .6, o1, o1),
    Volcanic=("5E4C5E", "8A7480", "3A2C42", "B49A96", "D6C0B4", "80686E", "8A7684", "C4AEB0", .7, o1, o1), Sky=("DCE4FF", "FFFFFF", "BFB4EE", "FFF0CC", "FFFBEC", "F0CFA6", "FFFFFF", "FFF3D0", .75, o1, o1), Galaxy=("9AA0BE", "C6CCE2", "6A7098", "7884B8", "AEBBE6", "565E92", "D6DCF2", "F6F8FF", .55, o1, o1))
G = {k: tuple(hx(x) if isinstance(x, str) else np.array(x, float) if isinstance(x, tuple) else x for x in v) for k, v in G.items()}; IX = {n: i for i, (n, a, b) in enumerate(Z)}
G["Crystal"] = G["Galaxy"]; HALF = 64      # wider borders than the old zones (owner 2026-12-23: blend them better)
SPOT = dict(Jungle=("7CC944", "2FA083"), Cavern=("6A8E5E", "4C4650"), Volcanic=("8A4A44", "4A3A54"), Sky=("FFD6EC", "A8E8D0"), Galaxy=("6FC8B8", "7A74B4"))      # patches of a second and third colour in the ground
_grass = grass_at
def grass_at(x, z, d, edge):
    k = _grass(x, z, d, edge); a = np.clip((nz(x + 300, z, 27) - .10) * 2.2, 0, 1); b = np.clip((nz(x, z + 700, 24) - .14) * 2.2, 0, 1)
    for n, w in zones(x, z): k = mix(k, hx(SPOT[n][0]), w * a * .50); k = mix(k, hx(SPOT[n][1]), w * b * .42)
    return k
def share(z): return float(sum(w * G[n][8] for n, w in zones(0, z)))
def stone_col(ctr, r): return sum(w * mix(G[n][6], G[n][7], r ** 1.5) for n, w in zones(ctr[0], ctr[1], 1.4))
PT = [np.array((-48 + (i + .5 + hsh(2, i, j, 0) * .72 - .36) * 5.6, 2236 + (j + .5 + hsh(2, i, j, 1) * .72 - .36) * 5.6)) for i in range(18) for j in range(432)]; PTA = np.array(PT)
def cracks(m, n, seed, lo, hi, count, w):
    """glowing cracks in the ground, away from the path"""
    _, a, b = Z[IX[n]]; f = path_(n); g = random.Random(seed); m.on("Glow", material="Neon", ao=False)
    for i in range(count):
        x, z = g.choice((-1, 1)) * g.uniform(24, 84), g.uniform(a + 14, b - 14); d = g.uniform(0, 6.28); p = [(x, z)]
        for j in range(g.randint(4, 7)): d += g.uniform(-.9, .9); s = g.uniform(3, 6); p.append((p[-1][0] + s * math.cos(d), p[-1][1] + s * math.sin(d)))
        p = [q for q in p if abs(q[0]) < 90 and a + 3 < q[1] < b - 3 and float(f(np.array(q[0]), np.array(q[1]))) > 2]
        if len(p) < 4: continue
        L, R = [], []
        for j, q in enumerate(p): u, v = p[max(j - 1, 0)], p[min(j + 1, len(p) - 1)]; dx, dz = v[0] - u[0], v[1] - u[1]; l = math.hypot(dx, dz) or 1; k = w * math.sin(math.pi * (j + .15) / (len(p) - .7)); L.append((q[0] - dz / l * k, q[1] + dx / l * k)); R.append((q[0] + dz / l * k, q[1] - dx / l * k))
        LL = m.L.setdefault("Glow", dict(v=[], f=[], c=[], s=[])); q0 = len(LL["v"]); LL["v"] += [(x, -z, .10) for pr in zip(L, R) for x, z in pr]
        for j in range(len(p) - 1): t = q0 + 2 * j; fc = [t, t + 1, t + 3, t + 2]; LL["f"] += [fc, fc[::-1]]; LL["c"] += [[hx(hi if j % 2 else lo)] * 2 + [hx(lo if j % 2 else hi)] * 2] * 2; LL["s"] += [False, False]
def stars(m, n, seed, count, cols):
    """little stars lying in the ground"""
    _, a, b = Z[IX[n]]; f = path_(n); g = random.Random(seed); m.on("Glow", material="Neon", ao=False); LL = m.L.setdefault("Glow", dict(v=[], f=[], c=[], s=[])); k = 0
    while k < count:
        x, z = g.uniform(-88, 88), g.uniform(a + 4, b - 4)
        if float(f(np.array(x), np.array(z))) < 1.5: continue
        r = g.uniform(.35, .95); t = g.uniform(0, 6); q0 = len(LL["v"]); nn = 8; LL["v"] += [(x + r * (1 if i % 2 == 0 else .34) * math.cos(t + 6.28318 * i / nn), -(z + r * (1 if i % 2 == 0 else .34) * math.sin(t + 6.28318 * i / nn)), .10) for i in range(nn)]; fc = list(range(q0, q0 + nn)); LL["f"].append(fc[::-1]); LL["c"].append([hx(cols[k % len(cols)])] * nn); LL["s"].append(False); k += 1
def creep(m):
    """the castle and the jungle run into each other (owner 2026-12-23): grass creeps over the last castle tiles, a few tiles lie lost in the grass"""
    nv = np.vectorize(lambda x, z, s: nz(float(x), float(z), s)); e = lambda x, z: (2240 - z) / 46 + .75 * (nv(x, z, 15) * 1.1 + nv(x + 90, z, 6) * .6) - .34 + .5 * np.clip((np.abs(x) - 60) / -60, -.3, 0)      # < 0 = grass
    raw(m, "Grass", grid2(lambda x, z: np.maximum(e(x, z), z - 2240.01), XS, np.arange(2192, 2240.1, 3)), .19, lambda x, z: grass_at(x, 2241, 9, 92 - abs(x)))
    L = m.L.setdefault("Stones", dict(v=[], f=[], c=[], s=[])); W, L_ = hx("FBF7FF"), hx("C9B8EC")
    for i in range(16):
        for j in range(5):
            x, z = -90 + i * 12, 2246 + j * 12; r = hsh(16, i, j)
            if abs(x) < 14 or abs(x) > 86 or r > .80 - .17 * j: continue
            tw = (hsh(18, i, j) - .5) * (.2 + .12 * j); sh = 5.6 * (.95 - .10 * j * hsh(19, i, j)); co, si = math.cos(tw), math.sin(tw); q = len(L["v"]); k = mix(W if (i + j) % 2 else L_, hx("9CC48A"), .10 + .09 * j)
            for w, h in ((0, .04), (.35, .15)): L["v"] += [(x + u * (sh - w) * co - v * (sh - w) * si, -(z + u * (sh - w) * si + v * (sh - w) * co), h) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            L["f"].append([q + 7, q + 6, q + 5, q + 4]); L["c"].append([k] * 4); L["s"].append(False)
            for t in range(4): L["f"].append([q + (t + 1) % 4, q + t, q + 4 + t, q + 4 + (t + 1) % 4]); L["c"].append([mix(k, [1, 1, 1], .4)] * 4); L["s"].append(False)
def new(n, seed):
    m = ground(n, n + "Ground", seed)
    if n == "Jungle": creep(m)
    if n == "Volcanic": cracks(m, n, 5, "FF6A1A", "FFC23A", 46, .55)
    return m
MK = {n + "Ground": (lambda n=n, i=i: new(n, 21 + i)) for i, (n, a, b) in enumerate(Z)}
if LOOK:
    import kit; kit.main = lambda *a, **k: None; import rocks; bpy.ops.wm.read_factory_settings(use_empty=True); pl = []
    for n, f in MK.items(): m = f(); pl.append((m.objects(), 0, 0, 0)); print("TRIS", n, {k: sum(len(q) - 2 for q in L["f"]) for k, L in m.L.items()}, flush=True)
    rocks.shots("ground_new", pl, [((-.1, -b + 175, 150), (0, -b - 25, 0), 26) for b in (2300, 2720, 3200, 3680, 4160, 4560)], (900, 480))
else: main("ground_new", MK)
