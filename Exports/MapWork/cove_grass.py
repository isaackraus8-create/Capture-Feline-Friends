# The grass around the spawn's ferry dock (owner request 2026-12-22): carries SpawnGround's painted grass, which ends in a circle there, on to the
# water with a soft lip. Same colour functions as ground_blend.py, so the seam can't be seen. ROBLOX x, z.   blender -b -P cove_grass.py  -> out/cove_grass.glb
import os; HERE_ = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE_, "ground_blend.py"), encoding="utf-8").read(); exec(compile(src[:src.index("MK = dict(")], "ground_blend.py", "exec"))
ell = lambda x, z: (1 - np.hypot((x - CX) / (A + 6), (z - CZ) / (B + 6))) * 170
def CoveGrass():
    m = Model("CoveGrass", 7); L = m.on("Grass", ao=False).L.setdefault("Grass", dict(v=[], f=[], c=[], s=[])); rg = random.Random(4); zs = np.arange(-70, -17.9, 1.0); hi, lo = c("grass_hi"), c("grass_lo"); rows = []
    for i, z in enumerate(zs):
        xo = -145.7 + .45 * math.sin(z * .55) + .3 * math.sin(z * 1.3 + 1); xs = np.linspace(xo, -100, 900); xi = xs[np.argmax(ell(xs, z) > 1.5)]; xi = max(xi, xo + 2); r = []
        drop = (.15, .5, 1.5, 1.1)[i % 4] * rg.uniform(.75, 1.15)
        def put(x, y, k): L["v"].append((x, -z, y)); r.append((len(L["v"]) - 1, k))
        for t in np.linspace(1, 0, 9):
            x = xo + (xi - xo) * t; g = grass_at(x, z, float(spawn_(np.array(x), np.array(z))), abs(float(ell(x, z))) * 2.5); put(x, .045, mix(g, hi, .45 * math.exp(-(x - xo) / 1.6)))
        for dx, y, k in ((.45, -.05, mix(c("grass"), hi, .8)), (.85, -.35, mix(c("grass"), hi, .45)), (1.05, -.9, c("grass")), (.95, -1.25 - drop, mix(c("grass"), lo, .7)), (.1, -1.0 - drop * .7, lo)): put(xo - dx, y, k)
        rows.append(r)
    for a, b in zip(rows, rows[1:]):      # a has the smaller z (larger blender y)
        for j in range(len(a) - 1): q = [a[j], a[j + 1], b[j + 1], b[j]]; L["f"].append([k[0] for k in q]); L["c"].append([k[1] for k in q]); L["s"].append(True)
    return m
main("cove_grass", dict(CoveGrass=CoveGrass))
