# Cat Castle and the Fishing Island (plus the zone sign and the dock gate for the whole map). See STYLE.md.
# Castle modules: wall face at y = 0 toward -Y, body behind it (y >= 0), trims at most 1.5 in front; walls are open at the back.
# Towers are eight-sided and as wide as their module, so their sides close against the ends of the neighbouring walls.
# Run: blender -b -t 3 --factory-startup -P zone_c.py -- [Names] --sheet      (VIEWS, COLS, PX in the environment change the picture)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
_main, _sheet0 = kit.main, kit.sheet; kit.main = lambda *a, **k: None      # nature.py and rocks.py build their own file when loaded; here only their helpers are wanted
from nature import raw, frame, spade, leaf, head, crown, blades
from rocks import Rocks, HAZE
kit.main, kit.sheet = _main, _sheet0
import store
from store import *
main = kit.main
P.update({k: hx(v) for k, v in dict(
    castle="F7EEF1", castle_hi="FFFCF8", castle_lo="DFD0E6", clilac="D8CAEE", clilac_hi="F0E8FC", clilac_lo="A796CE", royal="DF5CAA", royal_hi="FF9BCF", royal_lo="A8458F", sand="F6DDB0", sand_hi="FFF0CF", sand_lo="D9AE86",
    niche="8E5F55", niche_hi="B98068", niche_lo="5E3F4C", cocoa="6B4148", palm="57BE55", palm_hi="B4EA6C", palm_lo="2C8B58", flame="FFB24A", flame_hi="FFF0A8", flame_lo="FF8A3C", rose="F0569A", rose_hi="FFA3CB", rose_lo="B8387E").items()})
K3 = lambda n, **k: dict(dict(col=n, hi=n + "_hi", lo=n + "_lo"), **k)
CS, CL, RY, GD, PI_, SKY = K3("castle"), K3("clilac"), K3("royal"), K3("gold"), K3("pink"), K3("blue"); DKW = dict(col="wood_lo", hi="wood", lo="bark_lo"); TRIM = dict(col="pink_hi", hi="blossom_hi", lo="pink"); LAV = K3("rock"); CREAM = dict(col="cream", hi="white", lo="cream_lo")
BACK = (PI / 2, 0, PI)
flat_ = lambda x: dict(col=x, hi=x, lo=x)
def rz(a, x=0, y=0, z=0): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, "Z")
def mir(half): return half + [(-x, y) for x, y in half[::-1] if abs(x) > 1e-6]      # half an outline, from the bottom middle up the right side to the top middle
# ---------------------------------------------------------------- builders
def extr(m, xs, prof, cap=False, close=False, tag=.5, **k):
    """a profile of (y, z) points, going up the front and back over the top, pushed along x through xs; short steps count as bevels"""
    bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); R = [[bm.verts.new((x, y, z)) for y, z in prof] for x in xs]; n = len(prof)
    for a, b in zip(R, R[1:]):
        for i in range(n if close else n - 1): j = (i + 1) % n; f = bm.faces.new([a[i], b[i], b[j], a[j]]); f[T] = int(math.dist(prof[i], prof[j]) < tag)
    if cap:
        for r, s in ((R[0], -1), (R[-1], 1)):
            f = bm.faces.new(r); f.normal_update()
            if f.normal.x * s < 0: f.normal_flip()
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return m.add(bm, k.pop("col"), **k)
def plaque(m, x, z, w, h, out=.2, y=0, b=.17, t=None, **k):
    """a big flat stone showing in a wall: only a face and four slopes (10 triangles)"""
    k = k or CL; t = m.rng.uniform(-.035, .035) if t is None else t; bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); A = [bm.verts.new((x + a * w / 2, y + .04, z + (c_ + 1) * h / 2)) for a, c_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; B = [bm.verts.new((x + a * (w / 2 - b), y - out, z + b + (c_ + 1) * (h / 2 - b))) for a, c_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    bm.faces.new(B)
    for i in range(4): f = bm.faces.new([A[i], A[(i + 1) % 4], B[(i + 1) % 4], B[i]]); f[T] = 1
    return m.add(bm, **{**k, "col": np.clip(c(k["col"]) * (1 + t), 0, 1), "edge": .7})
def bond(m, x, z, rows, h=1.75, y=0, g=.14, **k):
    """a few stones in a running bond; rows: lists of (start, width) from the bottom up"""
    for i, r in enumerate(rows): [plaque(m, x + a + w / 2, z + i * h, w - g, h - g, y=y, **k) for a, w in r]
def fblock(m, o, h, at=(0, 0, 0), rot=FRONT, b=.18, base=0, **k):
    """a bevelled shape standing on a wall: face, slopes and sides, nothing at the back. o: outline (x, z) counter-clockwise"""
    bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); n = len(o); q = [V((*p, 0)) for p in o]; I = []
    for i in range(n):
        d0, d1 = (q[i] - q[i - 1]).normalized(), (q[(i + 1) % n] - q[i]).normalized(); n0, n1 = V((-d0.y, d0.x, 0)), V((-d1.y, d1.x, 0)); w = (n0 + n1); I.append(q[i] + w / max(w.length_squared / 2, .5) * b)
    A, B, C = [[bm.verts.new(p + V((0, 0, z))) for p in L] for L, z in ((q, base), (q, h - b), (I, h))]
    for X, Y, t in ((A, B, 0), (B, C, 1)):
        for i in range(n): f = bm.faces.new([X[i], X[(i + 1) % n], Y[(i + 1) % n], Y[i]]); f[T] = t
    f = bm.faces.new(C); n > 4 and bmesh.ops.triangulate(bm, faces=[f]); return m.add(bm, M=mat(at, rot), **k)
def fbox(m, w, h, d, x, y, z, b=.2, **k): return fblock(m, [(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h), (x - w / 2, z + h)], d, (0, y, 0), b=b, **k)
def paw(m, r, at, rot=FRONT, h=.15, col="cream", **k):
    """a small paw print for far-off or repeated spots (76 triangles; pawp has 150-220)"""
    pad = [(r * .56 * math.cos(t) * (1 - .26 * math.sin(t)), r * (-.26 + .42 * math.sin(t))) for t in np.linspace(0, 2 * PI, 9)[:-1]]; S = [pad] + [[(r * (x + a * math.cos(t) * math.cos(q) - b * math.sin(t) * math.sin(q)), r * (y + a * math.cos(t) * math.sin(q) + b * math.sin(t) * math.cos(q))) for t in np.linspace(.3, 2 * PI + .3, 6)[:-1]] for x, y, a, b, q in ((-.68, .16, .21, .29, .45), (-.25, .58, .22, .31, .14), (.25, .58, .22, .31, -.14), (.68, .16, .21, .29, -.45))]
    for o in S:
        bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); n = len(o); cx, cy = sum(p[0] for p in o) / n, sum(p[1] for p in o) / n; A = [bm.verts.new((x, y, 0)) for x, y in o]; B = [bm.verts.new((cx + (x - cx) * .74, cy + (y - cy) * .74, h)) for x, y in o]; bm.faces.new(B)
        for i in range(n): f = bm.faces.new([A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]]); f[T] = 1
        m.add(bm, col, M=mat(at, rot), **k)
    return m
def gball(m, r, at, n=8, **k): return m.lathe([(0, -r), (r * .74, -r * .67), (r, 0), (r * .74, r * .67), (0, r)], at, n=n, **k)
def ear(m, at, w, h, d, rot=(0, 0, 0), col="stone", inner=None, n=7, **k):
    """like the ear in props.py with fewer triangles"""
    M = mat(at, rot); pr = ((0, 1), (.38, .80), (.76, .42)); bm = bmesh.new(); an = [2 * PI * (i + .5) / n + PI / 2 for i in range(n)]; R = [[bm.verts.new((w / 2 * q * math.cos(a), d / 2 * q * math.sin(a) * (1 if math.sin(a) > 0 else .55), h * t)) for a in an] for t, q in pr]; tp = bm.verts.new((0, 0, h))
    for a, b in zip(R, R[1:]): [bm.faces.new([a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]]) for i in range(n)]
    [bm.faces.new([R[-1][i], R[-1][(i + 1) % n], tp]) for i in range(n)]; m.add(bm, col, M=M, smooth=True, **k)
    if inner is not None:
        bm = bmesh.new(); g = .05 * h ** .5; o = [(-.33, .05), (.33, .05), (.25, .38), (.10, .70), (0, .82), (-.10, .70), (-.25, .38)]; y = lambda z, x: -d / 2 * .55 * float(np.interp(z, (0, .38, .76, 1), (1, .80, .42, 0))) * math.sqrt(max(0, 1 - min(1, abs(x) * 2 / float(np.interp(z, (0, .38, .76, 1), (1, .80, .42, .01)))) ** 2)); A = [bm.verts.new((x * w, y(z, x) + g, h * z)) for x, z in o]; B = [bm.verts.new((x * w * .9, y(z, x) - g, h * (z * .95 + .02))) for x, z in o]; ce = bm.verts.new((0, y(.38, 0) - g * 1.2, h * .38))
        for i in range(7): j = (i + 1) % 7; bm.faces.new([A[i], A[j], B[j], B[i]]); bm.faces.new([B[i], B[j], ce])
        m.add(bm, inner, M=M, smooth=True)
def cube(m, size, at, b=.25, lid=True, bot=True, **k):
    """a cheap block: four sides, a wide slope, top and bottom (20 triangles)"""
    w, d, h = size; x, y, z = at; bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); q = ((-1, -1), (1, -1), (1, 1), (-1, 1)); R = [[bm.verts.new((x + a * (w / 2 - i), y + e * (d / 2 - i), z + zz)) for a, e in q] for i, zz in ((0, 0), (0, h - b), (b, h))]
    for j in (0, 1):
        for i in range(4): f = bm.faces.new([R[j][i], R[j][(i + 1) % 4], R[j + 1][(i + 1) % 4], R[j + 1][i]]); f[T] = j
    if lid: bm.faces.new(R[2])
    if bot: bm.faces.new(R[0][::-1])
    return m.add(bm, **k)
def octo(m, prof, ch=.5, tag=1.3, n=8, a0=0, **k):
    """an eight-sided drum with bevelled corners; prof: (distance of the sides from the middle, height)"""
    bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); R = []
    for r, z in prof:
        hl = r * math.tan(PI / n); e = min(ch, hl * .4); R.append([bm.verts.new((r * math.cos(a) - s * (hl - e) * math.sin(a), r * math.sin(a) + s * (hl - e) * math.cos(a), z)) for i in range(n) for a in (a0 - PI / 2 + i * 2 * PI / n,) for s in (-1, 1)])
    N = 2 * n
    for q, (A, B) in enumerate(zip(R, R[1:])):
        for i in range(N): f = bm.faces.new([A[i], A[(i + 1) % N], B[(i + 1) % N], B[i]]); f[T] = int(i % 2 or math.dist(prof[q], prof[q + 1]) < tag)
    return m.add(bm, **k)
def lid(m, r, z, n=8, a0=0, col="castle", **k): return m.lathe([(r / math.cos(PI / n), z), (0, z + .02)], n=n, rot=(0, 0, a0 - PI / 2 + PI / n), smooth=False, col=col, **k)
def tilecone(m, rows, ns, lift=.42, under=.95, eave=None, K=None, trim=None):
    """a round roof of cat-tongue tiles; rows: (radius, height) from the eaves up, ns: tiles per row"""
    K = K or RY; tk = m.rng
    m.lathe([(rows[0][0] * .55, rows[0][1] - .15)] + [(r * under if i else r * .985, z) for i, (r, z) in enumerate(rows)] + [(0, rows[-1][1] + .02)], n=ns[0], smooth=False, col=mix(c(K["col"]), c(K["lo"]), .55), hi=K["col"], lo=K["lo"])
    for j, (n, (r0, z0), (r1, z1)) in enumerate(zip(ns, rows, rows[1:])):
        ln = math.hypot(z1 - z0, r0 - r1); nr, nz = (z1 - z0) / ln, (r0 - r1) / ln; pt = lambda a, t, l: ((r0 + (r1 - r0) * t + l * nr) * math.cos(a), (r0 + (r1 - r0) * t + l * nr) * math.sin(a), z0 + (z1 - z0) * t + l * nz); d = 2 * PI / n; ph = -PI / 2 + (d / 2 if j % 2 else 0)
        for i in range(n):
            a = ph + i * d; o = ((-.5, 1.05), (-.5, .24), (-.27, 0), (.27, 0), (.5, .24), (.5, 1.05)); bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); F = [bm.verts.new(pt(a + u * d * .97, t, lift * (1 - .8 * min(t, 1)))) for u, t in o]; B = [bm.verts.new(pt(a + u * d * .97, t, -.06)) for u, t in o[1:5]]
            for q in ((0, 1, 4, 5), (1, 2, 3, 4)): bm.faces.new([F[e] for e in q])
            for e in range(3): f = bm.faces.new([B[e], B[e + 1], F[e + 2], F[e + 1]]); f[T] = 1
            m.add(bm, **{**K, "col": np.clip(c(K["col"]) * (1 + tk.uniform(-.055, .055)), 0, 1), "edge": .55})
    if trim is not False: r, z = rows[0]; m.lathe([(r * .55, z - .72), (r - .25, z - .72), (r - .02, z - .5), (r - .02, z - .12), (r * .9, z + .02)], n=ns[0], smooth=False, **(trim or TRIM))
def finial(m, x, y, z, s=1.0, n=6): m.lathe([(.42 * s, -.5 * s), (.34 * s, .3 * s), (.62 * s, .5 * s), (.3 * s, .8 * s)], (x, y, z), n=n, smooth=False, **GD); gball(m, .62 * s, (x, y, z + 1.25 * s), 7, **GD)
def ears(m, x, y, z, w, h, d, lean=.3, inner="pink_hi", **k):
    for s in (-1, 1): ear(m, (s * x, y, z), w, h, d, (0, s * lean, 0), inner=inner, **(k or RY))
def pennant(m, x, y, z, h, ln, s=1):
    """a flag on a golden pole; s = side it flies to"""
    m.tube([(x, y, z), (x, y, z + h)], .15, 5, smooth=False, **GD); m.ball(.3, (x, y, z + h + .15), sub=1, **GD); o = [(.1, -1.9), (ln * .5, -1.95), (ln, -1.7), (ln * .74, -1.0), (ln, -.35), (ln * .5, -.15), (.1, 0)]; o = [(s * a, b) for a, b in o]; bm = bmesh.new()
    A, B = [[bm.verts.new((x + a, y + e + .22 * math.sin(a * 1.9), z + h - .25 + b)) for a, b in o] for e in (-.08, .08)]
    for L, sg in ((A, -1), (B, 1)):
        for q in ((0, 1, 5, 6), (1, 2, 3), (1, 3, 5), (3, 4, 5)):
            f = bm.faces.new([L[i] for i in q]); f.normal_update()
            if f.normal.y * sg < 0: f.normal_flip()
    N = len(o); cx = sum(v.co.x for v in A) / N; cz = sum(v.co.z for v in A) / N
    for i in range(N):
        j = (i + 1) % N; f = bm.faces.new([A[i], A[j], B[j], B[i]]); f.normal_update()
        if f.normal.x * ((A[j].co.z - A[i].co.z) * s) < 0 or abs(f.normal.x) < .05 and f.normal.z * (A[i].co.z + A[j].co.z - 2 * cz) < 0: f.normal_flip()
    m.add(bm, **RY)
