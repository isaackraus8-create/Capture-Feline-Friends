# Coral Lagoon and Crystal Garden: corals, shells, lagoon ruins, crystals, giant mushrooms, magic trees and the two landmarks.
# Run: blender -b -t 3 --factory-startup -P zone_b.py -- [Names] --sheet     (VIEWS="((-28,22),(150,18))" COLS=4 PX=330 in the environment)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from props import moved, arcpts, block, strip, pawp, ringstones, ear, cull, post, PI, FRONT, WOOD, IRON
sin, cos = math.sin, math.cos; TAU = 2 * PI
P.update({k: hx(v) for k, v in dict(
    aqua="8FCFCD", aqua_hi="DDF7EE", aqua_lo="4F8DA8", moss="55BF95", moss_hi="B4EFB4", moss_lo="2C8580", sand="F6E4C4", sand_hi="FFF8E6", sand_lo="D3B6A0",
    cpink="FF86AE", cpink_hi="FFD3DD", cpink_lo="C24E90", corange="FF9468", corange_hi="FFD9AE", corange_lo="D2586E", cviolet="AE84F0", cviolet_hi="E8D8FF", cviolet_lo="6D4FB8", cteal="4CC4BE", cteal_hi="BDF5E4", cteal_lo="2A8199",
    kelp="37A98A", kelp_hi="A6E88E", kelp_lo="1C6776", sgrass="3FBFAE", sgrass_hi="B0F3D0", sgrass_lo="23788A", pearl="FFF6F2", pearl_lo="E3C9E8",
    vrock="8B79BE", vrock_hi="C6B8EA", vrock_lo="55468F", xpink="CF76F2", xpink_hi="FFF0FF", xpink_lo="6E38C4", xblue="55BFF6", xblue_hi="F0FDFF", xblue_lo="2E56CC",
    mpink="F277BE", mpink_hi="FFC4E4", mpink_lo="B8489F", mviolet="9C78EE", mviolet_hi="D9C8FF", mviolet_lo="6048BC", mstem="F3E4F2", mstem_hi="FFFAFD", mstem_lo="B79CCB", gill="FFDCEC", gill_lo="C58BC4",
    vbark="85609A", vbark_hi="B892C4", vbark_lo="4E3A72", vleaf="AC86EE", vleaf_hi="DCC6FF", vleaf_lo="7450BC", mleaf="CC88E4", mleaf_hi="EACBFF", mleaf_lo="8C54BE", pleaf="EE8FD6", pleaf_hi="FFD2EE", pleaf_lo="A85AC4", tleaf="42BDB4", tleaf_hi="B2F5DC", tleaf_lo="2A7296",
    vfern="9A74E6", vfern_hi="E3C6FF", vfern_lo="3E6A9E").items()})
def tri(n): return (n + "_lo", n, n + "_hi")
def kw(n): return dict(col=n, hi=n + "_hi", lo=n + "_lo")
AQ = dict(col="aqua", hi=mix(P["aqua"], P["aqua_hi"], .8), lo="aqua_lo")
def ramp(cols, t):
    cols = [c(x) for x in cols]; t = min(max(t, 0), .99999) * (len(cols) - 1); i = int(t); return mix(cols[i], cols[i + 1], t - i)
# ---------------------------------------------------------------- builders
def put(m, bm, fn, M=None, smooth=False):
    """adds bm; fn(position before M, face) gives the colour of every corner"""
    bm.normal_update(); bm.verts.index_update(); L = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"])
    for f in bm.faces: L["f"].append([b + v.index for v in f.verts]); L["s"].append(smooth); L["c"].append([np.asarray(fn(v.co, f), float) for v in f.verts])
    L["v"] += [tuple(M @ v.co if M is not None else v.co) for v in bm.verts]; bm.free(); return m
def raw(m, vs, fs, cs):
    """a two-sided sheet: one colour per vertex"""
    L = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"] += [tuple(float(x) for x in v) for v in vs]
    for f in fs: L["f"].append([b + i for i in f]); L["c"].append([np.asarray(cs[i], float) for i in f]); L["s"].append(False)
    m.flags.setdefault(m.layer, {})["two"] = True
def spl(pts, k=3):
    """soft curve through pts (tuples of any length: position and radius together)"""
    q = [np.array(p, float) for p in pts]; q = [2 * q[0] - q[1]] + q + [2 * q[-1] - q[-2]]; o = []
    for i in range(1, len(q) - 2):
        for j in range(k): t = j / k; a, b, d, e = q[i - 1:i + 3]; o.append(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3))
    return o + [q[-2]]
def limb(m, pr, cols, n=6, t=(0, 1), end="round", smooth=True, sect=None, inside=None, deep=1.2, hz=None):
    """a soft limb through (x, y, z, radius) points. end: round, open (a tube you can look into) or point; colours run along it from t[0] to t[1]"""
    pts = [V(p[:3]) for p in pr]; rad = [p[3] for p in pr]; bm = bmesh.new(); R = []; up = None; K = len(pts); T = {}
    def ring(p, d, r, tt, i):
        nonlocal up
        if up is None: up = V((1, 0, 0)) if abs(d.x) < .8 else V((0, 1, 0))
        x = (up - d * up.dot(d)).normalized(); up = x; y = d.cross(x); o = []
        for j in range(n): v = bm.verts.new(p + (x * cos(TAU * j / n) + y * sin(TAU * j / n)) * r * (sect(j, i) if sect else 1)); T[v] = tt; o.append(v)
        R.append(o)
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, K - 1)] - pts[max(i - 1, 0)]).normalized(); ring(p, d, rad[i], t[0] + (t[1] - t[0]) * i / (K - 1), i)
    r = rad[-1]; p = pts[-1]; nout = len(R)
    if end == "round": ring(p + d * r * .55, d, r * .80, t[1] + .04, K); top = p + d * r * .92
    elif end == "open": ring(p + d * r * .16, d, r * .88, 1.0, K); ring(p - d * r * .1, d, r * .66, -1, K); ring(p - d * r * deep, d, r * .5, -2, K); top = p - d * r * deep * 1.05
    else: top = p + d * r * (.6 if end == "point" else .45)
    for a, b in zip(R, R[1:]):
        for j in range(n): bm.faces.new([a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]])
    tv = bm.verts.new(top); T[tv] = -2 if end == "open" else t[1] + .06; [bm.faces.new([R[-1][j], R[-1][(j + 1) % n], tv]) for j in range(n)]; bm.faces.new(R[0][::-1])
    dk = c(inside) if inside is not None else c(cols[0]) * .72; md = mix(c(cols[0]), c(cols[1]), .4); q = {}; vl = {v.co.copy().freeze(): x for v, x in T.items()}
    def fn(co, f): x = vl.get(co.copy().freeze(), t[1]); return dk if x == -2 else md if x == -1 else ramp(cols, x)
    return put(m, bm, fn, smooth=smooth)
def wlathe(m, prof, at=(0, 0, 0), rot=(0, 0, 0), n=16, rad=None, dz=None, cols=None, shade=None, smooth=True, sx=1, sy=1, M=None, ret=False):
    """a lathe with a wavy outline: rad(angle, ring) scales the radius, dz(angle, ring) lifts. cols lo..hi over the height; shade(j, ring) mixes toward lo"""
    bm = bmesh.new(); R = []; S = {}
    for i, (r, z) in enumerate(prof):
        o = []
        for j in range(1 if r < 1e-5 else n): a = TAU * j / n; k = rad(a, i) if rad and r > 1e-5 else 1; v = bm.verts.new((r * k * cos(a) * sx, r * k * sin(a) * sy, z + (dz(a, i) if dz and r > 1e-5 else 0))); o.append(v)
        R.append(o)
    for i, (a, b) in enumerate(zip(R, R[1:])):
        for j in range(n):
            q = list(dict.fromkeys([a[j % len(a)], a[(j + 1) % len(a)], b[(j + 1) % len(b)], b[j % len(b)]]))
            if len(q) > 2: bm.faces.new(q)
    if shade: S = {v.co.copy().freeze(): shade(j, i) for i, o in enumerate(R) for j, v in enumerate(o)}
    zs = [v.co.z for v in bm.verts]; z0, z1 = min(zs), max(zs); M = M or mat(at, rot); bm.normal_update(); tree = BVHTree.FromBMesh(bm) if ret else None
    def fn(co, f): k = ramp(cols, (co.z - z0) / max(z1 - z0, 1e-6)); return mix(k, c(cols[0]), S[co.copy().freeze()]) if shade else k
    put(m, bm, fn, M, smooth); return (tree, M) if ret else m
def spot(m, tree, M, p, r, h, col, hi=None, n=7, sq=1, far=9):
    """a raised round spot that follows the surface under it: p = a point outside, seen toward the middle axis of the piece"""
    hit = tree.find_nearest(V(p)); q, nr = hit[0], hit[1]; q = V(q)
    if nr.dot(V(p) - q) < 0: nr = -nr
    x = nr.orthogonal().normalized(); y = nr.cross(x); bm = bmesh.new(); A, B = [], []
    def on(u):
        g = tree.ray_cast(q + u + nr * far * .2, -nr, far); return g[0] if g[0] is not None else q + u
    for j in range(n): d = (x * cos(TAU * j / n) + y * sin(TAU * j / n) * sq) * r; A.append(bm.verts.new(on(d) - nr * .05)); B.append(bm.verts.new(on(d * .74) + nr * h))
    ce = bm.verts.new(on(V((0, 0, 0))) + nr * h * 1.35)
    for j in range(n): k = (j + 1) % n; bm.faces.new([A[j], A[k], B[k], B[j]]); bm.faces.new([B[j], B[k], ce])
    C = c(col); H = c(hi) if hi is not None else mix(C, [1, 1, 1], .4); As = {v.co.copy().freeze() for v in A}; put(m, bm, lambda co, f: C * .93 if co.copy().freeze() in As else H, M, True)
def tilt(at, a, t, yaw=0, sc=1): return Matrix.Translation(V(at)) @ Matrix.Rotation(t, 4, V((-sin(a), cos(a), 0))) @ Matrix.Rotation(yaw, 4, "Z") @ Matrix.Scale(sc, 4)      # leans toward angle a by t
def moss(m, at, rx, ry, h=.5, drop=.35, n=12, seed=0, col="moss", rot=(0, 0, 0)):
    q = m.rng.random() * 6; wlathe(m, [(.94, -drop), (1.03, h * .05), (.72, h * .85), (0, h)], at, rot, n, lambda a, i: 1 + .10 * sin(3 * a + q) + .07 * sin(5 * a + 2 * q), lambda a, i: -.35 * drop * (1 + sin(4 * a + q)) if i < 2 else 0, tri(col), sx=rx, sy=ry)
