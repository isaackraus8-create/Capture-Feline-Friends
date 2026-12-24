# A painted cover for the fishing island's terrain (second version, 2026-12-22: crisp shapes instead of blurry gradients). Heights were read off the
# terrain in Studio (data/island_heights.json, 4-stud grid); origin = (6000, 0, -2500). The terrain stays underneath and does the colliding.
# Layers: Sand (wet rim, dry sand, ripples, pebbles, shells), Grass (a thick turf with a scalloped edge, darker and lighter patches, tufts), Path (sand path, flagstones, kerb).
import sys, os, json; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_)
src = open(os.path.join(H_, "ground.py"), encoding="utf-8").read(); src = src[:src.index("def SpawnGround")].replace("if ar < cell * cell * .22: continue", "if ar < cell * cell * .30 or not convex(poly): continue")
def convex(q):
    k = [(b[0] - a[0]) * (d[1] - b[1]) - (b[1] - a[1]) * (d[0] - b[0]) for a, b, d in zip(q, q[1:] + q[:1], q[2:] + q[:2])]; return all(v > -1e-3 for v in k) or all(v < 1e-3 for v in k)
exec(compile(src, "ground.py", "exec"))
D = json.load(open(os.path.join(H_, "data", "island_heights.json"))); H = np.array(D["h"], float); X0, Z0, S = D["x0"], D["z0"], D["step"]; X1, Z1 = X0 + S * (H.shape[1] - 1), Z0 + S * (H.shape[0] - 1); PI = math.pi
def ht(x, z):
    a, b = (np.asarray(x, float) - X0) / S, (np.asarray(z, float) - Z0) / S; i, j = np.clip(a, 0, H.shape[1] - 1.001).astype(int), np.clip(b, 0, H.shape[0] - 1.001).astype(int); u, v = a - i, b - j
    return (H[j, i] * (1 - u) + H[j, i + 1] * u) * (1 - v) + (H[j + 1, i] * (1 - u) + H[j + 1, i + 1] * u) * v
def nzs(x, z, s, o=0): return np.vectorize(lambda a, b: noise.noise(V((a / s, b / s, 3.3 + o))))(x, z)
def path(x, z):
    d = 99
    for a, b, r in (((1, 56), (2, 40), 5), ((2, 40), (0, 12), 4), ((0, 12), (24, 0), 3.6), ((24, 0), (52, -6), 3.6), ((0, 12), (-24, 2), 3.6), ((-24, 2), (-54, -10), 3.6)): d = smin(d, seg(np.asarray(x, float), np.asarray(z, float), a, b, r), 4)
    return smin(d, np.hypot(x, np.asarray(z) - 10) - 8, 5)
def turf(x, z):      # < 0: grass. Roughly in studs from the 5.25 height line, so the edge is as wavy on flat ground as on slopes
    x, z = np.asarray(x, float), np.asarray(z, float); g = np.hypot(ht(x + 4, z) - ht(x - 4, z), ht(x, z + 4) - ht(x, z - 4)) / 8
    return np.clip((5.25 - ht(x, z)) / np.maximum(g, .16), -9, 9) + nzs(x, z, 13) * 2.2 + .34 * np.sin(x * 1.25 + 1.3 * np.sin(z * .5)) * np.sin(z * 1.25 + 1.3 * np.sin(x * .5))
paved = lambda x, z: np.maximum(path(x, z) + .5 * nzs(x, z, 5, 2), 3.0 - ht(x, z))
SAND, SHI, SLO, WET, WETLO = map(hx, ("FFE2AC", "FFF2D0", "EDBE84", "D9A878", "B98465"))
def drape(m, layer, f, st, off, col, box=(X0, X1, Z0, Z1), smooth=True):
    """the terrain's surface where f < 0, cut exactly at the edge, `off` above it"""
    m.on(layer, ao=False); L = m.L.setdefault(layer, dict(v=[], f=[], c=[], s=[])); idx = {}
    for q in grid(f, box[0], box[1], box[2], box[3], st):
        ix = []
        for x, z in q:
            k = (round(float(x), 3), round(float(z), 3))
            if k not in idx: idx[k] = len(L["v"]); L["v"].append((k[0], -k[1], float(ht(*k)) + off))
            if idx[k] not in ix: ix.append(idx[k])
        if len(ix) < 3: continue
        P_ = [L["v"][i] for i in ix]; a = sum(P_[i][0] * P_[(i + 1) % len(P_)][1] - P_[(i + 1) % len(P_)][0] * P_[i][1] for i in range(len(P_))); ix = ix if a > 0 else ix[::-1]
        L["f"].append(ix); L["c"].append([col(L["v"][i][0], -L["v"][i][1]) for i in ix]); L["s"].append(smooth)
