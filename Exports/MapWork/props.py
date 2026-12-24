# Props of the map (lamps, benches, fences, ruins, fountain ...). Shared helpers here are also used by store.py.
# Run: blender -b -t 2 --factory-startup -P props.py -- [Names] --sheet
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from contextlib import contextmanager
PI = math.pi; FRONT = (PI / 2, 0, 0)      # FRONT turns a flat x-y shape so it stands up and faces the front (-Y)
WOOD = dict(col="wood", hi="wood_hi", lo="wood_lo"); IRON = dict(col="iron", hi="iron_hi", lo="iron_lo"); STONE = dict(col=mix(P["stone"], P["stone_lo"], .22), hi=mix(P["stone_hi"], P["stone"], .35), lo=P["stone_lo"] * .92); RUIN = dict(col=mix(P["stone"], P["rock"], .42), hi=mix(P["stone"], P["stone_hi"], .15), lo=mix(P["rock"], P["rock_lo"], .30)); VIO = dict(col=mix(P["pink_lo"], P["lilac_lo"], .35), hi="pink_hi", lo=mix(P["pink_lo"], P["iron"], .45))

# ---- helpers ----
@contextmanager
def moved(m, M):
    """everything added inside is moved by M afterwards (build it facing the front, then turn it)"""
    n0 = {k: len(L["v"]) for k, L in m.L.items()}; yield
    for k, L in m.L.items():
        for i in range(n0.get(k, 0), len(L["v"])): L["v"][i] = tuple(M @ V(L["v"][i]))
def arcpts(r, a0, a1, n, cx=0, cy=0, ry=None): return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + (ry or r) * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
def block(m, outline, h, at=(0, 0, 0), rot=(0, 0, 0), col="stone", bevel=.12, wob=0, **k):
    """like kit slab, but every edge is bevelled (a stone seen from all sides)"""
    bm = bmesh.new(); q = [(x + m.rng.uniform(-wob, wob), y + m.rng.uniform(-wob, wob)) for x, y in outline]; f = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in q]); f.normal_update()
    if f.normal.z > 0: f.normal_flip()
    e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "z", h) for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bevel_(bm, bevel); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); return m.add(bm, col, M=mat(at, rot), **k)
def strip(m, A, B, h, at=(0, 0, 0), rot=FRONT, col="pink", bevel=.12, closed=False, back=False, **k):
    """a bar with bevelled long edges between the lines A and B (lists of (x, y)), standing h proud: frames, curved mouldings"""
    bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); R = []
    for a, b in zip(A, B):
        a, b = V((*a, 0)), V((*b, 0)); d = (b - a).normalized() * bevel; up = V((0, 0, 1)); R.append([bm.verts.new(p) for p in (a, a + up * (h - bevel), a + d + up * h, b - d + up * h, b + up * (h - bevel), b)])
    for p, q in zip(R, R[1:] + (R[:1] if closed else [])):
        for i in ((0, 2, 4) if bevel == 0 else range(6 if back else 5)): j = (i + 1) % 6; f = bm.faces.new([p[i], p[j], q[j], q[i]]); f[T] = 1 if i in (1, 3) else 0
    if not closed: bm.faces.new(R[0]); bm.faces.new(R[-1][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if not back:      # open at the back: make sure the front really looks forward
        f = max(bm.faces, key=lambda f: f.calc_center_median().z); f.normal_update()
        if f.normal.z < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return m.add(bm, col, M=mat(at, rot), **k)
def pawp(m, r, at, rot=FRONT, h=.15, col="cream", bevel=None, n=12, **k):
    """the paw print used everywhere: a soft three-lobed pad and four toes"""
    M = mat(at, rot); S = []; pad = []
    for i in range(n + 4):
        t = 6.28318 * i / (n + 4) + .2; x = .56 * math.cos(t) * (1 - .26 * math.sin(t)); y = -.26 + .42 * math.sin(t); y += .10 * math.exp(-(x / .17) ** 2) if math.sin(t) < 0 else 0; pad.append((x, y))
    S.append(pad)
    for x, y, a, b, q in ((-.68, .16, .19, .27, .45), (-.25, .58, .20, .29, .14), (.25, .58, .20, .29, -.14), (.68, .16, .19, .27, -.45)):
        S.append([(x + a * math.cos(t) * math.cos(q) - b * math.sin(t) * math.sin(q), y + a * math.cos(t) * math.sin(q) + b * math.sin(t) * math.cos(q)) for t in np.linspace(0, 6.28318, n - 2)[:-1]])
    for o in S:
        bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); C = V((sum(p[0] for p in o) / len(o), sum(p[1] for p in o) / len(o), 0)) * r; b = h * .5 if bevel is None else bevel; R = []
        for z, s in ((0, 0), (h - b * .7, 0), (h, b)): R.append([bm.verts.new((p := V((x * r, y * r, 0))) + (C - p).normalized() * s + V((0, 0, z))) for x, y in o])
        for j in (0, 1):
            for i in range(len(o)): f = bm.faces.new([R[j][i], R[j][(i + 1) % len(o)], R[j + 1][(i + 1) % len(o)], R[j + 1][i]]); f[T] = j
        bm.faces.new(R[2]); m.add(bm, col, M=M, **k)
    return m
def ringstones(m, r0, r1, z, h, n, gap=.10, bevel=.12, wob=.04, segs=2, a0=0, a1=6.28318, **k):
    """a ring (or arc) of separate kerb stones lying flat"""
    k = {**STONE, **k}; d = (a1 - a0) / n; g = gap / r1
    for i in range(n):
        s = a0 + i * d + g; e = a0 + (i + 1) * d - g; j = m.rng.uniform(-wob, wob); t = m.rng.uniform(-.05, .05); m.slab(arcpts(r1 + j, s, e, segs) + arcpts(r0, e, s, segs), h + j, (0, 0, z), bevel=bevel, **{**k, "col": np.clip(c(k["col"]) * (1 + t), 0, 1)})
def ear(m, at, w, h, d, rot=(0, 0, 0), col="stone", inner=None, **k):
    """a cat ear: rounded triangle, thick at the foot, inner side to the front"""
    bm = bmesh.new(); R = []; n = 10
    for t, s in ((0, 1), (.35, .80), (.70, .46), (.92, .18)): R.append([bm.verts.new((w / 2 * s * math.cos(6.28318 * i / n), d / 2 * s * math.sin(6.28318 * i / n) * (1 if math.sin(6.28318 * i / n) > 0 else .55), h * t)) for i in range(n)])
    for a, b in zip(R, R[1:]):
        for i in range(n): bm.faces.new([a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]])
    tp = bm.verts.new((0, 0, h)); [bm.faces.new([R[-1][i], R[-1][(i + 1) % n], tp]) for i in range(n)]; M = mat(at, rot); m.add(bm, col, M=M, smooth=True, **k)
    if inner is not None:
        bm = bmesh.new(); o = [(-.30, .10), (.30, .10), (.24, .34), (.13, .62), (0, .80), (-.13, .62), (-.24, .34)]; vs = []; fr = []
        for x, z in o: s = float(np.interp(z, (0, .35, .70, .92, 1), (1, .80, .46, .18, 0))); q = min(1, abs(x) * 2 / s); y = -d / 2 * .55 * s * math.sqrt(1 - q * q); vs.append(bm.verts.new((x * w, y + .02, h * z))); fr.append(bm.verts.new((x * w * .9, y - .05 * h ** .5, h * (z * .96 + .02))))
        for i in range(len(o)): j = (i + 1) % len(o); bm.faces.new([vs[i], vs[j], fr[j], fr[i]])
        ce = bm.verts.new((0, -d / 2 * .55 * .75 - .05 * h ** .5, h * .38)); [bm.faces.new([fr[i], fr[(i + 1) % len(o)], ce]) for i in range(len(o))]; m.add(bm, inner, M=M, smooth=True)
