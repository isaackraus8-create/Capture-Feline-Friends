# Models for the box-opening and catch shows (2026-12-23; Controllers.ShowKit). White ones are tinted by the script.
# blender -b --factory-startup -P shows.py -- --sheet   -> out/shows.glb, renders/shows.png
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gear; from gear import *
W = dict(col="FFFFFF", hi="FFFFFF", lo="E4E4F2"); PW = dict(col="FFFFFF", hi="FFFFFF", lo="FFFFFF"); STAND = PI / 2
def leaf(L, w, q=.62, n=7): u = [(L * t, w * math.sin(PI * t ** q) ** .8 / 2) for t in np.linspace(0, 1, n)]; return [(x, -y) for x, y in u] + [(x, y) for x, y in u[-2:0:-1]]
def flat(m, o, h, at, ang, y=0, **k): m.slab(o, h, (at[0], y, at[1]), (STAND, -ang, 0), **k)         # a shape standing up, facing the front, turned by ang
def wing(s):
    m = Model("WingR" if s > 0 else "WingL", 3); K = dict(col="FFF7E4", hi="FFFFFF", lo="FFD98A"); K2 = dict(col="FFEBC0", hi="FFFFFF", lo="FFC860")
    with moved(m, Matrix.Diagonal((s, 1, 1, 1))):
        for i in range(10): a = 1.35 - i * .185; L = 11.5 - i * .75; flat(m, leaf(L, 1.75), .28, (.6 + i * .10, 2.2 - i * .34), a, y=.30 + i * .05, bevel=.10, **K)
        for i in range(8): a = 1.22 - i * .20; L = 7 - i * .48; flat(m, leaf(L, 1.6), .28, (.6 + i * .12, 2.0 - i * .30), a, y=-.05 + i * .04, bevel=.10, **K2)
        for i in range(6): a = 1.10 - i * .24; L = 3.8 - i * .22; flat(m, leaf(L, 1.45), .30, (.5 + i * .12, 1.8 - i * .26), a, y=-.40 + i * .03, bevel=.10, **K)
        m.tube([(0, -.3, -.6), (.5, -.45, 1.0), (1.5, -.5, 2.9), (2.9, -.4, 4.9)], [.75, .72, .55, .15], 8, **G3("gold")); m.ball((.62, .3, .62), (.75, -.95, 1.35), sub=2, **G3("ruby"))
    return m
def catring(m, r, z, **k): [m.box((r * .55, .5, r * .62), (a * r * .72, 0, z + r * .55), (0, a * .35, 0), taper=.12, bevel=.12, **k) for a in (-1, 1)]
def gateframe():
    m = Model("GateFrame", 4); C_ = dict(col="FFF6E6", hi="FFFFFF", lo="E9CFE4"); G = G3("gold")
    for a in (-1, 1):
        m.box((3.0, 3.0, 1.2), (a * 6.6, 0, 0), bevel=.25, **G); m.cyl(1.05, 11.5, (a * 6.6, 0, 1.2), n=14, r2=.92, bevel=.05, **C_)
        for t in range(3): m.tube([(a * 6.6 + 1.08 * math.cos(q * 1.0 + t * 2.1), 1.08 * math.sin(q * 1.0 + t * 2.1), 1.4 + q * 1.35) for q in np.linspace(0, 8, 26)], .13, 5, **G)
        m.box((2.9, 2.9, 1.0), (a * 6.6, 0, 12.6), bevel=.25, **G); m.ball(1.0, (a * 6.6, 0, 14.6), sub=2, **G); [m.ball((1.5, 1.0, .9), (a * 6.6 + dx, -.6 + dy, .2), sub=2, col="FFFFFF", hi="FFFFFF", lo="D9D4F6") for dx, dy in ((-1.3, 0), (1.2, -.3), (0, -1.0))]
    arch = [(6.6 * math.cos(t), 0, 13.2 + 4.6 * math.sin(t)) for t in np.linspace(0, PI, 25)]; m.tube(arch, .85, 8, **C_); m.tube([(x * 1.12, -.1, 13.2 + (z - 13.2) * 1.17) for x, y, z in arch], .32, 6, **G)
    for a in (-1, 1): m.box((2.6, 1.0, 3.0), (a * 3.3, 0, 17.2), (0, a * .33, 0), taper=.1, bevel=.2, **C_); m.box((1.3, .4, 1.6), (a * 3.35, -.55, 17.6), (0, a * .33, 0), taper=.1, bevel=.1, **G3("pink"))
    block(m, star(1.7, 8, .55), .7, (0, -.6, 17.9), FRONT, bevel=.15, **G); m.ball((.62, .5, .62), (0, -1.0, 17.9), sub=2, **G3("ruby")); return m
