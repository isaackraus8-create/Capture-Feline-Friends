# The wet night street of the Tokyo zone, and the Galaxy's ground again (its end now blends into the street).
# Run: blender -b -t 3 -P ground_tokyo.py -- [names]  -> out/ground_tokyo.glb ; -- look
import sys, os; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
_n = open(os.path.join(HERE_, "ground_new.py"), encoding="utf-8").read(); _n = _n[:_n.index("MK = {n +")]
_n = _n.replace('("Galaxy", 4160, 4640)]', '("Galaxy", 4160, 4640), ("Tokyo", 4640, 5120)]').replace("G = {k: tuple(", 'G["Tokyo"] = ("4A4C78", "666AA0", "33345C", "5A5C8C", "7C80B4", "3E3F68", "8488B8", "A8ACD8", .30, o1, o1)\nG = {k: tuple(', 1).replace('SPOT = dict(', 'SPOT = dict(Tokyo=("5A4A86", "3C5684"), ', 1).replace("range(432)", "range(520)")
exec(compile(_n, "ground_new.py", "exec")); A_, B_, M_ = 4640, 5120, 4880; C_ = [hx(k) for k in ("FF58C4", "38CFFF", "FF8A3C", "9E70FF", "FF4A60", "FFD040")]; R1, R0, SW = 34, 15, 27
def wet(x, z, k, s=1.0):
    """the signs mirrored in the wet street: long soft streaks of colour"""
    for i, q in enumerate(C_): w = max(0, nz(x * 2.6 + 311 * i, z * .55 + 97 * i, 17) - .16) * 2.3; k = mix(k, q, min(w, 1) * .50 * s)
    return k