def torus(m, R, r, M, cols, n=16, k=6):
    """a ring lying in x-y; cols: the colours taking turns along it"""
    pt = lambda i, j: ((R + r * math.cos(2 * PI * j / k)) * math.cos(2 * PI * i / n), (R + r * math.cos(2 * PI * j / k)) * math.sin(2 * PI * i / n), r * math.sin(2 * PI * j / k)); q = n // len(cols)
    for s, K in enumerate(cols):
        bm = bmesh.new(); G = [[bm.verts.new(pt(i, j)) for j in range(k)] for i in range(s * q, s * q + q + 1)]
        for A, B in zip(G, G[1:]): [bm.faces.new([A[j], B[j], B[(j + 1) % k], A[(j + 1) % k]]) for j in range(k)]
        m.add(bm, M=M, smooth=True, **K)
def catface(m, s, M, line="cocoa", nose="royal"):
    """closed happy eyes, nose and mouth on a flat face (x-z plane, looking to -Y)"""
    with moved(m, M):
        for q in (-1, 1): m.tube([(q * 1.45 * s + .72 * s * math.cos(a), 0, .15 * s + .46 * s * math.sin(a)) for a in np.linspace(.15, PI - .15, 5)], [.10 * s, .17 * s, .18 * s, .17 * s, .10 * s], 4, **flat_(line)); m.tube([(q * .02, 0, -.95 * s), (q * .32 * s, 0, -1.22 * s), (q * .72 * s, 0, -1.02 * s)], [.13 * s, .13 * s, .08 * s], 4, **flat_(line))
        m.ball((.36 * s, .2 * s, .25 * s), (0, 0, -.68 * s), sub=1, **K3(nose))
def sitcat(m, M, K, line="cocoa", collar=None, nose="royal"):
    """a chunky sitting cat, about 5.4 high, foot at z = 0"""
    with moved(m, M):
        m.lathe([(1.42, 0), (1.52, .3), (1.42, 1.0), (1.12, 1.8), (.86, 2.6), (.78, 3.1)], n=10, sy=.95, **K); m.ball((1.55, 1.3, 1.22), (0, -.12, 3.95), sub=2, **K); ears(m, .86, -.02, 4.6, 1.2, 1.3, .85, .28, "pink", **K)
        for q in (-1, 1): m.tube([(q * .42, -.62, 2.5), (q * .46, -1.02, 1.6), (q * .47, -1.18, .3)], [.26, .37, .36], 6, **K); m.ball((.42, .56, .30), (q * .48, -1.32, .26), sub=1, **K); m.ball((.62, .95, .72), (q * 1.12, -.2, .68), sub=2, **K)
        m.tube([(.5, 1.25, .36), (1.5, 1.2, .34), (2.0, .2, .34), (1.75, -.9, .36), (1.2, -1.35, .4)], [.32, .34, .33, .30, .18], 6, **K)
        with moved(m, mat((0, -1.36, 4.02), (.04, 0, 0), .52)):
            for q in (-1, 1): m.tube([(q * 1.18 + .62 * math.cos(a), .10 + .22 * abs(math.cos(a)) + .15 * (q * math.cos(a) > 0), .1 + .42 * math.sin(a)) for a in np.linspace(.15, PI - .15, 5)], [.10, .17, .18, .17, .10], 4, **flat_(line))
            m.ball((.34, .26, .24), (0, -.06, -.52), sub=1, **K3(nose))
        if collar: m.lathe([(.85, 2.78), (1.12, 2.9), (1.08, 3.12), (.8, 3.2)], n=10, **K3(collar)); m.ball(.27, (0, -1.12, 2.78), sub=1, **CREAM)
def rose(m, p, n, r, col="rose"):
    """an open rose: two rings of petals round a bud (36 triangles)"""
    p, n = V(p), V(n).normalized(); C = c(col); Hi = c(col + "_hi") if col + "_hi" in P else mix(C, [1, 1, 1], .4); Lo = c(col + "_lo") if col + "_lo" in P else C * .8; head(m, p, n, r, C, 5, None, inner=Lo, cup=.30, w=1.25, point=.95); head(m, p + n * r * .16, n, r * .64, mix(C, Hi, .45), 3, None, inner=C * .9, cup=.62, w=1.05, point=.95)
    _, x, y = frame(n, (1, .1, .2)); q = [p + n * r * .18 + (x * math.cos(a) + y * math.sin(a)) * r * .24 for a in (0, PI / 2, PI, PI * 1.5)]; raw(m, q + [p + n * r * .52], [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]], [Lo] * 4 + [Hi])
def climb(m, strands, size=1.7, y=-.3, gap=1.12, wid=1.5):
    """ivy climbing up a wall: strands of (x, z[, y]) from the ground up, wide and full at the foot, thin at the tip"""
    put = []
    for e, s in enumerate(strands):
        s = [(*p, y)[:3] if len(p) == 2 else p for p in s]; s = [(a, b, d - .035 * e) for a, b, d in s]; vs, cs = [], []; N = len(s) - 1; W = lambda g: wid * (1 - .82 * g ** 1.6)
        for i, (x, z, yy) in enumerate(s): w = W(i / N) * .72; vs += [(x - w, yy + .1, z), (x + w, yy + .1, z)]; cs += [mix(P["leaf_lo"], P["leaf"], .05 + .3 * i / N)] * 2
        raw(m, vs, [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(N)], cs)
        for k in range(int(N * 45)): g = m.rng.random(); d = g * N * .999; i = int(d); f = d - i; x, z, yy = [s[i][e] + (s[i + 1][e] - s[i][e]) * f for e in range(3)]; put.append((x + m.rng.uniform(-1, 1) * W(g), max(z, .5), yy, g))
        put.append((s[-1][0], s[-1][1], s[-1][2], 1))
    kept = []
    for p in put[::-1]:
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > gap for q in kept): kept.append(p)
    for x, z, yy, g in sorted(kept, key=lambda q: q[1]): spade(m, (x, yy - .05 - m.rng.uniform(0, .15), z), (m.rng.uniform(-.2, .2), -1, .2), (m.rng.uniform(-.55, .55), 0, -1), size * m.rng.uniform(.85, 1.15) * (1 - .28 * g), .22 + .035 * z + m.rng.uniform(-.15, .2), .22)
def window(m, x, y, z, w, h, t=.5, frame="cream", sill="pink", d=.55, deep=0, n=6, fine=False, **_):
    """arched lit window with small panes (two cross bars, so it never looks like a cross)"""
    zs = h - w / 2; A, B = [[(a + x, b + z + f) for a, b in archline(ww, 0, zs, n)] for ww, f in ((w, 0), (w - 2 * t, t * .5))]; F = dict(col=frame, hi="white", lo=c(frame) * np.array([.86, .82, .92])); strip(m, A, B, d + deep, (0, y + deep, 0), bevel=t * .22 if fine else 0, **F); glass(m, B, y - .12); q = .13 if fine else .1; bars = [(x - q, x + q, z + t * .5, z + h - t * .8, .21)] + [(x - w / 2 + t * .7, x + w / 2 - t * .7, z + h * f - q, z + h * f + q, .18) for f in (.36, .68)]
    for x0, x1, z0, z1, e in bars: bm = bmesh.new(); bm.faces.new([bm.verts.new((a, y - e, b)) for a, b in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]); m.add(bm, **F)
    fbox(m, w + .9, .42, d + .45, x, y + .05, z - .3, b=.1, **K3(sill))
def rocky(m, R):
    """puts the finished rocks of a Rocks model (with its grass) into the layer Main of m"""
    R.prune(); D = m.L.setdefault("Main", dict(v=[], f=[], c=[], s=[]))
    for L in R.L.values(): b = len(D["v"]); D["v"] += L["v"]; D["f"] += [[b + i for i in f] for f in L["f"]]; D["c"] += L["c"]; D["s"] += L["s"]
    return m
def board(m, x0, x1, z0, z1, y, e=.9, K=None):
    """a perfectly flat, empty board face at y; the extra points inside keep the frame's shade at the rim"""
    bm = bmesh.new(); g = .12; A = [bm.verts.new((x, y, z)) for x, z in ((x0 - g, z0 - g), (x1 + g, z0 - g), (x1 + g, z1 + g), (x0 - g, z1 + g))]; B = [bm.verts.new((x, y, z)) for x, z in ((x0 + e, z0 + e), (x1 - e, z0 + e), (x1 - e, z1 - e), (x0 + e, z1 - e))]; bm.faces.new(B); [bm.faces.new([A[i], A[(i + 1) % 4], B[(i + 1) % 4], B[i]]) for i in range(4)]
    return m.add(bm, **(K or dict(col="cream", hi="FFFAF3", lo=mix(P["cream"], P["cream_lo"], .2))))
@contextmanager
def roofs(K):
    """the tiles of store.py in another colour"""
    old = dict(store.RT); store.RT.update(K); yield; store.RT.update(old)
def noback(m, z=27, y=1.0):
    """castle modules: nobody sees the back of the walls"""
    for L in m.L.values():
        ok = []
        for f in L["f"]: p = [V(L["v"][i]) for i in f]; n = sum(((p[i] - p[0]).cross(p[i + 1] - p[0]) for i in range(1, len(p) - 1)), V((0, 0, 0))).normalized(); ok.append(not (n.y > .3 and max(q.z for q in p) < z and min(q.y for q in p) > y))
        for k in ("f", "c", "s"): L[k] = [x for x, o in zip(L[k], ok) if o]
    return m
# ---------------------------------------------------------------- Cat Castle: walls
WZ, WD = 34.0, 10.0      # height and depth of the castle wall
def curtain(m, w, xs, rows=(3.6, 11, 15.6, 23.3)):
    """the wall profile every module shares: base, plain wall, moulding, battlements and walkway"""
    x0, x1 = -w / 2, w / 2; n = 8; X = [-q for q in xs[::-1]] + list(xs); E = [x0, 0, x1]; Q = [x0, -11, 0, 11, x1]
    extr(m, X, [(0, 2.7)] + [(0, z) for z in rows] + [(0, 25.6)], tag=0, **CS); extr(m, Q, [(-.95, -1), (-.95, 2.5), (-.5, 3.1), (.1, 3.1)], tag=.8, **CL); extr(m, E, [(.1, 23.9), (-.32, 24.1), (-.32, 24.6), (.1, 24.8)], tag=0, **GD)
    extr(m, Q, [(.1, 25.0), (-.75, 25.9), (-.75, 27.0), (-.45, 27.35), (.1, 27.35)], tag=.6, **CL); extr(m, Q, [(-.42, 27.2), (-.42, 30.3), (1.5, 30.3), (1.5, 28.3)], tag=0, **CS); extr(m, E, [(1.4, 28.6), (WD, 28.6), (WD, 26)], tag=0, **CL)
    for x, s in ((x0, -1), (x1, 1)):      # ends
        for o, K in (([(0, -1), (0, 28.55), (WD, 28.55), (WD, -1)], CS), ([(-.42, 28.55), (-.42, 30.3), (1.5, 30.3), (1.5, 28.55)], CS), ([(-.42, 27.3), (-.42, 28.55), (0, 28.55), (0, 27.3)], CS), ([(-.95, -1), (-.95, 2.5), (-.5, 3.1), (0, 3.1), (0, -1)], CL), ([(0, 25.1), (-.75, 25.9), (-.75, 27), (-.45, 27.35), (0, 27.35)], CL)):
            bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, a, b)) for a, b in o]); f.normal_update(); (f.normal.x * s < 0) and f.normal_flip(); m.add(bm, **K)
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; cube(m, (3.3, 1.92 + .02, 3.0), (x, .54, 30.2), b=.02, lid=False, bot=False, col="castle", hi="castle_hi", lo=mix(P["castle"], P["castle_lo"], .5)); cube(m, (3.9, 2.6, 1.0), (x, .54, 33.0), b=.42, **CL)
def pilaster(m, x, w=3.0): fbox(m, w, 20, .6, x, .05, 3.0, b=.2, **CS); fbox(m, w + .8, 3.95, 1.2, x, 0, -.6, b=.25, **CL); fbox(m, w + .7, 1.5, .85, x, .05, 23.7, b=.22, **CL); fbox(m, w + .25, .55, .75, x, .05, 22.95, b=.1, **GD)
def wallA():
    m = Model("CastleWallA", 51); curtain(m, 44, (2.2, 5.3, 13.3, 16.4, 20.8, 22))
    for x in (-18.6, 0, 18.6): pilaster(m, x)
    for x in (-9.3, 9.3): window(m, x, 0, 8.2, 6.6, 12.2, d=.8, t=.85, frame="clilac", n=8, fine=True)
    bond(m, -16.2, 4.0, [[(0, 2.6), (2.6, 1.9)], [(0, 1.8), (1.8, 2.7)], [(0, 2.5)]]); bond(m, -6.2, 17.2, [[(2.0, 2.4)], [(.6, 2.2), (2.8, 1.7)], [(1.9, 2.6)]]); bond(m, 1.8, 4.0, [[(0, 1.8), (1.8, 2.6)], [(0, 2.8)]]); bond(m, 12.8, 16.2, [[(1.2, 2.5)], [(0, 1.9), (1.9, 2.2)], [(1.0, 2.7)]]); bond(m, 11.8, 4.0, [[(2.2, 2.8)], [(3.1, 1.9)]])
    return noback(cull(m))
SHIELD = mir([(0, -6.6), (2.7, -5.0), (4.7, -2.4), (5.4, .8), (5.4, 4.7), (2.9, 4.9), (0, 5.7)]); CATHEAD = mir([(0, -2.75), (1.9, -2.55), (3.3, -1.5), (3.75, .1), (3.6, 1.6), (3.45, 4.0), (2.95, 4.15), (1.55, 2.6), (0, 2.75)])
def catshield(m, x, y, z, s):
    A = [(a * s, b * s) for a, b in SHIELD]; m.slab(A, .5, (x, y, z), FRONT, bevel=0, **RY); strip(m, A, [(a * .84, (b - .1) * .86) for a, b in A], .85, (x, y, z), bevel=0, closed=True, **GD)
    fblock(m, [(a * s * .92, b * s * .92) for a, b in CATHEAD], .75, (x, y - .35, z - .15 * s), b=.2, **GD); catface(m, .92 * s, mat((x, y - 1.13, z)))