def lantern(m, at, s=1.0, back="Main", plain=False):
    """chunky lantern, about 2.2 s wide and 3.2 s high; at = middle of its bottom. The glass goes to layer Glow"""
    x, y, z = at; q = 0 if plain else 1; m.on("Main"); m.cyl(.62 * s, .34 * s, (x, y, z), n=8, r2=.85 * s, bevel=q * .06 * s, **IRON); m.box((1.7 * s, 1.7 * s, .22 * s), (x, y, z + .32 * s), bevel=q * .06 * s, **IRON)
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): m.tube([(x + a * .66 * s, y + b * .66 * s, z + .5 * s), (x + a * .90 * s, y + b * .90 * s, z + 2.1 * s)], .13 * s, 4, smooth=False, **IRON)
    m.box((2.35 * s, 2.35 * s, .26 * s), (x, y, z + 2.02 * s), bevel=q * .08 * s, **IRON); m.box((2.0 * s, 2.0 * s, .72 * s), (x, y, z + 2.26 * s), bevel=q * .08 * s, taper=.42, **IRON); m.cyl(.36 * s, .3 * s, (x, y, z + 2.94 * s), n=6, bevel=0, **IRON); m.ball(.24 * s, (x, y, z + 3.36 * s), sub=1, col="gold", hi="gold_hi", lo="gold_lo")
    m.on("Glow", material="Neon", ao=False); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: q = (1.18 if v.co.z < 0 else 1.66) * s; v.co = V((v.co.x * q, v.co.y * q, (v.co.z + .5) * 1.56 * s))
    m.add(bm, "glow", hi="FFF6D2", lo="FFD98A", M=mat((x, y, z + .5 * s))); m.on(back)
def blk(m, size, at, rot=(0, 0, 0), wob=.12, bevel=.28, **k):
    """one block of an old wall: slightly uneven, each with its own tint"""
    t = m.rng.uniform(-.055, .045); return m.box(size, at, rot, **{**dict(col=RUIN["col"] * (1 + t), hi=RUIN["hi"] * (1 + t), lo=RUIN["lo"] * (1 + t), bevel=bevel, wob=wob), **k})
def post(m, x, y, h, w=.95, z=-.6): m.box((w, w, h - z - .3), (x, y, z), bevel=.13, wob=.03, taper=.94, **WOOD); m.box((w * 1.16, w * 1.16, .42), (x, y, h - .42), bevel=.14, col="wood_hi", hi="wood_hi", lo="wood")

def cull(m, skip=("Glow", "Water", "Rotor", "Leaves", "Cloth"), ground=True):
    """drops faces nobody can see: those buried inside other solid pieces, and undersides lying in the ground (ground=False for things held in the hand: the rods lost their undersides, 2026-12-22)"""
    vs, fs = [], []
    for k, L in m.L.items():
        if k not in skip: b = len(vs); vs += [V(v) for v in L["v"]]; fs += [[b + i for i in f] for f in L["f"]]
    tree = BVHTree.FromPolygons(vs, fs); rays = [V((q * math.cos(i * 2.39996), q * math.sin(i * 2.39996), z)) for i in range(16) for z in (1 - (i + .3) / 16,) for q in (math.sqrt(1 - z * z),)]
    for k, L in m.L.items():
        if k in skip: continue
        keep = []
        for f in L["f"]:
            p = [V(L["v"][i]) for i in f]; n = V((0, 0, 0))
            for i in range(1, len(p) - 1): n += (p[i] - p[0]).cross(p[i + 1] - p[0])
            n.normalize(); mid = sum(p, V((0, 0, 0))) / len(p)
            if ground and n.z < -.9 and max(q.z for q in p) < .02: keep.append(False); continue
            rot = V((0, 0, 1)).rotation_difference(n); seen = False
            for s in [mid] + [mid.lerp(q, .97) for q in p] + [mid.lerp((q + r) / 2, .97) for q, r in zip(p, p[1:] + p[:1])] + [mid.lerp(q, t) for q in p for t in (.33, .66)] + [mid.lerp(q.lerp(r, t), u) for q, r in zip(p, p[1:] + p[:1]) for t in (.25, .5, .75) for u in (.45, .9)]:
                for d in rays:
                    d = rot @ d; h = tree.ray_cast(s + n * .004, d)
                    if h[0] is None or h[1].dot(d) <= 0: seen = True; break
                if seen: break
            keep.append(seen)
        for q in ("f", "c", "s"): L[q] = [x for x, y in zip(L[q], keep) if y]
        used = sorted({i for f in L["f"] for i in f}); ix = {v: i for i, v in enumerate(used)}; L["v"] = [L["v"][i] for i in used]; L["f"] = [[ix[i] for i in f] for f in L["f"]]
    return m

