# The painted ground and paving of the spawn and Cat Meadow. Positions here are ROBLOX x, z (the model origin is the world origin): blender y = -z.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
CX, CZ, A, B = 0, 29.5, 240, 227.5            # the spawn bowl: an ellipse whose edge meets the valley (x 90) at z 240
HUB = (0, 55); PLOTS = [(s * 90, 55 + d) if d else (s * 130, 55) for s in (-1, 1) for d in (-92, 0, 92)]      # (bigger since 2026-12-25)
def seg(px, pz, a, b, r):
    ax, az = a; bx, bz = b; t = np.clip(((px - ax) * (bx - ax) + (pz - az) * (bz - az)) / ((bx - ax) ** 2 + (bz - az) ** 2), 0, 1); return np.hypot(px - ax - t * (bx - ax), pz - az - t * (bz - az)) - r
def smin(a, b, k=7.0): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def terrace(x, z): qx, qz = np.abs(x) - 47.5, np.abs(z + 129) - 8; return np.hypot(np.maximum(qx, 0), np.maximum(qz, 0)) + np.minimum(np.maximum(qx, qz), 0) - 6
def bed_end(p): d = np.array([HUB[0] - p[0], HUB[1] - p[1]], float); d /= np.linalg.norm(d); return tuple(np.array(p) + d * 29)
def spawn(x, z):
    d = np.hypot(x - HUB[0], z - HUB[1]) - 33; d = smin(d, seg(x, z, (0, -96), (0, 262), 11.5)); d = smin(d, np.hypot(x * .86, z + 100) - 29, 10); d = smin(d, seg(x, z, (-30, -127), (30, -127), 9), 8)
    for p in PLOTS: d = smin(d, seg(x, z, HUB, bed_end(p), 6.8), 9)
    d = smin(d, terrace(x, z), 6)      # (the paving reaches the shop's front, benches and pots stand on it; owner request 2026-12-27)
    return smin(d, seg(x, z, (-24, -118), (-194, -107), 6), 9)
def meadow_x(z): return 15 * np.sin((z - 240) / 160 * 6.28318) * np.clip((z - 240) / 30, 0, 1) * np.clip((400 - z) / 24, 0, 1)
def meadow(x, z): return np.abs(x - meadow_x(z)) * .94 - 8.5 - 1.1 * np.sin(z * .21) - .8 * np.sin(z * .47 + 1)
def grid(f, x0, x1, z0, z1, st):
    """triangles of the area f < 0, cut exactly at the edge"""
    out = []; xs = np.arange(x0, x1 + .01, st); zs = np.arange(z0, z1 + .01, st); X, Z = np.meshgrid(xs, zs, indexing="ij"); F = f(X, Z)
    for i in range(len(xs) - 1):
        for j in range(len(zs) - 1):
            c4 = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if all(F[k] >= 0 for k in c4): continue
            q = []
            for a, b in zip(c4, c4[1:] + c4[:1]):
                fa, fb = F[a], F[b]; pa, pb = (xs[a[0]], zs[a[1]]), (xs[b[0]], zs[b[1]])
                if fa < 0: q.append(pa)
                if (fa < 0) != (fb < 0): t = fa / (fa - fb); q.append((pa[0] + (pb[0] - pa[0]) * t, pa[1] + (pb[1] - pa[1]) * t))
            if len(q) > 2: out.append(q)
    return out
def raw(m, layer, polys, h, col, **fl):
    """flat faces looking up; col(x, z) -> colour"""
    m.on(layer, ao=False, **fl); L = m.L.setdefault(layer, dict(v=[], f=[], c=[], s=[])); idx = {}
    for q in polys:
        f = []
        for x, z in q:
            k = (round(x, 3), round(z, 3))
            if k not in idx: idx[k] = len(L["v"]); L["v"].append((x, -z, h))
            if idx[k] not in f: f.append(idx[k])
        if len(f) < 3: continue
        a = sum(L["v"][f[i]][0] * L["v"][f[(i + 1) % len(f)]][1] - L["v"][f[(i + 1) % len(f)]][0] * L["v"][f[i]][1] for i in range(len(f)))
        if a < 0: f = f[::-1]
        L["f"].append(f); L["c"].append([col(L["v"][i][0], -L["v"][i][1]) for i in f]); L["s"].append(True)