def door(s):
    m = Model("DoorR" if s > 0 else "DoorL", 5); G = G3("gold"); C_ = dict(col="FFF3DC", hi="FFFFFF", lo="F1D3C0")     # hinge at x = 0, the door reaches toward the middle
    with moved(m, Matrix.Diagonal((-s, 1, 1, 1))):
        top = [(5.5 * t, 12.2 + 4.0 * math.sin(math.acos(1 - t))) for t in np.linspace(0, 1, 9)]; block(m, [(0, .6), (5.5, .6)] + top[::-1], .5, (0, .25, 0), FRONT, bevel=.12, **C_)
        for z0, z1 in ((1.4, 5.6), (6.4, 11.2)): block(m, [(.7, z0), (4.8, z0), (4.8, z1), (.7, z1)], .24, (0, -.22, 0), FRONT, bevel=.10, **G); block(m, [(1.1, z0 + .4), (4.4, z0 + .4), (4.4, z1 - .4), (1.1, z1 - .4)], .16, (0, -.42, 0), FRONT, bevel=.06, **C_)
        m.paw(.95, (2.75, -.58, 3.5), (STAND, 0, 0), .16, **G); m.paw(1.05, (2.75, -.58, 8.8), (STAND, 0, 0), .16, **G); m.ball(.38, (5.0, -.55, 6.0), sub=2, **G3("ruby"))
    return m
def halosun():
    m = Model("HaloSun", 6); G = G3("gold"); ring_(m, 5, .34, (0, 0, 0), (STAND, 0, 0), G, 49, 8); ring_(m, 4.1, .14, (0, 0, 0), (STAND, 0, 0), G, 49, 6)
    for i in range(24): a = i * PI / 12; L = (3.4, 1.6, 2.3, 1.6)[i % 4]; flat(m, [(0, -.34), (L, 0), (0, .34)], .3, (5.2 * math.cos(a), 5.2 * math.sin(a)), a, y=.15, bevel=.08, **G)
    for i in range(8): a = (i + .5) * PI / 4; m.ball(.3, (4.55 * math.cos(a), -.15, 4.55 * math.sin(a)), sub=1, **(G3("ruby") if i % 2 else dict(col="FFFFFF", hi="FFFFFF", lo="FFE9B0")))
    return m
def planet(name, cols, r=5, ringk=None, craters=None, seed=1):
    m = Model(name, seed); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=56, v_segments=40, radius=r); L = m.L.setdefault("Main", dict(v=[], f=[], c=[], s=[])); bm.verts.index_update(); L["v"] += [tuple(v.co) for v in bm.verts]; C_ = [hx(x) for x in cols]; cr = craters or []
    def colr(p):
        q = p.normalized(); t = (q.z * .5 + .5 + .035 * math.sin(math.atan2(q.y, q.x) * 3 + q.z * 9)) * (len(C_) - .01); k = C_[int(np.clip(t, 0, len(C_) - 1))]
        for d, w, k2 in cr:
            if q.dot(V(d).normalized()) > math.cos(w): k = hx(k2)
        return mix(k, [1, 1, 1], .28 * max(0, q.dot(V((-.5, -.6, .62)))) ** 2) * (.72 + .28 * (q.z * .5 + .5))
    for f in bm.faces: L["f"].append([v.index for v in f.verts]); L["s"].append(True); L["c"].append([colr(v.co) for v in f.verts])
    bm.free(); m.on("Main", ao=False)
    if ringk: m.on("Ring", ao=False); [m.lathe([(a, -.06), (b, -.06), (b, .06), (a, .06), (a, -.06)], (0, 0, 0), (0, 0, 0), 48, smooth=False, col=k, hi=k, lo=k) for a, b, k in ringk]
    return m
