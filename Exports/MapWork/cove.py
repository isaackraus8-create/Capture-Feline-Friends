# The harbour cove at the ferry dock (owner request 2026-12-22): two headlands, each one closed piece that stands on the sea floor, and the
# rock bank under the boardwalk. Blender (x, y, z) = Roblox (x - 190, z - 46, -y - 45): water at z 38, garden at z 46.
# Run: blender -b -P cove.py -- ; writes out/cove.glb, out/cove.json, out/cove_plants.json (where trees may stand); pictures only: -- look
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LOOK = "look" in sys.argv; sys.argv = [a for a in sys.argv if a != "look"]
import kit; kit_main = kit.main; kit.main = lambda *a, **k: None      # (rocks.py would export its own models)
import rocks; from rocks import *
WATER, LAND = 38, 46
def resample(P, step):
    P = [V((*p[:2], 0)) for p in P]; o = []
    for a, b in zip(P, P[1:] + P[:1]): n = max(1, round((b - a).length / step)); o += [a.lerp(b, i / n) for i in range(n)]
    return o
def smooth_(P, n=2):
    for _ in range(n): P = [q for a, b in zip(P, P[1:] + P[:1]) for q in (a.lerp(b, .25), a.lerp(b, .75))]
    return P
def normals(P):
    n = []
    for i in range(len(P)): d = (P[(i + 1) % len(P)] - P[i - 1]).normalized(); n.append(V((d.y, -d.x, 0)))
    return n
def ring(P, step): return resample(smooth_([V((*p, 0)) for p in P]), step)
def wall(m, P, z0, zf, rg, w=(10, 15), d=(10, 13), low=.32, out=2.6):
    """blocks shoulder to shoulder along a closed line, their faces turned outward; here and there a lower one in front, as a step"""
    L = [0]; Q = P + [P[0]]
    for a, b in zip(Q, Q[1:]): L.append(L[-1] + (b - a).length)
    ws = []
    while sum(ws) < L[-1]: ws.append(rg.uniform(*w))
    k = L[-1] / sum(ws); u = 0; last = False; ix = lambda t: max(j for j in range(len(P)) if L[j] <= max(0, min(L[-1] - .01, t)))
    for wi in ws:
        wi *= k; t = u + wi / 2; u += wi; i = ix(t); p = Q[i].lerp(Q[i + 1], (t - L[i]) / max(1e-6, L[i + 1] - L[i])); dr = (Q[ix(t + wi * .5) + 1] - Q[ix(t - wi * .5)]).normalized(); n = V((dr.y, -dr.x, 0))
        dp = rg.uniform(*d); o = out + rg.uniform(-.9, 1.1); e = p - n * (dp / 2 - o); yaw = math.atan2(dr.y, dr.x) + rg.uniform(-.10, .10); top = zf(p.x, p.y)
        m.block((e.x, e.y, z0), (wi * 1.32, dp, top - z0), yaw, rg.choice((5, 6, 6)), rg.randrange(9999), .93, tone=rg.uniform(-.45, .45), face=True)
        if rg.random() < low and not last: e = p + n * rg.uniform(.2, 1.4) + dr * rg.uniform(-2, 2); lo = max(z0, LAND - 8); m.block((e.x, e.y, z0), (wi * rg.uniform(.6, .8), 7, lo - z0 + (top - lo) * rg.uniform(.32, .62)), yaw + rg.uniform(-.3, .3), 5, rg.randrange(9999), .86, tilt=.04, tone=rg.uniform(0, .5), face=True); last = True
        else: last = False