def drips(m, x0, x1, y, z, n, L=1.4, r=.34, col="moss"):
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n + m.rng.uniform(-.2, .2); l = L * m.rng.uniform(.45, 1.15); limb(m, [(x, y, z, r * 1.25), (x, y, z - l, r * .85)], (col + "_hi", col, mix(P[col], P[col + "_lo"], .5)), 5, end="nub")
# ---------------------------------------------------------------- corals (each stands at the origin; use moved() to place one in a group)
def branchy(m, col, arms, H=6.6, r=.74, n=6, knobs=2, foot=1.5, lite=False):
    """arms: (angle, how far out, height, thickness); every arm carries short side knobs. lite: for corals inside a bigger model"""
    C = (P[col + "_lo"] * .92, mix(P[col + "_lo"], P[col], .5), c(col), mix(P[col], P[col + "_hi"], .5), c(col + "_hi")); m.lathe([(foot, -.4), (foot * .86, .3), (foot * .45, .85), (0, 1.0)], n=6 if lite else 8, col=mix(P[col + "_lo"], P[col], .2), lo=col + "_lo", hi=mix(P[col + "_lo"], P[col], .5))
    for i, (a, out, h, k) in enumerate(arms):
        d = V((cos(a), sin(a), 0)); s = V((-sin(a), cos(a), 0)); bend = m.rng.uniform(-.35, .35); at = lambda t: d * out * (t ** .75) + s * bend * sin(t * 3) + V((0, 0, h * (.30 * t + .70 * t ** 1.6) + .2)); L = [(*at(t), r * k * w) for t, w in (((0, 1.3), (.5, .95), (1, .92)) if lite else ((0, 1.35), (.42, 1.0), (1, .96)))]; limb(m, L, C, n, (.02, .5 + .42 * h / H))
        for j in range(knobs):
            t = (.50, .70, .4)[j]; sg = 1 if (i + j) % 2 else -1; p = at(t); u = (s * sg * 1.0 + d * .5 + V((0, 0, .45))).normalized(); l = r * k * (2.6 - .35 * j); q = p + u * l + V((0, 0, l * .55)); g = .1 + (.4 + .42 * h / H) * t; limb(m, [(*p, r * k * .74), (*(p + u * l * .62), r * k * .74), (*q, r * k * .78)], C, n, (g, min(.95, g + .32))) if not lite else limb(m, [(*p, r * k * .72), (*q, r * k * .74)], C, n - 1, (g, min(.95, g + .3)))
LA = [(0.3, 2.3, 4.4, .95), (2.4, 2.1, 5.4, 1), (4.4, 2.2, 4.0, .95)]      # a small coral for groups
def coral_branch(name, col, seed):
    m = Model(name, seed); A = [(0.2, 2.75, 4.4, .95), (1.55, 2.3, 5.4, 1), (3.0, 2.8, 4.0, .92), (4.55, 2.1, 5.9, 1.05), (5.4, 2.4, 2.9, .8)] if seed % 2 else [(-1.0, 2.7, 3.7, .92), (.35, 2.7, 5.0, 1), (1.9, 2.4, 4.0, .92), (3.2, 2.5, 5.7, 1.05), (4.3, 1.9, 4.5, .9)]; branchy(m, col, A, knobs=2); return m
def plates(m, spec, col="corange", n=15):
    """flat coral shelves on one leaning stem: (x, y, z, rx, ry, phase)"""
    z1 = spec[-1][2]; x1, y1 = spec[-1][:2]; limb(m, spl([(0, 0, -.5, 1.6), (.1, 0, .8, 1.05), (x1 * .5, y1 * .5, z1 * .55, .85), (x1, y1, z1 - .45, .8)], 2), (c(col + "_lo") * .92, col + "_lo", col), 8, end="point")
    for i, (x, y, z, rx, ry, q) in enumerate(spec):
        w = lambda a, k: 1 + .07 * sin(3 * a + q) + .05 * sin(5 * a + 2.3 * q) if k > 1 else 1; lift = lambda a, k: (.16 * sin(2 * a + q) + .10 * sin(3 * a + q * 2)) * (0, 0, 1, 1, 1, .5)[min(k, 5)]
        wlathe(m, [(0, -.78), (.20, -.75), (.90, -.22), (1.0, .0), (.93, .20), (.55, .12), (0, .02)], (x, y, z), n=n, rad=w, dz=lift, sx=rx, sy=ry, cols=(col + "_lo", mix(P[col + "_lo"], P[col], .6), col, mix(P[col], P[col + "_hi"], .75), col + "_hi"), shade=lambda j, k: .22 if k == 6 else .08 if k == 5 else 0)
def coral_table(): m = Model("CoralTable", 3); plates(m, [(.9, .5, 1.75, 3.3, 2.9, 1.0), (-1.1, -.3, 3.1, 2.9, 2.6, 2.6), (.55, .1, 4.5, 3.5, 3.0, 4.4)]); return m
def brain(m, R, h, ribs=8, seg=10, col="cpink", q=0, wig=.24, k=3):
    """a dome with winding folds that run over it from front to back: light ridges, dark valleys"""
    N = ribs * k; bm = bmesh.new(); G = []; S = {}
    for i in range(seg + 1):
        ph = -.17 + (PI + .34) * i / seg; o = []
        for j in range(N + 1):
            f = 0 if j % k == 0 else 1; e = .12 + (PI - .24) * j / N; th = e + wig * sin(ph * 4.2 + q + .5 * sin(e * 2)) * sin(e) ** .7 * min(8 / ribs, 1.25); b = 1 + (.07 if f else -.10) * min(8 / ribs, 1.5); v = bm.verts.new((-cos(th) * R * (1.06 if f else 1), -sin(th) * cos(ph) * R * b, max(sin(th) ** .85 * sin(ph) * h * b, -.45))); S[v.co.copy().freeze()] = f; o.append(v)
        G.append(o)
    for a, b in zip(G, G[1:]): [bm.faces.new([a[j], a[j + 1], b[j + 1], b[j]]) for j in range(N)]
    for e in (0, N): bm.faces.new([a[e] for a in G])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    def fn(co, f): t = max(co.z, 0) / h; k_ = ramp((mix(P[col + "_lo"], P[col], .6), col, mix(P[col], P[col + "_hi"], .7)), t); return k_ if S[co.copy().freeze()] else mix(P[col + "_lo"], k_, .12 + .25 * t)
    put(m, bm, fn, smooth=True)
def coral_brain():
    m = Model("CoralBrain", 4)
    with moved(m, mat((-.35, .1, 0))): brain(m, 2.2, 3.7)
    with moved(m, mat((1.85, -1.0, 0))): brain(m, 1.05, 1.6, 5, 6, q=1)
    return m
def tubes(m, spec, n=8):
    for x, y, h, r, lx, ly, col in spec: limb(m, [(x, y, -.4, r * .72), (x + lx * .12, y + ly * .12, h * .4, r * .82), (x + lx * .55, y + ly * .55, h * .78, r * .94), (x + lx, y + ly, h, r * 1.2)], (col + "_lo", mix(P[col + "_lo"], P[col], .7), col, mix(P[col], P[col + "_hi"], .5), col + "_hi"), n, (0, .85), "open", inside=P[col + "_lo"] * .62, deep=1.3)
