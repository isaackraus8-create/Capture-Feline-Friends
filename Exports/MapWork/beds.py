# The cat beds (2026-12-23): a plush tub with a padded, stitched rim, two cat ears at the back and two big paws hugging the entrance.
# One shape for all six plots, painted near-white; Studio tints each layer per plot (scripts/BedLook.luau). Sizes follow the old bed, whose
# parts stay as invisible colliders: base radius 23.5 (top 2), cushion top 3, rim path radius 21, opening 30 degrees each side of the front (-Y).
# BedStep: the round ledge in front of a grown bed (PlotService.SizeBed), radius 5.5, height 1.5, middle on the bed's front edge.
# Run: blender -b -t 3 --factory-startup -P beds.py -- --sheet
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
PI = math.pi
N_ = dict(col="F1ECF6", hi="FFFFFF", lo="C6BCDA"); E_ = dict(col="F8F5FA", hi="FFFFFF", lo="EAE4F0")
at = lambda a, r, z=0: V((r * math.sin(a), -r * math.cos(a), z))      # a = 0 at the front, turning to the +x side
SEG = 13; A0 = math.radians(33); A1 = 2 * PI - A0; R = 21.0
def grid(m, rows, wrap=True, caps=False, tint=None, **k):
    """a skin over rows of points; tint(i, j) darkens a corner"""
    bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r] for r in rows]; n = len(rows[0]); tn = {}
    for i, r in enumerate(vs):
        for j, v in enumerate(r): tn[v] = tint(i, j) if tint else 1
    for a, b in zip(vs, vs[1:]):
        for j in range(n if wrap else n - 1): bm.faces.new([a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]])
    if caps: bm.faces.new(vs[0][::-1]); bm.faces.new(vs[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.verts.index_update(); t = [tn[v] for v in sorted(bm.verts, key=lambda v: v.index)]
    L = m.L.get(m.layer); c0 = len(L["c"]) if L else 0; b0 = len(L["v"]) if L else 0; m.add(bm, smooth=True, **k); L = m.L[m.layer]
    for q in range(c0, len(L["c"])): L["c"][q] = [np.asarray(x) * t[v - b0] for x, v in zip(L["c"][q], L["f"][q])]
def sect(q, s):
    """outline of the padded rim (offset outward, height) for q in 0..2pi; s: how full it is (seams are pinched)"""
    x, z = math.cos(q), math.sin(q); w = 4.75 if x > 0 else 4.35; x = math.copysign(abs(x) ** .82, x); z = math.copysign(abs(z) ** .86, z)
    return x * w * s, 5.75 + z * 5.15 * (.35 + .65 * s if z > 0 else 1) + x * .35
def rim(m):
    m.on("Rim"); n = 16; K = 9; rows = []; full = []
    for i in range(SEG * K + 1):
        u = i / K; f = u % 1; s = .78 + .22 * abs(math.sin(PI * f)) ** .55; a = A0 + (A1 - A0) * i / (SEG * K); full.append(s); r = []
        for j in range(n): o, z = sect(2 * PI * j / n, s); r.append(at(a, R + o, z))
        rows.append(r)
    grid(m, rows, caps=True, tint=lambda i, j: (.74 if i % K == 0 else 1) * (1 if (i // K) % 2 else .965), **N_)
    m.on("Trim")      # cream piping in every seam, a button on the outside and a rope along the foot
    for i in range(1, SEG):
        a = A0 + (A1 - A0) * i / SEG; P_ = []
        for q in np.linspace(-.62, PI + .5, 15): o, z = sect(q, .80); P_.append(at(a, R + o, z))
        m.tube(P_, .24, 6, **E_)
        o, z = sect(.30, .80); m.ball((.8, .8, .8), at(a, R + o + .1, z), sub=2, **E_)
def paws(m):
    for s in (-1, 1):
        a = s * math.radians(29.5); p = at(a, R - .1); f = V((-s * .30, -1, 0)).normalized(); x = V((-f.y, f.x, 0)); yaw = math.atan2(f.y, f.x) + PI / 2
        m.on("Paw"); m.ball((5.7, 6.0, 5.3), p + V((0, 0, 5.0)), (0, 0, yaw), sub=3, **N_)
        for t, up in ((-1, 0), (0, .35), (1, 0)): m.ball((2.25, 2.7, 3.1), p + f * (3.75 + .7 * (t == 0)) + x * t * 3.25 + V((0, 0, 3.0 + up)), (0, 0, yaw - t * .3), sub=2, **N_)
        m.on("Trim")      # a cuff where the paw meets the rim
        aa = s * math.radians(43); P_ = [at(aa, R + sect(q, 1)[0] * 1.02, sect(q, 1)[1]) for q in np.linspace(-.7, PI + .6, 14)]; m.tube(P_, .62, 7, **E_)
def loft(m, h, w, d, M, cup=0., n=16, k=11, tip=.60, **kw):
    """a soft plush ear: wide foot, round tip; cup > 0 hollows the front (-y)"""
    rows = []
    for i in range(k + 1):
        t = math.sin(PI / 2 * i / k); q = ((1 - t) * .55 + .45 * (1 - t * t)) ** tip if i < k else .0; W = w * q; D = d * (.45 + .55 * q) * (1 if i < k else 0); r = []
        for j in range(n):
            a = 2 * PI * j / n; x, y = math.cos(a), math.sin(a); y = y * D + (cup * (1 - x * x) * q if y < 0 else 0); r.append(M @ V((x * W, y, t * h)))
        rows.append(r)
    grid(m, rows, caps=False, **kw)
def ears(m):
    for s in (-1, 1):
        a = PI + s * math.radians(37); p = at(a, R + .3, 7.4); yaw = a      # its front looks at the middle of the bed
        M = Matrix.Translation(p) @ Matrix.Rotation(a + PI, 4, "Z") @ Matrix.Rotation(-.10, 4, "X") @ Matrix.Rotation(-s * .13, 4, "Y")
        m.on("Rim"); loft(m, 12.6, 6.0, 2.0, M, cup=.7, **N_)
        m.on("Inner"); loft(m, 9.0, 3.9, .9, M @ Matrix.Translation((0, -1.05, 1.6)), n=12, k=7, **N_)
def tub(m):
    m.on("Shell"); m.lathe([(0, .02), (24.0, .02), (24.75, .30), (25.0, .9), (24.75, 1.55), (24.0, 1.93), (20.5, 2.0)], n=56, **N_)
    m.on("Trim"); m.lathe([(24.86, .62), (25.22, .70), (25.32, .92), (25.22, 1.14), (24.86, 1.22)], n=56, **E_)
    m.on("Cushion"); na = 80; rows = []; fl = []      # a round middle and ten pads round it, with sunk seams
    for r, seam in ((.02, 0), (4, 0), (8, 0), (10.4, .25), (11, 1), (11.6, .25), (13.5, 0), (16, 0), (18.4, .3)):
        row = []; g = []
        for j in range(na):
            d = 1 if j % 8 == 0 else .25 if j % 8 in (1, 7) else 0; q = max(seam, d if r > 10.8 else 0); row.append(at(2 * PI * j / na, r, 2.98 - .17 * q)); g.append(1 - .17 * q)
        rows.append(row); fl.append(g)
    for r, z in ((19.7, 2.72), (20.5, 2.2), (20.6, 1.9)): rows.append([at(2 * PI * j / na, r, z) for j in range(na)]); fl.append([.95] * na)
    grid(m, rows, tint=lambda i, j: fl[i][j], col="FBF8FC", hi="FFFFFF", lo="DDD5E6")
    m.on("Print", ao=False); m.paw(7.6, (0, .4, 2.90), (0, 0, PI), h=.17, **E_)
def bed():
    m = Model("CatBed", 401); tub(m); rim(m); paws(m); ears(m); return m
def step():
    m = Model("BedStep", 402); m.on("Step"); m.lathe([(0, .01), (4.9, .01), (5.38, .22), (5.5, .7), (5.36, 1.2), (4.8, 1.47), (0, 1.5)], n=32, **N_)
    m.on("StepTrim", ao=False); m.lathe([(5.38, .5), (5.66, .58), (5.72, .74), (5.66, .9), (5.38, .98)], n=32, **E_); m.paw(2.6, (0, -2.7, 1.40), (0, 0, PI), h=.18, **E_); return m
if __name__ == "__main__":
    if "--tint" in ARGS:      # what Studio's tints will look like
        T = dict(Rim="FF9CC8", Shell="D978AC", Cushion="FFE6F1", Trim="FFF6EA", Paw="FFF1F6", Print="FFB3D4", Inner="FF86B4", Step="FFB3D4", StepTrim="FFF6EA"); o0 = Model.objects
        def tinted(s, *a, **k):
            for n, L in s.L.items(): L["c"] = [[np.asarray(x) * hx(T[n]) for x in f] for f in L["c"]]
            return o0(s, *a, **k)
        Model.objects = tinted
    main("beds", {"CatBed": bed, "BedStep": step}, cols=2, px=900, views=((-28, 24), (150, 20)))