def wallB():
    m = Model("CastleWallB", 52); curtain(m, 44, (5.5, 11.5, 16.4, 20.8, 22), (3.6, 8.6, 15.6, 23.3)); [pilaster(m, x) for x in (-18.6, 18.6)]; zs, r0, r1 = 12.0, 8.6, 10.4
    A = archline(2 * r0 + .3, 2.9, zs, 12); m.slab(A, .10, (0, .02, 0), FRONT, bevel=0, col=mix(P["clilac"], P["clilac_lo"], .42), hi="clilac", lo=mix(P["clilac_lo"], P["lilac_lo"], .25)); n = 11
    for i in range(n): a, b = PI * i / n + .008, PI * (i + 1) / n - .008; k = i == n // 2; fblock(m, arcpts(r1 + (.55 if k else 0), a, b, 1 if k else 2, 0, zs) + arcpts(r0 - (.3 if k else 0), b, a, 1, 0, zs), .9 + (.35 if k else 0), b=.2, **{**(GD if k else CL), "col": c("gold" if k else "clilac") * (1 if k else m.rng.uniform(.97, 1.03))})
    for s in (-1, 1): fbox(m, 1.85, 8.6, .9, s * 9.5, 0, 2.9, **CL); fbox(m, 2.5, 1.0, 1.1, s * 9.5, 0, 11.3, **CS)
    catshield(m, 0, -.08, 12.2, 1.05); bond(m, -7.6, 3.2, [[(0, 2.6), (2.6, 2.2)], [(0, 1.9)]], y=-.08); bond(m, 3.4, 3.2, [[(.8, 2.0), (2.8, 1.8)], [(2.2, 2.4)]], y=-.08); bond(m, -16.6, 17.8, [[(0, 2.6), (2.6, 1.8)], [(0, 1.8), (1.8, 2.4)], [(0, 2.4)]]); bond(m, 11.8, 4.0, [[(1.4, 2.0), (3.4, 1.7)], [(.9, 2.6)]]); bond(m, 11.2, 19.5, [[(2.0, 2.4)], [(1.0, 1.9), (2.9, 2.6)]])
    m.on("Leaves"); climb(m, [[(-14.6, -.3, -1.1), (-14.6, 5), (-13.8, 9.5), (-12.0, 13.8, -.95), (-9.6, 18.2, -1.0), (-6.6, 21.3, -.95)], [(-16.2, -.3, -1.1), (-15.6, 4, -.6), (-15.6, 8), (-15.0, 12), (-14.8, 16)], [(-12.4, -.3, -1.1), (-11.4, 3.4, -1.05), (-10.0, 6.4, -1.05), (-9.4, 9.4, -1.1)], [(13.4, -.3, -1.1), (13.6, 3.2, -1.05), (14.0, 6), (13.4, 9.4)], [(11.4, -.3, -1.1), (10.8, 2.9, -1.05), (9.7, 5.6, -1.05)]], 2.3, -.36); L = m.L["Leaves"]; L["v"] = [(a, max(b, -1.5 + .03 * math.sin(a * 9 + c_ * 7)), c_) for a, b, c_ in L["v"]]
    return noback(cull(m))
# ---------------------------------------------------------------- Cat Castle: towers
def tower(m, x, ap, ze, zt, belt, rows, ns, low=((0, 13, 4.8, 9.6),), up=(), ear_=(.62, .30, .5), top=True, flag=0, thin=1.1):
    """an eight-sided tower with its front at y = 0. ze: eaves, zt: tip, belt: height of the middle moulding, low/up: windows as (side, foot, width, height); ear_: (share of the roof height, width and height as shares of the radius)"""
    a2 = ap - thin
    with moved(m, Matrix.Translation((x, ap, 0))):
        h = min(4.4, ze * .1); octo(m, [(ap + .9, -1), (ap + .9, h), (ap + .3, h + .7), (ap - .2, h + .7)], **CL); octo(m, [(ap, h + .5), (ap, belt * .36), (ap, belt * .68), (ap, belt - .8)], **CS)
        octo(m, [(ap - .1, belt - 1.6), (ap + .75, belt - .5), (ap + .75, belt + .7), (a2 - .1, belt + 1.4)], **CL); octo(m, [(ap - .1, belt - 2.5), (ap + .3, belt - 2.35), (ap + .3, belt - 1.9), (ap + .1, belt - 1.7)], tag=9, **GD)
        octo(m, [(a2, belt + 1.1), (a2, (belt + ze) / 2), (a2, ze - 3.0)], ch=.42, **CS); octo(m, [(a2 - .1, ze - 3.8), (a2 + .85, ze - 2.4), (a2 + .85, ze - .5)], ch=.42, **CL)
        r0 = ap + 1.3; R = [(r0 * r, ze + (zt - ze) * z) for r, z in rows]; tilecone(m, R, ns); finial(m, 0, 0, zt - .1, ap / 11)
        if flag: pennant(m, 0, 0, zt + .5, flag, 3.4, 1 if x >= 0 else -1)
        e, ew, eh = ear_; z = ze + (zt - ze) * e; r = float(np.interp(z, [q[1] for q in R], [q[0] for q in R])); ears(m, r * .74, -r * .12, z - .3, r0 * ew * 1.25, r0 * eh * 1.3, r0 * .34, .34)
        for L, rad in ((low, ap), (up, a2)):
            for sd, z, w, wh in L:
                with moved(m, rz(sd * PI / 4) @ Matrix.Translation((0, -rad, z))): window(m, 0, 0, 0, w, wh, d=.6, t=.62, frame="clilac")
ROOF = [(1, 0), (.77, .16), (.56, .35), (.36, .56), (.18, .79), (.045, 1)]
def castletower():
    m = Model("CastleTower", 53); tower(m, 0, 12, 58, 82.5, 38, ROOF, (13, 11, 9, 7, 5), low=((0, 15, 5.4, 11),), up=((0, 43, 4.6, 8.6), (1, 43, 4.0, 7.6), (-1, 43, 4.0, 7.6)), ear_=(.17, .34, .52))
    with moved(m, Matrix.Translation((0, 12, 0))):
        for sd, x, z, R in ((0, -4.6, 6.0, [[(0, 2.6), (2.6, 1.8)], [(0, 1.8)]]), (0, 1.0, 28.6, [[(.8, 2.6)], [(0, 1.9), (1.9, 2.4)]]), (-1, -3.8, 20, [[(0, 2.4), (2.4, 2.4)], [(1.2, 2.6)], [(0, 2.2)]]), (1, -1.4, 9, [[(0, 2.4), (2.4, 2.2)], [(1.2, 2.4)]]), (1, -4.2, 29, [[(0, 2.6)], [(0, 1.8), (1.8, 2.2)]])):
            with moved(m, rz(sd * PI / 4) @ Matrix.Translation((0, -12, 0))): bond(m, x, z, R)
    return noback(cull(m))
def castleturret():
    m = Model("CastleTurret", 54); tower(m, 0, 9, 44, 60, 31.5, [(1, 0), (.75, .19), (.50, .43), (.26, .70), (.05, 1)], (12, 10, 7, 5), low=((0, 12, 4.2, 8.6),), up=((0, 34.0, 3.4, 6.0), (1, 34.0, 3.0, 5.6), (-1, 34.0, 3.0, 5.6)), ear_=(.18, .36, .5))
    with moved(m, Matrix.Translation((0, 9, 0))):
        for sd, x, z, R in ((0, -3.3, 5.4, [[(0, 2.4), (2.4, 1.7)], [(0, 1.7)]]), (-1, -2.8, 17, [[(0, 2.2), (2.2, 1.9)], [(.9, 2.3)]]), (1, -1.2, 8, [[(0, 2.2), (2.2, 1.6)], [(.8, 2.2)]]), (1, -3, 23, [[(0, 2.4)], [(0, 1.7), (1.7, 1.8)]])):
            with moved(m, rz(sd * PI / 4) @ Matrix.Translation((0, -9, 0))): bond(m, x, z, R, h=1.6)
    return noback(cull(m))
def castlegate():
    m = Model("CastleGate", 55); zs, ri, ro = 12.6, 8.0, 10.0; X = [-13, -10.9, -3.9, 3.9, 10.9, 13]
    extr(m, X, [(0, -1), (0, 9), (0, 16), (0, 22.9), (0, 30.6), (0, 33)], tag=0, **CS); extr(m, X, [(.1, 32.4), (-.75, 33.3), (-.75, 34.4), (-.4, 34.8), (.1, 34.8)], tag=.6, **CL); extr(m, [-13, 0, 13], [(.1, 31.3), (-.32, 31.5), (-.32, 32.0), (.1, 32.2)], tag=0, **GD)
    extr(m, X, [(-.42, 34.6), (-.42, 37.6), (1.5, 37.6), (1.5, 35.8)], tag=0, **CS); extr(m, [-13, 0, 13], [(1.4, 36), (WD, 36), (WD, 30)], tag=0, **CL)
    for i in range(3): x = -5.6 + 5.6 * i; cube(m, (3.4, 1.94, 2.6), (x, .54, 37.5), b=.02, lid=False, bot=False, **CS); cube(m, (4.0, 2.6, 1.0), (x, .54, 39.9), b=.42, **CL)
    n = 11      # the doorway
    for i in range(n): a, b = PI * i / n + .008, PI * (i + 1) / n - .008; k = i == n // 2; fblock(m, arcpts(ro + (.7 if k else 0), a, b, 1 if k else 2, 0, zs) + arcpts(ri - (.35 if k else 0), b, a, 1, 0, zs), 1.2 + (.2 if k else 0), b=.22, **{**(GD if k else CL), "col": c("gold" if k else "clilac") * (1 if k else m.rng.uniform(.97, 1.03))})
    for s in (-1, 1): fbox(m, 2.1, 11.6, 1.2, s * 9.05, 0, .5, **CL); fbox(m, 2.5, 2.4, 1.4, s * 9.05, 0, -.6, **CS); fbox(m, 2.6, 1.0, 1.4, s * 9.05, 0, 11.7, **CS)
    DR = dict(col=mix(P["royal"], P["royal_lo"], .35), hi="royal", lo="royal_lo")
    for s in (-1, 1):
        for i in range(4):      # planks following the arch
            a, b = .08 + i * 2.02, .08 + i * 2.02 + 1.94; f = lambda q: zs + math.sqrt(max(0, 8.2 ** 2 - q * q)); o = [(s * a, -.2), (s * b, -.2), (s * b, f(b)), (s * (a + b) / 2, f((a + b) / 2)), (s * a, f(a))]; fblock(m, o if s > 0 else o[::-1], .42, (0, .02, 0), b=.10, **{**DR, "col": np.clip(DR["col"] * m.rng.uniform(.95, 1.05), 0, 1)})
        for z in (3.2, 16.6): w = 6.6 if z < 9 else 5.4; fblock(m, [(s * a, b) for a, b in ([(0, -.55), (w - 1, -.55), (w, 0), (w - 1, .55), (0, .55)] if s > 0 else [(0, .55), (w - 1, .55), (w, 0), (w - 1, -.55), (0, -.55)])], .25, (s * .5, -.36, z), b=.08, **GD)
        gball(m, .42, (s * 1.0, -.62, 6.0), n=7, **GD)
    m.cyl(3.7, .4, (0, -.36, 11.0), FRONT, n=16, bevel=.16, **GD); m.cyl(3.15, .5, (0, -.36, 11.0), FRONT, n=16, bevel=0, **CREAM); pawp(m, 2.35, (0, -.80, 10.85), h=.3, n=8, **RY)
    for x in (-6.2, 0, 6.2): window(m, x, 0, 24.3 if x == 0 else 23.2, 3.2, 5.6, d=.6, t=.55, frame="clilac", sill="pink")
    m.slab([(9.6, -1.5), (9.6, .3), (-9.6, .3), (-9.6, -1.5)], .5, (0, 0, -.15), bevel=.14, **CL)
    for s in (-1, 1): tower(m, s * 18, 6, 35.5, 45.6, 27, [(1, 0), (.72, .25), (.42, .58), (.06, 1)], (8, 6, 5), low=((0, 11, 3.4, 7),), up=((0, 28.9, 2.6, 3.9),), ear_=(.2, .40, .5), flag=3.8, thin=.7)
    return noback(cull(m))
def keepfar():
    m = Model("CastleKeepFar", 56); S, L_, R_ = dict(col="castle", hi="castle_hi", lo="clilac"), dict(col="clilac", hi="clilac_hi", lo="clilac_lo"), dict(col=mix(P["royal"], P["pink"], .4), hi="royal_hi", lo="royal_lo")
    def tw(x, y, r, z0, h, rh, n=8, e=False, band=True):
        a = (0, 0, PI / n); m.lathe([(r * 1.04, z0), (r, h - r * 1.15), (r * 1.52, h)], (x, y, 0), a, n, smooth=False, **S); m.lathe([(r * 1.52, h - .05), (r * .8, h + rh * .42), (0, h + rh)], (x, y, 0), a, n, smooth=False, **R_)
        if e:
            for s in (-1, 1): m.lathe([(r * .42, 0), (0, r * 1.25)], (x + s * r * .92, y - r * .1, h + rh * .16), (0, s * .32, 0), 4, smooth=False, **R_)
    def wl(x0, x1, y, d, z0, h, n=0):
        m.box((x1 - x0, d, h - z0), ((x0 + x1) / 2, y, z0), bevel=0, **S)
        for i in range(n): m.box(((x1 - x0) / n * .55, d * .5, 3), (x0 + (x1 - x0) * (i + .5) / n, y - d * .25 - .3, h - .3), bevel=0, **L_)
    def win(x, y, z, w=1.5, h=4): raw(m, [(x - w, y, z), (x + w, y, z), (x + w, y, z + h), (x, y, z + h + w * 1.4), (x - w, y, z + h)], [[0, 1, 2, 3, 4]], [P["glow"]] * 5)
    m.lathe([(1.02, -2), (1, 5), (.94, 9), (0, 9)], n=12, smooth=False, sx=53, sy=19, **L_)
    wl(-42, 42, -9, 8, 5, 26, 8); wl(-30, 30, 0, 12, 20, 44, 6); wl(-17, 17, 3, 12, 40, 62, 4); wl(-44, 44, 10, 7, 5, 24)
    tw(0, 3, 7.6, 45, 88, 31, 10, True); tw(-15, 2, 4.8, 30, 74, 21, 8, True); tw(16, 3, 4.4, 30, 68, 20, 8); tw(-28, 0, 5.4, 10, 55, 20, 8, True); tw(29, -1, 5.8, 10, 58, 22, 8, True); tw(-43, -7, 5.8, 3, 35, 18, 8, True); tw(43.5, -7, 5.6, 3, 33, 18, 8, True); tw(-12.5, -10, 4.0, 3, 35, 14, 8); tw(12.5, -10, 4.0, 3, 35, 14, 8); tw(8.8, 8, 2.9, 50, 80, 15, 6); tw(-40, 11, 4, 3, 43, 15, 6); tw(39, 11, 4, 3, 45, 15, 6)
    raw(m, [(x, -13.15, z) for x, z in ((-4.6, 8), (4.6, 8), (4.6, 15), (2.6, 19), (0, 20.6), (-2.6, 19), (-4.6, 15))], [[0, 1, 2, 3, 4, 5, 6]], [P["royal_lo"]] * 2 + [mix(P["royal_lo"], P["royal"], .6)] * 5)
    for q in ((0, -4.35, 70), (0, -3.07, 50, 1.8, 5), (-9, -6.07, 31), (9, -6.07, 31), (-20, -6.07, 31), (20, -6.07, 31), (-15, -2.53, 60, 1.2), (16, -1.16, 55, 1.2), (-28, -5.10, 38), (29, -6.46, 40)): win(*q)
    m.flags["Main"].pop("two", None) if "Main" in m.flags else None
    for L in m.L.values(): L["c"] = [[mix(x, HAZE, .38) for x in cs] for cs in L["c"]]
    ob = m.objects; m.objects = lambda **k: ob(ao=.35); return cull(m)