def lip(m, layer, f, st, off, deep, out, top, bot, box=(X0, X1, Z0, Z1)):
    """a sloping rim along the edge f = 0: the turf ends in a thick lip instead of a paper edge"""
    L = m.L[layer]; e = .4
    for q in grid(f, box[0], box[1], box[2], box[3], st):
        for a, b in zip(q, q[1:] + q[:1]):
            fa, fb = float(f(*a)), float(f(*b))
            if abs(fa) > .16 or abs(fb) > .16 or np.hypot(a[0] - b[0], a[1] - b[1]) < .03: continue
            g = lambda p: np.array([float(f(p[0] + e, p[1]) - f(p[0] - e, p[1])), float(f(p[0], p[1] + e) - f(p[0], p[1] - e))]); n = [v / max(np.linalg.norm(v), 1e-6) for v in (g(a), g(b))]
            p = [(a[0], -a[1], float(ht(*a)) + off), (b[0], -b[1], float(ht(*b)) + off)]; o = [(c_[0] + k[0] * out, c_[1] + k[1] * out) for c_, k in zip((a, b), n)]; r = [(c_[0], -c_[1], float(ht(*c_)) - deep) for c_ in o]
            i = len(L["v"]); L["v"] += [p[0], p[1], r[1], r[0]]; w = V(p[1]) - V(p[0]); nr = w.cross(V(r[1]) - V(p[0])); ix = [i, i + 1, i + 2, i + 3]; cs = [top, top, bot, bot]
            if nr.x * n[0][0] - nr.y * n[0][1] < 0: ix, cs = ix[::-1], cs[::-1]
            L["f"].append(ix); L["c"].append(cs); L["s"].append(False)
def blob(m, layer, x, z, rx, rz, rot, off, h, col, rim, n=8, rg=random):
    """a flat painted patch lying on the ground, with a small sloping rim"""
    L = m.on(layer, ao=False).L.setdefault(layer, dict(v=[], f=[], c=[], s=[])); ca, sa = math.cos(rot), math.sin(rot); P_ = []
    for i in range(n): a = -2 * PI * i / n; k = rg.uniform(.86, 1.12); u, v = rx * k * math.cos(a), rz * k * math.sin(a); P_.append((x + u * ca - v * sa, z + u * sa + v * ca))
    b = len(L["v"]); L["v"] += [(p, -q, float(ht(p, q)) + off) for p, q in P_] + [(x + (p - x) * .84, -(z + (q - z) * .84), float(ht(x + (p - x) * .84, z + (q - z) * .84)) + off + h) for p, q in P_]
    L["v"].append((x, -z, float(ht(x, z)) + off + h * 1.3)); [(L["f"].append([b + n + i, b + n + (i + 1) % n, b + 2 * n]), L["c"].append([col] * 3), L["s"].append(False)) for i in range(n)]
    for i in range(n): j = (i + 1) % n; L["f"].append([b + i, b + j, b + n + j, b + n + i]); L["c"].append([rim, rim, col, col]); L["s"].append(False)
def ripple(m, x, z, l, w, rot, bend, rg):
    """a wind ripple in the sand: a low crescent ridge, light on top, shaded at its foot"""
    L = m.L["Sand"]; n = 6; ca, sa = math.cos(rot), math.sin(rot); b = len(L["v"])
    for i in range(n + 1):
        t = 2 * i / n - 1; q = w * (1 - t * t) + .02; c0 = bend * (1 - t * t)
        for k, up in ((-q, 0), (-.15 * q, .16), (q * .8, 0)): u, v = l * t, c0 + k; X, Z = x + u * ca - v * sa, z + u * sa + v * ca; L["v"].append((X, -Z, float(ht(X, Z)) + .10 + up * (1 - t * t)))
    for i in range(n):
        for k in (0, 1):
            f = [b + i * 3 + k, b + i * 3 + k + 1, b + i * 3 + k + 4, b + i * 3 + k + 3]; P_ = [V(L["v"][i_]) for i_ in f]; cs = [SHI, SHI, SHI, SHI] if k == 0 else [SAND, SLO, SLO, SAND]
            if (P_[1] - P_[0]).cross(P_[2] - P_[0]).z < 0: f, cs = f[::-1], cs[::-1]
            L["f"].append(f); L["c"].append(cs); L["s"].append(False)
