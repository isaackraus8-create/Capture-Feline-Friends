# Second fix list of the owner (2026-12-24): mends (ski lift line, wreck, harp, lighthouse landing) and new versions (Poseidon fountain, seahorse,
# sphinx, castle knight, snow pines, icicles). These win over the same names in zone_a/b/j/k.py.
# Run: blender -b -t 3 --factory-startup -P fix2.py -- [Names] --sheet
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "zone_k.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "zone_k.py", "exec"))
pal(pos="CFE9E4 FBFFFC 7FAFC0", beardx="F2FBF8 FFFFFF A9CBD6", ptail="3FB9B4 A6F2DC 1F6E8C", horse="F7B93E FFE79A C4702A", horsefin="FF9A5C FFD9A0 D8583C", lime="F2BE76 FFE3A8 B4733C", nblue="5B7FB8 93B4DC 3E5688", ngold="F2C878 FFE6AE C08E4C", steel="B9C3DA F6F9FF 6C7698", cape="C8304E F2687C 7C1C40", capeb="3E58B8 7C98EC 243478",
    fneedle="2C8A9A 7FD6DC 1D4F78", vneedle="5668C0 A4B4F0 34387E", tneedle="38A694 A2ECD0 1E6A74", frostx="BEE6FF FFFFFF 78B4EC")
BARK, SNOW = KW("bark"), KW("snow")
def sheet_(m, vs, fs, cs, smooth=True, layer=None):
    """closed or open surface, faces wound as given"""
    L = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"] += [tuple(float(x) for x in v) for v in vs]
    for f in fs: L["f"].append([b + i for i in f]); L["c"].append([np.asarray(cs[i], float) for i in f]); L["s"].append(smooth)
def sculpt(m, src, voxel, tris, colfn, push=None, smooth=3):
    """melts the closed shapes of the model src together like carved stone and adds the result to m. colfn(point, normal), push(point, normal) -> new point"""
    vs, fs = [], []
    for L in src.L.values(): b = len(vs); vs += L["v"]; fs += [[b + i for i in f] for f in L["f"]]
    me = bpy.data.meshes.new("s"); me.from_pydata([tuple(v) for v in vs], [], fs); me.update(); o = bpy.data.objects.new("s", me); bpy.context.scene.collection.objects.link(o)
    r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = voxel; q = o.modifiers.new("q", "SMOOTH"); q.factor = .5; q.iterations = smooth
    def bake():
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); n = bpy.data.meshes.new_from_object(e); o.modifiers.clear(); o.data = n; return n
    me = bake()
    if push: ps = [push(v.co.copy(), v.normal.copy()) for v in me.vertices]; [setattr(v, "co", p) for v, p in zip(me.vertices, ps)]; me.update()
    me.calc_loop_triangles(); k = len(me.loop_triangles); d = o.modifiers.new("d", "DECIMATE"); d.ratio = min(1, tris / k); d.use_collapse_triangulate = True; me = bake()
    cs = [colfn(v.co, v.normal) for v in me.vertices]; sheet_(m, [v.co for v in me.vertices], [list(p.vertices) for p in me.polygons], cs); print("SCULPT", k, "->", len(me.polygons)); bpy.data.objects.remove(o)
def sweep(m, pts, n, rad, col, cap=True, up0=(0, 1, 0)):
    """a tube through (x, y, z, r); rad(i, a) scales the radius, col(i, a) colours; a = 0 looks along up0"""
    P_ = [V(p[:3]) for p in pts]; K = len(P_); vs, cs = [], []; up = V(up0)
    for i, p in enumerate(P_):
        d = (P_[min(i + 1, K - 1)] - P_[max(i - 1, 0)]).normalized(); x = (up - d * up.dot(d)).normalized(); y = d.cross(x); up = x
        for j in range(n): a = TAU * j / n; vs.append(p + (x * cos(a) + y * sin(a)) * pts[i][3] * rad(i, a)); cs.append(col(i, a))
    fs = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(K - 1) for j in range(n)]
    if cap: vs += [P_[0], P_[-1]]; cs += [col(0, 0), col(K - 1, 0)]; a, b = len(vs) - 2, len(vs) - 1; fs += [[a, (j + 1) % n, j] for j in range(n)] + [[b, (K - 1) * n + j, (K - 1) * n + (j + 1) % n] for j in range(n)]
    sheet_(m, vs, fs, cs)
def icic(m, x, y, z, L, r, n=5):
    if n == 4: m.lathe([(0, -L), (r * .8, -L * .25), (r, .08)], (x, y, z), n=4, smooth=False, col="frostx", hi="frostx_hi", lo="frostx_lo"); return
    m.lathe([(0, -L), (r * .42, -L * .5), (r * .78, -L * .18), (r, 0), (0, .06)], (x, y, z), n=n, smooth=False, col="frostx", hi="frostx_hi", lo="frostx_lo")
# ---------------------------------------------------------------- mends
def liftline2():
    """cables with cat gondolas and chairs: every hanger runs from its clamp on the wire into the cabin's roof"""
    m = Model("SnowLiftLine", 734); sag = lambda y: -2.0 * (1 - (y / 39) ** 2); YS = [-39, -31, -24, -16, -8, -1, 6, 14, 22, 30, 39]
    for s in (-1, 1): m.tube([(s * 6, y, sag(y)) for y in YS], .17, 5, "iron")
    for i, (s, y, c_) in enumerate(((-1, -24, "skir"), (1, -8, "skiy"), (-1, 6, "skib"), (1, 22, "scarf"))):
        x = s * 6; z = sag(y); m.box((.6, 1.3, .62), (x, y, z - .31), bevel=.1, **KW("iron"))
        if i % 2 == 0:
            zz = z - 5.0; m.tube([(x, y, z), (x, y, zz + 1.7)], .2, 6, "iron"); m.lathe([(.75, -.35), (.75, .05), (.45, .4), (.22, .6)], (x, y, zz + 2.1), n=10, smooth=False, **KW("iron"))
            m.ball((1.9, 2.3, 2.1), (x, y, zz), sub=3, **KW(c_)); m.lathe([(1.86, -.5), (2.02, -.35), (2.05, 0), (2.02, .35), (1.86, .5)], (x, y, zz - .5), n=16, smooth=False, sy=1.2, **KW("snow")); [ear(m, (x, y + d * 1.35, zz + 1.3), 1.2, 1.4, .7, (d * -.35, 0, PI / 2), c_, inner="pink_hi") for d in (-1, 1)]; glow(m); [m.ball((.2, .9, .75), (x + d * 1.72, y, zz + .7), sub=1, col="star_hi", hi="star_hi", lo="amber_hi") for d in (-1, 1)]; m.on("Main")
        else:
            zz = z - 6; m.tube([(x, y, z), (x, y, z - 2.2), (x, y + 1.0, z - 3.0), (x, y + 1.0, zz + .1)], .18, 6, "iron"); m.box((3.6, 1.8, .3), (x, y, zz), bevel=.1, **KW(c_)); m.box((3.6, .3, 1.7), (x, y + 1.0, zz + .3), bevel=.1, **KW(c_)); m.ball((.8, .8, .95), (x, y, zz + 1.1), sub=2, **KW("hive")); m.ball((.72, .68, .66), (x, y - .2, zz + 2.3), sub=2, **KW("hive")); [ear(m, (x + d * .42, y - .2, zz + 2.8), .5, .65, .3, (0, d * .3, 0), "hive", inner="pink_hi") for d in (-1, 1)]; [m.ball((.1, .06, .12), (x + d * .28, y - .85, zz + 2.4), sub=1, **KW("ink")) for d in (-1, 1)]; m.lathe([(.55, 0), (.75, .2), (.5, .45)], (x, y - .1, zz + 1.6), n=9, **KW("scarf"))
    return m
_catball = catball
def sailface(m, at, R, col, face="glow", ears=True, n=16):
    """the wreck's flag cat, painted on the sail instead of a ball that stuck through it"""
    w0, w1, z0, z1, B, y0 = 13, 11, 19.9, 13.0, 1.6, .4
    def on(x, z, d): v = (z - z0) / (z1 - z0); u = 2 * x / (w0 + (w1 - w0) * v); return (x, y0 - B * (1 - u * u) * sin(PI * (.15 + .75 * v)) + d, z)
    def patch(o, cx, cz, col_, d, rings=5):
        o = [(cx + x, cz + z) for x, z in o]; k = len(o); vs = [on(cx, cz, d)] + [on(cx + (x - cx) * r / rings, cz + (z - cz) * r / rings, d) for r in range(1, rings + 1) for x, z in o]; fs = [[0, 1 + j, 1 + (j + 1) % k] for j in range(k)] + [[1 + r * k + j, 1 + (r + 1) * k + j, 1 + (r + 1) * k + (j + 1) % k, 1 + r * k + (j + 1) % k] for r in range(rings - 1) for j in range(k)]
        cs = [P[col_]] * len(vs); raw(m, vs, fs if d < 0 else [f[::-1] for f in fs], cs)
    head = []
    for i in range(28):
        a = TAU * i / 28; x, z = 2.35 * cos(a), 1.85 * sin(a) - .3
        head.append((x, z))
    hd = [(2.35 * cos(a), 1.85 * sin(a) - .3) for a in np.linspace(-PI * 1.27, PI * .27, 20)] + [(1.95, 2.5), (.75, 1.55), (-.75, 1.55), (-1.95, 2.5)]
    for d, e in ((-.22, -.30), (.34, .42)):
        patch(hd, 0, 16.4, "ink", d); [patch([(.42 * cos(a), .52 * sin(a)) for a in np.linspace(0, TAU, 11)[:-1]], s * .95, 16.45, "snow", e, 2) for s in (-1, 1)]; patch([(0, -.22), (.26, .14), (-.26, .14)], 0, 15.75, "cpink", e, 1)
        for s in (-1, 1): patch([(s * x, z) for x, z in ((0, -.1), (.35, -.42), (.8, -.2), (.76, -.05), (.38, -.24), (.08, .06))][::s], 0, 15.4, "snow", e, 1)