# ---------------------------------------------------------------- Cat Castle: garden
def cloth(m, w, z0, z1, y, K, hem, tail=1.2, print_=None, n=6, wave=.13):
    """a hanging cloth with a swallow-free pointed end, both sides finished; hangs from z0 to z1"""
    X = [-w / 2, -w / 2 + .3, 0, w / 2 - .3, w / 2]; zb = lambda x: z1 + tail * abs(x) / (w / 2); b = len(m.L.get(m.layer, dict(v=[]))["v"])
    for hm in (0, 1):
        for sd in (-1, 1):
            bm = bmesh.new(); G = {}
            def g(i, j):
                if (i, j) not in G: t = j / n; G[i, j] = bm.verts.new((X[i], y + sd * .09, z0 + (zb(X[i]) - z0) * t))
                return G[i, j]
            for i in range(4):
                for j in range(n):
                    if (i in (0, 3) or j == n - 1) == bool(hm): q = [g(i, j), g(i + 1, j), g(i + 1, j + 1), g(i, j + 1)]; bm.faces.new(q[::-1] if sd < 0 else q)
            bm.normal_update()
            if list(bm.faces)[0].normal.y * sd < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
            m.add(bm, **(hem if hm else K))
    o = [(X[0], z0 + (zb(X[0]) - z0) * j / n) for j in range(n + 1)] + [(x, zb(x)) for x in X[1:]] + [(X[4], z0 + (zb(X[4]) - z0) * j / n) for j in range(n - 1, -1, -1)]; bm = bmesh.new(); A, B = [[bm.verts.new((x, y + e, z)) for x, z in o] for e in (-.09, .09)]; [bm.faces.new([A[i], A[i + 1], B[i + 1], B[i]]) for i in range(len(o) - 1)]; m.add(bm, **hem)
    if print_: zc, r = print_; paw(m, r, (0, y - .06, zc), h=.16); paw(m, r, (0, y + .06, zc), BACK, h=.16)
    L = m.L[m.layer]; L["v"][b:] = [(x, yy + wave * math.sin((z0 - z) * 1.1) * min(1, (z0 - z) / 3), z) for x, yy, z in L["v"][b:]]
def royalbanner():
    m = Model("RoyalBanner", 57); octo(m, [(1.25, -.4), (1.25, .35), (1.05, .6), (.3, .62)], ch=.2, tag=.5, **CL); octo(m, [(.85, .5), (.85, 1.2), (.6, 1.5), (.2, 1.5)], ch=.15, tag=.5, **CS); m.lathe([(.42, 1.4), (.42, 1.75), (.24, 1.9), (.21, 10.0)], n=8, smooth=False, **GD); m.tube([(-1.75, -.16, 9.55), (1.75, -.16, 9.55)], .17, 6, **GD); [m.ball(.32, (s * 1.85, -.16, 9.55), sub=1, **GD) for s in (-1, 1)]
    m.ball((.62, .52, .5), (0, 0, 10.25), sub=2, **GD); [ear(m, (s * .33, 0, 10.45), .5, .62, .42, (0, s * .3, 0), **GD) for s in (-1, 1)]
    m.on("Cloth", ao=False); cloth(m, 3.1, 9.6, 2.6, -.44, RY, dict(col="gold", hi="gold", lo="gold"), 1.1, (6.2, .95)); return cull(m)
def royallamp():
    m = Model("RoyalLamp", 58); octo(m, [(1.35, -.35), (1.35, .35), (1.1, .6), (.3, .6)], ch=.2, tag=.5, **CL); m.lathe([(.85, .5), (.9, .95), (.55, 1.5), (.42, 2.0)], n=8, smooth=False, **IRON); m.lathe([(.40, 1.9), (.66, 2.05), (.66, 2.35), (.36, 2.5)], n=8, smooth=False, **GD); m.lathe([(.34, 2.4), (.26, 6.2)], n=8, smooth=False, **IRON); m.lathe([(.24, 6.0), (.52, 6.15), (.52, 6.45), (.28, 6.65), (.62, 7.35)], n=8, smooth=False, **GD)
    for s in (-1, 1): m.tube([(s * .2, 0, 5.4), (s * .95, 0, 5.75), (s * 1.02, 0, 6.5), (s * .55, 0, 6.9)], [.13, .13, .12, .08], 5, **GD)
    a = PI / 8; m.lathe([(.4, 7.2), (.95, 7.3), (1.0, 7.6), (.8, 7.7)], n=8, rot=(0, 0, a), smooth=False, **GD)
    for i in range(4): q = PI / 4 + i * PI / 2; m.tube([(.86 * math.cos(q), .86 * math.sin(q), 7.6), (1.12 * math.cos(q), 1.12 * math.sin(q), 9.45)], .10, 4, smooth=False, **IRON)
    m.lathe([(.6, 9.35), (1.45, 9.35), (1.5, 9.6), (1.05, 9.95), (.55, 10.35), (.2, 10.5)], n=8, rot=(0, 0, a), smooth=False, **IRON); ears(m, .72, 0, 9.8, .78, .95, .6, .30, "gold_hi", **GD); m.ball(.27, (0, 0, 10.62), sub=1, **GD)
    m.on("Glow", material="Neon", ao=False); m.lathe([(.74, 7.62), (.98, 9.4)], n=8, rot=(0, 0, a), smooth=False, col="glow", hi="FFF6D2", lo="FFD98A"); m.on("Main"); return cull(m)
def bal_rails(m, x0, x1): E = [x0, x1]; extr(m, E, [(-.75, -.4), (-.75, .55), (-.55, .75), (.55, .75), (.75, .55), (.75, -.4)], cap=True, **CL); extr(m, E, [(-.45, 3.2), (-.75, 3.4), (-.75, 3.8), (-.55, 4.0), (.55, 4.0), (.75, 3.8), (.75, 3.4), (.45, 3.2)], cap=True, close=True, **CS)
def balustrade():
    m = Model("Balustrade", 59); bal_rails(m, -6, 6)
    for i in range(6): m.lathe([(.46, .7), (.46, .95), (.27, 1.1), (.55, 1.75), (.27, 2.65), (.46, 3.0), (.46, 3.25)], (-5 + 2 * i, 0, 0), (0, 0, PI / 6), 6, smooth=False, **CS)
    return cull(m)
def balpost():
    m = Model("BalustradePost", 60); cube(m, (2.3, 2.3, 1.3), (0, 0, -.4), b=.22, **CL); m.box((1.75, 1.75, 3.1), (0, 0, .8), bevel=.16, **CS); m.box((2.3, 2.3, .6), (0, 0, 3.7), bevel=.18, **CL); m.lathe([(.5, 4.2), (.34, 4.45)], n=8, smooth=False, **GD); m.ball(.52, (0, 0, 4.82), sub=2, **GD)
    for a in (0, PI):
        with moved(m, rz(a)): paw(m, .5, (0, -.84, 2.2), h=.13, **GD)
    return cull(m)
def royalurn():
    m = Model("RoyalUrn", 61); octo(m, [(1.35, -.35), (1.35, .4), (1.15, .6), (.3, .62)], ch=.22, tag=.5, **CL); m.lathe([(.95, .55), (.85, .9), (.5, 1.2), (.62, 1.5), (1.3, 2.0), (1.62, 2.7), (1.45, 3.25)], n=10, smooth=False, **CS); m.lathe([(1.4, 3.15), (1.85, 3.3), (1.85, 3.6), (1.45, 3.7), (1.3, 3.5), (0, 3.5)], n=10, smooth=False, **GD); m.lathe([(.48, 1.1), (.72, 1.2), (.72, 1.38), (.55, 1.5)], n=10, smooth=False, **GD)
    for s in (-1, 1): m.tube([(s * 1.35, 0, 2.1), (s * 2.0, 0, 2.3), (s * 2.05, 0, 3.0), (s * 1.6, 0, 3.35)], [.12, .15, .15, .12], 4, **GD)
    m.on("Leaves"); crown(m, [((0, 0, 4.35), (1.5, 1.45, 1.0))], 64, .95, shape=.75)
    for i, (a, z, r, k) in enumerate(((-1.6, .35, .56, "rose"), (-.5, .55, .5, "blossom"), (.6, .3, .54, "rose"), (1.6, .45, .54, "blossom"), (2.7, .4, .55, "rose"), (3.7, .5, .5, "blossom"), (-1.2, .96, .6, "blossom"))): q = math.sqrt(1 - z * z); d = V((q * math.cos(a), q * math.sin(a), z)); rose(m, V((0, 0, 4.35)) + V((d.x * 1.55, d.y * 1.5, d.z * 1.08)), d + V((0, 0, .25)), r, k)
    return cull(m)
def rosebush():
    m = Model("RoseBush", 62).on("Leaves"); cl = [((0, .1, 1.75), (1.95, 1.8, 1.7)), ((1.25, -.5, 1.05), (1.25, 1.2, 1.1)), ((-1.3, -.35, 1.1), (1.25, 1.25, 1.15))]; crown(m, cl, 100, 1.45, shape=.75)
    for k, a, z, col in ((0, -1.3, .62, "rose"), (0, -2.5, .72, "blossom"), (0, 1.5, .5, "rose"), (0, 2.6, .3, "blossom"), (1, -1.3, .25, "blossom"), (1, .3, .35, "rose"), (2, -1.8, .3, "rose")): at, r = cl[k]; q = math.sqrt(1 - z * z); d = V((q * math.cos(a), q * math.sin(a), z)); n = V((d.x / r[0], d.y / r[1], d.z / r[2])).normalized(); rose(m, V(at) + V((d.x * r[0], d.y * r[1], d.z * r[2])) * 1.08, n + V((0, 0, .2)), .56, col)
    return m
def clump(m, at, r, n, size): m.ball([x * .86 for x in r], at, sub=2 if min(r) > .9 else 1, col=mix(P["leaf_lo"], P["leaf"], .35), hi="leaf", lo=P["leaf_lo"] * .82); m.leaves(at, r, n, size, core=False, up=.06, shape=.70)
def hedgecat():
    """a cat stretching: front paws down, tail up"""
    m = Model("HedgeCat", 63); o = [(3.3 * math.cos(a) * 1.0, 1.75 * math.sin(a)) for a in np.linspace(0, 2 * PI, 17)[:-1]]; o = [(max(-2.9, min(2.9, x * 1.15)), y) for x, y in o]; m.slab(o, 1.15, (0, 0, -.4), bevel=.2, **CL); m.slab([(x * .9, y * .84) for x, y in o], .12, (0, 0, .72), bevel=0, **K3("leaf", col="leaf_lo", hi="leaf", lo="leaf_lo"))
    m.on("Leaves"); K = dict(size=.70, up=.08, shape=.70)
    clump(m, (1.4, 0, 3.45), (1.25, 1.12, 1.2), 59, .92); clump(m, (.1, 0, 2.75), (1.45, .95, .92), 50, .92); clump(m, (-1.65, 0, 3.15), (1.22, 1.35, 1.12), 74, .92)
    for y in (-.62, .62):
        clump(m, (1.75, y, 1.65), (.62, .56, 1.15), 19, .92); clump(m, (-.75, y * .9, 1.5), (.58, .46, .8), 11, .92); clump(m, (-1.95, y, 1.10), (.95, .46, .42), 14, .74)
    m.tube([(2.2, 0, 4.0), (2.65, 0, 5.0), (2.55, 0, 6.0), (1.95, 0, 6.55)], [.42, .40, .38, .28], 7, col="leaf_lo", hi="leaf", lo="leaf_lo")
    for p in ((2.45, 0, 4.45), (2.62, 0, 5.1), (2.52, 0, 5.8), (2.1, 0, 6.35)): m.leaves(p, (.46, .46, .5), 16, core=False, **{**K, "size": .58})
    turn = Matrix.Translation((-1.65, 0, 0)) @ Matrix.Rotation(.85, 4, "Z") @ Matrix.Translation((1.65, 0, 0))      # it looks at the visitor
    with moved(m, turn): [ear(m, (-1.6, y * .78, 3.85), 1.35, 1.4, .95, (-y * .42, 0, -PI / 2), col="leaf", hi="leaf_hi", lo="leaf_lo", inner="leaf_hi") for y in (-1, 1)]
    m.on("Main"); m.lathe([(.80, -.18), (.98, -.1), (1.0, .1), (.80, .18)], (-.72, 0, 2.95), (0, -1.15, 0), n=12, **PI_); m.ball(.27, (-1.12, 0, 1.98), sub=1, **GD)
    with moved(m, turn):
        m.ball((.17, .27, .20), (-2.88, 0, 3.05), sub=1, **PI_)
        for s in (-1, 1): m.tube([(-2.76 - .05 * math.sin(a), s * (.58 + .28 * math.cos(a)), 3.36 + .2 * math.sin(a)) for a in np.linspace(.1, PI - .1, 5)], .075, 4, **flat_("cocoa"))
    return cull(m)
def disc(m, rs, z, cols, n=24, at=(0, 0), mid=True):
    L = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"].append((at[0], at[1], z)); L["v"] += [(at[0] + r * math.cos(2 * PI * i / n), at[1] + r * math.sin(2 * PI * i / n), z) for r in rs for i in range(n)]; C = [c(x) for x in cols]
    for i in range(n):
        j = (i + 1) % n; L["f"].append([b, b + 1 + i, b + 1 + j]); L["c"].append([C[0], C[1], C[1]]); L["s"].append(True)
        for q in range(len(rs) - 1): L["f"].append([b + 1 + q * n + i, b + 1 + (q + 1) * n + i, b + 1 + (q + 1) * n + j, b + 1 + q * n + j]); L["c"].append([C[q + 1], C[q + 2], C[q + 2], C[q + 1]]); L["s"].append(True)