def pawspots(f): return [((x, -1, z), w, "8E86B8") for x, z, w in f]
def rockball(): m = Model("Asteroid", 9); m.rock((4, 3.4, 3.2), (0, 0, -1.6), col="8C82A8", hi="C9C0E4", lo="5A4F7C", cuts=9, bevel=.06); return m
def clockring():
    m = Model("ClockRing", 10); K = dict(col="F2D27A", hi="FFF6CC", lo="C08A3C"); T_ = dict(col="BFF7EE", hi="FFFFFF", lo="4FC9BC"); ring_(m, 10, .62, (0, 0, 0), (STAND, 0, 0), K, 57, 8); ring_(m, 8.9, .18, (0, 0, 0), (STAND, 0, 0), T_, 57, 6); ring_(m, 5.2, .16, (0, 0, 0), (STAND, 0, 0), K, 41, 6)
    for i in range(12):
        a = i * PI / 6; x, z = 7.2 * math.cos(a), 7.2 * math.sin(a)
        if i % 3 == 0: m.paw(1.25, (x, .1, z), (STAND, 0, 0), .4, **K)
        else: flat(m, [(-1.0, -.24), (1.0, -.40), (1.0, .40), (-1.0, .24)], .4, (x, z), a, y=.2, bevel=.1, **T_)
        m.ball(.42, (10.0 * math.cos(a + PI / 12), -.55, 10 * math.sin(a + PI / 12)), sub=1, **T_)
    for a in (-1, 1): m.box((3.2, .9, 3.6), (a * 5.0, 0, 9.2), (0, a * .5, 0), taper=.1, bevel=.2, **K)
    return m
def hand(name, L, w): m = Model(name, 11); K = dict(col="F2D27A", hi="FFF6CC", lo="C08A3C"); block(m, [(-w * .5, -1.2), (w * .5, -1.2), (w * .8, L * .55), (w * 1.7, L * .62), (0, L), (-w * 1.7, L * .62), (-w * .8, L * .55)], .3, (0, .15, 0), FRONT, bevel=.08, **K); m.ball((w * 1.6, .35, w * 1.6), (0, 0, 0), sub=2, **K); return m
def gearwheel(name="Gear", n=14, r=5): 
    m = Model(name, 12); K = dict(col="E9BC62", hi="FFF0BE", lo="A8743A"); o = []
    for i in range(n): a = i * 2 * PI / n; o += [(q * math.cos(a + d), q * math.sin(a + d)) for q, d in ((r * .84, -.5 * PI / n * 1.05), (r, -.32 * PI / n), (r, .32 * PI / n), (r * .84, .5 * PI / n * 1.05))]
    bm = bmesh.new(); i_ = [(r * .56 * math.cos(math.atan2(y, x)), r * .56 * math.sin(math.atan2(y, x))) for x, y in o]; N = len(o); vs = [[bm.verts.new((x, y0, y)) for x, y in P_] for P_, y0 in ((o, -.45), (i_, -.45), (i_, .45), (o, .45))]
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)): [bm.faces.new([vs[a][j], vs[a][(j + 1) % N], vs[b][(j + 1) % N], vs[b][j]]) for j in range(N)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, **K); m.cyl(r * .2, 1.2, (0, .6, 0), (STAND, 0, 0), n=16, bevel=.12, **K)
    for i in range(5): a = i * 2 * PI / 5; m.box((r * .5, .5, r * .13), (r * .38 * math.cos(a), 0, r * .38 * math.sin(a) - 0), (0, -a, 0), bevel=.06, **K)
    return m