# ---- models ----
def fountain():
    m = Model("FountainCat", 4)
    m.cyl(12.6, .9, (0, 0, -.3), n=32, bevel=.16, **STONE); ringstones(m, 10.6, 13, -.3, .82, 18, segs=2, bevel=.14)          # low step with kerb stones
    m.lathe([(9.7, .3), (9.9, .9), (9.45, 1.2), (9.45, 2.5), (8.2, 2.5), (8.0, 1.2), (0, 1.2)], n=32, smooth=False, **STONE); ringstones(m, 8.0, 10.1, 2.45, .75, 16, segs=2, bevel=.18, col="stone_hi", lo="stone")
    m.lathe([(2.9, 1.1), (2.9, 2.0), (2.3, 2.6), (1.5, 3.2), (1.35, 4.2), (1.8, 4.9), (3.4, 5.5), (4.7, 6.1), (5.1, 6.7), (5.1, 7.0), (4.8, 7.2), (4.35, 7.05), (4.1, 6.7), (0, 6.6)], n=20, **STONE)      # foot and upper bowl
    # the cat: pale stone, sitting, eyes happily closed
    S = dict(col="F1EAF2", hi="FFFFFF", lo="C2B7D6"); m.cyl(2.5, .8, (0, 0, 6.5), n=16, bevel=.16, **STONE)
    m.lathe([(2.05, 7.2), (2.3, 7.7), (2.25, 8.6), (1.85, 9.8), (1.45, 10.8), (1.2, 11.6)], n=14, sy=.95, **S)
    for x in (-1, 1): m.ball((.55, .72, .42), (x * .62, -1.95, 7.65), sub=2, **S); m.tube([(x * .56, -.85, 10.7), (x * .60, -1.42, 9.7), (x * .62, -1.72, 8.7), (x * .62, -1.75, 7.6)], [.30, .50, .50, .46], 8, **S); m.ball((.85, 1.25, .95), (x * 1.75, -.35, 8.05), sub=2, **S)
    m.tube([(.6, 1.9, 7.7), (2.1, 1.9, 7.65), (2.9, .5, 7.62), (2.65, -1.0, 7.65), (1.9, -1.9, 7.75)], [.5, .52, .5, .46, .30], 8, **S)
    m.ball((2.45, 2.05, 1.95), (0, -.25, 12.7), sub=3, **S)
    for x in (-1, 1):
        ear(m, (x * 1.35, -.1, 13.75), 1.9, 2.0, 1.3, (0, x * .30, 0), inner="blossom", **S); y = lambda px, pz: -.25 - 2.05 * math.sqrt(max(0, 1 - (px / 2.45) ** 2 - ((pz - 12.7) / 1.95) ** 2))
        pt = [(x * 1.0 + .46 * math.cos(a), 12.72 + .30 * math.sin(a)) for a in np.linspace(.1, PI - .1, 6)]; m.tube([(a, y(a, b) - .02, b) for a, b in pt], [.05, .10, .11, .11, .10, .05], 5, col="iron", hi="iron")
        pt = [(x * .02, 12.17), (x * .14, 12.02), (x * .30, 11.99), (x * .42, 12.10)]; m.tube([(a, y(a, b) - .02, b) for a, b in pt], [.06, .07, .07, .04], 4, col="iron", hi="iron"); m.ball((.30, .10, .18), (x * 1.55, y(1.55, 12.12) + .02, 12.12), (0, 0, x * .6), sub=1, col="blossom", hi="blossom_hi")
    m.ball((.17, .12, .12), (0, y(0, 12.30) - .03, 12.30), sub=1, col="pink", hi="pink_hi")
    m.lathe([(1.35, 10.72), (1.62, 10.80), (1.68, 11.0), (1.55, 11.2), (1.3, 11.22)], n=14, col="pink", hi="pink_hi", lo="pink_lo"); m.ball(.36, (0, -1.62, 10.72), sub=2, col="gold", hi="gold_hi", lo="gold_lo")
    m.on("Water", transparency=.15, ao=False); W = dict(smooth=True, col="water", hi="water_hi")
    def disc(rs, z, cols):
        bm = bmesh.new(); L = m.L.setdefault("Water", dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); n = 24; L["v"].append((0, 0, z)); L["v"] += [(r * math.cos(6.28318 * i / n), r * math.sin(6.28318 * i / n), z) for r in rs for i in range(n)]
        for i in range(n):
            j = (i + 1) % n; L["f"].append([b, b + 1 + i, b + 1 + j]); L["c"].append([c(cols[0]), c(cols[1]), c(cols[1])]); L["s"].append(True)
            for q in range(len(rs) - 1): L["f"].append([b + 1 + q * n + i, b + 1 + (q + 1) * n + i, b + 1 + (q + 1) * n + j, b + 1 + q * n + j]); L["c"].append([c(cols[q + 1]), c(cols[q + 2]), c(cols[q + 2]), c(cols[q + 1])]); L["s"].append(True)
        bm.free()
    disc((5.6, 7.4, 8.12), 2.35, ("water", "water", "water_hi", "foam")); disc((3.4, 4.32), 6.93, ("water", "water_hi", "foam"))
    for i in range(5):
        a = -PI / 2 + i * PI * 2 / 5; u = V((math.cos(a), math.sin(a), 0)); w = V((-u.y, u.x, 0)); bm = bmesh.new(); R = []
        for r, z, wd, th in ((4.5, 7.05, .55, .10), (5.15, 7.30, .60, .14), (5.65, 6.9, .58, .16), (6.05, 5.6, .52, .17), (6.3, 4.0, .55, .19), (6.45, 2.38, .75, .30)):
            p = u * r + V((0, 0, z)); o = u * th; R.append([bm.verts.new(p + w * wd), bm.verts.new(p + o), bm.verts.new(p - w * wd), bm.verts.new(p - o)])
        for A, B in zip(R, R[1:]): [bm.faces.new([A[j], A[(j + 1) % 4], B[(j + 1) % 4], B[j]]) for j in range(4)]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, "water_hi", hi="foam", lo="foam", smooth=True)
        bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=10, radius=1.15); m.add(bm, "foam", hi="foam", lo="foam", M=mat(tuple(u * 6.5 + V((0, 0, 2.42)))))
    return m
def lamppost():
    m = Model("LampPost", 2); m.box((1.9, 1.9, .5), (0, 0, -.2), bevel=.12, **IRON); m.lathe([(.80, .28), (.86, .7), (.62, 1.1), (.50, 1.9), (.60, 2.1), (.60, 2.35), (.38, 2.6), (.30, 6.4), (.50, 6.55), (.50, 6.8), (.32, 6.95), (.42, 7.6)], n=8, smooth=False, **IRON)
    for x in (-1, 1): m.tube([(x * .2, 0, 6.67), (x * .95, 0, 6.67)], [.15, .13], 5, **IRON); m.ball(.21, (x * 1.0, 0, 6.67), sub=1, **IRON)
    lantern(m, (0, 0, 7.5), 1.0); return m
def lampdouble():
    m = Model("LampDouble", 2); m.box((2.2, 2.2, .55), (0, 0, -.2), bevel=.14, **IRON); m.lathe([(.92, .33), (1.0, .8), (.72, 1.25), (.55, 2.2), (.70, 2.4), (.70, 2.7), (.42, 3.0), (.36, 8.3), (.62, 8.5), (.62, 9.3), (.40, 9.5), (.30, 11.2), (.42, 11.35), (.1, 11.9)], n=8, smooth=False, **IRON); m.ball(.40, (0, 0, 12.0), sub=2, col="gold", hi="gold_hi", lo="gold_lo")
    m.box((9.6, .42, .42), (0, 0, 8.7), bevel=.10, **IRON)
    for x in (-1, 1):
        m.ball(.36, (x * 4.85, 0, 8.91), sub=1, col="gold", hi="gold_hi", lo="gold_lo"); m.tube([(x * .3, 0, 10.9), (x * 1.0, 0, 11.0), (x * 1.45, 0, 10.4), (x * 1.55, 0, 9.0)], [.17, .17, .16, .15], 5, **IRON); lantern(m, (x * 3.1, 0, 9.05), .92)
    return m
def lanternpost():
    m = Model("Lantern", 3); m.box((1.1, 1.1, 9.6), (0, 0, -.6), bevel=.16, taper=.86, wob=.04, **WOOD); m.box((1.5, 1.5, 1.3), (0, 0, -.3), bevel=.16, wob=.05, col="wood_lo", hi="wood", lo="bark_lo"); m.box((1.35, 1.35, .45), (0, 0, 8.95), bevel=.14, col="wood_hi", hi="wood_hi", lo="wood")
    m.box((4.3, .62, .62), (1.45, 0, 7.9), bevel=.12, wob=.03, **WOOD); m.tube([(.35, 0, 6.2), (1.9, 0, 8.0)], .24, 5, smooth=False, **WOOD); m.tube([(3.0, 0, 8.0), (3.0, 0, 7.3)], .11, 5, **IRON); lantern(m, (3.0, 0, 4.15), .92); return m
def bench():
    m = Model("Bench", 5)
    for y in (-1.02, -.34, .34, 1.02): m.box((6, .58, .30), (0, y, 1.50), bevel=.08, wob=.02, **WOOD)
    for i, z in enumerate((2.35, 3.05, 3.75)): m.box((6, .26, .56), (0, 1.38 + i * .16, z), (-.22, 0, 0), bevel=.08, wob=.02, **WOOD)
    for x in (-2.45, 2.45):
        s = 1 if x > 0 else -1; m.box((.46, 2.7, .34), (x, .05, 1.17), bevel=.08, **VIO); m.tube([(x, -1.0, 1.3), (x, -1.18, .3)], [.24, .26], 6, **VIO); m.tube([(x, 1.35, .3), (x, 1.32, 1.3), (x, 1.72, 2.7), (x, 1.98, 4.25)], [.26, .25, .22, .20], 6, **VIO)
        q = x + s * .32; m.tube([(q, 1.72, 2.75), (q, .6, 2.95), (q, -.6, 2.95), (q, -1.15, 2.72)], [.19, .22, .22, .22], 6, **VIO); m.tube([(q, -.95, 2.8), (q, -1.0, 1.35)], .19, 6, **VIO); m.box((.5, .3, .3), (x + s * .16, 1.70, 2.6), bevel=.05, **VIO)
        for i, (px, py, pz) in enumerate(((q, -1.28, 2.70), (x, -1.32, .24), (x, 1.35, .24))):      # little paws at the arms and feet
            m.ball((.36, .44, .26), (px, py, pz), sub=2 if i == 0 else 1, col="pink", hi="pink_hi", lo="pink_lo")
            for d in (-.21, 0, .21) if i < 2 else (): m.ball(.14, (px + d, py - (.40 if d == 0 else .33), pz - .05), sub=1, col="pink_hi", hi="cream", lo="pink")
    return m