def jet(m, a, pts):
    """falling water: a flattened tube through (radius, height, half width, half thickness)"""
    u = V((math.cos(a), math.sin(a), 0)); w = V((-u.y, u.x, 0)); bm = bmesh.new(); R = []
    for r, z, wd, th in pts: p = u * r + V((0, 0, z)); o = u * th; R.append([bm.verts.new(p + w * wd), bm.verts.new(p + o), bm.verts.new(p - w * wd), bm.verts.new(p - o)])
    for A, B in zip(R, R[1:]): [bm.faces.new([A[j], A[(j + 1) % 4], B[(j + 1) % 4], B[j]]) for j in range(4)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, "water_hi", hi="foam", lo="foam", smooth=True)
def royalfountain():
    m = Model("RoyalFountain", 64); octo(m, [(10, -.4), (10, .45), (9.75, .7), (8.6, .7)], tag=.6, ch=.7, **CL); octo(m, [(9.0, .6), (9.0, 1.1), (8.6, 1.4), (8.6, 2.5)], tag=.6, ch=.7, **CS); octo(m, [(8.55, 2.4), (9.1, 2.65), (9.1, 3.15), (8.85, 3.4), (7.75, 3.4), (7.55, 3.2), (7.55, 1.2)], tag=.6, ch=.7, **CL)
    lid(m, 7.7, 1.25, col="water_lo", hi="water_lo", lo="water_lo")
    for i in range(8):
        with moved(m, rz(i * PI / 4 + PI / 8)): cube(m, (1.5, 1.3, 3.2), (0, -9.35, .5), b=.2, **CS); gball(m, .72, (0, -9.35, 4.05), **GD)
        if i % 2 == 0:
            with moved(m, rz(i * PI / 4)): paw(m, .62, (0, -8.6, 1.95), h=.16, **GD)
    m.lathe([(2.5, 1.2), (2.5, 2.2), (1.5, 2.9), (1.15, 4.0), (1.6, 4.8)], n=12, smooth=False, **CS); m.lathe([(1.5, 4.7), (3.6, 5.1), (5.1, 5.9), (5.4, 6.4), (5.2, 6.75), (4.75, 6.6), (4.4, 6.1), (0, 6.0)], n=16, **CL); m.lathe([(5.36, 6.12), (5.62, 6.3), (5.62, 6.55), (5.3, 6.72)], n=16, smooth=False, **GD)
    m.lathe([(1.5, 6.0), (1.0, 6.7), (.95, 7.4), (2.0, 7.9), (2.95, 8.4), (3.05, 8.8), (2.75, 8.95), (2.4, 8.6), (0, 8.5)], n=12, **CS); m.lathe([(2.95, 8.42), (3.22, 8.56), (3.22, 8.76), (2.95, 8.9)], n=12, smooth=False, **GD); m.lathe([(1.5, 8.4), (1.5, 9.0), (1.3, 9.2), (0, 9.2)], n=12, smooth=False, **CL)
    sitcat(m, mat((0, 0, 9.12), (0, 0, 0), .84), GD, collar="pink"); m.on("Water", transparency=.15, ao=False); disc(m, (4.6, 6.8, 7.85), 2.75, ("water", "water", "water_hi", "foam"), 24); disc(m, (3.4, 4.72), 6.42, ("water", "water_hi", "foam"), 16); disc(m, (1.9, 2.62), 8.72, ("water", "water_hi", "foam"), 12)
    for i in range(8): jet(m, i * PI / 4, ((4.9, 6.5, .5, .08), (5.55, 6.86, .55, .12), (6.0, 6.3, .5, .15), (6.35, 4.8, .46, .16), (6.5, 2.76, .7, .28)))
    for i in range(6): jet(m, i * PI / 3 + PI / 6, ((2.6, 8.78, .32, .06), (3.1, 9.05, .36, .1), (3.45, 8.5, .32, .11), (3.65, 6.43, .5, .2)))
    for i in range(8): disc(m, (.9,), 2.84, ("white", "foam"), 7, (6.5 * math.cos(i * PI / 4), 6.5 * math.sin(i * PI / 4)))
    return cull(m)
def royalpavilion():
    m = Model("RoyalPavilion", 65); octo(m, [(8, -.5), (8, .5), (7.8, .7), (6, .7)], tag=.5, ch=.5, **CL); octo(m, [(7.1, .6), (7.1, 1.2), (6.9, 1.4)], tag=.5, ch=.45, **CS); lid(m, 6.95, 1.38, col="castle", hi="castle_hi", lo="castle"); C1, C2 = [arcpts(r, 0, 2 * PI, 24)[:-1] for r in (5.0, 4.5)]; strip(m, C1, C2, .10, (0, 0, 1.36), (0, 0, 0), bevel=.03, closed=True, **flat_("royal_hi"))
    m.lathe([(0, 0), (2.0, 0), (2.35, .35), (2.3, .75), (1.9, 1.0), (1.5, .85), (0, .8)], (0, 0, 1.35), n=16, **PI_); m.ball((1.55, 1.55, .4), (0, 0, 2.2), sub=2, **CREAM)
    for i in range(8):
        with moved(m, rz(i * PI / 4 + PI / 8) @ Matrix.Translation((0, -6.3, 0))): cube(m, (1.45, 1.45, 1.0), (0, 0, 1.2), b=.2, **CL); m.lathe([(.58, 2.1), (.56, 3.4), (.52, 6.2), (.48, 8.8), (.46, 10.0)], n=8, smooth=False, **CS); m.lathe([(.44, 9.5), (.62, 9.7), (.62, 9.95), (.46, 10.1)], n=8, smooth=False, **GD); cube(m, (1.4, 1.4, .8), (0, 0, 10.1), b=.02, **CL)
    octo(m, [(5.1, 10.8), (6.75, 10.8), (6.75, 11.9), (6.95, 12.2)], tag=.5, ch=.45, **CS); octo(m, [(5.1, 12.0), (5.1, 10.8)], tag=0, ch=.4, **CS); octo(m, [(6.7, 11.15), (6.92, 11.25), (6.92, 11.55), (6.7, 11.65)], tag=9, ch=.45, **GD); m.lathe([(6.6, 12.3), (0, 12.25)][::1], n=8, smooth=False, **CL)
    R = [(8.0, 12.6), (6.75, 14.1), (4.9, 15.5), (2.7, 16.5), (.5, 17.1)]; tilecone(m, R, (18, 14, 11, 7), lift=.36); finial(m, 0, 0, 17.1, .85); ears(m, 4.7, -.3, 14.6, 3.0, 3.3, 1.7, .36); return cull(m)
def catthrone():
    m = Model("CatThrone", 66)
    for r, z, K in ((13, -.5, CL), (10.9, .8, CS), (8.8, 1.7, CL)): h = 1.4 if z < 0 else .9; m.lathe([(r, z), (r, z + h - .22), (r - .22, z + h), (0 if r < 9 else r - 2.5, z + h)], n=20, smooth=False, **K)
    m.lathe([(10.85, 1.12), (10.99, 1.18), (10.99, 1.42), (10.85, 1.5)], n=20, smooth=False, **GD)
    pr = [(-13.12, -.3), (-13.12, .92), (-12.9, 1.02), (-11.1, 1.02), (-11.1, 1.62), (-10.86, 1.82), (-8.92, 1.82), (-8.92, 2.52), (-8.76, 2.72), (-3, 2.72)]; extr(m, [-2.35, 2.35], pr, tag=.4, **RY)
    for s in (-1, 1): extr(m, sorted((s * 2.3, s * 2.85)), [(a - .05, b + .05) for a, b in pr], cap=False, tag=.4, **GD); bm = bmesh.new(); q = [(a - .05, b + .05) for a, b in pr] + [(-3, 2.5), (-8.5, 2.0), (-8.5, 1.5), (-10.6, 1.5), (-10.6, .6), (-12.6, .6), (-12.6, -.3)]; f = bm.faces.new([bm.verts.new((s * 2.85, a, b)) for a, b in q]); f.normal_update(); (f.normal.x * s < 0) and f.normal_flip(); bmesh.ops.triangulate(bm, faces=[f]); m.add(bm, **GD)
    # the seat
    m.box((9.0, 7.4, 1.0), (0, .4, 2.45), bevel=.22, **GD); m.box((8.2, 6.6, 2.2), (0, .4, 3.3), bevel=0, **CS); m.box((8.8, 7.1, .6), (0, .4, 5.3), bevel=.2, **GD); m.box((6.3, 6.2, 1.3), (0, .1, 5.75), bevel=.5, **PI_); paw(m, .95, (0, -2.9, 4.4), h=.2, **GD)
    for s in (-1, 1):
        m.box((1.35, 5.8, 2.6), (s * 3.75, .4, 5.7), bevel=.28, **CS); m.tube([(s * 3.75, 3.0, 8.5), (s * 3.75, -2.6, 8.5)], .92, 8, **GD); m.ball((1.05, .8, .98), (s * 3.75, -2.75, 8.5), sub=2, **GD)      # arms ending in paws
        for d in (-.5, 0, .5): m.ball((.30, .3, .38), (s * 3.75 + d, -3.42 + .1 * abs(d), 8.3), sub=1, col="gold_hi", hi="cream", lo="gold")
    # the back is a cat's head: pink cushion inside a golden frame, finished behind as well
    O = mir([(0, 0), (4.3, 0), (4.55, 3.6), (4.95, 7.0), (5.05, 9.6), (4.45, 14.7), (3.75, 14.9), (1.7, 12.0), (0, 12.25)]); y0, y1 = 2.6, 4.4; sc = lambda q, dz=.5: [(a * q, dz + b * q) for a, b in O]; m.slab(O, y1 - y0, (0, y1, 4.4), FRONT, bevel=0, **CS); I = mir([(0, .8), (3.4, .8), (3.65, 3.7), (4.0, 7.0), (4.05, 9.6), (3.78, 12.6), (3.6, 12.65), (2.0, 10.85), (0, 11.1)])
    Q = [(a * 1.02, b + .15) for a, b in O]; strip(m, Q, I, .55, (0, y0 + .1, 4.4), bevel=.18, closed=True, **GD); strip(m, Q, I, .55, (0, y1 - .1, 4.4), BACK, bevel=.18, closed=True, **GD)
    for y, r in ((y0 + .05, FRONT), (y1 - .05, BACK)):
        m.slab(mir([(0, 1.0), (3.2, 1.0), (3.45, 3.7), (3.8, 7.0), (3.85, 9.5), (3.6, 12.2), (1.95, 10.65), (0, 10.9)]), .42, (0, y, 4.4), r, bevel=.12, **(PI_ if r is FRONT else dict(col="pink", hi="pink_hi", lo="pink_lo"))); paw(m, 1.9, (0, y + (-.36 if r is FRONT else .36), 11.9 if r is FRONT else 11.2), r, h=.24, **GD)
    gball(m, .7, (0, 3.5, 17.2), **PI_); m.lathe([(.75, 16.4), (.95, 16.6), (.8, 16.9), (.4, 16.95)], (0, 3.5, 0), n=8, smooth=False, **GD)
    for s in (-1, 1): cube(m, (4.2, 4.2, 1.06), (s * 8.7, -2.6, .8), b=.2, **CL); m.lathe([(1.95, 1.6), (1.95, 2.3), (1.7, 2.5), (1.7, 3.2), (1.95, 3.4), (1.8, 3.75), (0, 3.75)], (s * 8.7, -2.6, 0), n=10, smooth=False, **CS); sitcat(m, mat((s * 8.7, -2.6, 3.68), (0, 0, -s * .22), 1.02), GD, collar="royal")
    return cull(m)
# ---------------------------------------------------------------- Fishing Island
def barrel(m, at, s=1.0, seed=0, n=10):
    x, y, z = at; k = [(1.18, 0), (1.45, 1.15), (1.5, 1.9), (1.45, 2.65), (1.18, 3.8), (.98, 3.8), (.96, 3.55), (0, 3.55)]; m.lathe([(a * s, b * s) for a, b in (k if n > 8 else k[:2] + k[3:])], at, (0, 0, seed), n, smooth=False, **WOOD)
    for h, r in ((.62, 1.33), (2.78, 1.445)): e = [(r, h), (r + .11, h + .08), (r + .11, h + .36), (r - .15, h + .46)]; m.lathe([(a * s, b * s) for a, b in e], at, (0, 0, seed), n, smooth=False, **IRON)
def barrel_(): m = Model("Barrel", 70); barrel(m, (0, 0, -.02)); m.tube([(0, 0, 3.4), (0, 0, 3.72)], .17, 6, **DKW); return cull(m)
def fishtail(m, at, rot, s, K):
    """the back half of a toy fish, tail up"""
    with moved(m, mat(at, rot, s)):
        m.lathe([(.55, -.6), (.52, 0), (.34, .7), (.17, 1.15)], n=7, sy=.55, **K); o = [(-.12, 0), (.12, 0), (.62, .55), (.72, 1.05), (.35, 1.0), (0, .72), (-.35, 1.0), (-.72, 1.05), (-.62, .55)]
        for r in (FRONT, BACK): fblock(m, o, .12, (0, 0, 1.0), r, b=.06, **K)
def fishcrate(m=None, at=(0, 0, 0)):
    m = m or Model("FishCrate", 71); x, y, z = at; w, d, h = 4.0, 3.0, 1.7
    with moved(m, mat(at)):
        m.box((w - .4, d - .4, h * .75), (0, 0, .02), bevel=0, **DKW)
        for q in (0, 1):
            zz = .08 + q * .84
            for s in (-1, 1): cube(m, (w, .28, .72), (0, s * (d / 2 - .14), zz), b=.08, **WOOD); cube(m, (.28, d - .6, .69), (s * (w / 2 - .16), 0, zz), b=.08, **WOOD)
        for a in (-1, 1):
            for b in (-1, 1): cube(m, (.5, .58, 1.85), (a * (w / 2 - .42), b * (d / 2 - .02), -.05), b=.08, **DKW)
        m.ball((1.62, 1.12, .55), (0, 0, 1.25), sub=2, col="water_hi", hi="white", lo="blue")
        for i, (a, b, rx, ry, k) in enumerate(((-1.0, .2, .1, -.45, "blue"), (-.1, -.25, .25, .05, "blossom"), (.85, .25, -.1, .42, "blue"), (.35, .55, -.35, .1, "lilac"))): fishtail(m, (a, b, 1.2), (rx, ry, i * .5 - .6), .82, K3(k, col=mix(P[k], P[k + "_lo"], .15)))
    return m