def column(): 
    m = Model("Column", 13); C_ = dict(col="FFF6E6", hi="FFFFFF", lo="E2CDEB"); G = G3("gold"); m.box((4, 4, 1.2), (0, 0, 0), bevel=.25, **C_); m.cyl(1.7, .8, (0, 0, 1.2), n=16, bevel=.2, **G); n = 14
    pr = [(1.42 * (1 if i % 2 else .88), i * PI / n) for i in range(2 * n)]; bm = bmesh.new(); a, b = [[bm.verts.new((r * s * math.cos(t), r * s * math.sin(t), z)) for r, t in pr] for z, s in ((2, 1), (19, .86))]; [bm.faces.new([a[i], a[(i + 1) % (2 * n)], b[(i + 1) % (2 * n)], b[i]]) for i in range(2 * n)]; m.add(bm, **C_)
    m.cyl(1.7, .8, (0, 0, 19), n=16, bevel=.2, **G); m.box((4.2, 4.2, 1.2), (0, 0, 19.8), bevel=.25, **C_); [m.box((1.2, .7, 1.5), (x, y, 21), taper=.1, bevel=.1, **G) for x in (-1.3, 1.3) for y in (0,)]; return m
def puff(): m = Model("CloudPuff", 14); [m.ball(r, p, sub=2, col="FFFFFF", hi="FFFFFF", lo="CFC8F2") for r, p in (((4.2, 2.8, 2.6), (0, 0, 2.0)), ((3, 2.4, 2.0), (-3.8, .2, 1.4)), ((3.2, 2.4, 2.1), (3.7, -.2, 1.5)), ((2.4, 2.0, 1.9), (-1.6, -.9, 3.5)), ((2.5, 2, 1.8), (1.9, -.6, 3.3)))]; return m
def link(): m = Model("ChainLink", 15); K = dict(col="7C6FA8", hi="D6C8FF", lo="3A2F60"); pts = [((.62 * math.cos(t)), 0, (.62 * math.sin(t)) + (.55 if math.sin(t) > 0 else -.55)) for t in np.linspace(0, 2 * PI, 19)]; m.tube(pts, .24, 7, smooth=False, **K); return m
def lock():
    m = Model("CatLock", 16); K = dict(col="8A78C0", hi="E0D4FF", lo="41336E"); block(m, [(1.7 * math.cos(t) * (1.08 if abs(math.cos(t)) > .5 else 1), 1.5 * math.sin(t)) for t in np.linspace(0, 2 * PI, 25)[:-1]], 1.1, (0, .55, 0), FRONT, bevel=.25, **K); [m.box((1.1, .8, 1.3), (a * 1.0, 0, 1.0), (0, a * .3, 0), taper=.12, bevel=.12, **K) for a in (-1, 1)]
    m.tube([(1.0 * math.cos(t), 0, 1.3 + 1.7 * math.sin(t)) for t in np.linspace(-.2, PI + .2, 17)], .26, 7, col="FFD66E", hi="FFF3C0", lo="B9853A"); m.ball((.34, .2, .4), (0, -.62, .1), sub=2, col="201638", hi="201638", lo="201638"); m.box((.3, .2, .8), (0, -.6, -.8), taper=1.6, bevel=.03, col="201638", hi="201638", lo="201638"); return m
def lotus():                                                        # one petal, its foot at 0, pointing up, hollow side to the front (-y)
    m = Model("LotusPetal", 17); bm = bmesh.new(); NX, NZ = 9, 12; G_ = [[None] * NX for _ in range(NZ)]
    for j in range(NZ):
        t = j / (NZ - 1); w = 2.5 * math.sin(PI * min(1, .10 + t * .90) ** .85) ** .75 * (1 if t < 1 else 0) + .02
        for i in range(NX): u = i / (NX - 1) * 2 - 1; G_[j][i] = bm.verts.new((w * u, .9 * (1 - u * u) * math.sin(PI * min(t * .9 + .1, 1)) - 1.5 * t * t + .9 * t, 9 * t))
    for j in range(NZ - 1):
        for i in range(NX - 1): bm.faces.new([G_[j][i], G_[j][i + 1], G_[j + 1][i + 1], G_[j + 1][i]])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.16); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, "FF8FA8", hi="FFF0F2", lo="E02E5A", smooth=True); return m