def fencerail():
    m = Model("FenceRail", 6); post(m, 0, 0, 3.6)
    for z, r in ((.95, .012), (2.25, -.010)): m.box((7.8, .42, .62), (4.0, 0, z), (0, r, 0), bevel=.11, wob=.03, **WOOD)
    for z in (1.27, 2.57): m.ball((.13, .08, .13), (0, -.47, z), sub=1, **IRON)
    return m
def fencepost(): m = Model("FencePost", 7); post(m, 0, 0, 3.6); [m.ball((.13, .08, .13), (0, -.47, z), sub=1, **IRON) for z in (1.27, 2.57)]; return m
def banner():
    m = Model("BannerPink", 1); m.on("Main", ao=False); m.tube([(-2.2, 0, -.55), (2.2, 0, -.55)], .23, 6, **WOOD); G = dict(col="gold", hi="gold_hi", lo="gold_lo")
    for x in (-1, 1): m.ball(.36, (x * 2.25, 0, -.55), sub=1, **G); m.box((.24, .14, .62), (x * 1.5, 0, -.52), bevel=.04, **G)
    m.on("Cloth", ao=False); X = [-2, -1.72, -.86, 0, .86, 1.72, 2]; n = 8; bot = lambda x: -7.2 + 1.35 * (1 - abs(x) / 2); bend = lambda x, z: .16 * math.sin((z + .4) * 1.05) * min(1, max(0, -z - .7) / 3)
    for hem in (0, 1):
        for sd in (-1, 1):
            bm = bmesh.new(); G_ = {}
            def vt(i, j): 
                if (i, j) not in G_: t = j / n; z = -.55 + (bot(X[i]) + .55) * t if j < n + 1 else 0; G_[i, j] = bm.verts.new((X[i], sd * .09, z))
                return G_[i, j]
            for i in range(6):
                for j in range(n):
                    if (i in (0, 5) or j == n - 1) == bool(hem): q = [vt(i, j), vt(i + 1, j), vt(i + 1, j + 1), vt(i, j + 1)]; bm.faces.new(q if sd > 0 else q[::-1])
            m.add(bm, "pink_lo" if hem else "pink", hi="pink_lo" if hem else "pink", lo=P["pink_lo"] * .92 if hem else mix(P["pink"], P["pink_lo"], .35))
    # rim closing the cloth's edge
    e = [(X[i], bot(X[i])) for i in range(7)]; o = [(-2, -.55)] + e + [(2, -.55)]; bm = bmesh.new(); n2 = []
    for a, b in zip(o, o[1:] + o[:1]):
        k = n if a[0] == b[0] else 1; n2 += [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for i in range(k)]
    A = [bm.verts.new((x, -.09, z)) for x, z in n2]; B = [bm.verts.new((x, .09, z)) for x, z in n2]; [bm.faces.new([A[i], A[(i + 1) % len(A)], B[(i + 1) % len(A)], B[i]]) for i in range(len(A))]; m.add(bm, "pink_hi", hi="pink_hi", lo="pink")
    pawp(m, 1.32, (0, -.06, -3.35), h=.17, n=10); pawp(m, 1.32, (0, .06, -3.35), (PI / 2, 0, PI), h=.17, n=10); L = m.L["Cloth"]; L["v"] = [(x, y + bend(x, z), z) for x, y, z in L["v"]]; 
    if os.environ.get("LIFT"): [L.update(v=[(x, y, z + 9) for x, y, z in L["v"]]) for L in m.L.values()]      # only for pictures
    return m
def signpaw():
    m = Model("SignPaw", 8); m.box((.78, .78, 5.0), (0, .1, -.6), bevel=.13, wob=.04, taper=.9, **WOOD); m.box((1.0, 1.0, .35), (0, .1, 4.3), bevel=.12, col="wood_hi", hi="wood_hi", lo="wood")
    m.box((4.0, .5, 1.12), (0, -.42, 1.95), (0, .012, 0), bevel=.13, wob=.04, **WOOD); m.box((4.1, .5, 1.12), (.04, -.45, 3.05), (0, -.015, 0), bevel=.13, wob=.04, **WOOD); pawp(m, .98, (0, -.66, 2.98), h=.16)
    for x in (-1.72, 1.72): m.ball((.12, .08, .12), (x, -.68, 3.6), sub=1, **IRON); m.ball((.12, .08, .12), (x, -.66, 2.5), sub=1, **IRON)
    return m
def archline(w, z0, zs, n=8, ry=None): r = w / 2; return [(r, z0)] + arcpts(r, 0, PI, n, 0, zs, ry) + [(-r, z0)]
def arch_window(m, x, y, z, w, h, d=.45, deep=0, t=.5, frame="cream", sill="pink", cross=True, n=8, lite=False):
    """a lit arched window standing on a wall whose face is at y; z = its foot, h = height over all"""
    n = 6 if lite else n; zs = h - w / 2; A = [(a + x, b + z) for a, b in archline(w, 0, zs, n)]; B = [(a + x, b + z) for a, b in archline(w - 2 * t, t * .5, zs, n)]; back = m.layer; n = 6 if lite else n; F = dict(col=frame, hi="white", lo=c(frame) * np.array([.86, .82, .92])); m.on("Main"); strip(m, A, B, d + deep, (0, y + deep, 0), bevel=t * .22, **F)
    m.on("Glow", material="Neon", ao=False); G = B; bm = bmesh.new(); bm.faces.new([bm.verts.new((a, 0, b)) for a, b in G]); bm.normal_update()
    if list(bm.faces)[0].normal.y > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces); m.add(bm, "FFE9AE", hi="FFF5CF", lo="FFD28C", M=mat((0, y - .12, 0))); m.on("Main")
    if cross: m.box((.24, .26, h - t * 1.2), (x, y - .14, z + t * .4), bevel=0, **F); m.box((w - t, .24, .24), (x, y - .13, z + zs), bevel=0, **F)
    if sill: m.box((w + .9, d + .5, .42), (x, y - (d + .5) / 2 + .05, z - .3), bevel=0 if lite else .12, col=sill, **({"hi": sill + "_hi", "lo": sill + "_lo"} if sill + "_hi" in P else {}))
    m.on(back)