def street(x, z): return min(abs(x) - SW, 99) if abs(z - M_) > 60 else min(abs(x) - SW, math.hypot(x, z - M_) - R1 - 6)
def on(z): return float(ss((z - A_ - 6) / 44))      # 0 at the border, 1 where the city has begun
def Tokyo():
    m = Model("TokyoGround", 26); g = random.Random(4); xs = np.unique(np.r_[np.arange(-92, 92.1, 4), -SW, SW]); zs = np.arange(A_, B_ + .1, 4)
    def col(x, z):
        e = 92 - abs(x); w = on(z); k = grass_at(x, z, 9, e); r = hx("3C3E68") if street(x, z) < 0 else hx("5E5C8E"); r = mix(r, hx("565A90") if street(x, z) < 0 else hx("7A78AC"), np.clip(.4 + nz(x, z, 11) * .9, 0, 1)); r = mix(r, hx("2A2A50"), .5 * math.exp(-max(e, 0) / 9)); return mix(k, wet(x, z, r, 1 if street(x, z) < 0 else .55), w)
    raw(m, "Grass", grid2(lambda x, z: -np.ones_like(x), xs, zs), .03, col)
    b_ = lambda x, z: base_(x, z) + 10 * ss((z - A_) / 52); raw(m, "Path", grid2(lambda x, z: np.maximum(b_(x, z), z - A_ - 60), np.arange(-48, 48.1, 4), np.arange(A_, A_ + 61, 4)), .07, lambda x, z: mix(path_at(x, z, float(b_(np.array(x), np.array(z)))), wet(x, z, hx("4A4C78")), on(z))); paving(m, lambda x, z: base_(x, z), A_, A_ + 34, .15, lambda z: .45 * (1 - (z - A_) / 34), stone_col)
    L = m.L.setdefault("Stones", dict(v=[], f=[], c=[], s=[]))
    def flat(ps, h, k, lay="Stones"):
        D = m.L.setdefault(lay, dict(v=[], f=[], c=[], s=[])); q = len(D["v"]); D["v"] += [(x, -z, h) for x, z in ps]; a = sum(ps[i][0] * ps[(i + 1) % len(ps)][1] - ps[(i + 1) % len(ps)][0] * ps[i][1] for i in range(len(ps))); f = list(range(q, q + len(ps))); D["f"].append(f[::-1] if a > 0 else f); D["c"].append([k(x, z) if callable(k) else k for x, z in ps][::-1] if a > 0 else [k(x, z) if callable(k) else k for x, z in ps]); D["s"].append(False)
    rect = lambda x0, x1, z0, z1, h, k, lay="Stones": flat([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], h, k, lay)
    # pavement slabs: big and pale, some of them missing toward the galaxy
    for i in range(-15, 16):
        for z in np.arange(A_ + 3, B_ - 3, 6):
            x = i * 6; 
            if min(street(a, b) for a in (x - 2.8, x + 2.8) for b in (z - 2.8, z + 2.8)) < 1.6 or abs(x) > 88 or hsh(3, i, z) > on(z) * .93: continue
            t = hsh(5, i, z); k = mix(mix(hx("6E6C9E"), hx("8E8CBE"), t), hx("4A4878"), .5 * math.exp(-(92 - abs(x)) / 9)); rect(x - 2.8, x + 2.8, z - 2.8, z + 2.8, .10, lambda a, b, k=k: wet(a, b, k, .5))
    # kerbs with a line of light in them
    pts = lambda s: [(s * SW, z) for z in np.arange(A_ + 44, M_ - 32, 6)] + [(s * max(SW, math.sqrt(max((R1 + 6) ** 2 - (z - M_) ** 2, 0))), z) for z in np.arange(M_ - 32, M_ + 33, 4)] + [(s * SW, z) for z in np.arange(M_ + 36, B_ - 1, 6)] + [(s * SW, B_ - 1)]
    for s in (-1, 1):
        P_ = pts(s)
        for (x0, z0), (x1, z1) in zip(P_, P_[1:]): flat([(x0 - s * .2, z0), (x0 + s * 1.5, z0), (x1 + s * 1.5, z1), (x1 - s * .2, z1)], .17, hx("B4B2DC")); flat([(x0 - s * .75, z0), (x0 - s * .25, z0), (x1 - s * .25, z1), (x1 - s * .75, z1)], .13, hx("FF6AD0") if s < 0 else hx("4ADFFF"), "Glow")
    W = hx("D8DAF4")
    for z in np.arange(A_ + 62, B_ - 8, 12):      # the dashed middle line and the crossings
        if abs(z - M_) > R1 + 22 and min(abs(z - q) for q in (A_ + 130, B_ - 96)) > 11: rect(-.45, .45, z, z + 6, .12, W)
    for zc in (M_ - R1 - 13, M_ + R1 + 13, A_ + 130, B_ - 96): [rect(x - 1.5, x + 1.5, zc - 6, zc + 6, .12, lambda a, b: wet(a, b, W, .4)) for x in np.arange(-22.5, 23, 5)]
    # the round square: rings of tiles and a big paw print at each side
    for j, (r0, r1, n, a, b) in enumerate(((R0, 19.6, 24, "A24A78", "7E3C6C"), (20, 24.6, 30, "5A5CA0", "464884"), (25, 29.6, 36, "8E8CC4", "6E6CA8"), (30, 33.8, 40, "B0567E", "8A4672"))):
        for i in range(n): u, v = (6.28318 * (i + q) / n for q in (.03, .97)); flat([(r * math.cos(t), M_ + r * math.sin(t)) for r, t in ((r0, u), (r1, u), (r1, (u + v) / 2), (r1, v), (r0, v), (r0, (u + v) / 2))], .13, lambda x, z, k=hx(a if i % 2 else b): wet(x, z, k, .45))
    m.on("Glow", material="Neon", ao=False)
    for i in range(48): u, v = 6.28318 * i / 48, 6.28318 * (i + 1) / 48; flat([(r * math.cos(t), M_ + r * math.sin(t)) for r, t in ((34.1, u), (34.7, u), (34.7, v), (34.1, v))], .14, hx("FFD24A"), "Glow")
    for x, z in ((-13, A_ + 88), (12, A_ + 176), (-11, M_ + 74), (14, B_ - 60)):      # manhole covers with a paw
        flat([(x + 2.6 * math.cos(6.28318 * i / 16), z + 2.6 * math.sin(6.28318 * i / 16)) for i in range(16)], .11, hx("7C6EA8")); flat([(x + 2.2 * math.cos(6.28318 * i / 16), z + 2.2 * math.sin(6.28318 * i / 16)) for i in range(16)], .13, hx("4E4680")); [flat([(x + a + r * math.cos(6.28318 * i / 8), z + b + r * math.sin(6.28318 * i / 8)) for i in range(8)], .15, hx("E8B45A")) for a, b, r in ((0, .5, .8), (-1.05, -.5, .33), (-.4, -1.05, .36), (.4, -1.05, .36), (1.05, -.5, .33))]
    return m
MK = dict(GalaxyGround=lambda: new("Galaxy", 25), TokyoGround=Tokyo)
if LOOK:
    import kit; kit.main = lambda *a, **k: None; import rocks; bpy.ops.wm.read_factory_settings(use_empty=True); pl = []
    for n, f in MK.items(): m = f(); pl.append((m.objects(), 0, 0, 0)); print("TRIS", n, {k: sum(len(q) - 2 for q in L["f"]) for k, L in m.L.items()}, flush=True)
    rocks.shots("ground_tokyo", pl, [((-.1, -b + 175, 150), (0, -b - 25, 0), 26) for b in (4640, 4790, 4900, 5080)], (900, 480))
else: main("ground_tokyo", MK)