def nz(x, z, s): return noise.noise(V((x / s, z / s, 3.3)))
def grass(edge, path):
    def f(x, z):
        k = c("grass"); n = nz(x, z, 38) * .8 + nz(x, z, 13) * .45; k = mix(k, c("grass_hi"), np.clip(.30 + n * .7, 0, .75)); k = mix(k, c("grass_lo"), np.clip(-n * .7 - .08, 0, .45)); d = float(path(np.array(x), np.array(z))); k = mix(k, c("grass_lo"), .38 * math.exp(-max(d, 0) / 5)); e = edge(x, z); return mix(k, c("grass_lo"), .55 * math.exp(-max(e, 0) / 13))
    return f
def flags(m, f, x0, x1, z0, z1, cell, gap, h, rg, cols, keep=1.0, medal=None):
    """flagstones: cells round scattered points, pulled in, with a sloping light rim"""
    pts = {}
    for i in range(int((x1 - x0) / cell) + 1):
        for j in range(int((z1 - z0) / cell) + 1): pts[i, j] = np.array([x0 + (i + .5 + rg.uniform(-.36, .36)) * cell, z0 + (j + .5 + rg.uniform(-.36, .36)) * cell])
    L = m.on("Stones", ao=False).L.setdefault("Stones", dict(v=[], f=[], c=[], s=[]))
    for (i, j), p in pts.items():
        if f(p[0], p[1]) > -1.5 or rg.random() > keep: continue
        poly = [p + np.array(d) * cell * 2 for d in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for di in range(-2, 3):
            for dj in range(-2, 3):
                q = pts.get((i + di, j + dj))
                if q is None or (di == 0 and dj == 0): continue
                n = q - p; ln = np.linalg.norm(n); n = n / ln; poly = clip(poly, p + n * (ln / 2 - gap / 2), n)
        if len(poly) < 3: continue
        ctr = sum(poly) / len(poly); poly = [ctr + (v - ctr) * min(1, .2 + .8 * (1 if f(*(v)) < -.7 else np.clip(.86 - max(f(*v) + .7, 0) / cell, .2, 1))) for v in poly]
        if any(f(*v) > -.4 for v in poly) or (medal and np.hypot(ctr[0] - medal[0], ctr[1] - medal[1]) < medal[2] + 2): continue
        ar = abs(sum(poly[k][0] * poly[(k + 1) % len(poly)][1] - poly[(k + 1) % len(poly)][0] * poly[k][1] for k in range(len(poly)))) / 2
        if ar < cell * cell * .22: continue
        k = mix(c(cols[0]), c(cols[1]), rg.random() ** 1.5); b = len(L["v"]); nn = len(poly); inn = [ctr + (v - ctr) * (1 - .42 / max(np.linalg.norm(v - ctr), .5)) for v in poly]; L["v"] += [(v[0], -v[1], h * .3) for v in poly] + [(v[0], -v[1], h) for v in inn]
        a = sum(poly[t][0] * -poly[(t + 1) % nn][1] + poly[(t + 1) % nn][0] * poly[t][1] for t in range(nn)); top = list(range(b + nn, b + 2 * nn)); L["f"].append(top if a > 0 else top[::-1]); L["c"].append([k] * nn); L["s"].append(False); rim = mix(k, [1, 1, 1], .45)
        for t in range(nn): q = [b + t, b + (t + 1) % nn, b + nn + (t + 1) % nn, b + nn + t]; L["f"].append(q if a > 0 else q[::-1]); L["c"].append([rim] * 4); L["s"].append(False)
def clip(poly, o, n):
    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        da, db = np.dot(a - o, n), np.dot(b - o, n)
        if da <= 0: out.append(a)
        if (da < 0) != (db < 0) and abs(da - db) > 1e-9: out.append(a + (b - a) * da / (da - db))
    return out
def kerb(m, f, x0, x1, z0, z1, step, rg, skip=lambda x, z: False):
    """stones along the edge of the path"""
    segs = []; done = []; st = 1.5
    for q in grid(f, x0, x1, z0, z1, st):
        for a, b in zip(q, q[1:] + q[:1]):
            if abs(f(*np.array(a))) < .12 and abs(f(*np.array(b))) < .12 and np.hypot(a[0] - b[0], a[1] - b[1]) > .05: segs.append((np.array(a), np.array(b)))
    ends = {}
    for s_ in segs:
        for e in (0, 1): ends.setdefault((round(s_[e][0], 2), round(s_[e][1], 2)), []).append(s_)
    used = set(); chains = []
    for s0 in segs:
        if id(s0) in used: continue
        ch = [s0[0], s0[1]]; used.add(id(s0))
        for side in (1, 0):
            while True:
                p = ch[-1] if side else ch[0]; nx = next((s_ for s_ in ends.get((round(p[0], 2), round(p[1], 2)), []) if id(s_) not in used), None)
                if nx is None: break
                used.add(id(nx)); q = nx[1] if np.hypot(*(nx[0] - p)) < .02 else nx[0]; ch.append(q) if side else ch.insert(0, q)
        chains.append(np.array(ch))
    m.on("Kerb", ao=False)
    for ch in chains:
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(ch, axis=0).T))]; n = max(int(d[-1] / step), 1)
        if d[-1] < 3: continue      # (a scrap where the edge ran through a grid point: a stone there lies crooked)
        for i in range(n):
            t = (i + .5) * d[-1] / n; p = [np.interp(t, d, ch[:, k]) for k in (0, 1)]; a = [np.interp(max(t - 1.5, 0), d, ch[:, k]) for k in (0, 1)]; b = [np.interp(min(t + 1.5, d[-1]), d, ch[:, k]) for k in (0, 1)]
            if skip(*p): continue
            m.box((d[-1] / n * rg.uniform(.86, .95), rg.uniform(1.3, 1.6), rg.uniform(.42, .56)), (p[0], -p[1], -.12), (0, 0, math.atan2(-(b[1] - a[1]), b[0] - a[0])), "stone", bevel=.16, taper=.94, hi="stone_hi", lo="stone_lo")
    for k in ("Kerb",):       # the undersides are never seen
        L = m.L[k]; keep = [i for i, f_ in enumerate(L["f"]) if not all(L["v"][v][2] < -.05 for v in f_)]; L.update(f=[L["f"][i] for i in keep], c=[L["c"][i] for i in keep], s=[L["s"][i] for i in keep])