def windmill():
    m = Model("Windmill", 9); CR = dict(col="FBEFE6", hi="white", lo="DCCEDD"); m.lathe([(8.2, -.8), (8.0, 3.2), (7.7, 6.0)], n=12, smooth=False, col="rock_hi", hi="stone", lo="rock"); ringstones(m, 6.9, 8.25, 5.6, .9, 14, wob=.1, bevel=.18)
    m.lathe([(7.2, 6.2), (6.86, 10), (6.5, 14), (6.1, 18), (5.7, 22), (5.5, 25), (5.3, 28)], n=16, **CR); m.lathe([(5.0, 27.4), (6.1, 28.0), (6.3, 28.7), (5.9, 29.2), (5, 29.2)], n=12, smooth=False, **WOOD)
    RF = dict(col="E8708F", hi="FFA3B5", lo="B04E7E"); m.lathe([(6.7, 28.9), (6.6, 29.5), (5.9, 31.8), (4.3, 34.6), (2.2, 36.8), (.7, 38.0), (0, 38.3)], n=12, smooth=False, **RF); m.lathe([(6.95, 28.75), (7.05, 29.1), (6.6, 29.75), (6.2, 29.6)], n=12, smooth=False, col="pink_hi", lo="pink_lo"); m.cyl(.35, 1.6, (0, 0, 37.8), n=6, **WOOD); m.ball(.75, (0, 0, 39.7), sub=2, col="gold", hi="gold_hi", lo="gold_lo")
    for i, (a, z, s) in enumerate(((-.62, 9, 1.0), (.75, 10.5, .8), (.4, 21.5, .9), (-.7, 18.5, .8), (2.2, 15, 1), (3.6, 10, .9), (3.0, 23, .8))):      # bare stones showing through the plaster
        r = float(np.interp(z + .8, (6.2, 14, 22, 28), (7.2, 6.5, 5.7, 5.3))) * .985
        for dx, dz, w in ((-.95 * s, 0, 1.7), (.95 * s, .1, 1.5), (.05, 1.05 * s, 1.9)): b = a + dx / r; m.box((w * s, .55, .95 * s), (r * math.sin(b), -r * math.cos(b), z + dz), (.10, 0, b), bevel=.14, wob=.05, **STONE)
    # door with stone frame, step
    with moved(m, Matrix.Translation((0, -8.15, 0))):
        A = archline(6.2, 0, 5.2, 8); B = archline(4.4, 0, 5.2, 8); strip(m, A, B, 1.6, (0, 1.1, -.3), bevel=.18, **STONE); m.slab(archline(4.5, 0, 5.2, 8), .5, (0, .35, -.3), FRONT, bevel=0, col="wood", hi="wood_hi", lo="wood_lo"); [m.box((.14, .1, 6.6), (x, -.17, .1), bevel=0, col="wood_lo") for x in (-.75, .75)]; m.ball(.26, (1.5, -.3, 3.2), sub=1, col="gold", hi="gold_hi", lo="gold_lo"); m.box((6.8, 2.6, .8), (0, -.9, -.4), bevel=.16, **STONE)
    for a, z in ((0, 13.4), (PI / 2, 16.0), (-PI / 2, 11.5), (PI, 17)):
        r = float(np.interp(z, (6.2, 14, 22, 28), (7.2, 6.5, 5.7, 5.3)))
        with moved(m, Matrix.Rotation(a, 4, "Z") @ Matrix.Translation((0, -r, z)) @ Matrix.Rotation(-.09, 4, "X")): arch_window(m, 0, -.02, 0, 2.9, 4.3, d=.5, deep=.6, t=.48, sill="wood", n=6)
    m.cyl(.95, 3.4, (0, -4.4, 31.0), FRONT, n=10, bevel=.14, **WOOD); m.on("Rotor", ao=False)      # hub sits in the cap; the wheel turns around y
    cy, cz = -8.35, 31.0; m.cyl(1.35, 1.1, (0, cy + .55, cz), FRONT, n=10, bevel=.22, col="E8708F", hi="FFA3B5", lo="B04E7E"); m.ball((.7, .45, .7), (0, cy - .55, cz), sub=1, col="gold", hi="gold_hi", lo="gold_lo")
    for q in range(4):
        with moved(m, Matrix.Translation((0, cy, cz)) @ Matrix.Rotation(q * PI / 2 + .42, 4, "Y")):
            W = dict(col="E8708F", hi="F890A8", lo="C4587F"); m.box((.62, .5, 12.6), (0, 0, .6), bevel=.12, taper=.8, **W)
            for x in (.95, 3.55): m.box((.36, .36, 9.0), (x, .02, 3.9), bevel=0, **W) if x > 1 else None
            for z in (3.9, 6.8, 9.7, 12.55): m.box((3.6, .32, .36), (1.85, 0, z), bevel=0, **W)
            for z in (4.2, 7.1, 10.0): m.box((3.2, .12, 2.65), (1.8, .06, z), bevel=0, col="cream", hi="white", lo="blossom_hi")
    return m
def ruinarch():
    m = Model("RuinArch", 12); D = 5.6
    for s in (-1, 1):
        blk(m, (7.0, 7.0, 2.2), (s * 9.5, 0, -.6), bevel=.35); z = 1.55; hs = (3.6, 3.1, 3.4, 3.0) if s < 0 else (3.0, 3.7, 3.0, 3.4)
        for i, h in enumerate(hs):
            if i % 2 == (s > 0): blk(m, (5.7, D, h + .06), (s * 9.6, 0, z))
            else: d = .5 * s; blk(m, (3.2, D - .1, h + .04), (s * 9.6 - 1.32 + d, 0, z)); blk(m, (2.5, D + .15, h + .06), (s * 9.6 + 1.55 + d * .7, 0, z))
            z += h
        blk(m, (6.6, 6.5, 1.3), (s * 9.55, 0, z - .02), bevel=.3); top = z + 1.25      # springer course at about z 15.9
    r0, r1, n = 6.4, 9.6, 9; cz = 15.0
    for i in range(n):
        g = .012; a, b = PI * i / n + g, PI * (i + 1) / n - g; key = i == n // 2; block(m, arcpts(r1 + (.9 if key else 0), a, b, 1 if key else 2, 0, cz - .2) + arcpts(r0 - (.25 if key else 0), b, a, 1 if key else 2, 0, cz - .2), D - .5 + (.9 if key else 0), (0, (D - .5 + (.9 if key else 0)) / 2, 0), FRONT, bevel=.26, wob=.06, **{**RUIN, "col": RUIN["col"] * m.rng.uniform(.95, 1.03)})
    blk(m, (5.0, 5.2, 3.2), (-10.6, 0, 16.0)); blk(m, (3.7, 5.0, 3.0), (-11.2, .1, 19.1)); blk(m, (5.4, 5.6, 2.5), (-8.6, 0, 21.95)); blk(m, (4.3, 5.2, 1.9), (-9.0, 0, 24.3), bevel=.3)       # left: still whole and tall
    blk(m, (3.0, 4.8, 2.9), (-7.35, .1, 19.2)); blk(m, (4.6, 5.0, 1.7), (-3.9, 0, 23.9), (0, .03, 0)) ; blk(m, (4.2, 4.7, 3.0), (10.9, 0, 16.0)); m.rock((3.8, 4.4, 2.7), (11.3, 0, 18.9), **RUIN, cuts=3, bevel=.09)      # right: broken off
    m.rock((3.4, 3.0, 2.4), (6.0, -5.4, -.5), (0, 0, .4), **RUIN, cuts=3, bevel=.09); m.rock((2.0, 1.9, 1.5), (4.0, -4.2, -.3), (0, 0, 1.1), **RUIN, cuts=3, bevel=.09); m.rock((2.6, 2.4, 1.9), (-12.6, -4.6, -.4), (0, 0, .2), **RUIN, cuts=3, bevel=.09); return m
def column(m, hs, r=2.0):
    blk(m, (6.0, 6.0, 1.6), (0, 0, -.6), bevel=.3); blk(m, (5.1, 5.1, .8), (0, 0, .95), wob=.05, bevel=.24); z = 1.7
    for i, h in enumerate(hs): t = m.rng.uniform(-.05, .04); q = r * (1 - .025 * i); m.lathe([(0, 0), (q - .22, 0), (q, .22), (q * .985, h - .22), (q * .985 - .22, h), (0, h)], (m.rng.uniform(-.09, .09), m.rng.uniform(-.09, .09), z), (0, 0, m.rng.random()), n=10, smooth=False, **{**RUIN, "col": RUIN["col"] * (1 + t)}); z += h - .03
    return z
def ruincola():
    m = Model("RuinColumnA", 13); z = column(m, (3.4, 3.0, 3.3, 3.0)); m.lathe([(1.75, 0), (2.1, .35), (2.6, .9), (2.6, 1.1)], (0, 0, z - .05), n=10, smooth=False, **RUIN); blk(m, (5.7, 5.7, 1.5), (0, 0, z + .95), bevel=.3); m.rock((3.0, 3.4, 1.4), (-.9, .4, z + 2.4), **RUIN, cuts=3, bevel=.12, taper=.9); return m
