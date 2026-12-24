# The cat wheels (2026-12-22). One set of shapes, painted near-white so WheelKit.ApplyTier can tint each layer; every tier adds its own
# painted ornaments (WheelOrn1 .. 15) that turn with the ring. Axle along x, middle of the wheel at z 0 for the ring and ornaments,
# ground at z 0 for the base. Sizes match the old wheel: tread radius 6.4, rim 7.6, lips at x +-3.95.
# Run: blender -b -t 3 --factory-startup -P wheel.py -- [Names] --sheet
import sys, os, colorsys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gear2 import *
N_ = dict(col="F4F1F6", hi="FFFFFF", lo="C9C2D8"); E_ = dict(col="F6F3F8", hi="FFFFFF", lo="F6F3F8")      # E_: even, for what turns (a gradient would turn with it); neutral: white with a soft violet shade
RT, RO, HW = 6.4, 7.6, 3.7
ang = lambda a, r, x=0: (x, r * math.sin(a), -r * math.cos(a))      # a = 0 at the bottom
def hoop(m, prof, n, k, hue=None, close=True, smooth=False, edge=()):
    """turns an outline of (x, radius) points round the axle. hue(a) -> colour gives rainbow rings"""
    for i in range(n if hue else 1):
        bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); q = 2 if hue else n + 1; R = [[bm.verts.new(ang((i + j) * 2 * PI / n, r, x)) for x, r in prof] for j in range(q - (0 if hue else 1))]
        P_l = list(zip(R, R[1:] + ([] if hue else R[:1])))
        for A, B in P_l:
            for j in range(len(prof) if close else len(prof) - 1): f = bm.faces.new([A[j], A[(j + 1) % len(prof)], B[(j + 1) % len(prof)], B[j]]); f[T] = 1 if j in edge else 0
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if hue:      # an open piece: make the outside look out
            f = max(bm.faces, key=lambda f: f.calc_center_median().yz.length); f.normal_update(); cc = f.calc_center_median()
            if f.normal.y * cc.y + f.normal.z * cc.z < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
        h = c(hue((i + .5) / n)) if hue else None; m.add(bm, smooth=smooth, **(dict(col=h, hi=mix(h, [1, 1, 1], .35), lo=h) if hue else k))
def hues(a, b):
    def f(t): q = 1 - abs(t * 2 - 1) if (a, b) != (0, 1) else t; return np.array(colorsys.hsv_to_rgb((a + (b - a) * q) % 1, .58, 1))
    return f