def coveshop():
    m = Model("CoveShop", 72); W, D, H = 12.0, 9.0, 10.6; zr = 18.4; WALL = dict(col="FFEDD6", hi="FFF8EC", lo="F6D9BE"); ox0, ox1, oz0, oz1 = -9.6, 3.4, 3.4, 8.7
    def boards(xs, z0, z1, n):
        """lapped planks: each board leans out at its foot"""
        pr = []; h = (z1 - z0) / n
        for i in range(n): pr += [(-.20, z0 + i * h), (-.02, z0 + (i + 1) * h)]
        extr(m, xs, pr, tag=.3, edge=-.25, **WALL)
    nb = 6; bh = H / nb
    with moved(m, side(0, 0, -D)): boards([-W, ox0], 0, H, nb); boards([ox1, W], 0, H, nb); boards([ox0, (ox0 + ox1) / 2, ox1], 0, 3.4, 2); boards([ox0, (ox0 + ox1) / 2, ox1], 8.7, H, 1)
    with moved(m, side(PI, 0, D)): boards([-W, -4, 4, W], 0, H, nb)
    for s in (-1, 1):
        with moved(m, side(s * PI / 2, s * W, 0)): boards([-D, 0, D], 0, H, nb)
    # gables
    for a, y in ((0, -D), (PI, D)):
        with moved(m, side(a, 0, y)):
            n = 3; h = (zr - .5 - H) / n; X = lambda z: 14.0 * (zr - .35 - z) / (zr - 9.7)
            for i in range(n):
                z0, z1 = H + i * h, H + (i + 1) * h; bm = bmesh.new(); a0, a1, b0, b1, c0, c1 = [bm.verts.new(q) for q in ((-X(z0), -.20, z0), (X(z0), -.20, z0), (-X(z1), -.02, z1), (X(z1), -.02, z1), (-X(z0), .0, z0), (X(z0), .0, z0))]; bm.faces.new([a0, a1, b1, b0]); bm.faces.new([c0, c1, a1, a0]); m.add(bm, **WALL)
    m.box((2 * W + 1.0, 2 * D + 1.0, .9), (0, 0, -.35), bevel=.18, **DKW)
    for a in (-1, 1):
        for b in (-1, 1): m.box((1.3, 1.3, H - .5), (a * (W - .15), b * (D - .15), .1), bevel=.18, wob=.03, **PI_)
    # the counter: a warm dark room behind the opening
    y0 = -D + .1; y1 = y0 + 3.6; N = dict(col="niche", hi="niche_hi", lo="niche_lo"); cx = (ox0 + ox1) / 2
    for q, C in (([(ox0, y1, oz0), (ox1, y1, oz0), (ox1, y1, oz1), (ox0, y1, oz1)], (1.0, 1.0, .72, .72)), ([(ox0, y0, oz0), (ox1, y0, oz0), (ox1, y1, oz0), (ox0, y1, oz0)], (.9,) * 4), ([(ox0, y0, oz1), (ox0, y1, oz1), (ox1, y1, oz1), (ox1, y0, oz1)], (.6,) * 4), ([(ox0, y0, oz0), (ox0, y1, oz0), (ox0, y1, oz1), (ox0, y0, oz1)], (.8, .8, .6, .6)), ([(ox1, y0, oz0), (ox1, y0, oz1), (ox1, y1, oz1), (ox1, y1, oz0)], (.8, .6, .6, .8))): raw(m, q, [[0, 1, 2, 3]], [P["niche_hi"] * v for v in C])
    m.flags["Main"].pop("two", None)
    for z in (5.15, 6.95): m.box((12.6, 1.3, .3), (cx, y1 - .6, z), bevel=.06, **WOOD)
    m.on("Main"); J = ("pink", "blue", "gold", "lilac", "pink", "cream", "blue")
    for i in range(6): x = ox0 + 1.4 + i * 2.05; K = CREAM if J[i] == "cream" else K3(J[i]); (m.lathe([(.5, 0), (.5, .8), (.32, 1.0), (.34, 1.25)], (x, y1 - .75, 5.42), n=6, smooth=False, **K) if i % 2 else cube(m, (1.05, .7, .85), (x, y1 - .75, 5.42), b=.1, bot=False, **K))
    for i in range(5): x = ox0 + 1.9 + i * 2.35; K = K3(("blue", "pink", "lilac", "gold", "pink")[i]); (cube(m, (1.2, .7, .75), (x, y1 - .75, 7.22), b=.1, bot=False, **K) if i % 2 == 0 else m.ball(.5, (x, y1 - .75, 7.7), sub=1, **K))
    F = dict(col="wood", hi="wood_hi", lo="wood_lo"); m.box((ox1 - ox0 + 1.6, 2.6, .55), (cx, -D - .75, oz0 - .3), bevel=.16, **F)
    for x in (ox0 - .05, ox1 + .05): m.box((.8, .7, oz1 - oz0 + 1.2), (x, -D - .15, oz0 - .1), bevel=.12, **PI_)
    m.box((ox1 - ox0 + 1.5, .75, .8), (cx, -D - .17, oz1 - .1), bevel=.12, **PI_)
    for x in (ox0 + 1.6, ox1 - 1.6): m.tube([(x, -D - .15, 1.6), (x, -D - 1.6, 3.15)], .2, 5, smooth=False, **WOOD)
    awning(m, cx, -D - .32, 11.3, 14.6, out=3.4, h=2.1, n=7); m.tube([(cx, -D + 1.2, oz1 - .02), (cx, -D + 1.2, oz1 - .5)], .07, 4, **IRON); m.on("Glow", material="Neon", ao=False); m.ball((.42, .42, .5), (cx, -D + 1.2, oz1 - .95), sub=1, col="glow", hi="FFF6D2", lo="FFD98A"); m.on("Main")
    # bait bucket and a bell on the counter
    m.lathe([(.5, 0), (.62, .85), (.52, .85), (.45, .6), (0, .6)], (1.9, -D - 1.1, oz0 + .22), n=8, smooth=False, **SKY); m.lathe([(.5, 0), (.42, .28), (.2, .42), (0, .5)], (-7.9, -D - 1.2, oz0 + .22), n=8, **GD)
    # the door on the right
    dx = 7.6; A = archline(5.0, .2, 6.6, 7, 1.7); B = archline(3.9, .2, 6.6, 7, 1.2); strip(m, [(a + dx, b) for a, b in A], [(a + dx, b) for a, b in B], .62, (0, -D + .1, 0), bevel=.13, **CREAM); m.slab([(a + dx, b) for a, b in archline(4.1, .2, 6.6, 7, 1.3)], .34, (0, -D + .05, 0), FRONT, bevel=0, **SKY)
    for x in (-.65, .65): m.box((.13, .1, 7.4), (dx + x, -D - .30, .4), bevel=0, col="blue_lo")
    m.on("Glow", material="Neon", ao=False); m.cyl(.72, .16, (dx, -D - .28, 5.7), FRONT, n=10, bevel=0, col="FFE9AE", hi="FFF5CF", lo="FFD28C"); m.on("Main"); torus(m, .78, .15, mat((dx, -D - .38, 5.7), FRONT), (CREAM,), 10, 4); m.ball(.24, (dx + 1.35, -D - .5, 3.6), sub=1, **GD); m.box((5.4, 1.7, .45), (dx, -D - 1.1, -.12), bevel=.12, **WOOD)
    # roof: tiles, bargeboards, ridge, ears
    xe, ze, yo = 14.0, 9.7, 10.9; ang = math.atan2(zr - ze, xe); RP = dict(col=RT["col"], hi=RT["hi"], lo=RT["lo"])
    for s in (-1, 1):
        o = [(-yo, ze - .55), (-yo, ze - .05)]; bm = bmesh.new(); q = [(s * xe, ze - .5), (s * xe, ze - .02), (0, zr - .02), (0, zr - .75)]; R = [[bm.verts.new((x, y, z)) for x, z in q] for y in (-yo, yo)]
        for i in range(4): bm.faces.new([R[0][i], R[0][(i + 1) % 4], R[1][(i + 1) % 4], R[1][i]])
        bm.faces.new(R[0]); bm.faces.new(R[1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, col=mix(P["pink_lo"], P["lilac_lo"], .3), hi="pink_lo", lo="pink_lo")
        with moved(m, side(s * PI / 2, s * xe, 0)): tiles(m, 2 * yo - 1.1, ze, zr, xe, rows=5, tw=3.5)
        for y in (-yo, yo):
            L = [(s * xe * t, ze + (zr - ze) * (1 - t)) for t in (1.0, .5, 0)]; f = 1 if y < 0 else -1; strip(m, [(a, b + .62) for a, b in L], [(a, b - .85) for a, b in L], .85, (0, y + .42, 0), bevel=.16, back=True, **CREAM)
        ear(m, (s * 7.7, -yo + .35, ze + (zr - ze) * (1 - 7.7 / xe) - .1), 4.0, 4.4, 1.9, (0, s * .42, 0), inner="pink_hi", **PI_)
    m.tube([(0, -yo - .5, zr + .35), (0, yo + .5, zr + .35)], .62, 7, **PI_); [gball(m, .78, (0, s * (yo + .5), zr + .35), **CREAM) for s in (-1, 1)]
    # sign board with a fish bone, hung on the gable
    sz, sy = 14.2, -yo - .32; block(m, [(-5.3, -1.75), (5.3, -1.75), (5.75, 0), (5.3, 1.75), (-5.3, 1.75), (-5.75, 0)], .7, (0, sy, sz), FRONT, bevel=.18, **WOOD); strip(m, [(-5.6, -2.05), (5.6, -2.05), (6.15, 0), (5.6, 2.05), (-5.6, 2.05), (-6.15, 0)], [(-5.1, -1.55), (5.1, -1.55), (5.5, 0), (5.1, 1.55), (-5.1, 1.55), (-5.5, 0)], .95, (0, sy, sz), bevel=.14, closed=True, **PI_); y = sy - .68; B_ = dict(col="cream", hi="white", lo="cream_lo")
    for x in (-3.6, 3.6): m.box((.6, 2.4, .6), (x, -D - 1.1, sz - 1.5), bevel=.1, **WOOD)      # brackets to the wall
    m.tube([(-1.9, y - .1, sz), (3.3, y - .1, sz)], .22, 5, **B_)
    for i, h in enumerate((1.15, 1.1, .92, .7)): x = -.95 + i * 1.05; m.tube([(x + .28, y - .1, sz - h), (x, y - .12, sz), (x + .28, y - .1, sz + h)], [.15, .21, .15], 5, **B_)
    block(m, [(-4.3, .1), (-3.9, -.75), (-2.9, -1.2), (-1.9, -.95), (-1.75, 0), (-1.9, .95), (-2.9, 1.2), (-3.9, .8)], .3, (0, y + .1, sz), FRONT, bevel=.1, **B_); m.ball((.24, .14, .24), (-3.1, y - .2, sz + .3), sub=1, **flat_("cocoa")); block(m, [(3.1, -.15), (4.5, -1.1), (4.2, 0), (4.5, 1.1), (3.1, .15)], .3, (0, y + .1, sz), FRONT, bevel=.09, **B_)
    # windows: sides and back, life ring, net
    for s in (-1, 1):
        with moved(m, side(s * PI / 2, s * W, 0)): x = 4.2 * s; window(m, x, -.08, 3.5, 3.8, 5.2, d=.6, t=.55, frame="cream", sill="pink"); flowerbox(m, x, -.2, 2.7, 4.2)
    with moved(m, side(PI, 0, D)):
        for x in (-6.2, 6.2): window(m, x, -.08, 3.7, 3.8, 5.2, d=.6, t=.55, frame="cream", sill="pink")
        strip(m, archline(4.8, .2, 5.4, 7), archline(3.7, .2, 5.4, 7), .62, (0, .1, 0), bevel=.13, **CREAM); m.slab(archline(3.9, .2, 5.4, 7), .34, (0, .05, 0), FRONT, bevel=0, **SKY); [m.box((.13, .1, 6.6), (x, -.30, .4), bevel=0, col="blue_lo") for x in (-.62, .62)]; m.ball(.24, (1.3, -.5, 3.4), sub=1, **GD); m.box((5.2, 1.6, .45), (0, -1.1, -.12), bevel=.12, **WOOD); paw(m, 1.5, (0, -.12, 13.4), h=.2, **PI_)
    torus(m, 1.35, .42, mat((-W - .5, -2.9, 6.2), (PI / 2, 0, -PI / 2)), (CREAM, PI_) * 4, 16, 5); m.tube([(-W - .1, -2.9, 7.9), (-W - .5, -2.9, 7.9)], .12, 5, **IRON); m.tube([(-W - .4, -2.9, 7.92), (-W - .42, -2.9, 7.45)], .1, 4, **WOOD)
    with moved(m, side(PI / 2, W, -3.9)):      # the net hangs from two pegs on the right wall
        N_ = dict(col="path_lo", hi="path", lo="wood"); f = lambda u, v: (u * (2.7 + .5 * v) + .0, -.42 - .35 * v * (1 - u * u), 8.6 - 1.1 * (1 - u * u) - v * 5.0)
        with moved(m, Matrix.Translation((0, 0, 0))):
            for u in (-1, -.5, 0, .5, 1): m.tube([f(u, v) for v in (0, .33, .67, 1)], .09, 3, smooth=False, **N_)
            for v in (.0, .25, .5, .75, 1): m.tube([f(u, v) for u in (-1, -.5, 0, .5, 1)], .09 if v else .13, 3, smooth=False, **N_)
            for u in (-1, 0, 1): a = f(u, 1); m.ball(.36, a, sub=1, **(PI_ if u else CREAM))
            for u in (-1, 1): m.tube([(u * 2.7, .1, 8.62), (u * 2.7, -.6, 8.72)], .15, 5, **DKW)
    barrel(m, (13.9, 6.2, -.02), .92, .3, 8); barrel(m, (-14.0, -4.6, -.02), .92, .5, 8); m.box((2.6, 2.6, 2.4), (-13.9, -1.4, 0), (0, 0, .12), bevel=.12, **WOOD)
    m.lathe([(.9, 0), (1.05, .12), (.95, .3), (1.0, .45), (.8, .6), (.35, .5), (0, .45)], (-13.9, -1.4, 2.36), n=10, **{**K3("path"), "lo": "wood"}); return cull(m)
def lighthouse():
    m = Model("Lighthouse", 73); R = Rocks("r", 73)
    for at, s, yaw, sd in (((0, .3, -.8), (13.0, 11.4, 3.2), .1, 31), ((-4.6, -3.0, -.8), (5.0, 4.4, 2.6), .5, 34), ((4.9, -2.6, -.8), (4.4, 4.2, 3.0), -.4, 36), ((4.0, 4.0, -.8), (5.6, 4.6, 2.5), .8, 38)): R.block(at, s, yaw, 7, sd, .84, tone=.25, bevel=.11, free=True)
    rocky(m, R)
    Z = [2.0, 7.4, 12.8, 18.2, 23.6, 28.4]; r = lambda z: 4.7 - (z - 2) * .052
    for i, (a, b) in enumerate(zip(Z, Z[1:])): K = dict(col=mix(P["cream"], P["cream_lo"], .25), hi="white", lo="cream_lo") if i % 2 == 0 else PI_; m.lathe([(r(a), a), (r(a + .55), a + .55), (r(b - .55), b - .55), (r(b), b)] if i % 2 == 0 else [(r(a) - .1, a - .12), (r(a) + .12, a), (r(b) + .12, b), (r(b) - .1, b + .12)], n=16, **K)
    m.lathe([(5.4, 1.6), (5.4, 2.6), (5.1, 2.9), (4.5, 2.9)], n=16, smooth=False, **CL); m.lathe([(3.2, 27.4), (4.7, 28.5), (4.9, 28.7), (4.9, 29.1), (4.7, 29.3), (0, 29.3)], n=16, smooth=False, **CREAM); n = 8      # gallery with railing
    for i in range(n): a = 2 * PI * i / n + PI / 8; m.tube([(4.45 * math.cos(a), 4.45 * math.sin(a), 29.1), (4.45 * math.cos(a), 4.45 * math.sin(a), 31.0)], .16, 5, smooth=False, **PI_)
    torus(m, 4.45, .2, mat((0, 0, 31.05)), (PI_,), 16, 5); m.lathe([(2.9, 29.2), (2.9, 30.2), (2.5, 30.4)], n=8, smooth=False, **CL)
    for i in range(8): a = 2 * PI * i / 8 ; m.tube([(2.45 * math.cos(a), 2.45 * math.sin(a), 30.3), (2.45 * math.cos(a), 2.45 * math.sin(a), 33.6)], .16, 4, smooth=False, **CREAM)
    m.on("Glow", material="Neon", ao=False); m.lathe([(2.25, 30.3), (2.25, 33.5)], n=8, smooth=False, col="glow", hi="FFF6D2", lo="FFD98A"); m.on("Main")
    tilecone(m, [(3.7, 33.9), (2.7, 35.6), (1.5, 37.2), (.25, 38.4)], (12, 9, 6), lift=.3); finial(m, 0, 0, 38.3, .62); ears(m, 2.35, -.1, 35.0, 1.9, 2.2, 1.2, .36); m.lathe([(2.3, 33.3), (3.0, 33.4), (3.0, 33.7)], n=8, smooth=False, **CREAM)
    with moved(m, Matrix.Translation((0, -r(4) - .18, 2.1))):      # door and steps
        strip(m, archline(4.1, .1, 4.0, 7), archline(3.0, .1, 4.0, 7), 1.1, (0, .75, 0), bevel=.16, **CL); m.slab(archline(3.2, .1, 4.0, 7), .5, (0, .45, 0), FRONT, bevel=0, **SKY); [m.box((.12, .1, 5.2), (x, -.1, .2), bevel=0, col="blue_lo") for x in (-.5, .5)]; m.ball(.2, (1.05, -.2, 2.4), sub=1, **GD)
        for i in range(3): m.box((4.6 - .2 * i, 1.7, .75 + .05 * i), (0, -2.5 + 1.1 * i, -1.71 + .62 * i), bevel=.14, **CL)
    for a, z in ((0, 13.8), (PI, 8.5), (PI, 19.2), (PI / 2, 19.2), (-PI / 2, 8.5)):
        with moved(m, rz(a) @ Matrix.Translation((0, -r(z + 1.5) + .02, z)) @ Matrix.Rotation(-.05, 4, "X")): window(m, 0, -.05, 0, 2.4, 3.6, d=.5, deep=.5, t=.45, sill="gold")
    return cull(m)
def palmbeach():
    m = Model("PalmBeach", 74); path = [V(p) for p in ((-3.0, 0, -.5), (-2.7, 0, 2.4), (-1.7, 0, 5.6), (-.2, 0, 8.8), (1.6, 0, 11.8), (3.0, 0, 14.0))]; N = 9; q = []
    for i in range(N + 1): t = i / N * 4.999; j = int(t); f = t - j; q.append(path[j].lerp(path[j + 1], f))
    for i in range(N): a, b = q[i], q[i + 1]; d = (b - a); R = d.to_track_quat("Z", "Y").to_euler(); u = 1.12 * (1 - .058 * i); m.lathe([(u * .80, -.1), (u * 1.08, d.length * .80), (u * .82, d.length + .04)], a, tuple(R), 8, smooth=False, **{**BARK_, "col": P["bark_hi"] * m.rng.uniform(.95, 1.04)})
    for i in range(5): a = 2 * PI * i / 5 + .4; m.tube([(-2.95 + .5 * math.cos(a), .5 * math.sin(a), .9), (-2.95 + 1.2 * math.cos(a), 1.2 * math.sin(a), .25), (-2.95 + 1.9 * math.cos(a), 1.9 * math.sin(a), -.35)], [.4, .36, .14], 5, **BARK_)
    T = q[-1]; 
    for a in (-1.9, -.5, 2.2): m.ball(.62, T + V((.85 * math.cos(a), .85 * math.sin(a), -.75)), sub=2, **{**BARK_, "hi": "wood_hi"})
    m.ball((.8, .8, .7), T, sub=1, **BARK_); m.on("Leaves"); C = ("palm_lo", "palm", "palm_hi")
    for lay, (n, ln, up, drop, ph) in enumerate(((7, 7.4, .28, 4.6, .15), (6, 6.0, .75, 2.3, .55))):
        for i in range(n):
            a = 2 * PI * i / n + ph + m.rng.uniform(-.1, .1); u = V((math.cos(a), math.sin(a), 0)); w = V((-u.y, u.x, 0)); L = ln * m.rng.uniform(.92, 1.06) * (.93 if u.x > .3 else 1); K = 6; mid = [T + V((0, 0, .35)) + u * L * (t - .10 * t * t) + V((0, 0, L * up * t * 1.6 - drop * t ** 2 * 1.25)) for t in np.linspace(0, 1, K + 1)]; vs, cs, fs = [], [], []
            for j, p in enumerate(mid): vs.append(p); cs.append(mix(P["palm"], P["palm_hi"], .35 + .5 * j / K))
            for s in (-1, 1):
                for j in range(K):      # feathers: every piece ends in a tip that points outward and down
                    t = (j + .5) / K; wd = 1.55 * math.sin(PI * min(1, .22 + t * .80)) ** .8 * (.9 + .1 * lay); p, e = mid[j], mid[j + 1]; tip = e + (e - p) * .35 + w * s * wd - V((0, 0, wd * .48)); fold = p + (e - p) * .10 + w * s * wd * .62 - V((0, 0, wd * .20)); b = len(vs); vs += [fold, tip]; k = .20 + .5 * t + .12 * lay + m.rng.uniform(-.08, .08); cs += [mix(P["palm_lo"], P["palm"], min(1, k * 1.5)), mix(P["palm"], P["palm_hi"], k)]; fs += [[j, b, b + 1], [j, b + 1, j + 1]] if s > 0 else [[j, b + 1, b], [j, j + 1, b + 1]]
            raw(m, vs, fs, cs)
    return cull(m)
BARK_ = dict(col="bark_hi", hi=mix(P["bark_hi"], P["wood_hi"], .5), lo="bark")
def umbrella():
    m = Model("BeachUmbrella", 75); tilt = Matrix.Translation((0, 0, 3)) @ Matrix.Rotation(.10, 4, "Y") @ Matrix.Rotation(.08, 4, "X") @ Matrix.Translation((0, 0, -3)); m.lathe([(1.0, -.1), (.8, .22), (.35, .42), (.2, .45)], n=10, col="sand", hi="sand_hi", lo="sand_lo")
    with moved(m, tilt):
        m.tube([(0, 0, -.6), (0, 0, 7.3)], .17, 7, **WOOD); n = 8; R = [(.0, 7.55), (1.5, 7.15), (2.8, 6.3), (3.45, 5.35)]; hem = 4.95
        for i in range(n):
            K = PI_ if i % 2 == 0 else CREAM; a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n; am = (a0 + a1) / 2; bm = bmesh.new(); p = lambda r, z, a: (r * math.cos(a), r * math.sin(a), z)
            for dz, sg in ((0, 1), (-.14, -1)):
                T = bm.verts.new((0, 0, R[0][1] + dz)); G = [[bm.verts.new(p(r - (.02 if sg < 0 else 0), z + dz, a)) for a in (a0, am, a1)] for r, z in R[1:]]; H = [bm.verts.new(p(3.5 - (.1 if sg < 0 else 0), z + (0 if sg > 0 else .0), a)) for z, a in ((hem + .22, a0 + .10), (hem - .12, am), (hem + .22, a1 - .10))]; G.append(H); F = [[T, G[0][0], G[0][1]], [T, G[0][1], G[0][2]]] + [[A[j], B[j], B[j + 1], A[j + 1]] for A, B in zip(G, G[1:]) for j in (0, 1)]; [bm.faces.new(f if sg > 0 else f[::-1]) for f in F]
            m.add(bm, **K)
        m.ball(.32, (0, 0, 7.72), sub=2, **GD)
        for s in (-1, 1): ear(m, (s * 1.55, 0, 6.85), 1.15, 1.25, .75, (0, s * .42, 0), inner="cream", **PI_)
        for i in range(4): a = i * PI / 2 + PI / 8; m.tube([(0, 0, 5.2), (1.6 * math.cos(a), 1.6 * math.sin(a), 6.86)], .06, 3, **WOOD)
    return m
def beachchair():
    m = Model("BeachChair", 76); f = lambda s: s * 1.72
    for s in (-1, 1):
        x = f(s); m.tube([(x, -1.75, 1.75), (x, 1.55, -.12)], .19, 5, smooth=False, **WOOD); m.tube([(x * .86, -1.35, -.12), (x * .86, 1.75, 3.35)], .19, 5, smooth=False, **WOOD); m.box((.55, 2.5, .22), (x * 1.02, -.35, 2.1), bevel=.08, **WOOD); m.tube([(x, -1.2, 1.4), (x, -1.2, 2.15)], .15, 5, smooth=False, **WOOD); m.tube([(x * .95, .68, 2.1), (x * .95, .75, 2.4)], .15, 5, smooth=False, **WOOD)
    for y, z, w in ((-1.72, 1.74, 1.95), (1.72, 3.32, 1.75)): m.tube([(-w, y, z), (w, y, z)], .2, 6, **WOOD)
    for y, z in ((-1.2, .05), (1.45, -.0)): m.tube([(-1.7, y, z), (1.7, y, z)], .13, 5, smooth=False, **WOOD)
    top = [(-1.80, 1.72), (-1.70, 1.80), (-1.3, 1.62), (-.6, 1.05), (.05, .95), (.6, 1.35), (1.15, 2.3), (1.6, 3.28), (1.72, 3.38)]; bot = [(1.78, 3.28), (1.62, 2.95), (1.25, 2.2), (.72, 1.2), (.1, .80), (-.65, .90), (-1.35, 1.45)]; n = 5; w = 2.84 / n
    for i in range(n): x = -1.42 + w * i; extr(m, [x, x + w], top + bot, cap=i in (0, n - 1), close=True, tag=0, **(PI_ if i % 2 == 0 else CREAM))
    m.box((2.3, .5, .8), (0, 1.12, 2.62), (-.42, 0, 0), bevel=.2, **CREAM); return m
def driftlog():
    m = Model("DriftLog", 77); W_ = dict(col=mix(P["path_lo"], P["bark_hi"], .30), hi="path", lo=mix(P["bark"], P["lilac_lo"], .25)); m.tube([(-3.7, .15, .62), (-1.8, -.1, .72), (.4, .05, .68), (2.4, .1, .78), (3.6, -.1, .95)], [.78, .86, .80, .72, .52], 8, smooth=False, **W_)
    for x, z, r, s, a in ((-3.72, .62, .60, -1, .12), (3.62, .95, .38, 1, 0)): m.cyl(r, .14, (x - s * .04, .15 if s < 0 else -.1, z), (0, s * PI / 2, a), n=8, bevel=0, col=mix(P["path_lo"], P["path"], .4), hi="path", lo="path_lo"); m.cyl(r * .5, .2, (x - s * .04, .15 if s < 0 else -.1, z), (0, s * PI / 2, a), n=7, bevel=0, **flat_("bark_hi"))
    m.tube([(-1.0, .2, 1.1), (-1.3, .8, 1.8), (-1.25, 1.0, 2.35)], [.36, .27, .18], 6, smooth=False, **W_); m.tube([(1.5, -.2, 1.0), (1.9, -.9, 1.35), (2.4, -1.35, 1.3)], [.32, .24, .15], 6, smooth=False, **W_); m.tube([(2.5, .2, .9), (3.1, .8, .9), (3.8, 1.05, .5)], [.3, .22, .12], 5, smooth=False, **W_)
    m.lathe([(0, 0), (.9, 0), (1.0, .12), (.55, .3), (0, .34)], (-2.4, -.05, 1.42), n=8, sy=.7, col="leaf_teal", hi="leaf_teal_hi", lo="pine"); st = [((.62 if i % 2 == 0 else .27) * math.cos(i * PI / 5 + .3), (.62 if i % 2 == 0 else .27) * math.sin(i * PI / 5 + .3)) for i in range(10)]; m.slab(st, .2, (.35, -.45, 1.22), (.62, 0, 0), bevel=.06, **PI_); return cull(m)
def splitz(L, zs):
    """cuts every face at the heights zs, so that a painted waterline has something to hold on to"""
    for z in zs:
        F, C, S = [], [], []
        for f, cs, s in zip(L["f"], L["c"], L["s"]):
            h = [L["v"][i][2] - z for i in f]
            if min(h) > -1e-3 or max(h) < 1e-3: F.append(f); C.append(cs); S.append(s); continue
            up, dn = ([], []), ([], [])
            for i in range(len(f)):
                j = (i + 1) % len(f); t = up if h[i] >= 0 else dn; t[0].append(f[i]); t[1].append(cs[i])
                if (h[i] >= 0) != (h[j] >= 0):
                    k = h[i] / (h[i] - h[j]); L["v"].append(tuple(V(L["v"][f[i]]).lerp(V(L["v"][f[j]]), k))); n = len(L["v"]) - 1; q = mix(cs[i], cs[j], k)
                    for t in (up, dn): t[0].append(n); t[1].append(q)
            for t in (up, dn):
                if len(t[0]) > 2: F.append(t[0]); C.append(t[1]); S.append(s)
        L["f"], L["c"], L["s"] = F, C, S
def waterline(m, z=1.0):
    """wet, darker stone below z with a pale salt line above it"""
    L = m.L["Main"]; splitz(L, (z, z + .32)); wet, salt = mix(P["rock_lo"], P["blue_lo"], .35), mix(P["rock_hi"], P["foam"], .6)
    for f, cs in zip(L["f"], L["c"]):
        h = sum(L["v"][i][2] for i in f) / len(f)
        if h < z: cs[:] = [mix(x, wet, .62) for x in cs]
        elif h < z + .32: cs[:] = [mix(x, salt, .7) for x in cs]
    return m
MOSS = dict(col=mix(P["leaf_teal"], P["grass"], .55), hi="grass_hi", lo=mix(P["grass_lo"], P["pine"], .4))
def searock():
    M = Model("SeaRock", 78); m = Rocks("r", 78); m.block((-.6, .3, -.9), (7.8, 6.8, 6.4), .2, 8, 41, .60, (.2, .2), tone=.25, facets=1, bevel=.17, sq=2.2, chop=(2.6, .9, 1.3), free=True); m.block((2.9, -.9, -.9), (4.6, 4.2, 4.4), -.4, 7, 34, .70, tone=.4, facets=1, bevel=.13, sq=2.3, free=True); m.block((-3.4, -1.7, -.9), (3.4, 3.0, 2.8), .5, 6, 36, .72, tone=.3, facets=1, bevel=.13, sq=2.3, free=True)
    m.k = .42; m.terrace([(-.3 + 1.75 * math.cos(t), .4 + 1.5 * math.sin(t)) for t in np.linspace(0, 2 * PI, 9)[:-1]], 3, 5.75, closed=True, tongue=(1.5, 2.6), drop=(.2, 1.2), grid=0, reach=2, **MOSS); return waterline(rocky(M, m), .85)
def seastack():
    M = Model("SeaStack", 79); m = Rocks("r", 79); m.block((0, .3, -1), (13, 11.6, 11), .2, 8, 31, .84, tone=.1, facets=3, bevel=.10, sq=2.6); m.block((.3, .4, 6), (9.8, 8.8, 21), -.3, 7, 44, .88, tone=.15, facets=3, bevel=.10, sq=2.6); m.block((-5.4, -2.6, -1), (5.4, 5, 6.8), .4, 7, 34, .72, tone=.3, facets=1, bevel=.12, sq=2.4, free=True); m.block((5.2, -3.0, -1), (4.6, 4.2, 4.6), -.3, 6, 36, .72, tone=.4, facets=1, bevel=.12, sq=2.4, free=True); m.block((-2.4, -3.6, 4), (4.4, 3.6, 9.5), .2, 6, 38, .72, tone=.25, facets=1, bevel=.12, free=True)
    m.block((1.6, 4.0, -1), (6.4, 4.6, 9), .3, 7, 41, .72, tone=.2, facets=1, bevel=.12, sq=2.4, free=True); m.k = .8; m.terrace([(.35 + 4.3 * math.cos(t), .5 + 3.9 * math.sin(t)) for t in np.linspace(0, 2 * PI, 12)[:-1]], 8, 24.8, closed=True, tongue=(2.0, 3.6), drop=(.5, 3.0), grid=0, reach=3); m = waterline(rocky(M, m), 1.2)
    m.ball((1.5, 1.4, 1.15), (1.6, .9, 25.2), sub=2, **K3("leaf")); m.ball((1.0, .95, .8), (.2, 1.7, 25.0), sub=1, **K3("leaf")); return m
def rowboat():
    m = Model("RowBoat", 80); T = np.linspace(0, 1, 8); L_ = 11.0; hw = lambda t: 2.35 * (math.sin(PI * min(1, .02 + t * .80)) ** .62) * (1 if t < .62 else 1 - .25 * ((t - .62) / .38) ** 2); zg = lambda t: 1.95 + .95 * (1 - t) ** 3 * 1.0 + .25 * t ** 3; zk = lambda t: -.05 + 1.0 * max(0, 1 - t * 5) ** 2; Y = lambda t: -L_ / 2 + L_ * t      # bow at -Y
    def sec(t, i): w, g, k = max(hw(t) - i * 1.25, .05), zg(t), zk(t) + i * 1.5; h = zg(t) - k; return [(w, g), (w * .90, k + h * .52), (w * .58, k + h * .10), (0, k), (-w * .58, k + h * .10), (-w * .90, k + h * .52), (-w, g)]
    LO, UP, IN = SKY, CREAM, WOOD
    for i, d in ((0, 0), (1, .22)):
        S = [[V((x, Y(t) + (0 if not i else .2 * (1 - 2 * t)), z)) for x, z in sec(t, d)] for t in T]
        for grp, K in ((((0, 1), (5, 6)), UP if not i else IN), (((1, 2), (2, 3), (3, 4), (4, 5)), LO if not i else IN)):
            bm = bmesh.new(); vm = {}
            def v(a, b):
                if (a, b) not in vm: vm[a, b] = bm.verts.new(S[a][b])
                return vm[a, b]
            for a in range(len(T) - 1): [bm.faces.new([v(a, p), v(a + 1, p), v(a + 1, q), v(a, q)][::-1 if i == 0 else 1]) for p, q in grp]
            m.add(bm, smooth=i == 0, **K)
        for q, sg in ((S[-1], 1), (S[0], -1)): bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p) for p in q]); f.normal_update(); (f.normal.y * sg * (1 if not i else -1) < 0) and f.normal_flip(); bmesh.ops.triangulate(bm, faces=[f]); m.add(bm, **(UP if not i else IN))
    for s in (-1, 1): m.tube([(s * max(hw(t) - .08, .02), Y(t) + (.1 if t == 0 else 0), zg(t)) for t in T], .23, 6, **PI_)
    e = hw(1); m.tube([(-e, Y(1) - .05, zg(1)), (e, Y(1) - .05, zg(1))], .23, 6, **PI_); m.ball((.34, .4, .34), (0, Y(0) + .1, zg(0) + .05), sub=1, **GD); pawp(m, .62, (0, Y(1) + .0, 1.2), BACK, h=.12, n=8, **PI_)
    for t in (.36, .68): m.box((2 * hw(t) * .86, 1.05, .28), (0, Y(t), 1.22), bevel=.08, **WOOD)
    m.box((1.7, 5.0, .14), (0, Y(.55), .36), bevel=0, **DKW)
    for s in (-1, 1): m.tube([(s * .75, -2.4, 1.62), (s * .95, 3.0, 1.66)], .13, 5, **WOOD); m.box((.75, 1.8, .16), (s * 1.0, 3.7, 1.60), (0, 0, -s * .05), bevel=.06, **PI_)
    return m