def ruincolb():
    m = Model("RuinColumnB", 14); z = column(m, (3.0, 2.4)); r = 1.93; bm = bmesh.new(); n = 10; A = [bm.verts.new((r * math.cos(6.28318 * i / n), r * math.sin(6.28318 * i / n), 0)) for i in range(n)]; B = [bm.verts.new((v.co.x * .97, v.co.y * .97, 1.25 + .85 * math.cos(6.28318 * i / n - 2.3) + (.35 if i % 3 == 0 else -.1))) for i, v in enumerate(A)]
    bm.faces.new(A[::-1]); ce = bm.verts.new((-.2, .2, 1.35))
    for i in range(n): j = (i + 1) % n; bm.faces.new([A[i], A[j], B[j], B[i]]); bm.faces.new([B[i], B[j], ce])
    bevel_(bm, .16); m.add(bm, M=mat((0, 0, z - .03), (0, 0, .3)), **RUIN); m.cyl(1.9, 2.7, (3.6, -3.1, 1.25), (PI / 2, 0, .6), n=10, bevel=.22, smooth=False, **RUIN); m.rock((1.5, 1.4, 1.1), (-3.3, -3.0, -.3), **RUIN, cuts=3, bevel=.1); return m
def ruinwall():
    m = Model("RuinWall", 15); y = 0
    for z, h, row in ((-.6, 3.2, ((-6.0, 4.6), (-1.35, 4.5), (3.05, 4.1), (6.65, 3.0))), (2.55, 2.7, ((-6.9, 2.9), (-3.2, 4.3), (1.1, 4.1), (4.7, 3.0))), (5.2, 2.7, ((-6.1, 4.3), (-2.05, 3.7), (1.35, 3.0))), (7.85, 2.5, ((-6.7, 3.0), (-3.6, 3.1)))):
        for x, w in row: blk(m, (w, 3.6 + m.rng.uniform(-.2, .2), h + .05), (x, 0, z), bevel=.26, wob=.08)
    blk(m, (4.6, 4.3, 1.1), (-6.1, 0, 10.3), bevel=.28); m.rock((2.4, 2.8, 1.5), (4.9, 0, 5.15), **RUIN, cuts=3, bevel=.1); m.rock((2.4, 2.2, 1.7), (5.8, -3.2, -.4), (0, 0, .5), **RUIN, cuts=3, bevel=.1); m.rock((1.4, 1.3, 1.0), (3.8, -2.9, -.25), **RUIN, cuts=3, bevel=.1); return m
def bridge():
    """long side = x (walk along x)"""
    m = Model("Bridge", 16); Z = lambda x: 1.75 * math.cos(x / 8.6 * PI / 2) ** 1.0 + .12; n = 13
    for i in range(n): x = -7.45 + 14.9 * i / (n - 1); a = math.atan((Z(x + .1) - Z(x - .1)) / .2); m.box((1.13, 7.5 + m.rng.uniform(-.15, .15), .34), (x, 0, Z(x)), (0, -a, 0), bevel=.08, wob=.03, **{**WOOD, "col": P["wood"] * m.rng.uniform(.93, 1.05)})
    X = np.linspace(-8, 8, 9)
    for y in (-3.45, 3.45): strip(m, [(x, Z(x) + .03) for x in X], [(x, Z(x) - 1.0) for x in X], .6, (0, y + .3, 0), bevel=.1, back=True, col="wood_lo", hi="wood", lo="bark_lo")
    for y in (-3.6, 3.6):
        for x in (-7.3, -2.6, 2.6, 7.3): e = abs(x) > 5; h = 3.7 if e else 3.0; m.box((.8 if e else .62, .8 if e else .62, h + (1.0 if e else .3)), (x, y, Z(x) - (1.0 if e else .3)), bevel=.12, taper=.92, **WOOD); e and m.box((1.0, 1.0, .4), (x, y, Z(x) + h - .1), bevel=.13, col="wood_hi", hi="wood_hi", lo="wood")
        X2 = np.linspace(-7.3, 7.3, 9); strip(m, [(x, Z(x) + 3.05) for x in X2], [(x, Z(x) + 2.5) for x in X2], .44, (0, y + .22, 0), bevel=.1, back=True, **WOOD); strip(m, [(x, Z(x) + 1.65) for x in X2], [(x, Z(x) + 1.25) for x in X2], .32, (0, y + .16, 0), bevel=.08, back=True, **WOOD)
    return m
def ponddock():
    m = Model("PondDock", 17)
    for i in range(9): m.box((5.7 + m.rng.uniform(-.08, .08), 1.04, .36), (m.rng.uniform(-.08, .08), -4.42 + i * 1.105, 1.0), bevel=.09, wob=.03, **{**WOOD, "col": P["wood"] * m.rng.uniform(.93, 1.05)})
    for x in (-2.1, 2.1): m.box((.55, 9.4, .55), (x, 0, .48), bevel=.08, col="wood_lo", hi="wood", lo="bark_lo")
    for y in (-4.5, 0, 4.3): m.box((6.6, .5, .5), (0, y, .1), bevel=.08, col="wood_lo", hi="wood", lo="bark_lo")
    for x in (-3.4, 3.4):
        for y, h in ((-4.5, 2.9), (0, 1.9), (4.3, 2.5)): m.cyl(.58, h + 3, (x, y, -3), n=8, r2=.50, bevel=.12, **WOOD); m.lathe([(.60, 0), (.64, .1), (.60, .34), (.5, .4)], (x, y, h - .75), n=8, col="path", hi="path_hi", lo="path_lo")
    return m
def crate(m=None, at=(0, 0, 0), s=3.2):
    m = m or Model("Crate", 18); x, y, z = at; m.box((s * .9, s * .9, s * .92), (x, y, z + s * .04), bevel=0, col="wood", hi="wood_hi", lo="wood_lo"); b = s * .15; D = dict(col="wood_lo", hi="wood", lo="bark_lo")
    for a in (-1, 1):
        for e in (-1, 1): m.box((b, b, s), (x + a * (s - b) / 2, y + e * (s - b) / 2, z), bevel=.06, **WOOD); [m.box((s - 2 * b + .06, b * .8, b), (x, y + a * (s - b * 1.0) / 2, z + (s - b) * (e + 1) / 2 + .02 * -e), bevel=.05, **WOOD), m.box((b * .8, s - 2 * b + .06, b), (x + a * (s - b * 1.0) / 2, y, z + (s - b) * (e + 1) / 2 + .02 * -e), bevel=.05, **WOOD)]
    for r in range(4):
        with moved(m, mat((x, y, z), (0, 0, r * PI / 2))): m.box((b * .8, b * .5, s * 1.0), (0, -(s * .9) / 2 - .03, s * .5), (0, .78, 0), bevel=0, **D) if False else m.tube([(-s * .33, -s * .465, s * .17), (s * .33, -s * .465, s * .83)], b * .38, 4, smooth=False, **WOOD)
    for i in range(3): m.box((s - 2 * b + .04, (s - 2 * b) / 3 - .05, .16), (x, y - (s - 2 * b) / 3 + i * (s - 2 * b) / 3, z + s * .94), bevel=.05, **WOOD)
    return m