def hill(z, bumps): return lambda x, y: z + sum(h * max(0, 1 - ((x - a) ** 2 + (y - b) ** 2) / r ** 2) ** 2 for a, b, r, h in bumps)
def head(name, seed, out, up, low, high, free):
    """out, up: the edges of the lower and the upper step; free: rocks on the top"""
    m = Rocks(name, seed); rg = random.Random(seed); P = ring(out, 3.4); wall(m, P, -.6, low, rg); U = ring(up, 3.4); wall(m, U, LAND - 6, high, rg, (11, 16), (11, 14), .3)
    f = lambda Q: [(p.x, p.y) for p in resample(Q, 3)]; m.terrace(f(P), 0, low, closed=True, tongue=(3, 5.6), grid=6.5); m.terrace(f(U), LAND - 4, high, closed=True, tongue=(3, 5.8), grid=7.5)
    n = normals(P); i = rg.randrange(6)      # boulders at the waterline, leaning on the wall
    while i < len(P):
        p, q = P[i], n[i]
        if not (p.x > 40 or p.x > 10 and abs(p.y) > 60):
            s = rg.uniform(7.5, 12); e = p + q * (2.2 + s * .16); h = rg.uniform(1.6, 5) * s / 10; m.block((e.x, e.y, WATER - 7), (s, s * .82, 7 + h), rg.uniform(0, 6), 6, rg.randrange(9999), .66, tilt=.10, tone=rg.uniform(.15, .55), bevel=.12, sq=2.5)
            if rg.random() < .65: e = e + V((-q.y, q.x, 0)) * s * .62 + q * .8; s *= .55; m.block((e.x, e.y, WATER - 6), (s, s * .9, 6 + h * .5), rg.uniform(0, 6), 5, rg.randrange(9999), .62, tilt=.1, tone=.4, bevel=.13, sq=2.5)
        i += rg.randrange(6, 15)
    for x, y, w, h, sd in free: m.block((x, y, high(x, y) - 7), (w, w * .85, h + 7), sd * .7, 5, sd, .74, (.4, .6), .12, free=True, tone=.3)
    return m
NORTH = [(50, -13), (40, -17), (22, -23), (0, -27), (-28, -28), (-48, -34), (-57, -48), (-58, -80), (-55, -120), (-57, -160), (-44, -172), (-24, -168), (-14, -130), (-4, -92), (10, -74), (30, -70), (41, -60), (45, -44), (49, -28), (52, -18)]
SOUTH = [(-52, 58), (-46, 44), (-28, 37), (0, 34), (22, 28), (38, 20), (49, 14), (52, 20), (54, 28), (60, 38), (63, 56), (48, 82), (24, 110), (2, 122), (-22, 116), (-42, 98), (-54, 78)]
NORTH_UP = [(16, -40), (0, -42), (-26, -43), (-40, -50), (-43, -66), (-43, -120), (-44, -150), (-36, -161), (-26, -158), (-20, -128), (-10, -92), (4, -76), (20, -66), (24, -52)]
SOUTH_UP = [(-38, 66), (-28, 54), (0, 50), (20, 44), (34, 40), (44, 44), (50, 56), (38, 78), (18, 102), (0, 112), (-18, 106), (-34, 90)]
def coveNorth(): return head("CoveNorth", 3, NORTH, NORTH_UP, hill(55, [(-20, -30, 30, 3.5), (45, -30, 26, 3), (-50, -90, 40, 2), (30, -65, 25, -3)]), hill(83, [(-30, -70, 40, 5), (-38, -140, 40, 4), (30, -45, 22, -5), (5, -50, 25, 3)]), [(-34, -60, 9, 7, 41), (-34, -118, 10, 8, 44), (8, -52, 7, 5, 45)])
def coveSouth(): return head("CoveSouth", 8, SOUTH, SOUTH_UP, hill(55.5, [(-30, 50, 30, 3.5), (50, 25, 24, -2), (10, 40, 22, 2)]), hill(83, [(-15, 75, 40, 6), (30, 60, 30, 3), (45, 35, 20, -6)]), [(-22, 70, 10, 8, 51), (18, 60, 7, 5, 52), (0, 96, 9, 6, 53)])
def coveBank():
    """the end of the land under the gate and the boardwalk"""
    m = Rocks("CoveBank", 5); rg = random.Random(5)
    for i, y in enumerate((-15, -8, -1, 6, 13)): m.block((44.5 + rg.uniform(-.6, .6), y, -.6), (10.5, 9, LAND - .6 - (.3 if abs(y) < 9 else .8)), -1.571, 5, 30 + i, .95, tone=rg.uniform(-.4, .4), face=True)
    for x, y, s, h in ((37.6, -9, 5.5, 2.4), (38.6, 8, 6.5, 3.6), (36.8, 12.5, 4, 1.6), (37.5, -13.5, 6, 4), (36.6, 3, 3.6, .8)): m.block((x, y, WATER - 7), (s * 1.3, s * 1.15, 7 + h), y, 6, int(50 + y), .62, tone=.3, bevel=.12, sq=2.6)
    return m