def ring(name, seed, hue=None):
    """layers Carpet, Band, Lip: the turning hoop"""
    m = Model(name, seed); n = 36
    m.on("Carpet"); H = (lambda f: (lambda t: mix(f(t), [1, 1, 1], .30)))(hue) if hue else None
    hoop(m, [(-HW - .1, RT + .34), (-HW - .1, RT + .10), (-HW + .2, RT + .02), (HW - .2, RT + .02), (HW + .1, RT + .10), (HW + .1, RT + .34)], n, E_, H)
    for i in range(n):      # soft ribs to grip
        a = i * 2 * PI / n + PI / n; k = E_ if not hue else (lambda h: dict(col=h, hi=mix(h, [1, 1, 1], .4), lo=h))(H(i / n)); M = Matrix.Rotation(a, 4, "X") @ Matrix.Translation((0, 0, -RT - .12))
        with moved(m, M): m.box((2 * HW - .5, .5, .2), (0, 0, 0), bevel=.08, **k)
    m.on("Band"); b = 18      # chunky curved boards round the outside
    for i in range(b):
        g = .018; a0, a1 = i * 2 * PI / b + g, (i + 1) * 2 * PI / b - g; k = E_ if not hue else (lambda h: dict(col=h, hi=mix(h, [1, 1, 1], .4), lo=h))(c(hue((i + .5) / b))); tn = m.rng.uniform(.955, 1.0) if not hue else 1
        bm = bmesh.new(); V_ = [[bm.verts.new(ang(a0 + (a1 - a0) * j / 2, r, x)) for x, r in ((-HW - .05, 6.72), (-HW - .05, 7.36), (HW + .05, 7.36), (HW + .05, 6.72))] for j in range(3)]
        for A, B in zip(V_, V_[1:]): [bm.faces.new([A[j], A[(j + 1) % 4], B[(j + 1) % 4], B[j]]) for j in range(4)]
        bm.faces.new(V_[0]); bm.faces.new(V_[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bevel_(bm, .07); m.add(bm, **{**k, "col": c(k["col"]) * tn})
    m.on("Lip")
    for s in (-1, 1):
        x0, x1 = s * (HW + .02), s * (HW + .55); hoop(m, [(x0, 5.92), (x0 + s * .14, 5.80), (x1 - s * .12, 5.80), (x1, 5.95), (x1, 7.48), (x1 - s * .14, 7.66), (x0 + s * .12, 7.66), (x0, 7.5)], n, E_, hue, edge=(0, 2, 4, 6))
        hoop(m, [(x1 - s * .05, 6.02), (x1 + s * .10, 6.08), (x1 + s * .10, 6.20), (x1 - s * .05, 6.26)], n, E_, hue); hoop(m, [(x1 - s * .05, 7.20), (x1 + s * .10, 7.26), (x1 + s * .10, 7.38), (x1 - s * .05, 7.44)], n, E_, hue)
    m.on("Paw", ao=False)
    for s in (-1, 1):
        for i in range(6): a = i * PI / 3; pawp(m, .62, ang(a, 6.74, s * (HW + .53)), (0, 0, 0), h=.16, n=9, **E_) if False else onlip(m, a, s, lambda: pawp(m, .62, (0, 0, 0), (0, 0, 0), h=.17, n=8, **E_))
    return m
def onlip(m, a, s, f, r=6.74, out=.53):
    """runs f in a frame standing on the outside of a lip: its x along the rim, y toward the outside of the wheel, z away from the wheel"""
    n = V((s, 0, 0)); y = V((0, math.sin(a), -math.cos(a))); x = y.cross(n); p = V(ang(a, r, s * (HW + out)))
    M = Matrix(((x.x, y.x, n.x, p.x), (x.y, y.y, n.y, p.y), (x.z, y.z, n.z, p.z), (0, 0, 0, 1)))
    with moved(m, M): f()
def wring(): return ring("WheelRing", 301)
def wrain(): return ring("WheelRingRainbow", 302, hues(0, 1))
def waur(): return ring("WheelRingAurora", 303, hues(.36, .84))
def base():
    """layers Wood, WoodDark, Trim: a cradle with four soft rollers; steps on the +x side"""
    m = Model("WheelBase", 304); K = N_
    m.on("Wood"); 
    for i in range(5): m.box((1.86, 12.6, .55), (-3.8 + 1.9 * i, 0, .24), bevel=.12, **{**K, "col": c(K["col"]) * m.rng.uniform(.95, 1)})
    m.box((1.5, 4.7, .62), (5.0, 0, 1.4), bevel=.2, **K); m.box((1.5, 4.7, .5), (6.35, 0, .72), bevel=.18, **K)      # step tops
    m.on("WoodDark"); [m.box((10.2, 1.0, .5), (0, y, -.1), bevel=.12, **K) for y in (-5.4, 5.4)]
    for y in (-1.9, 1.9): m.box((1.2, .6, 1.45), (5.0, y, 0), bevel=.1, **K); m.box((1.2, .6, .78), (6.35, y, 0), bevel=.1, **K)
    an = math.radians(40); rr = RO + .72; rz_, ry = 8.9 - rr * math.cos(an), rr * math.sin(an)
    for sx in (-1, 1):
        for sy in (-1, 1):
            X = sx * 5.15; block(m, [(-1.15, 0), (1.15, 0), (.78, rz_ + .1), (.55, rz_ + .62), (0, rz_ + .85), (-.55, rz_ + .62), (-.78, rz_ + .1)], .62, (X + .31, sy * ry, .3), (PI / 2, 0, PI / 2 if True else 0), bevel=.14, **K)
            m.box((.55, .55, 4.2), (X, sy * (ry - 1.7), .55), (sy * -.0, 0, 0), bevel=.1, **K) if False else None
        m.box((.6, 2 * ry - 1.6, .7), (sx * 5.15, 0, .78), bevel=.14, **K) if sx < 0 else [m.box((.6, 2.4, .7), (sx * 5.15, y, .78), bevel=.14, **K) for y in (-3.6, 3.6)]
    m.on("Trim")
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.lathe([(.35, -.52), (.62, -.44), (.70, -.2), (.60, 0), (.70, .2), (.62, .44), (.35, .52)], (sx * 3.97, sy * ry, rz_), (0, PI / 2, 0), 12, smooth=False, **K)
            m.lathe([(.24, 0), (.24, 1.6)], (sx * 4.3 if sx > 0 else -5.75, sy * ry, rz_), (0, PI / 2, 0), 8, smooth=False, **K); m.lathe([(.46, 0), (.46, .16), (.3, .30), (0, .32)], (sx * 5.45, sy * ry, rz_), (0, sx * PI / 2, 0), 10, smooth=False, **K)
    pawp(m, .62, (5.0, 0, 2.02), (0, 0, PI / 2), h=.05, n=9, **K); pawp(m, .5, (6.35, 0, 1.22), (0, 0, PI / 2), h=.05, n=9, **K)
    return cull(m, skip=("Glow",))
# ---------------------------------------------------------------- the ornaments of every tier: between the paws on both lips
F2 = (0, 0, 0)
def orn(tier, each, glow=False, rim=None, n=6, off=PI / 6):
    def f():
        m = Model("WheelOrn%d" % tier, 310 + tier)
        for s in (-1, 1):
            for i in range(n): onlip(m, off + i * 2 * PI / n, s, lambda: scaled(m, 1.5 if tier in (1, 8) else 1.25, lambda: each(m, i)))
        if rim: rim(m)
        return m
    return f
def scaled(m, q, f):
    with moved(m, Matrix.Diagonal((q, q, 1.15, 1))): f()
def flat(m, o, h=.2, z=0, b=.05, **k): return block(m, o, h, (0, 0, z), F2, bevel=b, **k)
circ = lambda r, n=12, x=0, y=0: [(x + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(0, 2 * PI, n + 1)[:-1]]
off_ = lambda o, x, y, s=1: [(p * s + x, q * s + y) for p, q in o]
def neon(m, f): m.on("Glow", material="Neon", ao=False); f(); m.on("Main")
def o1(m, i): m.lathe([(.34, 0), (.34, .1), (.22, .22), (0, .24)], n=8, smooth=False, **IRON); [m.lathe([(.14, 0), (.10, .10), (0, .12)], (x, 0, 0), F2, 6, smooth=False, **IRON) for x in (-1.0, 1.0)]
def o2(m, i): flat(m, off_(HEART_, 0, 0, .62), .24, b=.08, **(PI_ if i % 2 else G3("viol")))
def o3(m, i): flat(m, [(r * math.cos(t), r * math.sin(t)) for j in range(8) for r, t in ((.50, j * PI / 4 - .26), (.68, j * PI / 4 - .15), (.68, j * PI / 4 + .15), (.50, j * PI / 4 + .26))], .22, b=.05, **SILV); neon(m, lambda: m.lathe([(.28, .2), (.24, .32), (0, .34)], n=10, smooth=False, col="4FE3FF", hi="D8FBFF", lo="1BB6E8"))
def o4(m, i):
    for j, (x, k) in enumerate(((-.95, "pink"), (0, ("sky", "sun", "mint")[i % 3]), (.95, "viol"))): m.ball((.40, .40, .34) if j == 1 else (.28, .28, .24), (x, 0, .06), sub=2, **G3(k)); m.ball((.09, .09, .05), (x - .12, .14, .36 if j == 1 else .26), sub=1, **CREAM)
def o5(m, i): [m.ball((r, r, r * .7), (x, y, .04), sub=1, **CREAM) for x, y, r in ((-.55, -.05, .34), (-.1, .12, .44), (.42, 0, .36))]; flat(m, off_(star(.40), .75, .28), .26, z=.1, b=.06, **G3("sun"))
def o6(m, i):
    if i % 2: m.lathe([(0, .3), (.30, .26), (.34, .1), (.30, 0)][::-1], n=12, col="cream", hi="white", lo="blossom_hi"); m.lathe([(.56, 0), (.50, .16), (.36, .1)], n=12, smooth=False, **G3("coralr"))
    else: [block(m, [(-.10, -.45), (.10, -.45), (.20, .42), (0, .60), (-.20, .42)], .22, (math.sin(a) * .1, 0, 0), (0, 0, -a), bevel=.05, col="FFC0A8", hi="FFF1E4", lo="FF8F86") for a in (-.9, -.45, 0, .45, .9)]; m.box((.5, .24, .22), (0, -.48, 0), bevel=.06, col="FF9F90", hi="FFD6C6", lo="E8736E")
def o7(m, i):
    if i % 2: m.ball((.48, .48, .40), (0, 0, .06), sub=2, **[dict(col="FF9ED2", hi="FFE0B8", lo="A268F2"), G3("sky"), dict(col="FFC23A", hi="FFF1B0", lo="F0703A")][i // 2]); m.lathe([(.60, -.03), (.92, 0), (.60, .04)], (0, 0, .16), (.30, .22, 0), 16, smooth=False, **GD)
    else: neon(m, lambda: (flat(m, star(.62, 4, .34), .16, b=.02, col="FFE27A", hi="FFFBE0", lo="FFC23A"), flat(m, off_(star(.25, 4, .34), .85, .3), .12, b=0, col="FFE27A", hi="FFFBE0", lo="FFC23A")))
def o8(m, i):
    K = dict(col="B48CFF", hi="F1E6FF", lo="7A4FE0") if i % 2 else dict(col="6FE0F5", hi="EAFDFF", lo="3A9FE0")
    for a, h, r in ((0, .95, .24), (.75, .66, .17), (-.75, .66, .17)): gem(m, r, h, (0, -.35, .12), (-PI / 2 + .18, 0, 0) if a == 0 else (-PI / 2 + .18, a, 0), 6, **K)
    neon(m, lambda: gem(m, .13, .42, (0, -.5, .3), (-PI / 2 + .5, 0, 0), 5, col=K["hi"], hi="FFFFFF", lo=K["col"]))
def o9(m, i):
    with moved(m, mat((0, -.40, .22), (-PI / 2, 0, 0))): m.lathe([(0, .02), (.44, .02), (.50, .12), (.40, .24), (.34, .60), (.16, .82), (0, .84)], n=12, sx=1, sy=.62, **GD); m.ball(.12, (0, 0, -.02), sub=1, **G3("ruby"))
    [m.ball((.30, .17, .14), (a * .28, .52, .16), (0, 0, a * .4), sub=1, **G3("ruby")) for a in (-1, 1)]
def o10(m, i):
    if i % 2: m.lathe([(.56, 0), (.56, .08), (.40, .30), (0, .31)], (0, 0, .06), F2, 8, smooth=False, col="A9E4FF", hi="FFFFFF", lo="5FB4F0"); m.lathe([(.60, 0), (.68, .06), (.60, .16)], n=8, smooth=False, **GD)
    else: flat(m, [(-.62, -.38), (.62, -.38), (.74, .42), (.34, .06), (0, .62), (-.34, .06), (-.74, .42)], .22, b=.05, **GD); [m.ball((.11, .11, .09), p, sub=1, **G3("ruby")) for p in ((-.36, -.18, .22), (0, -.18, .22), (.36, -.18, .22))]
def o11(m, i): K = PI_ if i % 2 else dict(col="A9D8FF", hi="EAF6FF", lo="7FB2F0"); [m.ball((r, r, r * .75), (x, y, .05), sub=1, **K) for x, y, r in ((-.62, -.05, .34), (-.2, .22, .40), (.28, .2, .40), (.62, -.08, .32), (0, -.2, .42))]
def o12(m, i):
    for x, y, s in ((-.12, 0, .62), (.92, .22, .34)):
        for j in range(5): a = j * 2 * PI / 5 + PI / 2; m.ball((.40 * s, .30 * s, .12 * s + .03), (x + .52 * s * math.cos(a), y + .52 * s * math.sin(a), .1), (0, 0, a), sub=1, col="FFB7D3", hi="FFF0F6", lo="F47DAE")
        m.ball((.20 * s, .20 * s, .14 * s), (x, y, .16), sub=1, **G3("sun"))
    m.box((.24, .5, .10), (-.98, -.12, 0), (0, 0, .7), bevel=.03, **G3("mint"))
def o13(m, i):
    K = dict(col="EAF8FF", hi="FFFFFF", lo="9FD6FF")
    def f():
        for j in range(3): m.box((.13, 1.36, .13), (0, 0, .03), (0, 0, j * PI / 3), bevel=.02, **K)
        for j in range(6): a = j * PI / 3; [m.box((.09, .32, .10), (.46 * -math.sin(a) + .12 * math.cos(a) * s, .46 * math.cos(a) + .12 * math.sin(a) * s, .04), (0, 0, a - s * .8), bevel=0, **K) for s in (-1, 1)]
    f(); neon(m, lambda: m.lathe([(.18, .14), (.12, .24), (0, .25)], n=6, smooth=False, col="A8E8FF", hi="FFFFFF", lo="7FD0FF"))
def o14(m, i):
    def f():
        flat(m, star(.52, 4, .32), .14, b=.02, col="C8FFE8", hi="FFFFFF", lo="7FF0C8")
    neon(m, f)
    for j, k in enumerate(("5CF0B4", "8FA8FF")): m.tube([(x, .20 * math.sin(x * 4 + j * 2.2 + i) + (.34 if j else -.34), .06) for x in np.linspace(-1.05, 1.05, 9)], [.03, .08, .1, .1, .1, .1, .1, .08, .03], 5, col=k, hi="FFFFFF", lo=k)
MOON = [(.66 * math.cos(t), .66 * math.sin(t)) for t in np.linspace(1.05, 2 * PI - 1.05, 13)] + [(.24 + .58 * math.cos(t), .58 * math.sin(t)) for t in np.linspace(2 * PI - 1.42, 1.42, 11)][1:-1]
def o15(m, i):
    if i % 2: neon(m, lambda: flat(m, [(x, y) for x, y in MOON], .20, b=.03, col="FFE9A8", hi="FFFDF0", lo="FFCB5C"))
    else: flat(m, star(.60), .24, b=.06, **GD); [flat(m, off_(star(.22), x, y), .16, b=.03, **GD) for x, y in ((-.95, .2), (.95, -.15))]
MAKERS = dict(WheelRing=wring, WheelRingRainbow=wrain, WheelRingAurora=waur, WheelBase=base, **{"WheelOrn%d" % (i + 1): orn(i + 1, f) for i, f in enumerate((o1, o2, o3, o4, o5, o6, o7, o8, o9, o10, o11, o12, o13, o14, o15))})
MAKERS = {k: f if k == "WheelBase" else raised(f, 40) for k, f in MAKERS.items()}      # high above the ground, so its shade is not baked in: place these 40 lower
if __name__ == "__main__": main("wheel", MAKERS, cols=int(os.environ.get("COLS", 5)), px=int(os.environ.get("PX", 420)), views=eval(os.environ.get("VIEWS", "((60, 16),)")))