def wreck2():
    global catball; catball = sailface
    try: return wreck()
    finally: catball = _catball
def crystalharp2():
    """the crystal harp: every string runs from the glowing stud in the neck down into the sound body"""
    m = Model("CrystalHarp", 754); up_ = spl([(5.4, 0, -.6, 1.6), (5.8, 0, 5, 1.2), (4.6, 0, 11, 1.0), (1.6, 0, 15.6, .9), (-2.2, 0, 16.2, .85), (-4.6, 0, 18.4, .7), (-6.4, 0, 18.0, .5), (-6.2, 0, 16.6, .3)], 4); lo_ = spl([(5.4, 0, 0, 1.4), (1.2, 0, 1.3, 1.2), (-3.4, 0, 6.5, 1.0), (-5.6, 0, 12.0, .9), (-4.6, 0, 18.0, .7)], 5)
    limb(m, up_, ("wit_lo", "wit", "wit_hi"), 8, end="round"); limb(m, lo_, ("geo_lo", "geo", "geo_hi"), 8, end="round")
    def at(c_, x, best): zs = [a[2] + (b[2] - a[2]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(c_, c_[1:]) if min(a[0], b[0]) <= x <= max(a[0], b[0]) and abs(a[0] - b[0]) > 1e-6]; return best(zs)
    glow(m)
    for i in range(10):
        xb = 3.9 - .86 * i; xt = xb - .25; b = at(lo_, xb, min); t = at(up_, xt, max if xt > 4 else min); k = "geoi_hi" if i % 2 else "geob_hi"; m.tube([(xb, 0, b), (xt, 0, t)], .10, 5, k, hi="white", lo=k); r = .30; m.ball((r, 1.32, r), (xb, 0, b + .35), sub=1, col=k, hi="white", lo=k); m.ball((r, 1.05, r), (xt, 0, t), sub=1, col=k, hi="white", lo=k)
    m.on("Main"); cluster(m, [(6.6, -.6, -.3, 6.4, 1.2), (7.6, .9, -.55, 4.4, .9), (4.2, 1.4, .2, 3.6, .9)], (0, 0, -.3), xp("geoi")); cluster(m, [(-.8, -1.2, .1, 2.8, .7), (.6, 1.2, -.2, 2.4, .6)], (0, 0, -.3), xp("geob")); [crystal(m, Matrix.Translation((x, 0, z)) @ Euler((0, r, 0)).to_matrix().to_4x4(), h, .5, xp("geob")) for x, z, r, h in ((-2.0, 16.8, -.2, 2.2), (1.6, 16.2, .3, 1.8), (4.8, 11.6, .9, 1.7), (-5.6, 18.6, -.5, 1.8))]; m.lathe([(8, -.3), (7.6, .3), (0, .45)], (1, 0, 0), n=14, smooth=False, sy=.62, **KW("geo")); return m
def jetty():
    """in front of the lighthouse door: a stone landing and a wooden jetty with a moored rowing boat (same pivot and scale as the lighthouse)"""
    m = Model("LighthouseJetty", 801); L_ = KW("log_"); W = -3.2
    m.rock((8.6, 5.0, 5.4), (0, -9.4, -5.0), col="rock", cuts=5, seed=4, taper=.9); m.rock((5.0, 4.4, 4.4), (-4.6, -8.0, -5.0), col="rock", cuts=5, seed=7, taper=.84); m.rock((4.6, 4.2, 3.8), (4.8, -8.6, -5.0), col="rock", cuts=5, seed=9, taper=.84); m.box((6.4, 4.0, .5), (0, -9.7, .15), bevel=.16, wob=.05, **KW("stone"))
    for i in range(11): m.box((5.0, 1.02, .34), (.0, -12.1 - 1.12 * i, .05 - .0 * i), (0, 0, m.rng.uniform(-.03, .03)), bevel=.08, wob=.03, **(KW("plank") if i % 3 else L_))
    [m.box((.5, 12.6, .5), (s * 1.8, -17.6, -.42), bevel=.08, **KW("hulld")) for s in (-1, 1)]
    for y in (-12.6, -17.8, -23.2): [m.lathe([(.42, -15), (.42, 1.5), (.52, 1.55), (.52, 1.95), (0, 2.1)], (s * 2.5, y, 0), n=8, smooth=False, **L_) for s in (-1, 1)]; m.box((5.2, .4, .4), (0, y, -1.0), bevel=.06, **KW("hulld"))
    for s in (-1, 1): ys = np.linspace(-12.6, -23.2, 9); m.tube([(s * 2.5, y, 1.55 - .55 * abs(sin(PI * (i % 4) / 4))) for i, y in enumerate(ys)], .13, 5, "hive")
    m.lathe([(.3, 0), (.3, 4.4)], (2.5, -23.2, 1.8), n=7, smooth=False, **L_); m.box((.24, 1.6, .24), (2.5, -23.7, 5.9), bevel=.04, **L_); glow(m); m.ball((.62, .62, .72), (2.5, -24.3, 4.9), sub=2, col="star_hi", hi="star_hi", lo="amber_hi"); m.on("Main"); m.lathe([(.75, 0), (.5, .4), (.14, .55), (.14, .85)], (2.5, -24.3, 5.4), n=8, smooth=False, **KW("iron"))
    with moved(m, mat((5.6, -18.2, W - .75), (0, 0, .12))): hullm(m, 3.6, 1.75, 1.75, "skib", "snow", 8); [m.box((2.7, .7, .16), (0, y, 1.35), bevel=.04, **KW("plank")) for y in (-1.0, 1.2)]
    m.tube([(5.4, -20.9, W + 1.0), (4.0, -21.6, -1.6), (2.6, -22.9, 1.0)], .1, 4, "hive"); m.lathe([(.62, 0), (.7, .3), (.62, .9), (.7, 1.3), (0, 1.35)], (-1.5, -13.4, .38), n=9, smooth=False, **KW("log_")); return m
# ---------------------------------------------------------------- the sea king
def seaking(m):
    """King of the sea: a merman cat of pale marble with trident, crown and a long curling beard; about 17 high, foot at z = 0"""
    s_ = Model("s", 5); S = KW("pos"); b = lambda r, at, rot=(0, 0, 0): s_.ball(r, at, rot, sub=3, **S); t = lambda pts, k=4: limb(s_, spl(pts, k), ("pos_lo", "pos", "pos_hi"), 10)
    s_.lathe([(1.75, 0), (1.62, 1.0), (1.75, 2.0), (2.15, 3.2), (2.2, 3.9), (1.7, 4.6), (1.0, 5.2), (.95, 6.0)], (0, 0, 2.4), n=18, sy=.78, **S); [b((1.12, .75, .82), (d * .98, -1.22, 5.9)) for d in (-1, 1)]; [b((.52, .34, .42), (d * .50, -1.36, z), (0, 0, 0)) for d in (-1, 1) for z in (4.75, 4.0, 3.3)]
    [b((1.08, 1.0, 1.0), (d * 2.25, .05, 6.35)) for d in (-1, 1)]; t([(-2.35, 0, 6.3, .92), (-3.5, -.45, 5.35, .80), (-4.3, -1.15, 6.0, .62), (-4.55, -1.75, 7.2, .52)]); t([(2.35, 0, 6.3, .92), (3.55, -.1, 4.9, .80), (3.35, -1.2, 3.8, .62), (2.55, -2.1, 3.75, .5)]); b((.85, .82, .8), (-4.55, -2.0, 7.6)); [b((.33, .36, .3), (-4.55 + dx, -2.62, 7.6 + dz)) for dx, dz in ((-.45, .1), (0, .28), (.45, .1))]; b((.95, .85, .62), (2.2, -2.45, 3.7))
    b((2.35, 2.05, 2.0), (0, -.3, 9.7)); [b((1.05, .8, .8), (d * 1.35, -1.55, 9.0)) for d in (-1, 1)]; b((.95, .62, .58), (0, -2.15, 8.95)); s_.tube([(0, -1.9, 10.4), (0, -2.45, 9.5)], [.42, .36], 8, **S); [s_.tube([(d * .35, -2.12, 10.25), (d * 1.0, -2.18, 10.62), (d * 1.75, -1.65, 10.4)], [.24, .30, .16], 8, **S) for d in (-1, 1)]
    for d in (-1, 1): ear(s_, (d * 1.6, .0, 10.9), 1.7, 2.2, 1.1, (0, d * .42, 0), "pos")
    sculpt(m, s_, .17, 4200, lambda p, n: ramp(tr("pos"), .34 + .24 * n.z + .02 * p.z + .05 * n.x))
    [m.lathe([(.46, -.02), (.30, .05), (0, 1.35)], (d * 1.72, -.42, 11.25), (.12, d * .42, 0), 8, sx=1, sy=.35, col="cpink", hi="cpink_hi", lo="cpink") for d in (-1, 1)]
    for d in (-1, 1): m.ball((.46, .24, .36), (d * .98, -2.08, 9.92), (0, 0, d * .34), sub=2, col="white", hi="white", lo="beardx_lo"); m.ball((.24, .12, .30), (d * .92, -2.27, 9.92), (0, 0, d * .34), sub=2, **KW("ptail")); m.ball((.10, .06, .22), (d * .90, -2.36, 9.92), sub=1, **KW("ink")); m.tube([(d * .50, -2.28, 9.86), (d * .74, -2.36, 10.24), (d * 1.18, -2.18, 10.28), (d * 1.52, -1.88, 9.98)], [.05, .09, .09, .04], 5, "pos_lo", hi="pos_lo", lo="pos_lo")
    m.ball((.30, .2, .2), (0, -2.76, 9.28), sub=1, **KW("cpink"))
    # beard: a full fall of locks, each ending in a curl; moustache on top
    B = ("beardx_lo", "beardx", "beardx_hi"); lock = lambda x, y, z, L, w, cu, r=.42: limb(m, spl([(x, y, z, r * .8), (x + w * .5 - cu * .22, y - .32, z - L * .35, r), (x + w - cu * .08, y - .22, z - L * .72, r * .85), (x + w + cu * .15, y - .34, z - L, r * .62), (x + w + cu * .62, y - .42, z - L * 1.02, r * .56), (x + w + cu * .74, y - .44, z - L * .88, r * .48), (x + w + cu * .44, y - .46, z - L * .85, r * .36)], 4), B, 6, end="round")
    m.ball((1.55, .85, 1.35), (0, -1.75, 8.0), sub=2, **KW("beardx")); m.ball((1.05, .7, 1.5), (0, -1.75, 6.7), sub=2, **KW("beardx"))
    for x, y, z, L, w, cu, r in ((-1.75, -1.2, 9.0, 2.6, -.45, -.8, .42), (1.75, -1.2, 9.0, 2.6, .45, .8, .42), (-1.15, -1.75, 8.5, 3.3, -.35, -.8, .46), (1.15, -1.75, 8.5, 3.3, .35, .8, .46), (-.55, -2.1, 8.3, 4.0, -.15, -.7, .48), (.55, -2.1, 8.3, 4.0, .15, .7, .48), (0, -2.35, 8.2, 4.6, .0, .7, .46)): lock(x, y, z, L, w, cu, r)
    for d in (-1, 1): limb(m, spl([(d * .1, -2.72, 8.98, .28), (d * .8, -2.78, 8.72, .38), (d * 1.7, -2.4, 8.5, .32), (d * 2.3, -2.05, 8.9, .22), (d * 2.1, -2.1, 9.25, .12)], 3), B, 6, end="round")
    for x, y, z, L, w, cu in ((-2.0, .5, 10.2, 4.4, -.7, -.9), (2.0, .5, 10.2, 4.4, .7, .9), (-1.4, 1.4, 10.6, 5.2, -.6, -.9), (1.4, 1.4, 10.6, 5.2, .6, .9), (0, 1.75, 10.6, 5.6, .1, .8)): limb(m, spl([(x, y, z, .5), (x + w * .5, y + .35, z - L * .35, .62), (x + w, y + .15, z - L * .7, .5), (x + w + cu * .2, y + .1, z - L, .36), (x + w + cu * .7, y, z - L * .96, .22)], 3), B, 6, end="round")
    # crown
    m.lathe([(1.62, 0), (1.78, .12), (1.72, .62), (1.84, .78), (1.62, .9), (1.45, .5)], (0, -.12, 11.2), n=18, smooth=False, sy=.9, **KW("goldx"))
    for i in range(8):
        a = TAU * i / 8 - PI / 2; x, y = 1.7 * cos(a), 1.52 * sin(a) - .12; big = i % 2 == 0; h = 1.7 if big else 1.1; m.tube([(x, y, 11.9), (x * 1.08, y * 1.08, 11.9 + h * .55), (x * 1.02, y * 1.02, 11.9 + h)], [.24, .17, .07], 6, "goldx"); m.ball(.24 if big else .17, (x * 1.02, y * 1.02, 11.95 + h), sub=1, **KW("white" if False else "beardx")); m.ball((.24, .24, .28), (1.8 * cos(a), 1.62 * sin(a) - .12, 11.65), sub=1, **KW("cyanx" if big else "cpink"))
    # tail with scales, belt of shells, tail fin
    tl = spl([(0, .1, 3.2, 1.72), (.2, -.75, 2.1, 1.82), (1.3, -1.9, 1.35, 1.5), (3.0, -2.3, 1.05, 1.18), (4.5, -1.2, 1.1, .92), (4.9, .5, 1.7, .70), (4.7, 1.5, 3.2, .50), (4.9, 1.8, 4.6, .34)], 5); limb(m, tl, ("ptail", "ptail", "ptail_hi"), 12)
    P_ = [V(p[:3]) for p in tl]; up = None
    for i in range(2, len(tl) - 3):
        d = (P_[i + 1] - P_[i - 1]).normalized(); up = V((0, 0, 1)) if up is None else up; x = (up - d * up.dot(d)).normalized(); up = x; y = d.cross(x); r = tl[i][3]; k = max(6, round(r * 7))
        for j in range(k): a = TAU * (j + .5 * (i % 2)) / k; n_ = x * cos(a) + y * sin(a); p = P_[i] + n_ * r * 1.0; N.spade(m, tuple(p), tuple(n_), tuple(d + n_ * .16), .62 * r ** .45, (i / len(tl)) * .7 + .15 + m.rng.uniform(0, .15), .10, ("ptail_lo", "ptail", "ptail_hi"), simple=True)
    m.lathe([(1.7, -.22), (2.06, -.12), (2.06, .22), (1.7, .34)], (0, -.04, 4.02), (.10, 0, 0), n=20, smooth=False, sy=.84, **KW("goldx"))
    for sx in (-1, 1):
        vs, cs = [], []; o = V((4.9, 1.8, 4.5)); k = 7
        for j in range(k + 1): a = .12 + 1.35 * j / k; L = 2.9 * (1 - .32 * j / k) * (1 if j % 2 == 0 else .84); e = o + V((sx * sin(a) * L, .55 * sin(a) * L * .3, cos(a) * L)); vs += [o + V((0, -.12, 0)), e]; cs += [P["ptail"], P["ptail_hi"] if j % 2 == 0 else P["horsefin_hi"]]
        fs = [[2 * j, 2 * j + 1, 2 * j + 3] for j in range(k)]; raw(m, vs, fs, cs); raw(m, [v + V((0, .1, 0)) for v in vs], [f[::-1] for f in fs], cs)
        [m.tube([tuple(vs[2 * j]), tuple(vs[2 * j + 1])], [.12, .05], 4, "ptail_lo", hi="ptail") for j in range(0, k + 1, 2)]
    # shoulder shells and sash, bracelets
    for d in (-1, 1): m.lathe([(1.25, -.35), (1.32, .0), (1.05, .62), (.45, 1.0), (0, 1.08)], (d * 2.35, .05, 6.45), (0, d * .5, 0), 10, smooth=False, **KW("goldx")); m.ball(.34, (d * 2.95, -.85, 6.6), sub=1, **KW("cyanx"))
    m.tube([(-1.9, -1.0, 7.0), (-.9, -1.85, 6.2), (.4, -1.75, 5.1), (1.5, -1.15, 4.0), (1.6, .2, 3.6)], [.3, .42, .45, .4, .2], 6, "cape"); m.lathe([(.62, -.2), (.74, 0), (.62, .2)], (-4.42, -1.42, 6.6), (.4, -.15, 0), 10, smooth=False, **KW("goldx")); m.lathe([(.66, -.2), (.78, 0), (.66, .2)], (3.1, -1.45, 3.8), (PI / 2, 0, .6), 10, smooth=False, **KW("goldx"))
    # trident
    with moved(m, mat((-4.55, -2.05, 0), (0, -.05, 0))):
        G = KW("goldx"); m.tube([(0, 0, -.2), (0, 0, 13.0)], .22, 8, "goldx"); [m.lathe([(.22, -.2), (.42, 0), (.22, .2)], (0, 0, z), n=8, smooth=False, **G) for z in (4.8, 9.6, 12.6)]; m.ball((.44, .44, .44), (0, 0, 13.0), sub=2, **KW("cyanx")); m.tube([(0, 0, 13.2), (0, 0, 15.6)], [.26, .2], 7, "goldx"); m.lathe([(.2, 0), (.62, .15), (0, 1.7)], (0, 0, 15.5), n=4, smooth=False, sy=.5, **G)
        for d in (-1, 1): m.tube([(0, 0, 13.4), (d * .9, 0, 13.45), (d * 1.45, 0, 14.0), (d * 1.45, 0, 15.1)], [.2, .24, .24, .18], 7, "goldx"); m.lathe([(.18, 0), (.52, .15), (0, 1.4)], (d * 1.45, 0, 15.0), n=4, smooth=False, sy=.5, **G)
    m.rock((5.6, 4.6, 2.6), (.4, .4, -.5), col="rock", cuts=5, seed=12, taper=.8)
def lagoon_fountain2():
    """the lagoon fountain with the sea king on his shell throne"""
    m = Model("LagoonFountain", 17); K = {**AQ}; m.cyl(11.7, .9, (0, 0, -.4), n=22, bevel=0, **K); ringstones(m, 10.2, 12.1, -.4, 1.12, 18, segs=1, bevel=.16, **K)
    m.lathe([(8.9, .4), (9.1, 1.0), (8.7, 1.25), (8.7, 1.9), (7.6, 1.9), (7.5, .9), (4, .9)], n=20, smooth=False, **K); ringstones(m, 7.5, 9.35, 1.85, .7, 16, segs=1, bevel=.18, col="aqua_hi", hi="F2FFFA", lo="aqua")
    m.lathe([(4.6, .8), (4.5, 1.9), (3.9, 2.4), (3.9, 3.2)], n=16, smooth=False, **K); clam(m, 6.2, 2.9, 1.42, 5.3, .0, y=-.4, ribs=9, sub=1, sx=1.14, th=.42, ns=(.06, .42, .78, 1.0), up=5.7); m.lathe([(4.7, .1), (4.3, .5), (2.4, .85), (0, .95)], (0, -.5, 3.9), n=16, sx=1.12, col="sand", hi="sand_hi", lo="sand_lo")
    with moved(m, mat((0, .5, 4.6), sc=.98)): seaking(m)
    m.on("Glow", material="Neon", ao=False); m.ball((.95, .95, .95), (2.15, -2.0, 9.35), sub=2, col="FFF3EA", hi="FFFFFF", lo="FFD6EC"); m.on("Main")
    for a, s, q, col in ((-2.45, .62, .2, "cpink"), (.62, .66, 1.0, "cviolet")):
        with moved(m, mat((cos(a) * 10.0, sin(a) * 10.0, .5), (0, 0, q), s)): branchy(m, col, LA, n=5, knobs=1, lite=True)
    for a, s, col in ((-.55, .62, "corange"), (1.9, .6, "cpink")):
        with moved(m, mat((cos(a) * 10.4, sin(a) * 10.4, .5), sc=s)): brain(m, 2.1, 3.0, 4, 5, col=col)
    m.on("Water", transparency=.15, ao=False); n = 24; L = m.L.setdefault("Water", dict(v=[], f=[], c=[], s=[])); L["v"] += [(r_ * cos(TAU * i / n), r_ * sin(TAU * i / n), 1.75) for r_ in (3.8, 6.2, 7.65) for i in range(n)]
    for k, (a, b) in enumerate((("water", "water"), ("water", "foam"))):
        for i in range(n): j = (i + 1) % n; L["f"].append([k * n + i, (k + 1) * n + i, (k + 1) * n + j, k * n + j]); L["c"].append([c(a), c(b), c(b), c(a)]); L["s"].append(True)
    m.on("Main"); return m
def seahorse2():
    """a real seahorse, much enlarged: bent neck, long snout, bony rings, round belly, back fin, tail rolled round a stem of coral. Looks along -X"""
    m = Model("LagoonSeahorse", 747); m.lathe([(4.2, -.4), (4.2, .5), (3.4, .7), (3.2, 1.6), (0, 1.7)], n=12, smooth=False, **AQ)
    m.rock((3.6, 3.0, 1.7), (.6, .2, 1.3), col="rock", cuts=5, seed=3)
    body = [(-1.0, 18.1, 1.05), (.3, 18.0, 1.35), (1.3, 16.9, 1.25), (1.65, 15.4, 1.25), (1.35, 13.8, 1.55), (.65, 12.2, 2.0), (.1, 10.6, 2.35), (.25, 9.0, 2.15), (.95, 7.6, 1.65), (1.6, 6.3, 1.22), (1.95, 5.1, 1.0)]
    cx, cz = .15, 4.55; body += [(cx + R * cos(a), cz + R * sin(a), r) for a, R, r in ((-.45, 1.75, .88), (-1.2, 1.65, .78), (-2.0, 1.5, .70), (-2.8, 1.36, .62), (-3.6, 1.2, .54), (-4.4, 1.04, .46), (-5.2, .88, .38), (-6.0, .74, .32), (-6.8, .62, .24))]
    q = spl([(x, 0, z, r) for x, z, r in body], 6); K = len(q); H, HI, LO = P["horse"], P["horse_hi"], P["horse_lo"]
    def step(i): return max(0, 1 - abs((i % 3) - 1)) if i > 7 else 0
    # a: 0 = +Y side; the belly looks to -X
    flat = lambda i, a: (1 + .085 * step(i)) * (1 + .05 * cos(7 * a) * (1 if i > 7 else 0))
    def col(i, a):
        d = V((0, 0, 0)); p = q[i]; t = V(q[min(i + 1, K - 1)][:3]) - V(q[max(i - 1, 0)][:3]); t.normalize(); x = V((0, 1, 0)); y = t.cross(x); n = x * cos(a) + y * sin(a); belly = max(0, n.dot(V((-1, 0, 0)))) if i < K * .55 else 0
        k = mix(H, HI, .45 * step(i)) if step(i) else mix(H, LO, .42); return mix(k, P["cream"], .55 * belly) * (1 - .10 * (n.x > .75))
    sweep(m, q, 14, flat, col)
    for i in range(10, K - 14, 3):      # the bony points along the back and the sides
        p = V(q[i][:3]); t = (V(q[i + 1][:3]) - V(q[i - 1][:3])).normalized(); y = V((0, 1, 0)).cross(t); y = y if y.dot(V((1, 0, 0))) > 0 else -y
        if y.x < .2: continue
        r = q[i][3]
        for d in (y, (y * .55 + V((0, .85, 0))).normalized(), (y * .55 - V((0, .85, 0))).normalized()): m.lathe([(.26, -.12), (0, .5)], p + d * r * 1.02, tuple(d.to_track_quat("Z", "Y").to_euler()), 5, smooth=False, **KW("horsefin"))
    # head: cheek, snout, eyes with rings, crown
    m.ball((1.55, 1.12, 1.25), (-1.35, 0, 17.55), (0, -.35, 0), sub=3, **KW("horse")); [m.ball((.95, .35, .85), (-1.2, s * .85, 17.1), sub=2, **KW("horse")) for s in (-1, 1)]
    limb(m, spl([(-2.0, 0, 17.2, .92), (-3.2, 0, 16.55, .60), (-4.6, 0, 15.85, .46), (-5.7, 0, 15.35, .46), (-6.15, 0, 15.15, .62)], 4), ("horse", "horse", "horse_hi"), 10, end="open", inside="horse_lo"); m.lathe([(.52, -.1), (.70, 0), (.52, .1)], (-5.0, 0, 15.67), (0, -PI / 2 - .42, 0), 10, **KW("horsefin"))
    for s in (-1, 1): m.lathe([(.66, -.1), (.62, .12), (.40, .2)], (-1.75, s * 1.0, 17.95), (-s * PI / 2, 0, 0), 14, **KW("horse_" if False else "horsefin")); m.ball((.45, .32, .45), (-1.78, s * 1.08, 17.95), sub=2, **KW("ink")); m.ball((.13, .08, .13), (-1.94, s * 1.36, 18.12), sub=1, col="white", hi="white", lo="white")
    for i, (x, z, r, h) in enumerate(((-1.35, 18.55, -.55, 1.0), (-.75, 18.95, -.25, 1.45), (.0, 19.1, .08, 1.7), (.75, 18.85, .42, 1.4), (1.3, 18.2, .8, 1.0))): m.lathe([(.38, -.35), (.30, h * .35), (0, h)], (x, 0, z), (0, r, 0), 6, sy=.7, **KW("horsefin")); 
    [m.lathe([(.24, -.3), (0, .95)], (.0 + .4 * d, s * .55, 18.95), (-s * .5, .1, 0), 5, **KW("horsefin")) for s in (-1, 1) for d in (-1, 1)]
    def fan(o, dirs, L, col_a, col_b, th=(0, .1, 0)):
        k = len(dirs) - 1; vs, cs = [], []
        for j, (b, d) in enumerate(dirs): e = V(b) + V(d).normalized() * L(j / k) * (1 if j % 2 == 0 else .88); vs += [V(b), V(b).lerp(e, .55), e]; cs += [P[col_a], mix(P[col_a], P[col_b], .5), P[col_b]]
        fs = [f for j in range(k) for f in ([3 * j, 3 * j + 1, 3 * j + 4, 3 * j + 3], [3 * j + 1, 3 * j + 2, 3 * j + 5, 3 * j + 4])]; raw(m, vs, fs, cs); raw(m, [v + V(th) for v in vs], [f[::-1] for f in fs], cs); [m.tube([tuple(vs[3 * j]), tuple(vs[3 * j + 2])], [.11, .05], 4, col_a, hi=col_b, lo=col_a) for j in range(0, k + 1, 2)]
    fan(0, [((2.2 - .35 * abs(j / 10 - .35), 0, 12.4 - 4.0 * j / 10), (1, 0, .75 - 1.35 * j / 10)) for j in range(11)], lambda t: 2.5 * sin(PI * (.2 + .68 * t)) + .3, "horsefin", "horsefin_hi")
    for s in (-1, 1): fan(0, [((.55 + .1 * j / 6, s * .95, 16.7 - .8 * j / 6), (.75, s * .75, .9 - 1.6 * j / 6)) for j in range(7)], lambda t: 1.25 * sin(PI * (.25 + .5 * t)), "horsefin", "horsefin_hi", (0, s * .08, 0))
    # the coral the tail holds, bubbles
    limb(m, spl([(.15, 0, 1.6, .42), (.1, .0, 4.6, .40), (-.5, .1, 6.6, .36), (-1.6, .2, 8.0, .30), (-1.9, .2, 9.4, .24)], 3), ("cpink_lo", "cpink", "cpink_hi"), 7); limb(m, spl([(-.6, .1, 6.7, .3), (-.5, .9, 7.7, .26), (-.9, 1.3, 9.0, .2)], 3), ("cpink", "cpink", "cpink_hi"), 6); limb(m, spl([(-1.6, .2, 8.0, .26), (-2.7, -.2, 8.5, .24), (-3.1, -.3, 9.6, .18)], 3), ("cpink", "cpink", "cpink_hi"), 6)
    with moved(m, mat((-1.9, -1.3, 1.6), (0, 0, .5), .42)): branchy(m, "cviolet", LA, n=5, knobs=1, lite=True)
    [m.ball((r, r, r), (x, y, z), sub=2, col="cyanx_hi", hi="white", lo="jellyb") for x, y, z, r in ((-7.0, 0, 16.2, .38), (-7.5, .3, 17.5, .6), (-7.0, -.2, 19.2, .45))]; return m
# ---------------------------------------------------------------- the great sphinx
def sphinx2():
    """the great sphinx: a lying lion's body worn by wind into layers, a calm cat pharaoh's face, striped head-cloth, cobra, long forelegs"""
    m = Model("DesertSphinx", 711); s = Model("s", 3); S = KW("lime"); b = lambda r, at, rot=(0, 0, 0): s.ball(r, at, rot, sub=3, **S)
    b((5.7, 13.5, 5.3), (0, 10, 4.4)); b((5.3, 6.0, 6.6), (0, .5, 6.0)); s.box((9.6, 24, 6), (0, 9.5, -1), bevel=1.2, **S); b((3.6, 3.3, 5.0), (0, -3.6, 7.8))
    for d in (-1, 1):
        b((2.7, 5.0, 5.0), (d * 4.3, -.6, 5.0), (.15, 0, 0)); s.box((3.6, 17.5, 3.5), (d * 4.7, -10, -.9), bevel=1.1, taper=.88, **S); b((1.9, 3.4, 2.3), (d * 4.7, -3.6, 2.2)); b((2.35, 2.7, 1.95), (d * 4.7, -18.0, .95)); [b((.62, 1.35, .98), (d * 4.7 + (i - 1.5) * 1.08, -19.9 + .25 * abs(i - 1.5), .75)) for i in range(4)]
        b((3.3, 6.0, 5.3), (d * 4.8, 17.5, 3.7), (-.12, 0, 0)); b((2.0, 4.2, 1.7), (d * 6.9, 12.6, .8)); b((1.8, 1.7, 1.4), (d * 7.1, 8.9, .6)); [b((.5, .9, .7), (d * 7.1 + (i - 1) * .95, 7.6, .55)) for i in range(3)]
    limb(s, spl([(1.5, 23.0, 3.0, 1.1), (5.0, 24.0, 1.4, 1.0), (8.6, 21.5, .9, .95), (9.4, 17.0, 1.2, .9), (8.6, 13.6, 2.6, .85), (8.0, 12.4, 3.6, 1.15)], 4), ("lime", "lime", "lime"), 9)
    s.tube([(0, -2.4, 10), (0, -3.6, 13.5), (0, -4.0, 17)], [3.9, 3.1, 3.2], 14, **S)
    # face
    b((3.9, 3.9, 4.5), (0, -5.2, 18.4)); [b((1.7, 1.6, 1.7), (d * 1.95, -7.5, 17.1)) for d in (-1, 1)]; [b((1.12, .95, .88), (d * .78, -9.0, 16.45)) for d in (-1, 1)]; b((1.15, 1.0, .75), (0, -8.35, 15.35)); s.tube([(0, -8.2, 20.4), (0, -9.05, 18.6), (0, -9.55, 17.3)], [.62, .68, .62], 10, **S); b((.72, .45, .42), (0, -9.95, 17.25))
    for d in (-1, 1): s.tube([(d * .7, -8.75, 19.55), (d * 1.7, -8.72, 20.05), (d * 2.9, -7.75, 19.7)], [.42, .50, .30], 8, **S); b((1.0, .55, .66), (d * 1.72, -8.25, 18.75), (0, 0, d * .38))
    base = lambda p: .5 + .5 * sin(p.z * 3.1 + .5 * noise.noise(V((p.x * .12, p.y * .12, p.z * .3))) * 6); body = lambda p: max(0, min(1, (14.2 - p.z) / 2)) * (0 if p.y < -16.2 else 1)
    def push(p, n): w = body(p) * (1 - abs(n.z)) ; return p - n * (w * (.34 * base(p) ** 3 + .22 * max(0, noise.noise(p * .45))))
    def colr(p, n):
        t = .46 + .20 * n.z - .26 * body(p) * base(p) ** 3 + .10 * noise.noise(p * .33) + .008 * p.z - .05 * n.y; return mix(ramp(tr("lime"), min(1, max(.04, t))), P["rust_hi"], .10 * body(p) * (1 if base(p + V((0, 0, .9))) > .8 else 0))
    sculpt(m, s, .34, 11500, colr, push, 3)
    # eyes: carved almonds with a worn dark line
    for d in (-1, 1):
        ey = lambda x, z, o: (d * x, -8.72 - o + .32 * (x - 1.2) ** 2 * .9, z)
        m.ball((.82, .34, .44), (d * 1.70, -8.52, 18.78), (0, 0, d * .38), sub=2, col="lime_hi", hi="FFF6E0", lo="lime"); m.ball((.34, .2, .40), (d * 1.62, -8.76, 18.78), (0, 0, d * .3), sub=2, **KW("sdark"))
        m.tube([(d * .82, -8.86, 18.55), (d * 1.2, -8.98, 19.05), (d * 1.85, -8.86, 19.22), (d * 2.55, -8.34, 18.85), (d * 3.35, -7.45, 18.55)], [.08, .14, .16, .15, .07], 6, "sdark"); m.tube([(d * .82, -8.86, 18.55), (d * 1.6, -8.95, 18.30), (d * 2.55, -8.34, 18.80)], [.07, .10, .08], 6, "sdark"); m.tube([(d * .04, -9.98, 16.8), (d * .5, -9.86, 16.12), (d * 1.35, -9.35, 16.0), (d * 1.95, -8.8, 16.62)], [.09, .12, .12, .05], 5, "sdark")
        ear(m, (d * 2.9, -3.7, 23.0), 2.7, 3.3, 1.7, (0, d * .30, 0), "lime", inner="sdark_hi")
    # the head-cloth: rings of worn blue and gold round the back of the head, wings down to the shoulders
    lv = [(24.6, 1.0, .9), (24.2, 2.6, 2.2), (23.4, 3.9, 3.2), (22.2, 4.75, 3.9), (20.8, 5.2, 4.1), (19.2, 5.6, 4.0), (17.4, 6.2, 3.6), (15.6, 7.0, 3.2), (14.0, 7.7, 2.8), (12.8, 7.9, 2.5), (12.0, 7.4, 2.2)]
    f = spl([(z, a, b_) for z, a, b_ in lv], 3); n = 30; YC = lambda z: -3.2 + .0 * z
    for i in range(len(f) - 1):
        bl = i % 2; k = "nblue" if bl else "ngold"; g = 1 if not bl else .975; vs, cs = [], []
        for (z, a, b_), q_ in ((f[i], g), (f[i + 1], g)):
            for j in range(n): t = TAU * j / n; cx_, sy_ = cos(t), sin(t); e = .72 if z < 19 else .9; vs.append((a * q_ * math.copysign(abs(cx_) ** e, cx_), YC(z) + b_ * q_ * math.copysign(abs(sy_) ** e, sy_), z)); cs.append(mix(ramp(tr(k), .55 + .25 * (z - 12) / 12 + m.rng.uniform(-.05, .05)), P["lime"], .34))
        sheet_(m, vs, [[n + j, n + (j + 1) % n, j + 0][::1] if False else [n + j, n + (j + 1) % n, (j + 1) % n, j] for j in range(n)], cs, smooth=False)
    m.lathe([(0, 0), (1.0, 0)], (0, YC(24.6), 24.6), n=n, smooth=False, sy=.9, **KW("ngold")); m.lathe([(7.4, 0), (0, 0)], (0, YC(12), 12.0), n=n, sy=2.2 / 7.4, smooth=False, **KW("sdark"))
    m.lathe([(4.72, -.5), (4.98, -.42), (4.98, .42), (4.66, .5)], (0, -3.5, 21.55), n=26, smooth=False, sy=.93, **KW("ngold"))
    for d in (-1, 1):
        for i in range(9): z = 13.4 - .82 * i; m.box((2.35 - .03 * i, 1.0 if i % 2 else 1.14, .84), (d * 3.55, -7.15 - .17 * i + .035 * i * i, z - .84), bevel=.1, **{**KW("nblue" if i % 2 else "ngold"), "edge": .2})
    # beard, cobra, breast collar, the stone between the paws
    m.lathe([(.62, 0), (.95, 3.9), (.75, 4.3), (0, 4.4)], (0, -8.9, 10.9), (.10, 0, 0), 8, smooth=False, sy=.9, **KW("nblue")); [m.lathe([(.74 + .06 * i, 0), (.86 + .06 * i, .16), (.76 + .06 * i, .32)], (0, -8.92 - .08 * i * .6, 11.4 + .75 * i), n=8, smooth=False, sy=.9, **KW("ngold")) for i in range(5)]
    m.tube([(0, -7.0, 23.6), (0, -8.1, 22.4), (0, -8.5, 21.6), (0, -8.75, 22.8), (0, -8.9, 23.9)], [.3, .42, .5, .62, .42], 8, "ngold"); m.ball((.95, .34, 1.0), (0, -8.72, 22.9), sub=2, **KW("ngold")); m.ball((.42, .62, .36), (0, -9.2, 24.2), sub=2, **KW("ngold")); glow(m); m.ball((.26, .16, .36), (0, -9.08, 22.9), sub=1, col="cyanx", hi="cyanx_hi", lo="cyanx"); m.on("Main")
    m.slab([(-1.9, 0), (1.9, 0), (1.9, 5.0), (1.2, 6.3), (0, 6.8), (-1.2, 6.3), (-1.9, 5.0)], .9, (0, -8.6, -.2), FRONT, bevel=.18, **KW("lime")); pawp(m, 1.0, (0, -9.55, 4.4), FRONT, .1, "sdark"); [m.box((2.3 - .3 * (i % 2), .12, .2), (0, -9.56, 2.6 - .62 * i), bevel=.03, **KW("sdark")) for i in range(4)]
    [m.rock((a, b_, h), (x, y, -.4), (0, 0, y), col=mix(P["lime"], P["lime_lo"], .2), hi="lime_hi", lo="lime_lo", cuts=4, seed=i + 5) for i, (x, y, a, b_, h) in enumerate(((9.6, -5.6, 2.2, 1.8, 1.7), (8.6, -3.2, 1.4, 1.3, 1.0), (-9.2, 5.0, 2.0, 2.4, 1.5), (-1.9, -15.4, 1.1, 1.0, .8)))]
    [m.ball((rx, ry, rz_), p, sub=2, col="F2D6A2", hi="F8E2B4", lo="E6BE86") for p, rx, ry, rz_ in (((-10, 12, -1.2), 6, 12, 2.6), ((10.6, 17, -1.2), 6, 11, 2.4), ((0, 26, -1.2), 12, 6, 3.6), ((0, -13, -1.0), 2.6, 7, 1.5), ((8.6, -13, -1.1), 3.6, 6, 1.6))]; return m
# ---------------------------------------------------------------- the castle's knights
def royalknight2():
    """a cat in full plate armour: layered plates with gold edges, a cape, a paw shield, a feather plume, a halberd"""
    m = Model("RoyalKnight", 762); A = KW("steel"); G = KW("goldx"); D = KW("ink")
    m.box((6.6, 5.4, 1.0), (0, 0, -.3), bevel=.18, **KW("marble")); m.box((6.1, 4.9, .28), (0, 0, .7), bevel=.08, **G); m.box((5.7, 4.5, .9), (0, 0, .98), bevel=.16, **KW("marble")); m.box((2.4, .2, .6), (0, -2.3, 1.12), bevel=.05, **G); pawp(m, .26, (0, -2.42, 1.42), FRONT, .06, "steel_lo")
    Z = 1.88
    for s in (-1, 1):      # legs: foot plates, greaves, knee, thigh
        x = s * .88; [m.ball((.56 - .05 * i, .5, .40 - .06 * i), (x * 1.04, -.15 - .38 * i, Z + .28 - .02 * i), sub=2, **A) for i in range(4)]; m.lathe([(.58, 0), (.50, .5), (.62, 1.1), (.52, 1.55)], (x, .05, Z + .25), n=12, sy=1.05, **A); m.lathe([(.60, 0), (.66, .1), (.60, .2)], (x, .05, Z + .42), n=12, smooth=False, **G); m.ball((.58, .56, .48), (x, -.12, Z + 1.95), sub=2, **A); m.ball((.24, .16, .24), (x, -.66, Z + 1.95), sub=1, **G); m.slab([(0, -.32), (.42, 0), (0, .32)], .1, (x + s * .5, -.1, Z + 1.95), (PI / 2, 0, PI / 2), bevel=.02, **G); m.lathe([(.60, 0), (.76, .6), (.80, 1.2)], (x, .05, Z + 2.1), n=12, **A)
    for i in range(3): r = 1.62 - .13 * i; m.lathe([(r + .16, 0), (r + .14, .14), (r - .02, .62), (r - .1, .66)], (0, 0, 4.55 + .42 * i), n=18, smooth=True, sy=.84, **A); m.lathe([(r + .13, -.03), (r + .23, .06), (r + .13, .15)], (0, 0, 4.55 + .42 * i), n=18, smooth=False, sy=.84, **G)
    m.slab([(-.62, 0), (.62, 0), (.62, 2.0), (-.62, 2.0)], .14, (0, -1.52, 3.95), (PI / 2 - .05, 0, 0), bevel=.03, **KW("cape")); m.slab([(-.62, 0), (0, -.55), (.62, 0)], .14, (0, -1.54, 3.98), (PI / 2 - .05, 0, 0), bevel=.03, **KW("cape")); pawp(m, .36, (0, -1.72, 4.7), FRONT, .06, "goldx")
    m.lathe([(1.36, 0), (1.46, .16), (1.36, .34)], (0, 0, 5.8), n=18, smooth=False, sy=.84, **KW("hulld")); m.box((.62, .22, .5), (0, -1.22, 5.72), bevel=.08, **G)
    m.lathe([(1.28, 0), (1.52, .7), (1.74, 1.5), (1.62, 2.2), (1.05, 2.75), (.8, 2.8)], (0, 0, 6.08), n=20, sy=.86, **A); m.tube([(0, -1.18, 6.3), (0, -1.58, 7.3), (0, -1.36, 8.4)], [.09, .13, .09], 6, "goldx"); [m.tube([(s * .15, -1.5, 7.0), (s * .8, -1.42, 7.45), (s * 1.32, -.96, 8.05)], .075, 5, "goldx") for s in (-1, 1)]; m.lathe([(.98, 0), (1.12, .12), (.98, .5), (.86, .5)], (0, 0, 8.62), n=16, smooth=False, sy=.9, **G)
    for s in (-1, 1):      # shoulders in three plates, arms, gauntlets
        for i, (r, z, x) in enumerate(((1.04, 8.05, 1.78), (.88, 7.62, 1.96), (.74, 7.2, 2.06))): m.lathe([(r, -.25), (r * .96, .1), (r * .7, .46), (0, .62)], (s * x, 0, z), (0, s * .55, 0), 14, **A); m.lathe([(r * .97, -.32), (r * 1.09, -.24), (r * .98, -.12)], (s * x, 0, z), (0, s * .55, 0), 14, smooth=False, **G)
        pts = [(s * 2.1, .05, 7.2), (s * 2.42, -.25, 6.1), (s * 2.35, -1.05, 5.35)] if s > 0 else [(s * 2.1, .05, 7.2), (s * 2.45, -.1, 6.0), (s * 1.9, -1.15, 5.6)]; m.tube(pts, [.46, .42, .42], 9, "steel"); m.ball((.52, .52, .48), pts[1], sub=2, **A); m.ball(.2, (pts[1][0] + s * .42, pts[1][1] - .2, pts[1][2]), sub=1, **G); m.lathe([(.42, 0), (.62, .7), (.5, .75)], pts[2], tuple((V(pts[1]) - V(pts[2])).to_track_quat("Z", "Y").to_euler()), 10, smooth=False, **G); m.ball((.52, .5, .46), pts[2], sub=2, **A); [m.ball((.16, .24, .2), (pts[2][0] + (k - 1) * .3, pts[2][1] - .4, pts[2][2] + .06), sub=1, **A) for k in range(3)]
    # helmet: skull, brow band, open eye slit, pointed muzzle with breaths, ears, comb and plume
    z = 10.35; m.ball((1.62, 1.52, 1.5), (0, 0, z), sub=3, **A); m.lathe([(1.0, 0), (1.28, .25), (1.42, .7)], (0, 0, 8.95), n=18, sy=.94, **A); m.lathe([(1.56, -.12), (1.68, 0), (1.56, .12)], (0, 0, z + .52), n=22, smooth=False, sy=.95, **G)
    m.box((2.5, .8, .40), (0, -1.10, z - .02), bevel=.1, **D); glow(m); [m.ball((.30, .12, .15), (s * .60, -1.50, z + .18), sub=1, col="cyanx_hi", hi="cyanx_hi", lo="cyanx") for s in (-1, 1)]; m.on("Main")
    m.lathe([(1.42, 0), (1.30, .55), (.62, 1.05), (0, 1.12)], (0, -.72, z - .82), FRONT, 18, sy=.62, smooth=True, **A); m.tube([(0, -1.86, z - .30), (0, -1.95, z - .78), (0, -1.72, z - 1.3)], [.07, .10, .07], 5, "goldx"); [m.box((.13, .5, .42), (s * x, -1.52 + .12 * x, z - 1.02 - .06 * x), (0, 0, s * .4), bevel=.03, **D) for s in (-1, 1) for x in (.36, .66)]; [m.ball(.17, (s * 1.52, -.42, z + .02), sub=1, **G) for s in (-1, 1)]
    for s in (-1, 1): ear(m, (s * .98, .0, z + .95), 1.2, 1.55, .85, (0, s * .32, 0), "steel", inner="goldx")
    m.slab([(-1.35, 0), (-.9, .55), (0, .8), (.9, .5), (1.5, -.5), (1.3, -.7), (0, .2)], .16, (.08, .05, z + 1.32), (PI / 2, 0, PI / 2), bevel=.03, **G)
    for i in range(7): t = i / 6; w = (i % 3 - 1) * .28; limb(m, spl([(0, -.4 + .55 * t, z + 1.95, .16), (w * .5, .1 + .6 * t, z + 2.9 - .25 * t, .34), (w, 1.2 + .55 * t, z + 3.0 - .55 * t, .42), (w * 1.4, 2.35 + .3 * t, z + 2.0 - .7 * t, .34), (w * 1.6, 2.7 + .2 * t, z + .9 - .7 * t, .1)], 3), ("cape_lo", "cape", "cape_hi"), 6, end="point")
    # cape in folds down the back
    vs, cs = [], []; nx, nz = 14, 7
    for j in range(nz + 1):
        v = j / nz; w = 1.25 + 1.15 * v ** .8
        for i in range(nx + 1): u = i / nx * 2 - 1; vs.append((u * w, 1.62 + .75 * v - .62 * u * u * (1 - .4 * v) + .17 * v * cos(i * PI * .9), 8.75 - 6.4 * v)); cs.append(ramp(tr("cape"), .45 + .28 * cos(i * PI * .9) - .15 * v))
    q = nx + 1; fs = [[j * q + i, j * q + i + 1, (j + 1) * q + i + 1, (j + 1) * q + i] for j in range(nz) for i in range(nx)]; sheet_(m, vs, fs, cs); sheet_(m, [(x, y - .1, z_) for x, y, z_ in vs], [f_[::-1] for f_ in fs], [P["capeb"] * .9 for _ in cs]); e = [vs[nz * q + i] for i in range(q)]; m.tube(e, .13, 5, "goldx"); [m.ball(.26, (s * 1.12, .55, 8.75), sub=1, **G) for s in (-1, 1)]
    # shield (left paw), halberd (right paw)
    with moved(m, mat((-1.95, -1.75, 5.35), (0, 0, -.22))):
        sh = lambda k: [(-1.35 * k, 1.35 * k), (-1.4 * k, .1), (-.95 * k, -1.15 * k), (0, -1.95 * k), (.95 * k, -1.15 * k), (1.4 * k, .1), (1.35 * k, 1.35 * k), (.7 * k, 1.18 * k), (0, 1.5 * k), (-.7 * k, 1.18 * k)]; m.slab(sh(1), .3, (0, 0, 0), FRONT, bevel=.08, **G); m.slab(sh(.86), .16, (0, -.28, 0), FRONT, bevel=.05, **KW("capeb")); pawp(m, .72, (0, -.47, .05), FRONT, .12, "goldx"); [m.ball(.11, (x, -.36, zz), sub=1, **KW("marble")) for x, zz in ((-1.18, 1.08), (1.18, 1.08), (0, -1.66), (-1.2, .0), (1.2, .0))]
    hx_, hy = 2.35, -1.45; m.tube([(hx_, hy, 1.9), (hx_, hy, 13.75)], .16, 8, "hulld"); [m.lathe([(.18, -.16), (.30, 0), (.18, .16)], (hx_, hy, zz), n=8, smooth=False, **G) for zz in (2.2, 4.6, 6.4, 12.0)]; m.lathe([(.26, 0), (.36, .3), (.24, .7), (.42, 1.0), (0, 3.1)], (hx_, hy, 13.6), n=4, smooth=False, sy=.5, **A)
    m.slab([(.1, -.55), (.9, -.95), (1.65, -1.35), (1.95, -.5), (2.0, .3), (1.8, 1.15), (1.0, .7), (.1, .5)], .2, (hx_, hy + .1, 13.2), FRONT, bevel=.06, **A); m.slab([(1.55, -1.2), (1.72, -1.36), (2.06, -.5), (2.1, .3), (1.88, 1.2), (1.72, 1.05), (1.86, .3), (1.82, -.45)], .12, (hx_, hy + .06, 13.2), FRONT, bevel=.02, **G); m.slab([(-.05, .5), (-1.35, -.25), (-.05, -.35)], .18, (hx_, hy + .09, 13.2), FRONT, bevel=.04, **A)
    limb(m, spl([(hx_, hy, 12.1, .12), (hx_ + .5, hy - .1, 11.4, .24), (hx_ + .35, hy - .15, 10.5, .22), (hx_ + .8, hy - .1, 9.7, .05)], 3), ("cape_lo", "cape", "cape_hi"), 5, end="point")
    limb(m, spl([(.3, .9, 4.6, .30), (.9, 1.3, 2.9, .31), (1.9, 2.2, 2.25, .30), (2.75, 2.0, 2.9, .29), (2.9, 1.7, 4.1, .25)], 4), ("steel_lo", "steel", "steel_hi"), 8, end="round"); return m
# ---------------------------------------------------------------- the snow forest
def bough(m, p, a, L, w, needle, droop=.5, ice=0, snow=True, up=.25, seg=4):
    """one heavy bough: a drooping fan of needles with a pillow of snow on it and icicles at its rim"""
    p = V(p); d = V((cos(a), sin(a), 0)); s = V((-sin(a), cos(a), 0)); lo, md, hi = P[needle + "_lo"], P[needle], P[needle + "_hi"]
    at = lambda t: p + d * L * t + V((0, 0, L * (up * t - droop * t * t))); wd = lambda t: w * (.35 + .65 * sin(PI * min(1, .18 + .62 * t))) if t < 1 else 0
    m.on("Leaves"); vs, cs = [], []
    for i in range(seg + 1):
        t = i / seg; q = at(t); W = wd(t) * (1 if i < seg else 0); j = .18 * W * (1 if i % 2 else -1); vs += [q - s * (W + j) - V((0, 0, W * .55)) + d * j, q + V((0, 0, W * .12)), q + s * (W + j) - V((0, 0, W * .55)) + d * j, q - V((0, 0, W * .5 + .1))]; k = mix(md, hi, .55 * t); cs += [mix(k, hi, .35), k, mix(k, hi, .2), lo]
    fs = []
    for i in range(seg): b, n = 4 * i, 4 * i + 4; fs += [[b, n, n + 1, b + 1], [b + 1, n + 1, n + 2, b + 2], [b, b + 3, n + 3, n], [b + 3, b + 2, n + 2, n + 3]]
    sheet_(m, vs, [f[::-1] for f in fs], cs, smooth=False); m.on("Main")
    if snow:
        vs, cs = [], []; k = 5
        for i in range(seg + 1):
            t = .10 + .82 * i / seg; q = at(t) + V((0, 0, wd(t) * .10)); W = wd(t) * .60 * (1 if 0 < i < seg else .45); h = min(.62, .42 * w) * (1 if 0 < i < seg else .4)
            for j in range(k): u = j / (k - 1) * 2 - 1; vs.append(q + s * W * u + V((0, 0, h * (1 - u * u) ** .6 - W * .50 * u * u - .02))); cs.append(ramp(tr("snow"), .55 + .45 * (1 - abs(u)) if 0 < i < seg else .5))
        sheet_(m, vs, [[i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1][::-1][::-1] for i in range(seg) for j in range(k - 1)], cs)
    for i in range(ice): t = .93 if i == 0 else round(.55 * seg) / seg; e = (0, -1, 1, .9)[i]; q = at(t) + s * wd(t) * e * .8 - V((0, 0, wd(t) * .40 if i else .02)); icic(m, q.x, q.y, q.z, L * m.rng.uniform(.20, .34), .15 * w ** .5, 4)
def pine_big2():
    """the frost giant: roots over the snow, boughs bent by snow and hung with icicles, a crown of ice"""
    m = Model("PineSnowBig", 21); g = m.rng
    m.tube([(0, 0, -.8), (.15, .1, 3.0), (-.1, .1, 8), (.1, 0, 18), (.0, 0, 31)], [1.9, 1.3, 1.05, .75, .2], 9, **BARK)
    for i in range(6): a = TAU * i / 6 + g.uniform(-.2, .2); x, y = cos(a), sin(a); m.tube([(x * .5, y * .5, 2.6), (x * 1.7, y * 1.7, 1.1), (x * 3.0, y * 3.0, .35), (x * 4.0, y * 4.0, -.5)], [.62, .62, .42, .14], 6, **BARK)
    m.lathe([(4.4, -.3), (3.6, .35), (2.0, .62), (0, .7)], n=12, **SNOW)
    T = 8
    for i in range(T):
        f = i / (T - 1); z = 6.6 + 20.8 * f ** .82; R = 8.0 * (1 - f) ** .85 + 1.9; n = [8, 8, 7, 7, 6, 6, 5, 4][i]
        for j in range(n): a = TAU * (j + .5 * (i % 2)) / n + g.uniform(-.10, .10); bough(m, (cos(a) * .3, sin(a) * .3, z), a, R * g.uniform(.92, 1.08), R * .33 + .35, "fneedle" if i % 2 else "tneedle", .56, 2 if i < 5 and j % 2 == 0 else 1 if i < 6 else 0, seg=3)
        m.on("Leaves"); m.lathe([(0, z + R * .10 + 1.4), (R * .30, z + .1), (R * .20, z - 1.2), (0, z - 1.6)][::-1], n=8, col=P["fneedle_lo"], lo=P["fneedle_lo"] * .8, hi="fneedle"); m.on("Main")
    m.lathe([(1.25, 28.4), (.9, 29.5), (.45, 31.2), (0, 32.4)], n=8, **SNOW); glow(m)
    for i, (x, y, tx, ty, h, r) in enumerate(((0, 0, 0, 0, 4.4, .55), (.45, 0, .1, .55, 2.9, .40), (-.40, .2, .1, -.55, 2.7, .38), (0, -.45, .55, 0, 2.6, .36), (.0, .45, -.55, 0, 2.4, .34))): m.lathe([(r * .7, 0), (r, h * .62), (0, h)], (x, y, 31.0), (tx, ty, .4 * i), 6, smooth=False, col="cyanx_hi", hi="white", lo="frostx_lo")
    m.on("Main"); return m
def pine_mid2():
    """the spiral spruce: one ribbon of snowy boughs winding up a slender leaning tree with a curled tip"""
    m = Model("PineSnowMid", 22); g = m.rng; H = 19.5; ln = lambda z: (1.5 * sin(z / H * 2.6) * (z / H), .5 * (z / H) ** 2)
    m.tube([(*ln(z), z) for z in (-.7, 1.6, 5, 10, 15, 18.5)], [1.35, .92, .75, .55, .35, .16], 8, **BARK); [m.tube([(cos(a) * .4, sin(a) * .4, 1.4), (cos(a) * 1.5, sin(a) * 1.5, .5), (cos(a) * 2.5, sin(a) * 2.5, -.4)], [.42, .38, .1], 5, **BARK) for a in (.4, 1.7, 2.9, 4.2, 5.4)]
    N_ = 46
    for i in range(N_): f = i / (N_ - 1); z = 3.6 + 14.4 * f ** .95; R = 5.5 * (1 - f) ** .8 + .85; a = i * .565; x, y = ln(z); bough(m, (x + cos(a) * .2, y + sin(a) * .2, z), a, R, R * .30 + .25, "vneedle", .62, 1 if i % 3 == 0 and i < 34 else 0, True, .16, 3)
    m.on("Leaves"); [m.lathe([(0, z - 1.3), (r, z - .3), (0, z + 2.2)], (*ln(z), 0), n=7, col=P["vneedle_lo"], lo=P["vneedle_lo"] * .85, hi="vneedle") for z, r in ((5.0, 1.9), (7.6, 1.6), (10.2, 1.25), (12.8, .95), (15.2, .65))]; m.on("Main")
    x, y = ln(18); limb(m, spl([(x, y, 17.4, .72), (x + .3, y, 19.0, .52), (x + 1.2, y, 20.1, .38), (x + 2.1, y, 19.7, .27), (x + 2.2, y, 18.9, .17)], 4), ("snow_lo", "snow", "snow_hi"), 8); icic(m, x + 2.2, y, 18.8, 1.3, .16); m.lathe([(3.0, -.3), (2.4, .28), (0, .5)], n=10, **SNOW); return m
def pine_small2():
    """a young fir under a thick bonnet of snow with two cat-ear peaks"""
    m = Model("PineSnowSmall", 23); m.tube([(0, 0, -.6), (0, 0, 1.4), (0, 0, 3)], [.85, .55, .45], 7, **BARK); m.lathe([(2.2, -.3), (1.7, .22), (0, .4)], n=9, **SNOW); g = m.rng
    for i, (z, R, n) in enumerate(((1.9, 3.5, 9), (3.7, 2.9, 8), (5.4, 2.2, 7))):
        for j in range(n): a = TAU * (j + .5 * (i % 2)) / n + g.uniform(-.1, .1); bough(m, (0, 0, z), a, R * g.uniform(.94, 1.06), R * .34 + .15, "tneedle" if i % 2 == 0 else "fneedle", .58, 1 if j % 3 == 0 else 0, True, .2, 3)
        m.on("Leaves"); m.lathe([(0, z - .9), (R * .42, z - .1), (0, z + 1.8)], n=7, col=P["fneedle_lo"], lo=P["fneedle_lo"] * .85, hi="fneedle"); m.on("Main")
    pr = [(1.0, -.4), (1.28, -.1), (1.15, .55), (.85, 1.2), (.42, 1.65), (0, 1.8)]; m.lathe(pr, (0, 0, 5.8), n=12, **SNOW); [ear(m, (s * .58, 0, 6.6), .85, 1.35, .7, (0, s * .28, 0), "snow", inner="ice") for s in (-1, 1)]
    for i in range(7): a = TAU * i / 7; icic(m, 1.12 * cos(a), 1.12 * sin(a), 5.45, .8 + .5 * (i % 3 == 0) + .3 * (i % 2), .17, 4)
    return m
def icicles(name, seed, W, spec):
    """a row of icicles under a rock edge: its top (z = 0) goes under the edge; W wide along X, snow roll on top"""
    m = (Hang if False else Model)(name, seed); g = m.rng; D = 9.0; n = 13; pts = [(-W / 2 + W * i / (n - 1), g.uniform(-.25, .25), D + g.uniform(-.12, .12), (.62 if 0 < i < n - 1 else .2) * g.uniform(.8, 1.2)) for i in range(n)]; limb(m, spl(pts, 2), ("snow_lo", "snow", "snow_hi"), 7)
    for x, L, r in spec: icic(m, x * W / 2, g.uniform(-.3, .3), D + .05, L, r, 6)
    return m
IC = dict(IcicleRowA=lambda: icicles("IcicleRowA", 41, 12, [(-.9, 2.0, .3), (-.72, 4.2, .5), (-.55, 2.6, .36), (-.36, 6.6, .66), (-.18, 3.4, .42), (-.02, 2.0, .3), (.14, 4.8, .54), (.32, 8.0, .74), (.5, 3.8, .46), (.66, 2.2, .32), (.82, 4.0, .46), (.94, 1.6, .26)]),
    IcicleRowB=lambda: icicles("IcicleRowB", 42, 9, [(-.9, 1.6, .28), (-.66, 3.2, .44), (-.42, 5.4, .60), (-.18, 2.4, .36), (.04, 3.8, .48), (.28, 1.8, .3), (.5, 4.6, .54), (.74, 2.6, .36), (.92, 1.4, .24)]))
F2 = dict(SnowLiftLine=liftline2, LagoonWreck=wreck2, CrystalHarp=crystalharp2, LighthouseJetty=jetty, LagoonFountain=lagoon_fountain2, LagoonSeahorse=seahorse2, DesertSphinx=sphinx2, RoyalKnight=royalknight2, PineSnowBig=pine_big2, PineSnowMid=pine_mid2, PineSnowSmall=pine_small2, **IC)
if __name__ == "__main__": main(os.environ.get("SHEET", "fix2"), F2, px=int(os.environ.get("PX", "560")), cols=int(os.environ.get("COLS", "4")), views=eval(os.environ.get("VIEWS", "((-28, 18),)")))