def yarn(m, at, r, col="pink", tail=True, loops=5, n=12):
    hi, lo = mix(c(col), [1, 1, 1], .45), c(col) * np.array([.80, .72, .86]); x, y, z = at; m.ball(r * .95, at, sub=2 if r < 1 else 3, col=c(col) * .93, hi=col, lo=lo)
    for i in range(loops):
        a = i * 1.1 + .3; M = Euler((.55 + .5 * math.sin(i * 2.1), i * .72, a)).to_matrix(); of = (-.32, .28, 0, .46, -.12, .1)[i % 6] * r; q = math.sqrt(r * r - of * of); bm = bmesh.new(); R = []
        for j in range(n): t = 6.28318 * j / n; u = V((math.cos(t), math.sin(t), 0)); k = r * .13; R.append([bm.verts.new(V(at) + M @ (u * (q + dq) + V((0, 0, of + dz)))) for dq, dz in ((-.06 * r, -k), (.07 * r, 0), (-.06 * r, k))])
        for j in range(n): A, B = R[j], R[(j + 1) % n]; [bm.faces.new([A[h], B[h], B[h + 1], A[h + 1]]) for h in (0, 1)]
        bm.normal_update(); f = list(bm.faces)[0]
        if f.normal.dot(f.calc_center_median() - V(at)) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
        m.add(bm, mix(c(col), hi, .3), hi=hi, lo=c(col) * .92, smooth=True)
    if tail: m.tube([(x + r * .7, y - r * .55, z - r * .55), (x + r * 1.15, y - r * .9, z - r * .92), (x + r * 1.7, y - r * .7, z - r * .92), (x + r * 1.9, y - r * 1.3, z - r * .92), (x + r * 2.5, y - r * 1.35, z - r * .92)], r * .08, 5, col=col, hi=hi)
def yarnball(): m = Model("YarnBall", 19); yarn(m, (0, 0, 1.45), 1.5, "pink"); return m
def basket():
    m = Model("Basket", 20); H = 1.9; W2 = dict(col="path_lo", hi="path", lo="wood")
    m.lathe([(1.45, 0), (1.62, .15), (1.75, .6), (1.68, .7), (1.88, 1.2), (1.82, 1.3), (2.0, H), (1.72, H), (1.5, 1.35), (0, 1.35)], n=16, smooth=False, **W2)
    for i in range(16): a = 6.28318 * (i + .5) / 16; m.tube([(1.60 * math.cos(a), 1.60 * math.sin(a), .22), (1.98 * math.cos(a), 1.98 * math.sin(a), H - .1)], .11, 4, smooth=False, **WOOD) if i % 2 else None
    k = 14; R0, r = 1.95, .24; bm = bmesh.new(); T = [[bm.verts.new(((R0 + r * math.cos(q * PI * 2 / 6)) * math.cos(6.28318 * i / k), (R0 + r * math.cos(q * PI * 2 / 6)) * math.sin(6.28318 * i / k), H + r * math.sin(q * PI * 2 / 6))) for q in range(6)] for i in range(k)]
    for i in range(k): [bm.faces.new([T[i][q], T[(i + 1) % k][q], T[(i + 1) % k][(q + 1) % 6], T[i][(q + 1) % 6]]) for q in range(6)]
    m.add(bm, smooth=False, **W2)
    m.tube([(2.0 * math.cos(a), 0, 1.75 + 2.5 * math.sin(a)) for a in np.linspace(0, PI, 9)], .17, 6, **WOOD); m.box((.6, .7, .5), (0, 0, 4.0), bevel=.14, col="pink", hi="pink_hi", lo="pink_lo")
    yarn(m, (-.72, -.48, 2.0), .86, "pink", False, 3, 9); yarn(m, (.78, -.35, 1.95), .80, "lilac", False, 3, 9); yarn(m, (.05, .75, 2.05), .84, "blue", False, 3, 9); return m
def cathouse():
    """a stone cat house, finished all the way round: a dome of stone courses, a ring of big stones in front, paw window behind"""
    m = Model("CatHouse", 21); R, zs, n = 5.4, 2.6, 14; arc = [(R, -.5)] + [(R * math.cos(PI * i / n), zs + R * math.sin(PI * i / n)) for i in range(n + 1)] + [(-R, -.5)]
    def shell(rows, flip, **k):
        bm = bmesh.new(); G = [[bm.verts.new((x * sc, y, z if z < 0 else z * sz)) for x, z in arc] for sc, sz, y in rows]
        for A, B in zip(G, G[1:]):
            for i in range(len(A) - 1): q = [A[i], A[i + 1], B[i + 1], B[i]]; bm.faces.new(q[::-1] if flip else q)
        m.add(bm, smooth=True, **k)
    G_ = dict(col="C9C2D6", hi="F0EBF4", lo="A198BC"); C = lambda t: (math.cos(t), math.sin(t)); dome = [(1, 1, -2.6), (1, 1, .4)] + [(C(t)[0], C(t)[0], .4 + 5.2 * C(t)[1]) for t in (.25, .5, .75, 1.0, 1.25, 1.42, 1.5707)]
    shell(dome, True, **G_); shell([(.80, .84, -2.7), (.80, .84, .4)] + [(.80 * C(t)[0], .84 * C(t)[0], .4 + 4.0 * C(t)[1]) for t in (.4, .8, 1.2, 1.5707)], False, col="7B6F9C", hi="8F82B4", lo="5C5180")
    # hoops of stones over the dome, and a low ring of stones round its foot
    for y, k, cnt in ((-.35, 1.0, 9), (2.5, .915, 7)):
        for i in range(cnt): a, b = PI * i / cnt + .02, PI * (i + 1) / cnt - .02; block(m, [(x, z) for x, z in arcpts(5.72 * k, a, b, 2, 0, zs * k)] + arcpts(5.1 * k, b, a, 2, 0, zs * k), .95, (0, y + .95, 0), FRONT, bevel=.16, wob=.03, **{**STONE, "col": STONE["col"] * m.rng.uniform(.95, 1.02)})
        for s in (-1, 1): m.box((.75, .95, zs * k + .5), (s * 5.38 * k, y + .47, -.5), bevel=.15, wob=.02, **STONE)
    for i in range(9): t = PI * (i + .5) / 9; m.box((1.75, 1.1, 1.35), (5.45 * math.cos(t), .5 + 5.25 * math.sin(t), -.45), (0, 0, t + PI / 2), bevel=.2, wob=.05, **{**STONE, "col": STONE["col"] * m.rng.uniform(.95, 1.02)})
    # round paw plate on the back, leaning with the dome
    M = (-.62, 0, PI); m.lathe([(0, 0), (1.62, 0), (1.62, .34), (1.4, .5), (0, .5)], (0, 4.0, 5.55), (-(PI / 2 - .72), 0, 0), n=16, **STONE); pawp(m, .98, (0, 4.38, 5.98), (PI / 2 - .72, 0, PI), h=.2, col="pink")
    # front ring of big stones
    for i in range(9): a, b = PI * i / 9 + .012, PI * (i + 1) / 9 - .012; block(m, arcpts(5.95, a, b, 2, 0, zs) + arcpts(4.1, b, a, 2, 0, zs), 1.7, (0, -2.1, 0), FRONT, bevel=.18, wob=.03, **{**STONE, "col": STONE["col"] * m.rng.uniform(.96, 1.03)})
    for s in (-1, 1): m.box((1.85, 1.8, zs + .55), (s * 5.0, -2.95, -.6), bevel=.18, wob=.03, **STONE); ear(m, (s * 3.7, -2.4, 6.4), 3.7, 3.9, 2.5, (0, s * .52, 0), inner="blossom", **STONE)
    m.slab([(-4.4, -5.0), (-3.6, -5.8), (3.6, -5.8), (4.4, -5.0), (4.4, 2.2), (-4.4, 2.2)], .85, (0, 0, -.35), bevel=.15, **STONE)
    m.lathe([(0, 0), (3.2, 0), (3.6, .35), (3.6, .8), (3.2, 1.15), (2.5, .95), (0, .85)], (0, -.9, .48), n=18, sy=.86, col="pink", hi="pink_hi", lo="pink_lo"); m.ball((2.6, 2.2, .5), (0, -.9, 1.25), sub=2, col="cream", hi="white", lo="blossom_hi")
    pawp(m, .85, (0, -3.72, 7.68), h=.2, col="pink"); return m