def IslandGround():
    m = Model("IslandGround", 1); rg = random.Random(12)
    # sand in three crisp bands: under water / wet rim / dry
    wetline = lambda x, z: 1.15 + .35 * nzs(x, z, 7); under = lambda x, z: -3.6 - ht(x, z); shore = lambda x, z: ht(x, z) - wetline(x, z)
    def dry(x, z): n = float(nzs(x, z, 26)) * .8 + float(nzs(x, z, 9)) * .4; return mix(mix(SAND, SHI, np.clip(.25 + n, 0, .8)), SLO, np.clip(-n * .8 - .05, 0, .45))
    # (dry sand is left out under the turf)
    drape(m, "Sand", lambda x, z: np.maximum(-shore(x, z), -turf(x, z) - 2.5), 2, .10, dry); drape(m, "Sand", lambda x, z: np.maximum(shore(x, z), under(x, z)), 4, .06, lambda x, z: mix(WETLO, WET, np.clip((float(ht(x, z)) + 3) / 4, 0, 1)))
    lip(m, "Sand", lambda x, z: -shore(x, z), 2, .10, .02, .5, SHI, SLO)
    pts = []; free = lambda x, z, r, a, b: a < float(ht(x, z)) < b and float(turf(x, z)) > r and float(path(x, z)) > r and all(np.hypot(x - p[0], z - p[1]) > p[2] + r for p in pts)
    for i in range(2600):
        x, z = rg.uniform(X0 + 4, X1 - 4), rg.uniform(Z0 + 4, Z1 - 4)
        if len(pts) < 78 and free(x, z, 2.1, 1.9, 9): a = math.atan2(z, x) + PI / 2 + rg.uniform(-.3, .3); pts.append((x, z, 2.1)); [ripple(m, x - math.sin(a) * o, z + math.cos(a) * o, rg.uniform(1.5, 2.8), rg.uniform(.28, .42), a, rg.uniform(.25, .7), rg) for o in ((0, 1.05) if rg.random() < .6 else (0,))]
    n = 0
    for i in range(1500):       # pebbles and shell bits, in loose groups
        x, z = rg.uniform(X0 + 4, X1 - 4), rg.uniform(Z0 + 4, Z1 - 4)
        if n < 46 and free(x, z, .5, 1.3, 9):
            n += 1; m.on("Sand")
            for k in range(rg.randint(1, 3)): a, b = x + rg.uniform(-1.1, 1.1), z + rg.uniform(-1.1, 1.1); q = rg.uniform(.16, .36); m.ball((q, q * .8, q * .5), (a, -b, float(ht(a, b)) + .10), (0, 0, rg.uniform(0, 3)), sub=1, smooth=False, col=rg.choice(("stone", "stone_hi", "blossom_hi", "lilac_hi", "path_lo")))
    # turf
    G, GH, GL = hx("63C74E"), hx("8FDC5C"), hx("3FA052")
    def gcol(x, z): n = float(nzs(x, z, 34)) * .8 + float(nzs(x, z, 12)) * .4; e = float(turf(x, z)); k = mix(G, GH, np.clip(.25 + n * .8, 0, .75)); k = mix(k, GL, np.clip(-n * .8 - .05, 0, .4)); return mix(k, GH, .55 * math.exp(min(e, 0) / .5))
    lawn = lambda x, z: np.maximum(turf(x, z), -paved(x, z) + .15); drape(m, "Grass", lawn, 2, .34, gcol); lip(m, "Grass", lawn, 2, .34, .05, .42, GH, hx("2F8650")); pts = []; n = 0
    for i in range(3000):
        x, z = rg.uniform(X0 + 4, X1 - 4), rg.uniform(Z0 + 4, Z1 - 4); r = rg.uniform(.8, 2.1)
        if n < 64 and float(turf(x, z)) < -r - .8 and float(paved(x, z)) > r + 1 and all(np.hypot(x - p[0], z - p[1]) > p[2] + r + .8 for p in pts): n += 1; pts.append((x, z, r)); k = gcol(x, z); d = rg.random() < .5; c2 = mix(k, GH, .75) if d else mix(k, GL, .55); blob(m, "Grass", x, z, r * 1.25, r * .8, rg.uniform(0, 3), .36, .07, c2, mix(c2, k, .5), 9, rg)
    n = 0
    for i in range(6000):       # little tufts
        x, z = rg.uniform(X0 + 4, X1 - 4), rg.uniform(Z0 + 4, Z1 - 4)
        if n < 300 and float(turf(x, z)) < -.3 and float(paved(x, z)) > .7:
            n += 1; m.on("Grass"); y = rg.uniform(0, 6.28); b = float(ht(x, z)) + .30
            for k in (-1, 0, 1): m.blade((x + k * .2 * math.cos(y), -z + k * .2 * math.sin(y), b), rg.uniform(.55, .95), .13, (k * .28 * math.cos(y), k * .28 * math.sin(y)), col=G, hi="grass_hi", lo=GL, yaw=y)
    # path: packed sand, flagstones, kerb stones only where it crosses the grass
    drape(m, "Path", paved, 2, .20, lambda x, z: mix(hx("DDB98E"), hx("F3DDB6"), np.clip(.5 + float(nzs(x, z, 7)) * .9 - .35 * math.exp(float(min(paved(x, z), 0)) / .9), 0, 1)))
    m2 = Model("t", 3); m2.L = {}; flags(m2, lambda x, z: float(paved(x, z)) , X0, X1, Z0, Z1, 3.3, .42, .16, rg, ("path", "path_hi"), .92)
    kerb(m2, lambda x, z: np.maximum(paved(x, z), turf(x, z) + 0 * z), X0, X1, Z0, Z1, 2.5, rg, lambda x, z: float(turf(x, z)) > -.9)
    P2 = m.on("Path", ao=False).L["Path"]
    for L in m2.L.values(): b = len(P2["v"]); P2["v"] += [(p[0], p[1], p[2] + float(ht(p[0], -p[1])) + .22) for p in L["v"]]; P2["f"] += [[b + i for i in f] for f in L["f"]]; P2["c"] += L["c"]; P2["s"] += L["s"]
    return m
if __name__ == "__main__": main("island", dict(IslandGround=IslandGround), px=1100, cols=2, views=((-20, 55), (15, 24)))