def tikitorch():
    m = Model("TikiTorch", 81); m.lathe([(.26, -.6), (.24, 1.5), (.32, 1.6), (.24, 1.75), (.22, 3.3), (.30, 3.4), (.22, 3.55), (.21, 4.9)], n=7, smooth=False, **WOOD); m.lathe([(.22, 4.6), (.52, 5.0), (.70, 5.7), (.62, 5.85), (.5, 5.7), (0, 5.65)], n=8, smooth=False, **DKW)
    for z, r in ((5.02, .55), (5.45, .67)): m.lathe([(r - .03, z), (r + .08, z + .05), (r + .08, z + .2), (r - .0, z + .25)], n=8, smooth=False, **PI_)
    m.on("Glow", material="Neon", ao=False); m.lathe([(.30, 5.6), (.46, 5.95), (.36, 6.4), (.14, 6.85), (0, 7.05)], n=7, **K3("flame")); m.on("Main"); return m
# ---------------------------------------------------------------- signs for the whole map
def signpost(m, x, y, h, w, cap=True): m.box((w, w, h + .6), (x, y, -.6), bevel=.18, wob=.03, taper=.96, **WOOD); m.box((w + .5, w + .5, 1.3), (x, y, -.4), bevel=.2, **CL); m.box((w + .35, w + .35, .55), (x, y, h - .1), bevel=.18, col="wood_hi", hi="wood_hi", lo="wood")
def zonesign():
    m = Model("ZoneSignFrame", 82); z0, z1, X = 5.5, 14.0, 7.5; board(m, -X, X, z0, z1, -.35); [fblock(m, [(-1.53, 0), (1.53, 0), (1.53, z1 - z0 + .4), (-1.53, z1 - z0 + .4)], .4, (-6.14 + 3.07 * i, 0, z0 - .2), BACK, b=.08, **{**WOOD, "col": P["wood"] * m.rng.uniform(.95, 1.05)}) for i in range(5)]
    for s in (-1, 1): signpost(m, s * 9.15, .1, 14.9, 1.55); gball(m, .62, (s * 9.15, .1, 15.6), **PI_)
    o = lambda e, r: [(-X - e, z0 - e + r), (-X - e + r, z0 - e), (X + e - r, z0 - e), (X + e, z0 - e + r), (X + e, z1 + e - r), (X + e - r, z1 + e), (-X - e + r, z1 + e), (-X - e, z1 + e - r)]
    A, B = o(1.0, .7), [(-X, z0), (-X, z0), (X, z0), (X, z0), (X, z1), (X, z1), (-X, z1), (-X, z1)]; A, B = o(1.0, .001)[::2], [(-X, z0), (X, z0), (X, z1), (-X, z1)]
    strip(m, A, B, 1.05, (0, .32, 0), bevel=.2, closed=True, **PI_); strip(m, A, B, .5, (0, .32, 0), BACK, bevel=.16, closed=True, **PI_)
    for a in (-1, 1):
        for b in (z0 - .5, z1 + .5): m.ball((.34, .2, .34), (a * (X + .5), -.66, b), sub=1, **GD)
    ears(m, 5.0, .1, 14.55, 3.2, 2.7, 1.5, .16, "blossom_hi", **PI_)
    for z in (6.9, 11.6): m.box((15.2, .35, .9), (0, .5, z), bevel=.1, **DKW)      # battens on the back
    return cull(m)