def bell():
    m = Model("GiantBell", 18); G = G3("gold"); m.lathe([(0, 9.4), (1.6, 9.2), (2.5, 8.2), (2.9, 6), (3.5, 3.4), (4.9, 1.2), (5.3, .3), (5.1, 0), (4.6, .1), (4.2, 1.2), (2.9, 3.6), (2.2, 8), (0, 8.6)][::-1], n=30, **G); ring_(m, 4.6, .3, (0, 0, 1.7), (0, 0, 0), dict(col="FFF1B8", hi="FFFFFF", lo="E0A040"), 41, 6); ring_(m, 3.0, .2, (0, 0, 6.6), (0, 0, 0), dict(col="FFF1B8", hi="FFFFFF", lo="E0A040"), 33, 6)
    ring_(m, 1.0, .32, (0, 0, 10.3), (STAND, 0, 0), G, 21, 7); m.paw(1.35, (0, -3.35, 4.3), (STAND + .22, 0, 0), .35, **G3("ruby")); m.on("Clapper"); m.tube([(0, 0, 8), (0, 0, .4)], .22, 6, **G); m.ball(1.15, (0, 0, -.1), sub=2, **G); return m
def crystal(): m = Model("BigCrystal", 19); m.lathe([(1.0, 0), (1.5, 1.2), (1.35, 5.2), (0, 8)], n=6, smooth=False, col="F4F4FF", hi="FFFFFF", lo="BDBDE4", edge=0); [m.lathe([(.5, 0), (.75, .6), (.65, 2.2), (0, 3.6)], p, r, 6, smooth=False, col="F4F4FF", hi="FFFFFF", lo="BDBDE4") for p, r in (((1.2, -.3, 0), (0, .45, .3)), ((-1.1, .2, 0), (.1, -.5, .9)))]; return m
def shard(i, o): m = Model("Shard%d" % i, 20 + i); m.on("Main", ao=False); m.slab(o, .22, (0, .11, 0), (STAND, 0, 0), bevel=.07, col="FFFFFF", hi="FFFFFF", lo="C9D6FF"); return m
def crown():                                                        # the crown a big splash makes
    m = Model("SplashCrown", 23); n = 13; r = m.rng; bm = bmesh.new(); N = n * 6; pr = []
    for j, (rr, z) in enumerate(((3.6, 0), (3.9, 1.0), (4.5, 2.1), (5.2, 3.0))): pr.append([(rr, z) for _ in range(N)])
    tall = [r.uniform(.6, 1.25) for _ in range(n)]
    def pt(j, i): rr, z = pr[j][0]; a = i / N * 2 * PI; k = (math.cos(i / 6 * 2 * PI) * .5 + .5) ** 1.6 * tall[(i + 3) // 6 % n]; q = j / 3; return ((rr + k * q * q * 1.7) * math.cos(a), (rr + k * q * q * 1.7) * math.sin(a), z + k * q * q * 3.6)
    vs = [[bm.verts.new(pt(j, i)) for i in range(N)] for j in range(4)]; [bm.faces.new([vs[j][i], vs[j][(i + 1) % N], vs[j + 1][(i + 1) % N], vs[j + 1][i]]) for j in range(3) for i in range(N)]
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.3); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, "9FE2FF", hi="FFFFFF", lo="3FA4EE", smooth=True)
    for i in range(n): a = i * 6 / N * 2 * PI; R_ = 5.2 + tall[i] * 2.4; m.ball(r.uniform(.25, .5), (R_ * math.cos(a), R_ * math.sin(a), 3.6 + tall[i] * 4.2), sub=1, col="D8F6FF", hi="FFFFFF", lo="8FD4FF")
    return m
def spout():                                                        # a twisting column of water
    m = Model("WaterSpout", 24); n = 7
    for s in range(n): m.tube([((2.0 + 1.5 * (abs(t - .45) * 1.6) ** 2 * 2.6) * math.cos(s * 2 * PI / n + t * 5.4), (2.0 + 1.5 * (abs(t - .45) * 1.6) ** 2 * 2.6) * math.sin(s * 2 * PI / n + t * 5.4), 24 * t) for t in np.linspace(0, 1, 26)], [.35 + 1.0 * math.sin(PI * min(t * .85 + .15, 1)) for t in np.linspace(0, 1, 26)], 6, **(dict(col="8AD8FF", hi="F4FDFF", lo="3C9CEC") if s % 2 else dict(col="C6F0FF", hi="FFFFFF", lo="5AB8F4")))
    return m