def medallion():
    m = Model("PawMedallion", 22); m.on("Main", ao=False); m.cyl(14.6, .55, (0, 0, -.4), n=40, bevel=0, col="stone_lo", hi="stone_lo", lo="stone_lo"); ringstones(m, 13.1, 15, -.35, .60, 26, gap=.07, bevel=.07, wob=.015, segs=1)
    F = lambda x: dict(col=x, hi=x, lo=x); m.lathe([(13.0, 0), (13.0, .18), (12.9, .20), (0, .20)], n=44, smooth=False, **F(mix(P["cream"], P["cream_lo"], .45))); C1, C2 = [arcpts(r, 0, 2 * PI, 44)[:-1] for r in (12.3, 11.1)]; strip(m, C1, C2, .10, (0, 0, .16), (0, 0, 0), bevel=.05, closed=True, col="pink_hi", hi="pink_hi", lo="pink_hi"); pawp(m, 9.6, (0, -.9, .14), (0, 0, 0), h=.13, col="pink", hi="pink", lo="pink", bevel=.08, n=20); return m
def curb(): m = Model("PlazaCurb", 23); m.box((5.92, 1.2, 1.3), (0, 0, -.5), bevel=.17, wob=.03, **STONE); return m
def planter():
    m = Model("Planter", 24); m.lathe([(1.9, -.3), (2.05, .25), (1.8, .45), (2.15, 1.3)], n=16, smooth=False, **STONE); ringstones(m, 1.95, 2.5, 1.25, .62, 10, gap=.05, bevel=.12, wob=.02, col="stone_hi", lo="stone"); m.lathe([(2.1, 1.45), (1.2, 1.6), (0, 1.62)], n=12, col="soil", hi="soil", lo="soil_lo"); return m
def blanket():
    m = Model("PicnicBlanket", 25); n = 8; S = 9.6; wave = lambda x, y: .14 + .05 * math.sin(x * 1.3 + y * .7) + .22 * max(0, (abs(x) + abs(y)) / S - .72) * (1 if x * y > 0 else .4); pos = lambda i, j: ((i / n - .5) * S * (1 + .02 * math.sin(j * 1.9)), (j / n - .5) * S * .86 * (1 + .025 * math.sin(i * 2.3)))
    for t in range(3):
        bm = bmesh.new(); G = {}
        def g(i, j):
            if (i, j) not in G: x, y = pos(i, j); G[i, j] = bm.verts.new((x, y, wave(x, y)))
            return G[i, j]
        for i in range(n):
            for j in range(n):
                if (i % 2) + (j % 2) == t: bm.faces.new([g(i, j), g(i + 1, j), g(i + 1, j + 1), g(i, j + 1)])
        k = ("cream", "pink_hi", "pink")[t]; m.add(bm, k, hi=k, lo=c(k) * .97, smooth=True)
    e = [(i, 0) for i in range(n)] + [(n, j) for j in range(n)] + [(i, n) for i in range(n, 0, -1)] + [(0, j) for j in range(n, 0, -1)]; bm = bmesh.new(); A = []; B = []
    for i, j in e: x, y = pos(i, j); A.append(bm.verts.new((x, y, wave(x, y)))); B.append(bm.verts.new((x * 1.03, y * 1.03, -.05)))
    [bm.faces.new([B[i], B[(i + 1) % len(A)], A[(i + 1) % len(A)], A[i]]) for i in range(len(A))]; m.add(bm, "pink_lo", hi="pink", lo="pink_lo")
    m.lathe([(0, 0), (.9, 0), (1.25, .2), (1.2, .28), (.85, .14), (0, .14)], (1.9, .9, .13), n=14, col="white", hi="white", lo="cream_lo")      # a plate with a fish biscuit
    B_ = dict(col="gold", hi="gold_hi", lo="gold_lo"); m.ball((.62, .36, .16), (1.8, .9, .40), sub=2, **B_); m.slab([(0, 0), (.42, -.32), (.36, 0), (.42, .32)], .16, (2.32, .9, .33), bevel=.05, **B_)
    m.lathe([(0, 0), (1.5, 0), (1.7, .28), (1.4, .62), (0, .72)], (-2.2, .8, .13), n=14, col="lilac", hi="lilac_hi", lo="lilac_lo"); m.ball(.2, (-2.2, .8, .86), sub=1, col="cream"); return m
def topiary():
    m = Model("CatTopiary", 26); m.box((5.6, 5.0, .9), (0, 0, -.4), bevel=.16, **STONE); m.box((4.7, 4.1, 1.1), (0, 0, .45), bevel=.14, **STONE); m.box((5.3, 4.7, .45), (0, 0, 1.5), bevel=.14, **STONE); pawp(m, .5, (0, -2.03, .98), h=.12, col="pink"); m.on("Leaves"); K = dict(size=.86, up=.12, shape=.62)
    m.leaves((0, .25, 3.55), (1.75, 1.6, 1.85), 135, **K); m.leaves((0, -.35, 6.0), (1.65, 1.42, 1.3), 125, **K)
    for s in (-1, 1):
        m.leaves((s * .75, -1.2, 2.5), (.58, .78, .62), 26, **{**K, "size": .7}); m.leaves((s * 1.35, -.1, 2.75), (.8, 1.05, .9), 28, **{**K, "size": .75}); ear(m, (s * 1.0, -.25, 6.7), 1.35, 1.7, 1.0, (0, s * .30, 0), col="leaf", hi="leaf_hi", lo="leaf_lo", inner="leaf_hi")
    m.tube([(.8, 1.5, 2.45), (1.9, 1.35, 2.5), (2.5, .3, 2.5), (2.4, -.8, 2.55)], [.45, .5, .48, .32], 7, col="leaf_lo", hi="leaf", lo="leaf_lo")
    for p in ((1.35, 1.45, 2.55), (2.3, .75, 2.55), (2.5, -.25, 2.55), (2.4, -.85, 2.6)): m.leaves(p, (.46, .46, .46), 12, core=False, **{**K, "size": .7})
    m.on("Main"); m.lathe([(1.30, -.18), (1.52, -.12), (1.58, .02), (1.50, .16), (1.25, .2)], (0, -.05, 4.92), (.10, 0, 0), n=14, sy=.94, col="pink", hi="pink_hi", lo="pink_lo"); m.ball((.24, .18, .17), (0, -1.80, 5.95), sub=1, col="pink", hi="pink_hi"); m.ball(.3, (0, -1.52, 4.6), sub=1, col="gold", hi="gold_hi", lo="gold_lo")
    return m
def gardenbed(): m = Model("GardenBed", 27); ringstones(m, 3.6, 4.5, -.4, 1.05, 14, gap=.07, bevel=.15, wob=.06); m.lathe([(3.8, .1), (3.4, .42), (2, .62), (0, .7)], n=16, col="soil", hi="B98262", lo="soil_lo"); return m
MAKERS = dict(FountainCat=fountain, LampPost=lamppost, LampDouble=lampdouble, Lantern=lanternpost, Bench=bench, FenceRail=fencerail, FencePost=fencepost, BannerPink=banner, SignPaw=signpaw, Windmill=windmill, RuinArch=ruinarch, RuinColumnA=ruincola, RuinColumnB=ruincolb, RuinWall=ruinwall, Bridge=bridge, PondDock=ponddock, Crate=crate, Basket=basket, CatHouse=cathouse, PawMedallion=medallion, PlazaCurb=curb, Planter=planter, PicnicBlanket=blanket, YarnBall=yarnball, CatTopiary=topiary, GardenBed=gardenbed)
if __name__ == "__main__": main("props", {k: (lambda f=f: cull(f())) for k, f in MAKERS.items()}, cols=6 if len(ARGS) < 3 else 3, px=330 if len([a for a in ARGS if a[0] != "-"]) == 0 else 640, views=((-28, 22),) if not os.environ.get("VIEWS") else eval(os.environ["VIEWS"]))