def hanglamp(m, x, y, z, s=.72): m.tube([(x, y, z), (x, y, z - .6)], .11, 5, **IRON); lantern(m, (x, y, z - .5 - 3.45 * s), s, plain=True)
def dockgate():
    m = Model("DockGate", 83); BL = dict(col="blue", hi="blue_hi", lo="blue_lo")
    for s in (-1, 1):
        for y in (-1.05, 1.05): m.box((1.25, 1.1, 18.0), (s * 7.75, y, -.8), bevel=.17, wob=.03, taper=.97, **WOOD)      # up into the roof beam
        m.box((1.9, 3.5, .7), (s * 7.75, 0, 16.3), bevel=.16, col="wood_hi", hi="wood_hi", lo="wood")
        m.box((1.9, 3.9, 1.7), (s * 7.95, 0, -.6), bevel=.22, **CL); m.box((1.0, 1.6, .9), (s * 7.75, 0, 5.4), bevel=.12, **DKW); m.box((1.0, 1.6, .9), (s * 7.75, 0, 12.4), bevel=.12, **DKW); m.lathe([(.95, 0), (1.02, .15), (.95, .8), (.8, .9)], (s * 7.75, 0, 3.0), n=8, smooth=False, sx=1.0, sy=1.9, col="path", hi="path_hi", lo="path_lo")
        m.box((3.4, .7, .7), (s * 9.3, 0, 13.35), bevel=.12, **WOOD); m.tube([(s * 8.1, 0, 11.3), (s * 9.9, 0, 13.4)], .2, 5, smooth=False, **WOOD); hanglamp(m, s * 10.1, 0, 13.4, .74); [m.tube([(s * 7.4, y, 10.6), (s * 5.2, y, 13.2)], .28, 5, smooth=False, **WOOD) for y in (-.95, .95)]
    m.box((17.6, .8, .92), (0, -.95, 13.0), bevel=.16, **WOOD); m.box((17.6, .8, 1.0), (0, .95, 13.0), bevel=.16, **WOOD)
    # the empty board (front face y = -1.6, z 14 .. 17)
    board(m, -6, 6, 14, 17, -1.6, .55); A, B = [(-6.55, 13.45), (6.55, 13.45), (6.55, 17.55), (-6.55, 17.55)], [(-6, 14), (6, 14), (6, 17), (-6, 17)]; strip(m, A, B, 1.0, (0, -.95, 0), bevel=.14, closed=True, **PI_)
    m.box((12.6, .5, 3.4), (0, .9, 13.8), bevel=.12, **WOOD); paw(m, 1.15, (0, 1.12, 15.45), BACK, h=.18)
    # roof beam
    for s in (-1, 1):
        with moved(m, side(0 if s < 0 else PI, 0, s * 2.05)), roofs(dict(col=P["blue"], hi="blue_hi", lo=mix(P["blue"], P["blue_lo"], .7))): tiles(m, 21, 17.2, 18.9, 2.05, rows=2, tw=2.1)
        ear(m, (s * 7.6, 0, 18.15), 2.9, 2.6, 1.7, (0, s * .2, 0), inner="pink_hi", **BL)
    m.box((20.8, 3.5, .5), (0, 0, 16.9), bevel=.12, **WOOD); m.tube([(-10.7, 0, 19.0), (10.7, 0, 19.0)], .42, 7, **BL); [gball(m, .6, (s * 10.7, 0, 19.0), **CREAM) for s in (-1, 1)]
    for s in (-1, 1): m.slab([(-1.9, 17.3), (1.9, 17.3), (.2, 18.8), (-.2, 18.8)], .3, (10.3 if s > 0 else -10.0, 0, 0), (PI / 2, 0, PI / 2), bevel=0, **WOOD)
    return cull(m)
MAKERS = dict(CastleWallA=wallA, CastleWallB=wallB, CastleTower=castletower, CastleTurret=castleturret, CastleGate=castlegate, CastleKeepFar=keepfar, RoyalBanner=royalbanner, RoyalLamp=royallamp, Balustrade=balustrade, BalustradePost=balpost, RoyalUrn=royalurn, RoseBush=rosebush, HedgeCat=hedgecat, RoyalFountain=royalfountain, RoyalPavilion=royalpavilion, CatThrone=catthrone,
    CoveShop=coveshop, Lighthouse=lighthouse, PalmBeach=palmbeach, BeachUmbrella=umbrella, BeachChair=beachchair, DriftLog=driftlog, SeaRock=searock, SeaStack=seastack, Barrel=barrel_, FishCrate=lambda: cull(fishcrate()), RowBoat=rowboat, TikiTorch=tikitorch, ZoneSignFrame=zonesign, DockGate=dockgate)
if __name__ == "__main__": main("zone_c", MAKERS, cols=int(os.environ.get("COLS", 6)), px=int(os.environ.get("PX", 330)), views=eval(os.environ.get("VIEWS", "((-28, 22), (150, 18))")))