TUBES = [(0, .2, 5.7, .84, -.1, .1, "cviolet"), (1.15, .5, 4.3, .72, .45, .2, "cviolet"), (-1.15, .35, 4.6, .74, -.4, .2, "cteal"), (.55, -.85, 3.2, .7, .3, -.35, "cteal"), (-.7, -.9, 2.5, .64, -.3, -.4, "cviolet"), (.1, 1.4, 3.6, .7, .1, .5, "cteal"), (1.6, -.55, 1.9, .54, .3, -.2, "cviolet")]
def coral_tubes(): m = Model("CoralTubes", 5); tubes(m, TUBES); m.lathe([(2.35, -.4), (2.1, .15), (1.2, .5), (0, .6)], n=10, **{**kw("cviolet"), "col": mix(P["cviolet_lo"], P["cviolet"], .3), "hi": mix(P["cviolet_lo"], P["cviolet"], .5)}); return m
def fan(m, R, z0, col="cpink", ribs=7, A=1.28, th=.12, forks=True):
    """sea fan standing in x-z: a thin scalloped web with round ribs showing on both sides"""
    N = ribs * 4; bm = bmesh.new(); F, B = [], []; rs = (.0, .62, 1.0); edge = lambda i: 1 + .055 * cos((i / 4 - .5) * TAU) - .08 * abs(i / N * 2 - 1) ** 3
    for y, G in ((-th, F), (th, B)):
        for s in rs: G.append([bm.verts.new((sin(a := -A + 2 * A * i / N) * R * s * edge(i), y * (1 if s < 1 else .4), z0 + cos(a) * R * s * edge(i))) for i in range(N + 1)] if s else [bm.verts.new((0, y, z0))])
    for G, fl in ((F, 0), (B, 1)):
        for a, b in zip(G, G[1:]):
            for i in range(N): q = list(dict.fromkeys([a[min(i, len(a) - 1)], b[i], b[i + 1], a[min(i + 1, len(a) - 1)]])); bm.faces.new(q[::-1] if not fl else q)
    for i in range(N): bm.faces.new([F[-1][i], F[-1][i + 1], B[-1][i + 1], B[-1][i]])
    for j in range(2):
        for e in (0, N): g = lambda G, k, e=e: G[k][min(e, len(G[k]) - 1)]; bm.faces.new([g(F, j), g(F, j + 1), g(B, j + 1), g(B, j)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); put(m, bm, lambda co, f: ramp((col + "_lo", mix(P[col + "_lo"], P[col], .55), col, mix(P[col], P[col + "_hi"], .35)), math.hypot(co.x, co.z - z0) / R), smooth=False)
    C = (mix(P[col + "_lo"], P[col], .5), col, mix(P[col], P[col + "_hi"], .5), col + "_hi")
    for i in range(ribs):
        a = -A + 2 * A * (i + .5) / ribs; rr = R * .93 * (1 - .08 * abs((i + .5) / ribs * 2 - 1) ** 3); w = .40 * R / 5.6; f = lambda s, b=0: (sin(a + b) * rr * s, 0, z0 + cos(a + b) * rr * s); limb(m, [(*f(.03), w * 1.25), (*f(.5, .04 * (-1) ** i), w * 1.1), (*f(.97), w * .85)], C, 5, (.05, .95), "nub")
        if forks: d = A / ribs * .52; [limb(m, [(*f(.42), w * .8), (*f(.66, d * g * .8), w * .78), (*f(.90, d * g), w * .7)], C, 4, (.5, .9), "nub") for g in (-1, 1)]
def coral_fan():
    m = Model("CoralFan", 6); m.lathe([(1.5, -.4), (1.3, .35), (.7, .95), (.42, 1.4), (0, 1.6)], n=8, sy=.8, col=mix(P["cpink_lo"], P["cpink"], .4), lo="cpink_lo", hi="cpink")
    with moved(m, mat((0, 0, 0), (0, -.06, .12))): fan(m, 5.6, .85, ribs=6, A=.95)
    with moved(m, mat((.35, -.35, 0), (0, .34, -.5))): fan(m, 3.3, .5, ribs=4, A=.95, forks=False)
    return m
def coral_big():
    m = Model("CoralBig", 7); m.rock((9.5, 7.4, 3.6), (0, .3, -.6), (0, 0, .2), col="aqua", seed=12, cuts=4, taper=.7); m.rock((5.2, 4.8, 2.4), (-4.2, -1.6, -.6), (0, 0, .9), col="aqua", seed=15, cuts=4); m.rock((4.6, 4.6, 2.2), (4.3, .2, -.6), (0, 0, .3), col="aqua", seed=8)
    with moved(m, mat((-1.4, .5, 2.2), (0, 0, .4), 1.33)): branchy(m, "cpink", [(0.2, 2.2, 4.5, 1), (1.6, 2, 5.2, 1), (2.9, 2.3, 4.6, .95), (4.2, 1.9, 4.1, .95), (5.4, 1.5, 6.2, 1.05)], foot=1.6, n=5, knobs=1)
    with moved(m, mat((2.6, .3, 2.2), (0, 0, -.3), .98)): plates(m, [(.7, .1, 1.7, 2.9, 2.6, 1.0), (-.5, .2, 3.2, 2.3, 2.1, 2.6)], n=11)
    with moved(m, mat((.4, -2.6, 1.6), (.12, 0, 0), .78)): brain(m, 2.1, 3.0, 4, 5, col="cviolet")
    with moved(m, mat((-4.6, -1.5, 1.2), (0, 0, 0), .92)): tubes(m, [TUBES[i] for i in (0, 1, 2, 3, 5)], 7)
    with moved(m, mat((4.8, -1.8, .2), (0, 0, 0), .5)): brain(m, 2.1, 3.0, 4, 5, col="corange")
    with moved(m, mat((3.4, 3.0, .6), (0, 0, 2.6), .9)): tubes(m, [TUBES[i] for i in (1, 3, 4)], 6)
    return m
# ---------------------------------------------------------------- lagoon plants
def gblade(m, at, h, w, lean=(0, 0), yaw=0, cols=("sgrass_lo", "sgrass", "sgrass_hi")):
    x, y, z = at; lx, ly = lean; vs, cs = [], []; sx, sy = cos(yaw) * w / 2, sin(yaw) * w / 2; dr = .16 * math.hypot(lx, ly)
    for t, ww, k in ((0, .55, 0), (.34, 1, .42), (.70, .74, .78)): px, py, pz = x + lx * t * t, y + ly * t * t, z + h * t - dr * t * t; vs += [(px - sx * ww, py - sy * ww, pz), (px + sx * ww, py + sy * ww, pz)]; cs += [ramp(cols, k)] * 2
    vs.append((x + lx * 1.05, y + ly * 1.05, z + h - dr)); cs.append(ramp(cols, 1)); raw(m, vs, [[0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 6]], cs)
def blades(m, n, h, w, spread, lean, at=(0, 0), **k):
    for i in range(n): a = i * 2.39996 + m.rng.uniform(-.3, .3); q = math.sqrt((i + .4) / n); hh = h * m.rng.uniform(.8, 1.1) * (1.1 - .32 * q); gblade(m, (at[0] + cos(a) * q * spread, at[1] + sin(a) * q * spread, -.12), hh, w * (.6 + .4 * hh / h) * m.rng.uniform(.8, 1.05), (cos(a) * lean * q, sin(a) * lean * q), yaw=a + 1.57 + m.rng.uniform(-.5, .5), **k)
def kelp():
    m = Model("Kelp", 8).on("Leaves"); K = 9
    for i, (x, y, h, w, yaw, q) in enumerate(((0, .1, 13.2, 1.9, .3, 0), (1.35, -.35, 10.2, 1.7, -.5, 1.9), (-1.35, -.2, 11.2, 1.75, .9, 3.4), (.45, 1.1, 8.6, 1.6, 2.0, 5), (-.5, -1.1, 6.8, 1.5, -.15, 2.7))):
        vs, cs = [], []
        for k in range(K + 1):
            t = k / K; am = .75 * t ** .8; px, py, pz = x * (1 + .35 * t) + am * sin(t * 6.2 + q), y * (1 + .5 * t) + am * .7 * cos(t * 5 + q * 1.3), h * t - .3; tw = yaw + .55 * sin(t * 4 + q); ww = w / 2 * (.42 + .58 * min(1, t * 3.2)) * (1 if t < .72 else max(0, 1 - ((t - .72) / .28) ** 2)); d = V((cos(tw), sin(tw), 0)); nr = V((-sin(tw), cos(tw), 0)); f = .22 * w * (1 if t < 1 else 0); ru = .16 * (-1) ** k
            vs += [V((px, py, pz)) - d * ww * (1 + ru) + nr * (f * .5 + ru * .7), V((px, py, pz)) - nr * f * .4, V((px, py, pz)) + d * ww * (1 - ru) + nr * (f * .5 - ru * .7)]; u = ramp(tri("kelp"), t * .95 + .02); cs += [mix(u, P["kelp_hi"], .30), u * .9, mix(u, P["kelp_hi"], .14)]
        raw(m, vs, [q_ for k in range(K) for q_ in ([3 * k, 3 * k + 1, 3 * k + 4, 3 * k + 3], [3 * k + 1, 3 * k + 2, 3 * k + 5, 3 * k + 4])], cs)
    m.lathe([(1.75, -.4), (1.5, .25), (.8, .7), (0, .85)], n=8, col="kelp_lo", hi=mix(P["kelp_lo"], P["kelp"], .5), lo=P["kelp_lo"] * .85); return m
def sea_grass(): m = Model("SeaGrass", 9).on("Leaves"); blades(m, 12, 2.45, .52, .6, 1.0); return m
def anemone():
    m = Model("Anemone", 10).on("Leaves"); m.flags["Leaves"] = dict(two=True); wlathe(m, [(1.15, -.35), (.95, .3), (1.0, .8), (1.22, 1.12), (.9, 1.2), (0, 1.05)], n=9, cols=(P["cviolet_lo"], P["cviolet"], mix(P["cviolet"], P["cviolet_hi"], .5)))
    for i in range(13):
        ring = i < 8; a = (i if ring else i + .4) * TAU / (8 if ring else 5); r0, o, h = (.92, 1.62, 2.0) if ring else (.42, .72, 2.5); k = m.rng.uniform(.92, 1.08); d = lambda r, z: (cos(a) * r, sin(a) * r, z, .22); limb(m, [(*d(r0, .95)[:3], .25), (*d(o * k, h * k - .15)[:3], .24)], ("cpink", "cpink", mix(P["cpink"], P["cpink_hi"], .6), "sand_hi"), 5, (.0, .95))
    return m
# ---------------------------------------------------------------- shells
def valve(m, M, R, H, th=.22, ribs=7, ns=(.05, .32, .60, .84, 1.0), A=1.30, sx=1.0, out=("cpink", "cpink_lo", "cpink_hi"), inn=("pearl_lo", "pearl"), sub=1):
    """one half of a scallop: hinge at the origin, reaching 2R along +y, its back bulging to +z"""
    N = ribs * 2 * sub; bm = bmesh.new(); O, I = [], []; S = {}
    for s in ns:
        o, q = [], []
        for i in range(N + 1):
            a = -A + 2 * A * i / N; rb = -cos(TAU * i / (2 * sub)); L = 2 * R * max(cos(a), .32) * (1 + .035 * rb); x, y = sin(a) * L * s, cos(a) * L * s; d2 = min(1, (x * x + (y - R) ** 2) / R ** 2); z = H * (1 - d2) ** .72 + .045 * R * rb * s * (1 - .5 * d2)
            v = bm.verts.new((x * sx, y, z)); S[v.co.copy().freeze()] = (0, s, rb); o.append(v); w = bm.verts.new((x * sx * .985, y, z - th * (1 - .45 * s))); S[w.co.copy().freeze()] = (1, s, rb); q.append(w)
        O.append(o); I.append(q)
    for G, fl in ((O, 0), (I, 1)):
        for a, b in zip(G, G[1:]):
            for i in range(N): q = [a[i], a[i + 1], b[i + 1], b[i]]; bm.faces.new(q if fl else q[::-1])
    for i in range(N): bm.faces.new([O[-1][i], O[-1][i + 1], I[-1][i + 1], I[-1][i]]); bm.faces.new([O[0][i], I[0][i], I[0][i + 1], O[0][i + 1]])
    for e in (0, N):
        for j in range(len(ns) - 1): bm.faces.new([O[j][e], O[j + 1][e], I[j + 1][e], I[j][e]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); C, Lo, Hi = (c(x) for x in out)
    def fn(co, f):
        k = S.get(co.copy().freeze())
        if k is None: return C
        side, s, rb = k; return ramp(inn, .15 + .85 * s + .06 * rb) if side else mix(mix(Lo, C, min(1, s * 1.5)), Hi, max(0, .38 * rb + .30 * s + .08)) * (1 - .10 * max(0, -rb))
    put(m, bm, fn, M, True)
def clam(m, R, H, op, z, lean=0, y=0, ribs=7, sub=1, sx=1.0, th=.22, ns=(.06, .42, .78, 1.0), up=None):
    """an open shell facing the front: hinge at y + R, height z; op = how far the lid stands open"""
    hinge = Matrix.Translation((0, y + R, z)); valve(m, hinge @ Matrix.Rotation(PI - lean, 4, "X"), R, H, th, ribs, ns, sx=sx, sub=sub); valve(m, hinge @ Matrix.Rotation(-op, 4, "X") @ Matrix.Rotation(PI, 4, "Z"), up or R, H * .85, th, ribs, ns, sx=sx, sub=sub); _hinge(m, R, z, y, sx)
def _hinge(m, R, z, y, sx):
    limb(m, [(-.60 * R * sx, y + R + .02 * R, z + .02 * R, .075 * R), (-.3 * R * sx, y + R + .03 * R, z, .125 * R), (.3 * R * sx, y + R + .03 * R, z, .125 * R), (.60 * R * sx, y + R + .02 * R, z + .02 * R, .075 * R)], ("cpink_lo", "cpink", mix(P["cpink"], P["cpink_hi"], .3)), 6, (.5, .6))
def pearl(m, r, at, n=12, k=5): pr = [(r * cos(t), r * sin(t)) for t in np.linspace(-PI / 2, PI / 2, k + 2)]; pr[0] = (0, -r); pr[-1] = (0, r); m.lathe(pr, at, n=n, col="pearl", hi="white", lo="pearl_lo")
def shell_big(): m = Model("ShellBig", 11); clam(m, 2.9, 1.6, 1.22, 1.35, .06, ribs=7, sx=1.15); pearl(m, 1.0, (0, -.6, .95), 10, 4); return m
def shell_spiral():
    m = Model("ShellSpiral", 12); T = 2.6 * TAU; K = 25; n = 7; bm = bmesh.new(); R = []; S = {}; M = mat((-.35, .15, 1.28), (.30, .95, .15), 1.0)
    for i in range(K + 4):
        t = min(i / K, 1) * T; s = 2.05 ** ((t - T) / TAU) * (1 if i <= K else 1); rr = s * 1.12; ce = V((s * 1.02 * cos(t), s * 1.02 * sin(t), 2.7 * (1 - s) - .4)); u = V((cos(t), sin(t), 0)); w = V((0, 0, 1)); tg = V((-sin(t), cos(t), 0)); k = 1
        if i > K: k = (1.12, .84, .55)[i - K - 1]; ce = ce + tg * (.22, .24, -.7)[i - K - 1]
        o = []
        for j in range(n): a = TAU * j / n + .2; v = bm.verts.new(ce + (u * cos(a) + w * sin(a) * 1.12) * rr * k); S[v.co.copy().freeze()] = (i, j); o.append(v)
        R.append(o)
    for a, b in zip(R, R[1:]): [bm.faces.new([a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]]) for j in range(n)]
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    def fn(co, f): i, j = S[co.copy().freeze()]; return c("cpink_hi") if i in (K + 1, K + 2) else P["cpink_lo"] * .85 if i > K + 2 else mix(mix(P["sand"], P["corange"], .30 if i % 3 else .85), P["sand_hi"], .45 * (j in (1, 2)))
    put(m, bm, fn, M, True); lo = min(v[2] for v in m.L["Main"]["v"]); m.L["Main"]["v"] = [(x, y, z - lo - .3) for x, y, z in m.L["Main"]["v"]]; return m
def starfish():
    m = Model("Starfish", 13); n = 20; f = lambda j: (1.62, 1.12, .70, 1.12)[j % 4]; bm = bmesh.new(); R = []
    for s, z in ((.97, -.12), (1.0, .14), (.80, .36), (.36, .54)): R.append([bm.verts.new(((q := (f(j) * s if s > .5 else f(j) * .22 + .2)) * cos(TAU * j / n + .31), q * sin(TAU * j / n + .31), z * (1 if j % 4 or s < .5 else .9))) for j in range(n)])
    top = bm.verts.new((0, 0, .60)); [bm.faces.new([a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]]) for a, b in zip(R, R[1:]) for j in range(n)]; [bm.faces.new([R[-1][j], R[-1][(j + 1) % n], top]) for j in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update(); tree = BVHTree.FromBMesh(bm)
    put(m, bm, lambda co, f: ramp(("corange_lo", "corange", mix(P["corange"], P["corange_hi"], .35), mix(P["corange"], P["corange_hi"], .6)), (co.z + .1) / .7), smooth=True); spot(m, tree, Matrix(), (0, 0, 2), .17, .05, "sand_hi", n=6)
    for i in range(5): a = TAU * i / 5 + .31; [spot(m, tree, Matrix(), (cos(a) * q, sin(a) * q, 2), r, .05, "sand_hi", n=5) for q, r in ((.62, .13), (1.05, .10))]
    return m
# ---------------------------------------------------------------- lagoon stone
def ablk(m, size, at, rot=(0, 0, 0), wob=.10, bevel=.28, **k): t = m.rng.uniform(-.05, .04); return m.box(size, at, rot, **{**dict(col=c(AQ["col"]) * (1 + t), hi=AQ["hi"], lo=c(AQ["lo"]) * (1 + t), bevel=bevel, wob=wob), **k})
def drum(m, x, y, z, r, h, n=10, rot=None): m.lathe([(0, 0), (r - .22, 0), (r, .22), (r * .985, h - .22), (r * .985 - .22, h), (0, h)], (x + m.rng.uniform(-.07, .07), y + m.rng.uniform(-.07, .07), z), rot or (0, 0, m.rng.random()), n, smooth=False, **{**AQ, "col": P["aqua"] * m.rng.uniform(.95, 1.04)})
def lagoon_arch():
    m = Model("LagoonArch", 14)
    for s in (-1, 1):
        x = s * 9.45; ablk(m, (5.0, 6.4, 1.7), (x, 0, -.6), bevel=.3); ablk(m, (4.6, 5.4, .8), (x, 0, 1.05), bevel=.22, wob=.05); z = 1.8
        for h in ((3.3, 3.0, 3.2) if s < 0 else (2.9, 3.4, 3.2)): drum(m, x, 0, z, 2.08, h + .03, 10); z += h
        m.lathe([(1.8, 0), (2.05, .3), (2.45, .75), (2.45, 1.0)], (x, 0, z - .04), n=12, smooth=False, **AQ); ablk(m, (4.95, 5.2, 1.0), (x, 0, z + .75), bevel=.2, wob=.05)      # up to z 13.05
    for x, w, dz in ((-8.0, 7.7, 0), (0, 8.2, .12), (8.0, 7.7, -.05)): ablk(m, (w, 4.7, 2.95 + dz), (x, 0, 13.0), bevel=.3)
    ablk(m, (12.0, 5.9, 1.25), (-5.9, 0, 15.85), bevel=.25, wob=.06); ablk(m, (8.2, 5.9, 1.3), (4.3, 0, 15.8), bevel=.25, wob=.08); m.rock((3.0, 5.0, 1.3), (9.6, 0, 15.75), col="aqua", cuts=4, seed=5)
    ablk(m, (8.6, 4.4, 1.3), (-1.0, 0, 17.0), bevel=.25, wob=.08); m.rock((3.4, 3.9, 1.3), (-7.6, .2, 17.0), col="aqua", cuts=4, seed=2)
    for b in (0, 1):      # a scallop in relief on both faces of the middle stone
        with moved(m, Matrix.Rotation(PI * b, 4, "Z")): valve(m, mat((0, -2.28, 13.35), (PI / 2, 0, 0)), 1.15, .62, .1, 5, (.05, .5, .85, 1), sx=1.1)
    moss(m, (-9.3, -.6, 16.95), 2.7, 2.7, .7, .55); moss(m, (2.8, .7, 18.15), 1.9, 1.8, .6, .4, 10); moss(m, (6.6, .3, 16.95), 1.9, 2.8, .6, .5); drips(m, -11.2, -7.6, -2.98, 16.9, 3, 1.9); drips(m, -10.6, -8.4, 2.98, 16.9, 2, 1.7); drips(m, 5.2, 8.0, 2.98, 16.8, 2, 1.6); drips(m, 5.4, 7.8, -2.98, 16.8, 2, 1.3)
    with moved(m, mat((-10.6, -3.4, -.1), (0, 0, .5), .55)): branchy(m, "cpink", LA, n=5, knobs=1, lite=True)
    with moved(m, mat((10.4, 3.2, -.1), (0, 0, 2), .55)): branchy(m, "cviolet", LA, n=5, knobs=1, lite=True)
    with moved(m, mat((10.6, -3.4, -.1), (0, 0, 0), .52)): brain(m, 2.1, 3.0, 4, 5, col="corange")
    with moved(m, mat((-10.2, 3.5, -.1), (0, 0, 0), .48)): brain(m, 2.1, 3.0, 4, 5, col="cpink")
    moss(m, (-8.2, -2.7, 1.1), 1.3, .9, .4, .4, 9); moss(m, (8.6, 2.8, 1.1), 1.4, .8, .4, .4, 9); return m
def lagoon_column():
    m = Model("LagoonColumn", 15); ablk(m, (5.7, 5.7, 1.6), (0, 0, -.6), bevel=.3); ablk(m, (4.9, 4.9, .8), (0, 0, .95), bevel=.22, wob=.05); z = 1.7
    for h in (3.2, 2.9, 1.9): drum(m, 0, 0, z, 1.95, h, 10); z += h - .03
    n = 10; r = 1.92; bm = bmesh.new(); A = [bm.verts.new((r * cos(TAU * i / n), r * sin(TAU * i / n), 0)) for i in range(n)]; B = [bm.verts.new((v.co.x * .97, v.co.y * .97, 1.3 + .85 * cos(TAU * i / n - 2.3) + (.35 if i % 3 == 0 else -.1))) for i, v in enumerate(A)]; bm.faces.new(A[::-1]); ce = bm.verts.new((-.2, .2, 1.3))
    for i in range(n): j = (i + 1) % n; bm.faces.new([A[i], A[j], B[j], B[i]]); bm.faces.new([B[i], B[j], ce])
    bevel_(bm, .16); m.add(bm, M=mat((0, 0, z - .03), (0, 0, .3)), **AQ); moss(m, (.75, -.6, z + .95), 1.35, 1.35, .5, .6, 10); drips(m, .1, 1.1, -1.86, z + .8, 2, 1.7, .3)
    m.rock((1.7, 1.6, 1.3), (-2.5, -2.4, .7), (0, 0, .5), col="aqua", cuts=3, seed=4); moss(m, (-2.0, 1.6, .95), 1.0, 1.2, .4, .3, 9)
    with moved(m, mat((2.2, -2.2, .75), (0, 0, .4), .42)): branchy(m, "cpink", LA, n=5, knobs=1, lite=True)
    with moved(m, mat((1.9, 2.3, .8), (0, 0, .4), .36)): brain(m, 2.1, 3.0, 4, 5, col="cviolet")
    return m
def lagoon_lantern():
    m = Model("LagoonLantern", 16); ablk(m, (2.9, 2.9, 1.0), (0, 0, -.4), bevel=.18, wob=.04); ablk(m, (2.3, 2.3, .6), (0, 0, .55), bevel=.14, wob=.03); m.lathe([(.98, 1.1), (.78, 1.6), (.66, 3.4), (.62, 5.0), (.80, 5.3)], n=8, smooth=False, **AQ); m.lathe([(.85, 3.05), (1.0, 3.2), (1.0, 3.55), (.85, 3.7)], n=8, smooth=False, col="aqua_hi", lo="aqua")
    n = 24; rb = lambda a, i: 1 + (.05 if i < 2 else .10) * cos(6 * a); wlathe(m, [(.55, 5.2), (1.15, 5.65), (1.52, 6.5), (1.60, 7.15), (1.38, 7.12), (1.1, 6.2), (0, 5.9)], n=n, rad=rb, dz=lambda a, i: .26 * cos(6 * a) if i in (3, 4) else 0, cols=("cpink_lo", "cpink", "cpink_hi"), shade=lambda j, i: .28 if j % 4 == 2 else 0)
    m.on("Glow", material="Neon", ao=False); r = 1.24; m.lathe([(0, -r)] + [(r * cos(t), r * sin(t)) for t in np.linspace(-1.15, 1.2, 7)] + [(0, r)], (0, 0, 7.6), n=12, col="FFF3EA", hi="FFFFFF", lo="FFD6EC"); m.on("Main"); moss(m, (.7, -.7, 1.12), .75, .7, .25, .2, 8); return m
def stonecat(m, S, collar="cpink", M=Matrix()):
    """a sitting cat, 8.6 high, eyes happily closed, facing the front"""
    with moved(m, M @ mat((0, 0, -7.2))):
        m.lathe([(2.05, 7.2), (2.3, 7.7), (2.25, 8.6), (1.85, 9.8), (1.45, 10.8), (1.2, 11.6)], n=12, sy=.95, **S)
        for x in (-1, 1): m.ball((.55, .72, .42), (x * .62, -1.95, 7.65), sub=1, **S); m.tube([(x * .56, -.85, 10.7), (x * .60, -1.42, 9.7), (x * .62, -1.72, 8.7), (x * .62, -1.75, 7.6)], [.30, .50, .50, .46], 6, **S); m.ball((.85, 1.25, .95), (x * 1.75, -.35, 8.05), sub=1, **S)
        m.tube([(.6, 1.9, 7.7), (2.1, 1.9, 7.65), (2.9, .5, 7.62), (2.65, -1.0, 7.65), (1.9, -1.9, 7.75)], [.5, .52, .5, .46, .30], 6, **S); m.ball((2.45, 2.05, 1.95), (0, -.25, 12.7), sub=2, **S)
        y = lambda px, pz: -.25 - 2.0 * math.sqrt(max(0, 1 - (px / 2.45) ** 2 - ((pz - 12.7) / 1.95) ** 2))
        for x in (-1, 1):
            ear(m, (x * 1.35, -.1, 13.75), 1.9, 2.0, 1.3, (0, x * .30, 0), inner="blossom", **S); pt = [(x * 1.0 + .46 * cos(a), 12.72 + .30 * sin(a)) for a in np.linspace(.1, PI - .1, 6)]; m.tube([(a, y(a, b) - .02, b) for a, b in pt], [.05, .10, .11, .11, .10, .05], 4, col="iron", hi="iron"); m.ball((.30, .10, .18), (x * 1.55, y(1.55, 12.12) + .02, 12.12), (0, 0, x * .6), sub=1, col="blossom", hi="blossom_hi")
            pt = [(x * .02, 12.17), (x * .14, 12.02), (x * .30, 11.99), (x * .42, 12.10)]; m.tube([(a, y(a, b) - .02, b) for a, b in pt], [.06, .07, .07, .04], 3, col="iron", hi="iron")
        m.ball((.17, .12, .12), (0, y(0, 12.30) - .03, 12.30), sub=1, col="pink", hi="pink_hi"); m.lathe([(1.35, 10.72), (1.62, 10.80), (1.68, 11.0), (1.55, 11.2), (1.3, 11.22)], n=12, **kw(collar))
def lagoon_fountain():
    m = Model("LagoonFountain", 17); K = {**AQ}; m.cyl(11.7, .9, (0, 0, -.4), n=22, bevel=0, **K); ringstones(m, 10.2, 12.1, -.4, 1.12, 18, segs=1, bevel=.16, **K)
    m.lathe([(8.9, .4), (9.1, 1.0), (8.7, 1.25), (8.7, 1.9), (7.6, 1.9), (7.5, .9), (4, .9)], n=20, smooth=False, **K); ringstones(m, 7.5, 9.35, 1.85, .7, 16, segs=1, bevel=.18, col="aqua_hi", hi="F2FFFA", lo="aqua")
    m.lathe([(4.6, .8), (4.5, 1.9), (3.9, 2.4), (3.9, 3.2)], n=16, smooth=False, **K)
    ns = (.06, .42, .78, 1.0); clam(m, 6.2, 2.9, 1.42, 5.3, .0, y=-.4, ribs=9, sub=1, sx=1.14, th=.42, ns=ns, up=5.7)
    m.lathe([(4.7, .1), (4.3, .5), (2.4, .85), (0, .95)], (0, -.5, 3.9), n=16, sx=1.12, col="sand", hi="sand_hi", lo="sand_lo")
    S = dict(col="CDEBE6", hi="FBFFFC", lo="86B4C8"); stonecat(m, S, M=mat((0, 1.9, 4.45), sc=.98)); m.on("Glow", material="Neon", ao=False); r = 1.95; pr = [(0, -r)] + [(r * cos(t), r * sin(t)) for t in np.linspace(-1.2, 1.25, 8)] + [(0, r)]; m.lathe(pr, (0, -3.0, 6.0), n=16, col="FFF3EA", hi="FFFFFF", lo="FFD6EC"); m.on("Main")
    for a, s, q, col in ((-2.45, .62, .2, "cpink"), (.62, .66, 1.0, "cviolet")):
        with moved(m, mat((cos(a) * 10.0, sin(a) * 10.0, .5), (0, 0, q), s)): branchy(m, col, LA, n=5, knobs=1, lite=True)
    for a, s, col in ((-.55, .62, "corange"), (1.9, .6, "cpink")):
        with moved(m, mat((cos(a) * 10.4, sin(a) * 10.4, .5), sc=s)): brain(m, 2.1, 3.0, 4, 5, col=col)
    m.on("Water", transparency=.15, ao=False); n = 24; L = m.L.setdefault("Water", dict(v=[], f=[], c=[], s=[])); L["v"] += [(r_ * cos(TAU * i / n), r_ * sin(TAU * i / n), 1.75) for r_ in (3.8, 6.2, 7.65) for i in range(n)]
    for k, (a, b) in enumerate((("water", "water"), ("water", "foam"))):
        for i in range(n): j = (i + 1) % n; L["f"].append([k * n + i, (k + 1) * n + i, (k + 1) * n + j, k * n + j]); L["c"].append([c(a), c(b), c(b), c(a)]); L["s"].append(True)
    m.on("Main"); return m
# ---------------------------------------------------------------- crystals
XP = ("xpink_lo", mix(P["xpink_lo"], P["xpink"], .75), "xpink", mix(P["xpink"], P["xpink_hi"], .55), "xpink_hi"); XB = ("xblue_lo", mix(P["xblue_lo"], P["xblue"], .75), "xblue", mix(P["xblue"], P["xblue_hi"], .55), "xblue_hi")
def crystal(m, M, h, r, cols, n=6, bevel=.07, tip=.26, foot=.78, both=False, z0=0):
    """a hexagonal crystal with a cut point: deep at the foot, nearly white at the tip, every facet its own tone, light edges"""
    g = m.rng; bm = bmesh.new(); q = g.random() * 6; sh = [h * (1 - tip * g.uniform(.72, 1.25)) for _ in range(n)]; A = [bm.verts.new((r * foot * cos(TAU * i / n), r * foot * sin(TAU * i / n), z0)) for i in range(n)]; B = [bm.verts.new((r * cos(TAU * i / n), r * sin(TAU * i / n), sh[i])) for i in range(n)]; T = bm.verts.new((r * .22 * cos(q), r * .22 * sin(q), h))
    for i in range(n): j = (i + 1) % n; bm.faces.new([A[i], A[j], B[j], B[i]]); bm.faces.new([B[i], B[j], T])
    if both: E = bm.verts.new((0, 0, z0 - r * 1.1)); [bm.faces.new([A[(i + 1) % n], A[i], E]) for i in range(n)]
    else: bm.faces.new(A[::-1])
    if bevel: bevel_(bm, r * bevel)
    ed = bm.faces.layers.int.get("edge"); lowz = z0 - (r * 1.1 if both else 0)
    def fn(co, f):
        t = (co.z - lowz) / (h - lowz); k = ramp(cols, t)
        if ed and f[ed]: return mix(k, c(cols[-1]), .5)
        a = math.atan2(f.normal.y, f.normal.x); w = .5 + .5 * sin(a * 1.0 + q + (1.2 if f.normal.z > .15 else 0)); return mix(k * (.90, .87, .96) if w < .5 else k, c(cols[-1]), .30 * max(0, w - .5) * 2 * (.4 + .6 * t))
    put(m, bm, fn, M)
def cluster(m, spec, at=(0, 0, 0), cols=XP):
    """spec: (angle, distance, lean, height, radius[, cols, bevel])"""
    for s in spec: a, d, t, h, r = s[:5]; crystal(m, tilt((at[0] + cos(a) * d, at[1] + sin(a) * d, at[2]), a, t, m.rng.random()), h, r, s[5] if len(s) > 5 and s[5] else cols, bevel=s[6] if len(s) > 6 else .07 if r > .8 else 0)
def crystal_big(name, cols, seed):
    m = Model(name, seed); g = -1 if seed % 2 else 1
    cluster(m, [(g * 1.2, .3, .05, 17.3, 2.05), (g * .1, 2.1, .30, 12.6, 1.55), (g * 2.7, 2.2, .27, 13.8, 1.65), (g * -1.35, 2.3, .34, 9.6, 1.35), (g * 1.5, 2.6, .36, 9.2, 1.3), (g * -2.4, 3.0, .52, 6.6, 1.0, None, 0), (g * -.5, 3.3, .55, 5.6, .9, None, 0)], (0, 0, .3), cols)
    for i, (a, d, s, h) in enumerate(((-1.2, 3.3, 3.6, 1.9), (.4, 3.4, 3.7, 2.1), (1.9, 3.2, 3.8, 2.0), (3.4, 3.4, 3.8, 1.8), (0, 0, 5.4, 2.3))): m.rock((s, s * .92, h), (cos(a) * d, sin(a) * d, -.6), (0, 0, a), col="vrock", cuts=3, seed=seed + i)
    return m
def crystal_mid(name, cols, seed):
    m = Model(name, seed); g = -1 if seed % 2 else 1; cluster(m, [(g * 2.0, .2, .08, 9.7, 1.35), (g * .2, 1.4, .33, 7.0, 1.0), (g * 3.0, 1.4, .36, 6.2, .95), (g * -1.3, 1.5, .42, 4.9, .85), (g * 1.5, 1.8, .45, 4.2, .75, None, 0)], (0, 0, .2), cols)
    for i, (a, d, s, h) in enumerate(((-1.0, 2.0, 2.4, 1.3), (1.0, 2.0, 2.5, 1.5), (2.9, 2.0, 2.6, 1.4), (0, 0, 3.4, 1.6))): m.rock((s, s * .92, h), (cos(a) * d, sin(a) * d, -.5), (0, 0, a), col="vrock", cuts=3, seed=seed + i)
    return m
def crystal_small(name, cols, seed):
    m = Model(name, seed); g = -1 if seed % 2 else 1; cluster(m, [(g * 1.7, .1, .10, 3.9, .68), (g * .1, .75, .42, 2.8, .5), (g * 3.0, .75, .46, 2.5, .48, None, 0), (g * -1.4, .8, .5, 2.0, .42, None, 0)], (0, 0, .1), cols); m.rock((2.5, 2.3, .95), (0, 0, -.4), col="vrock", cuts=3, seed=seed); return m
# ---------------------------------------------------------------- mushrooms
def mushroom(m, at, H, R, col, bend=(0, 0), tl=(0, 0), n=18, r=None, spots=9, skirt=True, k=5, dome=.72, seed=0):
    """H = height over all, R = cap radius, bend = where the top stands, tl = tilt of the cap"""
    x, y, z = at; r = r or R * .21; h = H - R * dome * .98; bx, by = bend; ns = max(6 if n > 10 else 5, n // 2)
    limb(m, spl([(x, y, z - .5, r * 1.75), (x + bx * -.10, y - by * .1, z + h * .10, r * 1.28), (x + bx * .12, y + by * .1, z + h * .5, r * .95), (x + bx * .75, y + by * .75, z + h * .85, r * .98), (x + bx, y + by, z + h + R * .1, r * 1.15)], 2 if n > 10 else 1), ("mstem_lo", mix(P["mstem_lo"], P["mstem"], .75), "mstem", "mstem_hi", "mstem"), ns, end="point")
    M = mat((x + bx, y + by, z + h), (tl[1], tl[0], 0)); g = 2 * n if n > 10 else n + n % 2; ri = r
    bm = bmesh.new(); G = [[bm.verts.new((q * cos(TAU * j / g), q * sin(TAU * j / g), zz * R + (.022 * R if j % 2 else -.012 * R) * w)) for j in range(g)] for q, zz, w in ((ri, .10, .3), (R * .56, .06, 1.2), (R * .93, .03, 1))[::1 if n > 10 else 2]]; ev = {v.co.copy().freeze(): (j % 2, i) for i, o in enumerate(G) for j, v in enumerate(o)}
    for a, b in zip(G, G[1:]): [bm.faces.new([a[(j + 1) % g], b[(j + 1) % g], b[j], a[j]]) for j in range(g)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
    if sum(f.normal.z for f in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    put(m, bm, lambda co, f: mix(P["gill_lo"], P["gill"], (.95, .12)[ev[co.copy().freeze()][0]] * (.6 + .2 * ev[co.copy().freeze()][1])), M)
    tree, _ = wlathe(m, ([(R * .86, R * .055), (R * .94, -R * .035), (R * 1.01, R * .02), (R * 1.0, R * .16), (R * .90, R * dome * .50)] if n > 8 else [(R * .88, -R * .03), (R * 1.01, R * .06), (R * .92, R * dome * .48)]) + ([(R * .68, R * dome * .79), (R * .36, R * dome * .95)] if n > 10 else [(R * .55, R * dome * .84)]) + [(0, R * dome)], n=n, rad=lambda a, i: 1 + .018 * sin(3 * a + seed) + .012 * sin(5 * a), dz=lambda a, i: (-.025 * R * sin(2 * a + seed) if i < 4 else 0), cols=(mix(P[col + "_lo"], P[col], .15), mix(P[col + "_lo"], P[col], .8), col, mix(P[col], P[col + "_hi"], .55), col + "_hi"), M=M, ret=True)
    for i in range(spots):
        a = i * 2.39996 + seed; e = math.asin(.30 + .66 * (i + .3) / spots); p = (cos(a) * cos(e) * R * 1.3, sin(a) * cos(e) * R * 1.3, sin(e) * R * dome * 1.4); spot(m, tree, M, p, R * (.155, .105, .13, .09)[i % 4], R * .035, "mstem_hi", "white", 7 if n > 10 else 5, far=R)
    if skirt: s = .72; wlathe(m, [(r * .9, h * s + r * .5), (r * 1.45, h * s + r * .05), (r * 1.62, h * s - r * .30), (r * 1.4, h * s - r * .22), (r * .8, h * s + r * .1)][::-1], (x + bx * .62, y + by * .62, z), n=ns, rad=lambda a, i: 1 + .05 * sin(4 * a), cols=("mstem_lo", "mstem", "mstem_hi"))
def giant_pink(): m = Model("MushroomGiantPink", 20); mushroom(m, (-.6, .2, 0), 19.8, 8.9, "mpink", (1.0, -.2), (.06, .05), 22, 1.75, 13, seed=.6); m.on("Main"); small = (3.6, -2.2, 0); mushroom(m, small, 4.6, 2.0, "mpink", (.4, -.3), (.16, .1), 10, .5, 5, False, seed=2); return m
def giant_violet(): m = Model("MushroomGiantViolet", 21); mushroom(m, (.5, 0, 0), 14.8, 7.0, "mviolet", (-1.1, .2), (-.09, .03), 20, 1.45, 12, dome=.62, seed=2.2); mushroom(m, (-3.0, -1.5, 0), 5.2, 2.0, "mviolet", (-.5, -.3), (-.18, .1), 10, .5, 5, False, seed=1); mushroom(m, (3.1, .9, 0), 3.6, 1.5, "mpink", (.4, .2), (.2, -.1), 10, .42, 5, False, seed=4); return m
def mush_mid(): m = Model("MushroomMid", 22); mushroom(m, (-.3, .6, 0), 7.9, 2.75, "mviolet", (.1, .1), (.05, .06), 14, .62, 8, seed=.4); mushroom(m, (1.9, -.5, 0), 5.2, 1.95, "mpink", (.35, -.25), (.16, .10), 10, .5, 6, False, seed=1.7); mushroom(m, (-1.9, -.7, 0), 3.7, 1.55, "mpink", (-.3, -.25), (-.2, .12), 10, .42, 5, False, seed=3.1); return m
def mush_tiny():
    m = Model("MushroomTiny", 23)
    for x, y, h, R, col, t in ((0, .15, 2.0, .72, "mpink", 0), (.85, -.2, 1.35, .55, "mviolet", .25), (-.8, -.1, 1.5, .58, "mpink", -.22), (.25, -.75, .95, .44, "mviolet", .1)): mushroom(m, (x, y, .25), h - .25, R, col, (t * .5, -.05), (t, .08), 8, .17, 3 if h > 1.2 else 2, False, seed=x + 1)
    return m
# ---------------------------------------------------------------- magic trees
def crown(m, clumps, total, size, shape=.8, under=.42):
    """leaf clumps (middle, radii, colour name), like the approved trees but every clump has its own colour"""
    area = [((r[0] * r[1]) ** 1.6 / 2 + (r[0] * r[2]) ** 1.6 / 4 + (r[1] * r[2]) ** 1.6 / 4) ** (1 / 1.6) for _, r, _ in clumps]; z0 = min(a[2] - r[2] for a, r, _ in clumps); z1 = max(a[2] + r[2] for a, r, _ in clumps)
    for i, (at, r, col) in enumerate(clumps):
        Lo, C, H = (c(x) for x in tri(col)); dk = under * (1 - (at[2] - z0) / (z1 - z0)); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); bm.transform(Matrix.Translation(V(at)) @ Matrix.Diagonal((*[x * .87 for x in r], 1))); m.add(bm, mix(Lo, C, .55 - dk * .6), hi=mix(C, H, .15), lo=Lo * .86, smooth=True)
        t = Model("t", m.rng.random()); t.leaves(at, r, int(total * 1.18 * area[i] / sum(area)), size, col, col + "_hi", col + "_lo", core=False, shape=shape); L = t.L["Main"]
        for j in range(0, len(L["v"]), 4):
            vs = L["v"][j:j + 4]; p = np.mean(vs, 0)
            if any(k != i and sum(((p - np.array(a2)) / np.array(r2)) ** 2) < .72 for k, (a2, r2, _) in enumerate(clumps)): continue
            f = j // 2; d = min(dk * .8 + .55 * max(0, .12 - (p[2] - at[2]) / r[2]), .8); cs = [mix(x, Lo, d) for x in (L["c"][f][0], L["c"][f][1], L["c"][f][2], L["c"][f + 1][2])]; a, b, e, g = (np.array(v) for v in vs); u = e - a; q = a + u * .5
            raw(m, [a, q + (b - q) * .92, b + u * .30 - (b - g) * .16, e - u * .02, g + u * .30 + (b - g) * .16, q + (g - q) * .92], [[0, 1, 2, 3], [0, 3, 4, 5]], [cs[0], cs[1], mix(cs[1], cs[2], .7), cs[2], mix(cs[3], cs[2], .6), cs[3]])
VB = ("vbark_lo", mix(P["vbark_lo"], P["vbark"], .8), "vbark", mix(P["vbark"], P["vbark_hi"], .6))
def twisted(m, pts, turns=1.1, n=9, k=2, amp=.20):
    """a trunk wrung like a rope: a three-lobed section that turns on its way up"""
    pr = spl(pts, k); K = len(pr); limb(m, pr, VB, n, end="point", sect=lambda j, i: 1 + amp * cos(3 * (TAU * j / n - turns * TAU * i / K)))
def roots(m, r, n=5, reach=1.9, lift=1.2, q=.3):
    for i in range(n): a = q + TAU * i / n + m.rng.uniform(-.2, .2); x, y = cos(a), sin(a); k = m.rng.uniform(.88, 1.15) * reach; limb(m, [(x * r * .3, y * r * .3, lift, r * .42), (x * r * 1.05, y * r * 1.05, lift * .42, r * .36), (x * r * k, y * r * k, -.35, r * .14)], VB, 5, (.45, .1), "point")
def magic_tree():
    m = Model("MagicTree", 24); twisted(m, [(0, 0, -.5, 1.75), (.5, .1, 1.6, 1.25), (.9, .2, 4, 1.0), (.1, .1, 7, .9), (-.5, 0, 10, .7), (0, 0, 13.4, .5)]); roots(m, 1.6)
    limb(m, spl([(.5, .1, 5.6, .6), (2.8, -.5, 7.0, .5), (5.0, -.4, 9.4, .34)], 2), VB, 6, (.4, .9)); limb(m, spl([(0, .1, 7.0, .55), (-2.6, -.4, 7.8, .46), (-4.9, .1, 9.8, .32)], 2), VB, 6, (.4, .9)); limb(m, spl([(0, .3, 7.4, .5), (.2, 2.4, 8.2, .4), (.1, 4.2, 9.8, .3)], 2), VB, 5, (.4, .9)); m.on("Leaves")
    crown(m, [((5.2, -.6, 10.2), (3.1, 2.9, 1.9), "vleaf"), ((-5.1, 0, 10.4), (3.1, 3.0, 2.0), "vleaf"), ((.3, 4.2, 10.6), (3.5, 2.8, 2.0), "vleaf"), ((-.4, -3.7, 10.4), (3.4, 2.8, 1.9), "vleaf"), ((.2, .1, 13.2), (4.4, 4.2, 2.5), "mleaf"), ((0, 0, 16.0), (2.9, 2.7, 2.0), "pleaf")], 175, 2.7); return m
def magic_teal():
    m = Model("MagicTreeTeal", 25); twisted(m, [(-.6, 0, -.5, 1.45), (-1.0, 0, 1.4, 1.0), (.3, .1, 4.0, .82), (1.0, .1, 6.6, .68), (.0, 0, 9.2, .52), (-.6, 0, 11.6, .4)], 1.3); 
    with moved(m, mat((-.7, 0, 0))): roots(m, 1.3)
    limb(m, spl([(.5, .1, 4.6, .5), (2.6, -.6, 5.2, .42), (4.1, -.6, 6.8, .3)], 2), VB, 6, (.4, .9)); limb(m, spl([(.8, .1, 7.2, .46), (-1.6, .3, 7.4, .4), (-3.4, .3, 8.4, .28)], 2), VB, 6, (.4, .9)); m.on("Leaves")
    crown(m, [((4.1, -.7, 7.7), (2.5, 2.4, 1.6), "tleaf"), ((-3.8, .3, 9.2), (2.7, 2.6, 1.7), "tleaf"), ((-.5, 0, 12.2), (3.3, 3.1, 2.4), "tleaf"), ((1.5, 1.7, 10.7), (2.3, 2.1, 1.6), "tleaf"), ((1.0, -1.8, 10.5), (2.2, 1.9, 1.5), "tleaf")], 180, 2.35); return m
# ---------------------------------------------------------------- small magic plants
def glow_flowers():
    m = Model("GlowFlowers", 26).on("Leaves")
    for i, (x, y, h, a, col) in enumerate(((0, .2, 3.5, -.6, "xblue"), (.75, -.1, 2.7, -.2, "mpink"), (-.75, .1, 2.9, 3.5, "mpink"), (.15, -.6, 2.0, -1.4, "xblue"))):
        d = (cos(a), sin(a)); tip = (x + d[0] * .72, y + d[1] * .72, h - .42); limb(m, spl([(x * .5, y * .5, -.15, .09), (x * .9, y * .9, h * .6, .075), (x + d[0] * .14, y + d[1] * .14, h - .12, .07), (x + d[0] * .42, y + d[1] * .42, h, .065), (x + d[0] * .64, y + d[1] * .64, h - .16, .06), (*tip, .06)], 1), ("vfern_lo", "sgrass", "sgrass"), 4, end="point")
        C = (mix(P[col], [1, 1, 1], .72), mix(P[col], [1, 1, 1], .30), c(col), mix(P[col], P["cviolet_lo"], .35)); wlathe(m, [(.62, -.98), (.40, -.55), (.27, -.08), (0, .08)], tip, (-.18 * d[1], .18 * d[0], 0), 10, lambda t, i: 1 + (.14 * cos(5 * t) if i == 0 else 0), lambda t, i: -.10 * cos(5 * t) if i == 0 else 0, C); m.ball(.15, (tip[0], tip[1], tip[2] - .80), sub=1, col="glow", hi="white", lo="gold_hi") if i < 3 else None
    blades(m, 8, 1.35, .42, .6, .8, cols=("vfern_lo", "sgrass", "sgrass_hi")); return m
def curl_fern():
    m = Model("CurlFern", 27).on("Leaves"); C = (mix(P["vfern_lo"], P["vfern"], .5), mix(P["vfern_lo"], P["vfern"], .85), "vfern", mix(P["vfern"], P["vfern_hi"], .6), "pleaf_hi")
    for i, (a, o, h, k) in enumerate(((-.30, 1.0, 1.9, 1.0), (2.65, 1.0, 2.2, 1.05), (.75, .7, 2.75, .95), (-2.45, .7, 1.35, .85))):
        d = V((cos(a), sin(a), 0)); s = V((-sin(a), cos(a), 0)); R = .56 * k; pr = [(d * .12 - V((0, 0, .15)), .22), (d * o * .30 + V((0, 0, h * .40)), .19), (d * o * .55 + V((0, 0, h * .78)), .17)]; ce = d * (o * .55 + R) + V((0, 0, h * .84))
        for j in range(8): t = j / 7; q = PI * .82 - t * TAU * 1.05; r = R * (1 - .66 * t); pr.append((ce + d * cos(q) * r + V((0, 0, sin(q) * r * 1.05)), .165 - .03 * t))
        limb(m, [(*p, r * k) for p, r in pr], C, 4, (.05, .95))
        for j in (1, 2, 3):      # small leaflets in pairs up the stalk
            f = .5 + j * .55; b = int(f); p = pr[b][0].lerp(pr[b + 1][0], f - b); e = (pr[b + 1][0] - pr[b][0]).normalized(); w = (.6, .56, .50, .40)[j] * k; u = ramp(C, .15 + .14 * j)
            for g in (-1, 1): raw(m, [p - e * .13, p + s * g * w * .55 - e * .08, p + s * g * w + e * w * .55, p + s * g * w * .4 + e * w * .55, p + e * .15], [[0, 1, 2, 3, 4]], [u * .85, u, mix(u, P["vfern_hi"], .6), mix(u, P["vfern_hi"], .3), u])
    blades(m, 5, 1.0, .46, .45, .9, cols=("vfern_lo", "vfern", "vfern_hi")); return m
def crystal_grass():
    m = Model("CrystalGrass", 28).on("Leaves"); blades(m, 8, 1.95, .42, .5, .85, cols=("vfern_lo", "sgrass", "sgrass_hi")); blades(m, 5, 1.6, .40, .35, .8, (.1, -.1), cols=("vfern_lo", "vfern", "vfern_hi"))
    for a, d, t, h, r, col in ((-1.2, .45, .35, 1.25, .2, XP), (2.4, .5, .4, 1.1, .18, XB), (.5, .5, .4, .95, .17, XP)): crystal(m, tilt((cos(a) * d, sin(a) * d, -.15), a, t), h, r, col, 5, 0)
    return m
# ---------------------------------------------------------------- crystal garden, big
def crystal_arch():
    m = Model("CrystalArch", 29); R_ = dict(col="vrock", cuts=3)
    for s in (-1, 1): m.rock((8.2, 9.0, 7.4), (s * 14.5, 0, -.8), (0, 0, .15 * s), seed=11 + s, taper=.86, **R_); m.rock((6.2, 7.0, 7.0), (s * 14.0, .1, 5.2), (0, 0, -.2 * s), seed=21 + s, taper=.90, **R_); m.rock((4.4, 5, 3.2), (s * 16.4, -2.6 * s, -.6), (0, 0, .5), seed=31 + s, **R_); m.rock((3.2, 3.4, 2.4), (s * 12.6, 4.0 * s, -.6), (0, 0, 1.2), seed=41 + s, **R_)
    n = 7
    for i in range(n):
        a = PI * (.06 + .88 * (i + .5) / n); rx, rz = 13.9, 11.2; z = 9.2 + sin(a) * rz; x = cos(a) * rx; th = math.atan2(sin(a) * rx, cos(a) * rz * 1.0); th = math.atan2(sin(a) / rz, cos(a) / rx); L = 7.2 + (.5 if i == 3 else 0); D = (7.6 if 0 < i < 6 else 6.8) + (i % 2) * .8; H = 6.2 + (i % 3 == 1) * .7
        m.rock((L, D, H), (x - cos(th) * H * .5, (i % 2 - .5) * .5, z - sin(th) * H * .5), (0, PI / 2 - th, 0), seed=52 + i, taper=.92, **R_)
    m.rock((5.5, 5.4, 2.6), (-3.2, .3, 21.4), (0, -.12, .3), seed=71, **R_); m.rock((3.4, 3.6, 2.4), (4.2, -.4, 21.2), (0, .2, .8), seed=73, **R_)
    cluster(m, [(1.2, .1, .06, 5.0, .85, XP), (-.4, .8, .42, 3.6, .62, XP), (2.9, .8, .45, 3.2, .6, XP, 0), (-2.0, .7, .5, 2.6, .5, XP, 0)], (6.6, -1.2, 20.0)); cluster(m, [(1.6, .1, .3, 5.2, .9, XB), (3.0, .8, .6, 3.8, .65, XB), (.1, .8, .2, 3.2, .55, XB, 0)], (-11.6, -1.0, 16.9))
    cluster(m, [(-1.6, .1, .28, 6.0, 1.0, XB), (-.2, 1.0, .4, 4.0, .75, XB), (-2.8, 1.0, .45, 3.6, .7, XP), (-1.4, 1.5, .7, 2.8, .55, XP, 0)], (11.8, -3.9, .2)); cluster(m, [(-1.6, .1, .28, 5.0, .9, XP), (-.2, 1.0, .45, 3.4, .65, XP), (-2.8, 1.0, .45, 3.0, .6, XB, 0)], (-13.2, -4.4, .2)); cluster(m, [(1.6, .1, .26, 5.6, .95, XP), (.2, 1.0, .45, 3.8, .7, XP), (2.9, 1.0, .45, 3.2, .65, XB, 0)], (-13.4, 4.2, .2)); cluster(m, [(1.6, .1, .3, 4.0, .75, XB), (.4, .8, .5, 2.8, .55, XB, 0)], (14.8, 4.2, .2)); cluster(m, [(1.7, .1, .5, 4.2, .75, XP), (.6, .7, .7, 3.0, .55, XP, 0)], (3.6, 2.0, 21.2))
    return m
def crystal_lantern():
    m = Model("CrystalLantern", 30); m.rock((2.9, 2.7, 1.2), (-1.0, 0, -.5), col="vrock", cuts=3, seed=3); W = dict(col=mix(P["wood"], P["vbark"], .35), hi=mix(P["wood_hi"], P["vbark_hi"], .25), lo=mix(P["wood_lo"], P["vbark_lo"], .5))
    m.box((.95, .95, 9.4), (-1.0, 0, 0), bevel=.14, wob=.03, taper=.86, **W); m.box((1.25, 1.25, .5), (-1.0, 0, 9.3), bevel=.15, **W); m.box((3.7, .62, .66), (.55, 0, 8.25), bevel=.13, wob=.03, **W); m.box((.42, .42, 2.3), (-.55, 0, 6.55), (0, .75, 0), bevel=.08, **W)
    x = 1.65; m.tube([(x, 0, 8.4), (x, 0, 7.0)], .09, 5, **IRON); m.cyl(.42, .3, (x, 0, 6.75), n=6, r2=.22, bevel=.05, **IRON); m.lathe([(.98, 6.12), (1.0, 6.3), (.52, 6.8), (0, 6.95)], (x, 0, 0), n=6, smooth=False, **IRON)
    for i in range(6): a = TAU * i / 6; m.tube([(x + cos(a) * .90, sin(a) * .90, 6.25), (x + cos(a) * .93, sin(a) * .93, 5.55), (x + cos(a) * .72, sin(a) * .72, 5.0)], .075, 3, **IRON) if i % 2 == 0 else None
    m.on("Glow", material="Neon", ao=False); bm = bmesh.new(); rr = [[bm.verts.new((q * cos(TAU * i / 6), q * sin(TAU * i / 6), z)) for i in range(6)] for q, z in ((.52, 6.4), (.82, 5.75), (.70, 4.9))]; e = bm.verts.new((0, 0, 3.75))
    for a, b in zip(rr, rr[1:]): [bm.faces.new([a[(i + 1) % 6], a[i], b[i], b[(i + 1) % 6]][::-1]) for i in range(6)]
    [bm.faces.new([rr[2][i], rr[2][(i + 1) % 6], e]) for i in range(6)]; bm.faces.new(rr[0]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); put(m, bm, lambda co, f: ramp(("B07BFF", "D9A8FF", "F6E2FF"), (co.z - 3.75) / 2.6) * (1 if f.normal.x > 0 else .94), mat((x, 0, 0))); m.on("Main")
    cluster(m, [(-1.9, .1, .3, 1.9, .36, XP, 0), (-.6, .4, .5, 1.5, .3, XB, 0)], (-.7, -1.0, -.1)); cluster(m, [(1.9, .1, .3, 1.9, .34, XB, 0)], (-1.4, .9, -.1)); return m
def mine_cart():
    m = Model("MineCart", 31); W = dict(col=mix(P["wood"], P["vbark"], .3), hi=mix(P["wood_hi"], P["vbark_hi"], .2), lo=mix(P["wood_lo"], P["vbark_lo"], .45))
    for i in range(6): m.box((1.0, 6.2, .62), (-5 + i * 2 + m.rng.uniform(-.08, .08), m.rng.uniform(-.1, .1), -.3), (0, 0, m.rng.uniform(-.03, .03)), bevel=.1, wob=.03, **W)
    for y in (-1.75, 1.75): m.box((12, .42, .5), (0, y, .27), bevel=.09, **IRON)
    for x in (-1.75, 1.75):
        m.cyl(.16, 4.0, (x, 2.0, 1.45), FRONT, n=5, bevel=0, **IRON)
        for y in (-1, 1): m.cyl(.85, .42, (x, y * 1.75 + .21, 1.6), FRONT, n=10, bevel=.1, **IRON); m.cyl(.32, .2, (x, y * 1.96 + (.0 if y < 0 else .2), 1.6), FRONT, n=6, bevel=0, col="gold", hi="gold_hi", lo="gold_lo")
    m.box((5.6, 2.9, .5), (0, 0, 1.95), bevel=.1, **IRON); lx, ly, h, z = 5.4, 3.7, 2.35, 2.4; fl = 1.2
    m.box((lx, ly, h), (0, 0, z), bevel=.1, taper=fl, **{**W, "col": P["vbark_lo"], "hi": "vbark_lo"})      # dark core, planks over it
    sl = math.atan(lx * (fl - 1) / 2 / h); sl2 = math.atan(ly * (fl - 1) / 2 / h)
    for r in range(3):
        zz = z + .06 + r * .78; t = (zz + .36 - z) / h * (fl - 1) + 1
        for g in (-1, 1): m.box((lx * t + .1, .22, .70), (0, g * (ly * t / 2 + .02), zz), (g * -sl2, 0, 0), bevel=.07, wob=.02, **W); m.box((.22, ly * t + .1, .70), (g * (lx * t / 2 + .02), 0, zz), (0, g * sl, 0), bevel=.07, wob=.02, **W)
    lt, wt = lx * fl, ly * fl
    for g in (-1, 1): m.box((lt + .7, .5, .48), (0, g * wt / 2, z + h - .15), bevel=.1, **IRON); m.box((.5, wt - .4, .46), (g * lt / 2, 0, z + h - .14), bevel=.1, **IRON)
    for gx in (-1, 1):
        for g in (-1, 1): m.box((.5, .16, h + .1), (gx * 1.7, g * (ly * (1 + fl) / 4 + .20), z - .05), (g * -sl2, 0, 0), bevel=0, **IRON); m.ball(.17, (gx * 1.75, g * (ly * (1 + fl) / 4 + .30), z + h * .5), sub=1, col="gold", hi="gold_hi")
    m.rock((6.3, 4.3, 1.3), (0, 0, z + h - .75), col="vrock", taper=.7, cuts=2, seed=4, bevel=.08); zc = z + h - .5
    cluster(m, [(1, 0, .1, 2.6, .62, XP), (.2, 1.5, .42, 2.1, .52, XB), (3.0, 1.5, .45, 2.2, .55, XB), (-1.3, .8, .5, 1.7, .46, XP, 0), (1.6, .8, .45, 1.8, .46, XB, 0), (3.3, .6, .15, 1.9, .42, XP, 0), (-.5, 1.6, .7, 1.5, .4, XP, 0), (2.5, 1.9, .7, 1.4, .38, XP, 0)], (0, 0, zc)); return m
CAT = ("6A3DC4", "9C62EE", "9A8CF8", "78BDF8", "8DE9F6", "EFFFFF")
def facet_body(parts, tris, voxel=.28):
    """one closed body out of overlapping balls and limbs, cut down to a few hundred big facets, the same on both sides"""
    t = Model("t"); [f(t) for f in parts]; L = t.L["Main"]; me = bpy.data.meshes.new("t"); me.from_pydata(L["v"], [], L["f"]); o = bpy.data.objects.new("t", me); bpy.context.scene.collection.objects.link(o)
    a = o.modifiers.new("r", "REMESH"); a.mode = "VOXEL"; a.voxel_size = voxel; s = o.modifiers.new("s", "SMOOTH"); s.factor = .5; s.iterations = 5; dg = bpy.context.evaluated_depsgraph_get(); n = len(o.evaluated_get(dg).data.polygons) * 2; d = o.modifiers.new("d", "DECIMATE"); d.ratio = tris / n; d.use_symmetry = True; d.symmetry_axis = "X"; d.use_collapse_triangulate = True
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); bm = bmesh.new(); bm.from_mesh(o.evaluated_get(dg).data); bpy.data.objects.remove(o); return bm
def crystal_cat():
    m = Model("CrystalCat", 32); V_ = kw("vrock"); m.cyl(10.9, 1.5, (0, 0, -.5), n=28, bevel=.22, **V_); ringstones(m, 9.4, 11.3, -.5, 1.75, 20, segs=1, bevel=.2, **V_); m.lathe([(7.8, .9), (7.7, 2.1), (7.3, 2.45), (0, 2.5)], n=16, smooth=False, col="vrock_hi", hi=mix(P["vrock_hi"], [1, 1, 1], .35), lo="vrock")
    z = 2.35; S = {}
    B = lambda r, at: (lambda t: t.ball(r, at, sub=3)); T = lambda pts, rad: (lambda t: t.tube(pts, rad, 10))
    parts = [B((4.1, 4.0, 3.7), (0, .7, 3.3)), B((2.9, 2.7, 4.6), (0, -.5, 6.8)), B((2.1, 2.0, 2.4), (0, -.7, 10)), B((3.9, 3.3, 3.05), (0, -1.2, 13.0)), B((1.55, 1.1, 1.0), (0, -3.85, 12.0))]
    for x in (-1, 1): parts += [T([(x * 1.35, -1.6, 8), (x * 1.45, -2.9, 5), (x * 1.45, -3.2, .8)], [1.0, 1.15, 1.05]), B((1.15, 1.6, .95), (x * 1.5, -3.9, .75)), B((1.9, 3.0, 2.6), (x * 3.0, -.3, 2.6)), B((1.1, 1.7, .85), (x * 3.4, -2.9, .7))]
    bm = facet_body(parts, 350); tree = BVHTree.FromBMesh(bm); bmesh.ops.dissolve_limit(bm, angle_limit=.13, verts=bm.verts, edges=bm.edges); bevel_(bm, .075); ed = bm.faces.layers.int.get("edge")
    def fn(co, f):
        t = co.z / 18.5; k = ramp(CAT, t)
        if ed and f[ed]: return mix(k, [1, 1, 1], .42)
        w = .5 + .5 * sin(f.normal.x * 5.1 * (1 if f.normal.x > 0 else -1) + f.normal.y * 3.7 + f.normal.z * 4.3); return mix(k * np.array([.90, .88, .97]), mix(k, [1, 1, 1], .30), w)
    M = mat((0, 0, z)); put(m, bm, fn, M)
    def ears(x):
        A, B_, D, E, T_ = V((-1.8, -.75, -.3)), V((1.8, -.75, -.3)), V((1.25, 1.0, -.3)), V((-1.25, 1.0, -.3)), V((.25 * x, .1, 3.9)); Me = mat((x * 2.15, -1.0, z + 14.95), (.05, x * .30, 0)); bm = bmesh.new(); vs = [bm.verts.new(v) for v in (A, B_, D, E)]; tp = bm.verts.new(T_); [bm.faces.new([vs[i], vs[(i + 1) % 4], tp]) for i in range(4)]; bm.faces.new(vs[::-1]); bevel_(bm, .12); e2 = bm.faces.layers.int.get("edge"); put(m, bm, lambda co, f: mix(ramp(CAT, .80 + .05 * co.z), [1, 1, 1], .4 if f[e2] else .16 * (f.normal.x > 0)), Me)
        n_ = (B_ - A).cross(T_ - A).normalized(); ce = (A + B_) * .36 + T_ * .28; bm = bmesh.new(); o = [ce + (v - ce) * .66 for v in (A, B_, T_)]; lo_ = [bm.verts.new(v - n_ * .05) for v in o]; up_ = [bm.verts.new(ce + (v - ce) * .88 + n_ * .13) for v in o]; bm.faces.new(up_); [bm.faces.new([lo_[i], lo_[(i + 1) % 3], up_[(i + 1) % 3], up_[i]]) for i in range(3)]; put(m, bm, lambda co, f: mix(P["mpink"], P["mpink_hi"], min(1, max(0, .35 + co.z / 3.5))), Me)
    ears(1); ears(-1)
    pr = [(0, 2.2, 1.3, .9), (2.6, 4.2, 1.0, 1.05), (4.9, 2.9, .95, 1.1), (6.0, .3, .95, 1.1), (5.7, -2.5, .95, 1.05), (4.4, -4.6, .95, .95), (3.2, -5.6, 1.0, .75)]; limb(m, [(x, y, a + z, r) for x, y, a, r in pr], (CAT[0], CAT[1], CAT[2], CAT[3], "xpink_hi"), 6, (.1, .9), "point", smooth=False)
    hit = lambda x, a: tree.ray_cast(V((x, -12, a)), V((0, 1, 0)))[0]
    def line(pts, r, n=4, col="4A2C98"): q = [hit(x, a) for x, a in pts]; m.tube([(p.x, p.y - .06, p.z + z) for p in q], [r * k for k in ([.45] + [1] * (len(q) - 2) + [.45])], n, col=col, hi=col, lo=col)
    for x in (-1, 1): line([(x * 1.72 + .82 * cos(a), 12.95 + .55 * sin(a)) for a in np.linspace(.05, PI - .05, 7)], .19); line([(x * .04, 11.88), (x * .25, 11.62), (x * .55, 11.58), (x * .80, 11.80)], .10, 3)
    p = hit(0, 12.35); m.ball((.36, .24, .25), (p.x, p.y - .03, p.z + z), sub=1, col="pink", hi="pink_hi")
    for i in range(8):      # rune plates around the top step
        a = TAU * (i + .5) / 8 - PI / 2
        with moved(m, Matrix.Rotation(a + PI / 2, 4, "Z") @ mat((0, -10.35, 1.24))):
            F = dict(col="xblue_hi", hi="xblue_hi", lo="xblue", bevel=.04)
            if i % 2: pawp(m, .72, (0, 0, 0), (0, 0, 0), h=.10, n=8, **{**F, "bevel": .03})
            else: strip(m, arcpts(.66, .5, TAU - .5, 8), arcpts(.42, .8, TAU - .8, 8, .10), .10, (0, 0, 0), (0, 0, PI / 2), closed=False, **F)
    for i, (a, d, h, cols) in enumerate(((-2.2, 8.4, 4.6, XB), (-.95, 8.4, 3.8, XP), (.15, 8.5, 5.0, XP), (1.25, 8.3, 4.2, XB), (2.25, 8.4, 5.2, XP), (3.3, 8.5, 4.2, XB))): cluster(m, [(a, 0, .16, h, h * .17, cols), (a + 1.7, .75, .42, h * .62, h * .125, cols, 0), (a - 1.7, .75, .45, h * .52, h * .12, cols, 0)], (cos(a) * d, sin(a) * d, 1.0))
    return m
MK = dict(CoralBranchPink=lambda: coral_branch("CoralBranchPink", "cpink", 1), CoralBranchViolet=lambda: coral_branch("CoralBranchViolet", "cviolet", 2), CoralTable=coral_table, CoralBrain=coral_brain, CoralTubes=coral_tubes, CoralFan=coral_fan, CoralBig=coral_big, Kelp=kelp, SeaGrass=sea_grass, Anemone=anemone,
    ShellBig=shell_big, ShellSpiral=shell_spiral, Starfish=starfish, LagoonArch=lagoon_arch, LagoonColumn=lagoon_column, LagoonLantern=lagoon_lantern, LagoonFountain=lagoon_fountain,
    CrystalBigPink=lambda: crystal_big("CrystalBigPink", XP, 1), CrystalBigBlue=lambda: crystal_big("CrystalBigBlue", XB, 2), CrystalMidPink=lambda: crystal_mid("CrystalMidPink", XP, 3), CrystalMidBlue=lambda: crystal_mid("CrystalMidBlue", XB, 4), CrystalSmallPink=lambda: crystal_small("CrystalSmallPink", XP, 5), CrystalSmallBlue=lambda: crystal_small("CrystalSmallBlue", XB, 6),
    MushroomGiantPink=giant_pink, MushroomGiantViolet=giant_violet, MushroomMid=mush_mid, MushroomTiny=mush_tiny, MagicTree=magic_tree, MagicTreeTeal=magic_teal, GlowFlowers=glow_flowers, CurlFern=curl_fern, CrystalGrass=crystal_grass, CrystalArch=crystal_arch, CrystalLantern=crystal_lantern, MineCart=mine_cart, CrystalCat=crystal_cat)
if __name__ == "__main__": main("zone_b", {k: (lambda f=f: cull(f())) for k, f in MK.items()}, cols=int(os.environ.get("COLS", 6)), px=int(os.environ.get("PX", 330)), views=eval(os.environ.get("VIEWS", "((-28, 22), (150, 18))")))