CORNER = [(37, 42), (43, 36), (50, 30), (57, 26), (62, 24), (67, 24.5), (72, 28), (75, 34), (68, 42), (58, 56), (48, 62), (40, 54)]
def coveCorner():
    """the green step under the end of the shop's cliff (its second step was built floating): joins that cliff's ledge to the southern headland"""
    m = Rocks("CoveCorner", 12); rg = random.Random(12); P = ring(CORNER, 3); zf = hill(63.9, [(42, 40, 16, 2.4)]); wall(m, P, 44, zf, rg, (7.5, 10.5), (8, 10), .3, 1.5)
    m.terrace([(p.x, p.y) for p in resample(P, 2.6)], 44, zf, closed=True, tongue=(2.2, 4.2), grid=6); return m
MAKE = dict(CoveCorner=coveCorner, CoveNorth=coveNorth, CoveSouth=coveSouth, CoveBank=coveBank)
if LOOK:
    bpy.ops.wm.read_factory_settings(use_empty=True); pl = []
    for n, f in MAKE.items(): m = f(); pl.append((m.objects(), 0, 0, 0)); print("TRIS", n, {k: sum(len(q) - 2 for q in L["f"]) for k, L in m.L.items()}, flush=True)
    if "corner" in sys.argv:      # with the neighbouring pieces of the old wall
        def up(f, x, y, z, r):
            o = f().objects(); [q.data.transform(Matrix.Translation((0, 0, z))) for q in o]; pl.append((o, x, y, r))
        from mathutils import Matrix
        up(rocks.cliffC, 88.7, 27.1, 46, math.radians(39.1)); (lambda o: ([q.data.transform(Matrix.Translation((0, 0, 45.8)) @ Matrix.Scale(.745, 4)) for q in o], pl.append((o, 67, 26, math.radians(37.2)))))(rocks.cliffLow().objects()); rocks.shots("cove_corner", pl, [((20, -8, 70), (62, 38, 62), 22), ((62, -24, 86), (60, 40, 62), 26), ((100, -10, 52), (62, 34, 62), 26)], (1000, 520)); sys.exit()
    rocks.shots("cove", pl, [((-150, -10, 80), (0, 0, 45), 24), ((-70, 0, 55), (30, 0, 48), 20), ((90, 0, 52), (20, 0, 55), 20), ((-20, 0, 300), (-20, .1, 0), 22)], (1000, 520))
else:
    out = {}
    for n in ("CoveNorth", "CoveSouth"):
        m = MAKE[n](); L = m.L["Grass"]; T = BVHTree.FromPolygons([V(v) for v in L["v"]], L["f"]); R = m.tree_(); q = []; xs = [v[0] for v in L["v"]]; ys = [v[1] for v in L["v"]]; dn = V((0, 0, -1))
        for x in np.arange(min(xs), max(xs), 4):
            for y in np.arange(min(ys), max(ys), 4):
                hs = [T.ray_cast(V((x + a, y + b, 150)), dn)[0] for a, b in ((0, 0), (4.5, 0), (-4.5, 0), (0, 4.5), (0, -4.5))]; r = R.ray_cast(V((x, y, 150)), dn)[0]
                if all(hs) and max(h.z for h in hs) - min(h.z for h in hs) < 2.2 and (r is None or r.z < hs[0].z): q.append((round(float(x), 1), round(float(y), 1), round(hs[0].z, 1)))
        out[n] = q
    json.dump(out, open(os.path.join(HERE, "out", "cove_plants.json"), "w")); kit_main("cove", MAKE)
