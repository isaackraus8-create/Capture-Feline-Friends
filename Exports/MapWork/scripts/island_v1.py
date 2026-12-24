# A painted cover for the fishing island's terrain. Heights were read off the terrain in Studio (data/island_heights.json, 4-stud grid);
# origin = (6000, 0, -2500). The terrain stays underneath and does the colliding.
import sys, os, json; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_)
src = open(os.path.join(H_, "ground.py"), encoding="utf-8").read(); exec(compile(src[:src.index("def SpawnGround")], "ground.py", "exec"))
D = json.load(open(os.path.join(H_, "data", "island_heights.json"))); H = np.array(D["h"]); X0, Z0, S = D["x0"], D["z0"], D["step"]      # H[z][x]
def ht(x, z):
    a, b = (x - X0) / S, (z - Z0) / S; i, j = int(min(max(a, 0), H.shape[1] - 1.001)), int(min(max(b, 0), H.shape[0] - 1.001)); u, v = a - i, b - j
    return (H[j, i] * (1 - u) + H[j, i + 1] * u) * (1 - v) + (H[j + 1, i] * (1 - u) + H[j + 1, i + 1] * u) * v
def path(x, z):
    d = 99
    for a, b, r in (((1, 56), (2, 40), 5), ((2, 40), (0, 12), 4), ((0, 12), (24, 0), 3.6), ((24, 0), (52, -6), 3.6), ((0, 12), (-24, 2), 3.6), ((-24, 2), (-54, -10), 3.6)): d = smin(d, float(seg(np.array(float(x)), np.array(float(z)), a, b, r)), 4)
    return smin(d, math.hypot(x, z - 10) - 8, 5)
C1 = {k: hx(v) for k, v in dict(sand="FBE3B4", sand_hi="FFF1D2", sand_lo="E9BE8C", wet="D9AE84", g="6CCB52", ghi="A6E667", glo="3E9E4C", p="F2DFC4", plo="D3B79C").items()}
def col(x, z):
    h = ht(x, z); n = nz(x, z, 30) * .8 + nz(x, z, 10) * .45; e = (ht(x + 3, z) - ht(x - 3, z), ht(x, z + 3) - ht(x, z - 3)); st = min(1, math.hypot(*e) / 6)
    s = mix(C1["sand"], C1["sand_hi"], np.clip(.35 + n, 0, .9)); s = mix(s, C1["sand_lo"], np.clip(-n * .7, 0, .5)); s = mix(s, C1["wet"], np.clip((1.3 - h) / 2.2, 0, .85))
    g = mix(C1["g"], C1["ghi"], np.clip(.35 + n * .8, 0, .8)); g = mix(g, C1["glo"], np.clip(st * .8 - n * .3, 0, .6)); w = np.clip((h - 5.3 + nz(x, z, 8) * 1.6) / .9, 0, 1); k = mix(s, g, w)
    d = path(x, z); q = np.clip(.5 - d / 1.4, 0, 1) * np.clip((h - 2) / 2, 0, 1); k = mix(k, C1["glo"], .35 * w * math.exp(-max(d, 0) / 3) * (1 - q)); return mix(k, mix(C1["p"], C1["plo"], np.clip(.25 - n, 0, .7)), q)
def IslandGround():
    m = Model("IslandGround", 1); m.on("Grass", ao=False); L = m.L.setdefault("Grass", dict(v=[], f=[], c=[], s=[])); st = 2; nx, nz_ = (H.shape[1] - 1) * 2, (H.shape[0] - 1) * 2; idx = {}
    def v(i, j):
        if (i, j) not in idx: x, z = X0 + i * st, Z0 + j * st; idx[i, j] = len(L["v"]); L["v"].append((x, -z, ht(x, z) + .18)); C[idx[i, j]] = col(x, z)
        return idx[i, j]
    C = {}
    for i in range(nx):
        for j in range(nz_):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if max(ht(X0 + a * st, Z0 + b * st) for a, b in q) < -3.5: continue
            f = [v(*k) for k in q][::-1]; f = f if True else f
            a = sum(L["v"][f[k]][0] * L["v"][f[(k + 1) % 4]][1] - L["v"][f[(k + 1) % 4]][0] * L["v"][f[k]][1] for k in range(4))
            if a < 0: f = f[::-1]
            L["f"].append(f); L["c"].append([C[k] for k in f]); L["s"].append(True)
    return m
main("island", dict(IslandGround=IslandGround), px=900, cols=1, views=((-20, 45),))