def SpawnGround():
    m = Model("SpawnGround", 4); rg = random.Random(8); ell = lambda x, z: (1 - np.hypot((x - CX) / (A + 6), (z - CZ) / (B + 6))) * 170
    area = lambda x, z: np.maximum(-ell(x, z), z - 240.0); raw(m, "Grass", grid(area, -180, 180, -120, 240, 10), .03, grass(lambda x, z: ell(x, z), spawn))
    pave = lambda x, z: np.maximum(spawn(x, z), z - 240.0); raw(m, "Path", grid(pave, -140, 112, -64, 240, 4), .07, lambda x, z: mix(c("path_lo"), c("path"), np.clip(.45 + nz(x, z, 9) * .9, .1, .9)))
    flags(m, pave, -140, 112, -64, 240, 7.0, .55, .17, rg, ("path", "path_hi"), 1, (*HUB, 15)); kerb(m, spawn, -141, 111, -63, 243, 4.6, rg, lambda x, z: z > 239.2 or z < -47 and abs(x) < 52 or x < -127); return m
def MeadowGround():
    m = Model("MeadowGround", 5); rg = random.Random(3); edge = lambda x, z: 92 - np.abs(x); raw(m, "Grass", grid(lambda x, z: -np.ones_like(x), -92, 92, 240, 400, 8), .03, grass(edge, meadow))
    raw(m, "Path", grid(meadow, -45, 45, 240, 400, 4), .07, lambda x, z: mix(c("path_lo"), c("path"), np.clip(.5 + nz(x, z, 9) - .35 * math.exp(min(float(meadow(np.array(x), np.array(z))), 0) / 2.5), 0, .9))); flags(m, lambda x, z: np.maximum(np.maximum(meadow(x, z), z - 399.0), 241.0 - z), -44, 44, 240, 400, 5.6, 1.1, .15, rg, ("path", "path_hi"), .6); return m
if __name__ == "__main__": main("ground", dict(SpawnGround=SpawnGround, MeadowGround=MeadowGround), px=900, cols=2, views=((0, 50),))