def burst():  # (no shading: they are tinted)
    m = Model("StarBurst", 25); m.on("Main", ao=False)
    for i in range(46): z = 1 - 2 * (i + .5) / 46; a = i * 2.39996; q = math.sqrt(1 - z * z); d = V((q * math.cos(a), q * math.sin(a), z)); L = m.rng.uniform(3.2, 6.2); e = V((0, 0, 1)).rotation_difference(d).to_euler(); m.lathe([(0, 0), (.62, .9), (0, L)], (0, 0, 0), tuple(e), 4, smooth=False, col="FFFFFF", hi="FFFFFF", lo="FFFFFF")
    return m
def shockring(): m = Model("ShockRing", 26); m.on("Main", ao=False); m.lathe([(4.0, 0), (4.9, .12), (5.4, .62), (5.6, 1.35), (5.05, .82), (4.5, .35), (4.0, 0)][::-1], n=48, **W); return m
def isle():
    m = Model("Isle", 27); m.lathe([(0, -4.6), (1.4, -3.9), (3.4, -2.2), (5.6, -.95), (6.1, -.6)], n=16, smooth=False, col="8D83B4", hi="CFC6EC", lo="4C4276"); m.lathe([(6.1, -.62), (6.45, -.4), (6.45, -.1), (6.2, 0), (0, 0)], n=32, smooth=False, **W)
    ring_(m, 5.3, .13, (0, 0, .03), (0, 0, 0), G3("gold"), 49, 6); m.paw(2.3, (0, 0, -.02), (0, 0, 0), .1, col="FFFFFF", hi="FFFFFF", lo="E8DCFF"); [m.rock((1.4, 1.2, 1.6), (2.8 * math.cos(a), 2.8 * math.sin(a), -4.2 + .5 * i), col="8D83B4", hi="CFC6EC", lo="4C4276", cuts=4) for i, a in enumerate((.5, 2.6, 4.4))]; return m
def coin(): m = Model("Coin", 28); m.cyl(1, .28, (0, .14, 0), (STAND, 0, 0), n=18, bevel=.07, **G3("gold")); m.paw(.55, (0, -.13, -.02), (STAND, 0, 0), .07, col="FFF1B8", hi="FFFFFF", lo="FFE08A"); return m
MK = dict(WingR=lambda: wing(1), WingL=lambda: wing(-1), GateFrame=gateframe, DoorR=lambda: door(1), DoorL=lambda: door(-1), HaloSun=halosun,
    PlanetPeach=lambda: planet("PlanetPeach", ("D8588A", "F58A6E", "FFC08A", "F2785E", "FFD9A0", "F08A9C", "C85A98"), 5, [(6.4, 7.6, "FFD9A0"), (7.8, 9.4, "F2A0C0"), (9.6, 10.1, "FFF0D0")]), PlanetTeal=lambda: planet("PlanetTeal", ("1E5FA8", "2C9CC8", "5CD6C8", "2C9CC8", "9CF0D8", "3AB0C8", "2468B0"), 5),
    MoonPaw=lambda: planet("MoonPaw", ("CFC8EC", "DCD6F4", "E6E0FA", "DCD6F4"), 5, None, pawspots(((0, -.18, .34), (-.42, .22, .15), (-.15, .42, .16), (.15, .42, .16), (.42, .22, .15)))), Asteroid=rockball, ClockRing=clockring, HandLong=lambda: hand("HandLong", 8.2, .42), HandShort=lambda: hand("HandShort", 5.4, .55), Gear=gearwheel,
    Column=column, CloudPuff=puff, ChainLink=link, CatLock=lock, LotusPetal=lotus, GiantBell=bell, BigCrystal=crystal, Shard1=lambda: shard(1, [(-1.4, -1.8), (1.2, -1.1), (.5, 2.3)]), Shard2=lambda: shard(2, [(-1.0, -1.6), (.9, -2.0), (1.6, .4), (-.2, 1.9)]), Shard3=lambda: shard(3, [(-.5, -2.4), (.7, -.6), (.1, 2.6), (-.9, .3)]),
    SplashCrown=crown, WaterSpout=spout, StarBurst=burst, ShockRing=shockring, Isle=isle, Coin=coin)
if __name__ == "__main__": main("shows", MK, cols=8, px=230, views=((-20, 18),))
