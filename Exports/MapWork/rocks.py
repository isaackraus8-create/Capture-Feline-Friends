# Rocks, cliffs and waterfalls of the map (see STYLE.md). Cliff modules stand side by side along X, front = -Y, everything at y >= 0.
# Rock blocks are convex and may run deep into each other: faces nobody can see (inside another block, under the ground) are cut away.
# Extra test pictures: -- --row CliffA,CliffB,... [--noexport] -> renders/rocks_row.png (front, 60 degrees from the side, player eye)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from mathutils.geometry import delaunay_2d_cdt
HAZE = hx("B9D3F0")
class Rocks(Model):
    def __init__(s, name, seed=1, ao=.5, haze=0, ymin=None): super().__init__(name, seed); s.ao = ao; s.haze = haze; s.ymin = ymin; s.k = 1; s.solid = []; s.under = []; s.cut = set(); s.front = False; s.gap = 1.35
    def add(s, bm, col, hi=None, lo=None, M=None, **k):
        """remembers which faces belong to which convex piece, to cut the hidden ones later"""
        if M is not None: bm.transform(M)
        bm.normal_update(); n = np.array([f.normal[:] for f in bm.faces]); p = np.array([f.verts[0].co[:] for f in bm.faces]); v = np.array([q.co[:] for q in bm.verts]); d = (n * p).sum(1); L = s.L.get(s.layer); a = len(L["f"]) if L else 0
        if s.layer == "Main" and (v @ n.T - d).max() < .12: s.solid.append((s.layer, a, a + len(bm.faces), n, d))
        return super().add(bm, col, hi=hi, lo=lo, **k)
    def stone(s, at, size, yaw=0, seed=None, tone=0, lean=(0, 0), cuts=5, bevel=.085, taper=.74, skew=.10, **k):
        """one block; tone -1..1 = a little darker/cooler .. lighter"""
        w = lambda q: mix(c(q), c("rock_hi") if tone > 0 else c("rock_lo"), abs(tone) * .3); k = dict(dict(col=w("rock"), hi=mix(w("rock"), c("rock_hi"), .8), lo=w("rock_lo"), edge=.6), **k)
        return s.rock(size, at, (lean[1], lean[0], yaw), cuts=cuts, bevel=bevel, taper=taper, skew=skew, seed=seed, **k)
    def block(s, at, size, yaw=0, n=6, seed=0, taper=.90, lean=(0, 0), tilt=0, chop=None, tone=0, bevel=.085, sq=3.6, facets=2, free=False, face=False, **k):
        """a big cliff block: an uneven n-sided pillar with wide light bevels and a nearly flat top. at = middle of the bottom; lean moves the top; tilt lowers one side of the top (share of h);
        chop: (angle, up, share) cuts a slanting shoulder off the top; facets: slanting planes cut from the front; free: stands higher than the grass (others are kept under it)"""
        r = random.Random(seed); a0 = r.uniform(0, 6.283); bm = bmesh.new(); pl = []
        for i in range(n):
            a = a0 + 6.28318 * (i + r.uniform(-.24, .24)) / n; x, y = math.cos(a), math.sin(a); q = (abs(x) ** sq + abs(y) ** sq) ** (-1 / sq); pl.append((x * q, y * q))
        x0, x1, y0, y1 = min(p[0] for p in pl), max(p[0] for p in pl), min(p[1] for p in pl), max(p[1] for p in pl); pl = [((x - (x0 + x1) / 2) / (x1 - x0) * size[0], (y - (y0 + y1) / 2) / (y1 - y0) * size[1]) for x, y in pl]; ta = r.uniform(0, 6.283); R = max(size[:2]) / 2
        lo = [bm.verts.new((x, y, 0)) for x, y in pl]; hi = [bm.verts.new((x * taper + lean[0], y * taper + lean[1], size[2] * (1 - tilt * .5 * (1 + (x * math.cos(ta) + y * math.sin(ta)) / R)))) for x, y in pl]
        bm.faces.new(lo[::-1]); bm.faces.new(hi)
        for i in range(n): bm.faces.new((lo[i], lo[(i + 1) % n], hi[(i + 1) % n], hi[i]))
        sd = r.choice((-1, 1)); fc = [(-1.571 - (0 if face else yaw) + sd * (-1) ** i * r.uniform(.45, 1.15), r.uniform(.05, .20) * (1 if i % 2 == 0 else -1.3), min(size[:2]) * r.uniform(.10, .22) + size[2] * .02) for i in range(facets)]
        for an, up, sh in fc + ([chop] if chop else []):
            m = V((math.cos(an), math.sin(an), up)).normalized(); ds = [v.co.dot(m) for v in bm.verts]; g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=m * (max(ds) - sh), plane_no=m, clear_outer=True); e = [x for x in g["geom_cut"] if isinstance(x, bmesh.types.BMEdge)]
            if len(e) > 2: bmesh.ops.holes_fill(bm, edges=e)
        bmesh.ops.dissolve_degenerate(bm, dist=.05, edges=bm.edges); bmesh.ops.dissolve_limit(bm, angle_limit=.02, verts=bm.verts, edges=bm.edges); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bevel_(bm, min(1.1, min(size) * bevel))
        w = lambda q: mix(c(q), c("rock_hi") if tone > 0 else c("rock_lo"), abs(tone) * .3); k = dict(dict(hi=mix(w("rock"), c("rock_hi"), .8), lo=mix(w("rock_lo"), c("rock"), .12), edge=.42), **k); a = len(s.L.get("Main", dict(v=[]))["v"]); s.add(bm, k.pop("col", w("rock")), M=mat(at, (0, 0, yaw)), **k)
        if not free: s.under.append((a, len(s.L["Main"]["v"]), at[2]))
        return s
    def mass(s, path, z0, zf, inset=3.6):
        """the plain dark body behind the blocks of a terrace, so that no gap can be seen through; open at the top, under the grass"""
        q = [V((*path[0], 0))]
        for e in path[1:]:
            e = V((*e, 0)); n = max(1, round((e - q[-1]).length / (5.5 * max(1, s.k * 1.5)))); a = q[-1].copy(); q += [a.lerp(e, (i + 1) / n) for i in range(n)]
        o = []
        for i, p in enumerate(q):
            a, b = (p - q[i - 1]).normalized() if i else (q[1] - p).normalized(), (q[i + 1] - p).normalized() if i < len(q) - 1 else (p - q[i - 1]).normalized(); d = (a + b).normalized(); X = max(abs(k.x) for k in q); o.append((max(-X + 1.1, min(X - 1.1, p.x - d.y * min(inset, 3.6 * s.k))), p.y + d.x * min(inset, 3.6 * s.k)))
        b = len(s.L.get("Main", dict(v=[]))["v"]); s.slab(o, 1, (0, 0, z0), bevel=0, col=mix(c("rock"), c("rock_lo"), .6), hi=mix(c("rock"), c("rock_lo"), .35), lo="rock_lo"); L = s.L["Main"]; v = L["v"]
        for i in range(b, len(v)):
            if v[i][2] > z0 + .5: v[i] = (v[i][0], v[i][1], zf(v[i][0], v[i][1]) - s.k * 1.15)
        for i in range(len(L["f"]) - 1, -1, -1):      # the top is under the grass
            f = L["f"][i]
            if f[0] < b: break
            if min(v[k][2] for k in f) > z0 + .5: s.cut.add(id(f))
        return s
    def under_(s, path, zf):
        """keeps the tops of the blocks that carry this terrace just below its grass"""
        v = s.L["Main"]["v"]; m = sum(zf(*p) for p in path) / len(path)
        for a, b, z0 in s.under:
            if max(q[2] for q in v[a:b]) < m - 6 * max(1, s.k) or z0 > m - 7.5 * min(1, s.k) or max(q[2] for q in v[a:b]) > m + 9: continue
            for i in range(a, b):
                x, y, z = v[i]; v[i] = (x, y, min(z, zf(x, y) - s.gap * s.k))
    def terrace(s, path, z0, z, **k): zf = z if callable(z) else (lambda x, y: z); s.under_(path, zf); s.mass(path, z0, zf); return s.cap(path, z, **k)
    def tree_(s):
        L = s.L["Main"]; return BVHTree.FromPolygons([V(v) for v in L["v"]], L["f"])
    def cap(s, path, z, layer="Grass", tongue=(2.6, 5.4), drop=(.4, 2.9), grid=5.5, closed=False, over=1.15, side=7, thick=1.7, col="grass", hi="grass_hi", lo="grass_lo", hug=True, reach=5):
        """the grass on a terrace (s.k scales its thickness). path: (x, y) points from the back left round the front to the back right; z: number or function(x, y). The lip looks for the rock and hangs over it."""
        rg = s.rng; K = s.k; over *= K; thick *= K; X = max(abs(p[0]) for p in path); zf = z if callable(z) else (lambda x, y: z); T = s.tree_() if hug else None; keep = s.layer; P0 = [V((*p, 0)) for p in path]; P0 = P0 + [P0[0]] if closed else P0
        q = []  # stations: point, outward normal, drop, main?
        for a, b in zip(P0, P0[1:]):
            d = b - a; ln = d.length; d /= ln; n = V((d.y, -d.x, 0)); hid = abs(n.x) > .8 and not closed and abs(a.x) > X * .85; w = side if hid else (tongue[0] + tongue[1]) / 2; k = max(1, round(ln / w)); cu = np.cumsum([0] + [rg.uniform(.6, 1.4) if not hid else 1 for _ in range(k)]); cu = cu / cu[-1] * ln
            for i in range(k):
                u, W = cu[i], cu[i + 1] - cu[i]
                if hid: q.append([a + d * u, n, .8 * K, True]); continue
                big = drop[0] + (drop[1] - drop[0]) * rg.random() ** 1.4 * min(1, W / tongue[0] * .8); q += [[a + d * u, n, drop[0] * rg.uniform(.5, .9), True], [a + d * (u + W * rg.uniform(.24, .36)), n, big, False], [a + d * (u + W * rg.uniform(.64, .78)), n, big * rg.uniform(.7, 1), False]]
        if not closed: q.append([P0[-1], q[-1][1], .8 * K, True])
        N = len(q); pts = [x[0] for x in q]
        nr = []
        for i in range(N):
            m = V((0, 0, 0))
            for j in range(-2, 3):
                jj = (i + j) % N if closed else min(max(i + j, 0), N - 1); m += q[jj][1]
            nr.append(m.normalized())
        zz = [zf(p.x, p.y) for p in pts]
        def hit(i, h):
            if not hug: return 0
            r = T.ray_cast(pts[i] + nr[i] * reach + V((0, 0, h)), -nr[i], reach * 2); return reach - r[3] if r[0] is not None else -K
        raw = [min(max(hit(i, zz[i] - (s.gap + .4) * K), hit(i, zz[i] - (s.gap + 1.3) * K), -1.6 * K), reach - .3) for i in range(N)]
        idx = lambda i: range(i - 3, i + 4) if closed else range(max(i - 3, 0), min(i + 4, N)); dil = [max(raw[j % N] for j in idx(i) if (pts[j % N] - pts[i]).length < 1.6 * K) for i in range(N)]; off = [sum(dil[j % N] for j in idx(i)) / len(idx(i)) for i in range(N)]; off = [max(o, r - .1) for o, r in zip(off, raw)]
        C, H, Lo = c(col), c(hi), c(lo); L = s.L.setdefault(layer, dict(v=[], f=[], c=[], s=[])); s.flags.setdefault(layer, {}); b = len(L["v"]); cc = []
        def put(p, k): L["v"].append((p.x, max(p.y, s.ymin) if s.ymin is not None else p.y, p.z)); cc.append(k); return len(L["v"]) - 1
        def tri(*f): L["f"].append(list(f)); L["c"].append([cc[i - b] for i in f]); L["s"].append(True)
        R = []; mains = []
        for i in range(N):
            p, n = pts[i], nr[i]; o = off[i]; e = V((0, 0, 1)); t = rg.uniform(0, .25); dr = q[i][2]; zb = zz[i] - thick - dr; h3 = max(hit(i, zb + .3 * K) + over * .4, o + over * .35) if hug else o + over * .6
            r1 = put(p + n * (o + over * .35) + e * (zz[i] - thick * .22), mix(C, H, .75 + t)); r2 = put(p + n * (o + over) + e * (zz[i] - thick), mix(C, H, .28 + t)); r3 = put(p + n * min(h3, reach) + e * zb, mix(Lo, C, .25 + t)); r4 = put(p + n * (o - (2.2 if closed else 4.8) * K) + e * (zz[i] - thick - .1 * K), Lo * .85)      # a ceiling under the lip, so no sky shows above the blocks
            R.append((r1, r2, r3, r4))
            if q[i][3]: mains.append((i, put(p + n * (o - 1.3 * K) + e * zz[i], mix(C, H, .30 + t))))
        rng = range(N) if closed else range(N - 1)
        for i in rng:
            A, B = R[i], R[(i + 1) % N]
            for k in range(3): tri(A[k + 1], B[k + 1], B[k], A[k])
        M = mains + [(mains[0][0] + N, mains[0][1])] if closed else mains
        for (i, a), (j, d) in zip(M, M[1:]):
            m = (i + j + 1) // 2
            for k in range(i, j):
                tri(R[k % N][0], R[(k + 1) % N][0], a if k + 1 <= m and k < m else d)
            tri(a, R[m % N][0], d)
        ring = [a for _, a in mains]; P2 = [V(L["v"][a][:2]) for a in ring]; xs = [p.x for p in P2]; ys = [p.y for p in P2]; ins = []
        if grid:
            nx, ny = max(1, int((max(xs) - min(xs)) / grid)), max(1, int((max(ys) - min(ys)) / grid))
            for i in range(nx):
                for j in range(ny):
                    x = min(xs) + (i + .5 + (.25 if j % 2 else -.25)) * (max(xs) - min(xs)) / nx + rg.uniform(-.5, .5); y = min(ys) + (j + .5) * (max(ys) - min(ys)) / ny + rg.uniform(-.5, .5)
                    if min((V((x, y)) - p).length for p in P2) > grid * .45: ins.append(V((x, y)))
        r = delaunay_2d_cdt(P2 + ins, [], [list(range(len(P2)))], 1, 1e-4); mp = []
        for p, src in zip(r[0], r[3]):
            k = next((i for i in src if i < len(P2)), None)
            mp.append(ring[k] if k is not None else put(V((p.x, p.y, zf(p.x, p.y) + rg.uniform(-.12, .12) * K)), mix(C, H, rg.uniform(.0, .42))))
        if any(not src for src in r[3]): print("WARN", s.name, "the edge of a terrace crosses itself near", [tuple(round(q, 1) for q in p) for p, src in zip(r[0], r[3]) if not src])
        for f in r[2]:
            f = [mp[i] for i in f]; A, B, D = (V(L["v"][i]) for i in f[:3])
            if (B - A).cross(D - A).z < 0: f = f[::-1]
            tri(*f)
        s.layer = keep; return s
    def prune(s):
        """cut faces inside other pieces, below the ground, and unused corners"""
        L = s.L.get("Main"); V_ = np.array(L["v"]); dead = set()
        for i, f in enumerate(L["f"]):
            p = V_[f]
            if id(f) in s.cut: dead.add(i); continue
            if p[:, 2].max() <= .001: dead.add(i); continue
            for ly, a, b, n, d in s.solid:
                if a <= i < b: continue
                if (p @ n.T - d).max() < -.03: dead.add(i); break
        for k in ("f", "c", "s"): L[k] = [x for i, x in enumerate(L[k]) if i not in dead]
        if s.front:      # far shapes: nobody sees their back
            for L in s.L.values():
                P3 = [[V(L["v"][i]) for i in f[:3]] for f in L["f"]]; ok = [(b - a).cross(e - a).normalized().y < .3 for a, b, e in P3]
                for k in ("f", "c", "s"): L[k] = [x for x, o in zip(L[k], ok) if o]
        for L in s.L.values():
            u = sorted({i for f in L["f"] for i in f}); m = {a: b for b, a in enumerate(u)}; L["v"] = [L["v"][i] for i in u]; L["f"] = [[m[i] for i in f] for f in L["f"]]
    def objects(s, **k):
        s.prune()
        if s.haze:
            for L in s.L.values(): L["c"] = [[mix(x, HAZE, s.haze) for x in cs] for cs in L["c"]]
        lo = min(v[1] for L in s.L.values() for v in L["v"])
        if s.ymin is not None and lo < -.001: print("WARN", s.name, "reaches y", round(lo, 2))
        return super().objects(ao=s.ao)
# ---- cliffs: at both ends every module has its first terrace near z 18 and its second near z 38, so neighbours always meet ----
def ends(m, W=20, h1=18, h2=38, y1=4, y2=18, back=45):
    """the blocks at both ends of a module: they run past the nominal width into the neighbour"""
    for sx, sd, dy in ((-1, 11, 0), (1, 24, 1.0)):
        m.block((sx * (W - 1.8), y1 + 4 + dy, -.6), (9, 8, h1 - .3), .12 * sx, 6, sd, tone=.2 * sx)
        if h2: m.block((sx * (W - 1.5), y2 + 4.5 + dy, h1 - 3), (8.4, 9, h2 - h1 + 2.1), -.12 * sx, 5, sd + 5, tone=-.3 * sx); m.block((sx * (W - 2.4), y2 + 17, h1 - 4), (7.6, 20, h2 - h1 + 3.1), .02 * sx, 5, sd + 9, tone=-.3)
def level(a, b, W, bumps=()):
    """height of a terrace: a at the left end, b at the right end, soft bumps (x, width, height) between"""
    def f(x, y):
        t = min(max((x + W) / (2 * W), 0), 1); return a + (b - a) * t + sum(h * max(0, 1 - ((x - cx) / w) ** 2) ** 2 for cx, w, h in bumps)
    return f
def cliffA():      # a big bulging buttress left of the middle
    m = Rocks("CliffA", 1, ymin=.05); ends(m)
    m.block((-5.5, 8.6, -.6), (17, 14, 22), .10, 6, 4, .80, (0, 1.2), tone=.4); m.block((8.5, 9.6, -.6), (15, 10, 19), -.1, 5, 15, tone=-.25); m.block((4.8, 5.8, -.6), (9.5, 9, 9), .35, 5, 9, .82, (0, .6), .15, tone=.2); m.stone((11.4, 3.4, -.6), (5.5, 5, 4), .3, 5); m.stone((-14.4, 3.7, -.6), (5, 4.4, 5), -.3, 22, .2)
    m.block((-8, 23.4, 13), (15, 12, 26), .15, 5, 31, tone=.1); m.block((3, 27, 13), (12, 9, 26), -.2, 5, 33, tone=-.5); m.block((10.5, 23, 13), (12, 11, 27), .15, 5, 37, .85, tone=.4); m.block((2.4, 21.6, 13), (9, 7, 14), .5, 5, 41, .8, tilt=.18, tone=.1)
    m.terrace([(-21.3, 20), (-21.3, 5), (-14, 5), (-11.5, 3), (.5, 3), (3, 7), (13, 7), (15, 6), (21.3, 6), (21.3, 20)], 0, level(17.9, 18.5, 20, ((-5.5, 11, 3.4),)))
    m.terrace([(-21.2, 45), (-21.2, 19), (-3.5, 19), (-2, 23), (4, 23), (5, 19), (21.2, 19.5), (21.2, 45)], -.6, level(37.7, 38.3, 20, ((10, 11, 3),)), grid=9)
    m.block((-9, 34, 34), (15, 12, 13), .3, 6, 44, .74, (-1, 1), .14, free=True, tone=.3); m.block((-.5, 31.5, 34), (7, 6.5, 8), -.3, 5, 45, .8, tilt=.12, free=True)
    return m
def cliffB():      # a deep recess with a low green ledge in it
    m = Rocks("CliffB", 2, ymin=.05); ends(m)
    m.block((-11, 7.4, -.6), (12, 12, 20), -.15, 5, 51, .86, (-.3, .6), tone=.35); m.block((13, 8.4, -.6), (10, 11, 19), .2, 5, 57, .9, tone=-.1); m.block((1, 17, -.6), (20, 8, 19), .06, 5, 52, tone=-.45)
    m.block((-.6, 11.6, -.6), (11, 10, 8), .2, 6, 54, .92, facets=1); m.block((6, 10, -.6), (8, 8, 8), -.3, 5, 58, .92, facets=1, tone=.3); m.stone((8.6, 4.2, -.6), (5.6, 5, 3.6), .4, 6, .1)
    m.block((-11, 25.5, 13), (14, 11, 27), .1, 5, 61, tone=-.2); m.block((1.5, 24.6, 13), (15.5, 12, 34), -.1, 6, 62, .80, (0, 1), tone=.4); m.block((12.5, 26, 13), (11, 9, 27), .1, 5, 63, tone=-.3); m.block((-6.6, 21.4, 13), (8, 6, 13), -.3, 5, 64, .8, tilt=.15)
    m.terrace([(-6, 16), (-6, 7.6), (8.4, 7), (8.6, 16)], 0, 7.4, drop=(.3, 1.8), thick=1.2, tongue=(2.4, 4.4), grid=4)
    m.terrace([(-21.3, 21), (-21.3, 5), (-7.5, 4.6), (-5.6, 6.5), (-5, 13.5), (8, 13.5), (9, 4), (15, 5), (21.3, 6), (21.3, 21)], 0, level(18.1, 17.7, 20, ((-10, 8, 1.6),)))
    m.terrace([(-21.2, 45), (-21.2, 19), (-15, 20), (-7, 21), (-2, 19.6), (6, 19.6), (11, 21.4), (15, 21), (21.2, 19.5), (21.2, 45)], -.6, level(38.2, 37.8, 20, ((1.5, 12, 6.5),)), grid=8)
    return m
def cliffC():      # a tall leaning rock standing free in front of the second step
    m = Rocks("CliffC", 3, ymin=.05); ends(m)
    m.block((7.6, 9.4, -.6), (13, 12.5, 33), .2, 6, 71, .66, (2.4, 1.8), .08, chop=(2.6, 1.3, 1.6), tone=.35, facets=1, free=True); m.block((.2, 6.4, -.6), (9, 9, 13), -.3, 5, 72, .74, (.8, .8), .15, tone=.1); m.stone((14.2, 4.0, -.6), (6.4, 6, 5.4), .3, 7, .2)
    m.block((-10.5, 8, -.6), (14, 10.5, 18), .1, 5, 75, tone=-.1); m.block((-2, 12, -.6), (11, 9, 18), -.2, 5, 76, tone=-.5); m.block((13.5, 12, -.6), (9, 7, 19), 0, 5, 77, tone=-.4)
    m.block((-9, 23.5, 11), (16, 12, 28), -.12, 6, 81, .88, tone=.2); m.block((2, 26.4, 11), (13, 9, 28), .2, 5, 82, tone=-.4); m.block((11.5, 25.5, 11), (13, 9, 28), 0, 5, 83, tone=-.1)
    m.terrace([(-21.3, 21), (-21.3, 5), (-15, 4.6), (-6, 4.4), (-4, 8), (3, 8), (4, 9), (13, 9), (15, 6), (21.3, 6), (21.3, 21)], 0, level(18.2, 18.0, 20, ((-7, 12, -2.4),)))
    m.terrace([(-21.2, 45), (-21.2, 19), (-3, 19), (-2, 22), (15, 21.6), (16, 19.5), (21.2, 19.5), (21.2, 45)], -.6, level(37.6, 38.2, 20, ((-1, 18, -3.4),)), grid=9)
    m.block((13, 34, 33), (12, 11, 10), -.3, 5, 86, .76, (.6, .8), .12, free=True, tone=.2)
    return m
def cliffLow():
    m = Rocks("CliffLow", 4, ymin=.05); ends(m, h1=14.2, h2=None)
    m.block((-8.5, 7.4, -.6), (15, 11, 15.5), .1, 6, 91, .86, tone=.3); m.block((3, 9.6, -.6), (12, 9, 15), -.15, 5, 92, tone=-.4); m.block((12, 7.6, -.6), (10, 9, 15), .15, 5, 93, tone=.1); m.block((2.6, 5.4, -.6), (10, 7.5, 7), .3, 5, 94, .82, tilt=.15, tone=.2); m.stone((8.6, 3.2, -.6), (5, 4.6, 3.2), .2, 9)
    return m.terrace([(-21.3, 25), (-21.3, 5), (-15, 4), (-2, 4), (-.5, 7), (6, 7), (8, 4.6), (21.3, 6), (21.3, 25)], 0, level(13.9, 14.4, 20, ((-8, 11, 1.8),)))
def cliffTall():
    m = Rocks("CliffTall", 5, ymin=.05); ends(m, W=22)
    m.block((-9.5, 7.6, -.6), (14, 11, 20), -.1, 5, 101, .86, tone=.1); m.block((3.5, 7, -.6), (15, 12, 23), .12, 6, 102, .84, (0, .8), tone=.35); m.block((13.5, 9.6, -.6), (10, 9, 19), -.2, 5, 103, tone=-.4); m.stone((-3.6, 3.6, -.6), (6, 5.4, 4.6), .3, 12, .1)
    m.block((-9, 23.6, 13), (15, 12, 29), .1, 6, 104, .86, tone=.35); m.block((3, 25, 13), (13, 9, 26), -.15, 5, 105, tone=-.45); m.block((13, 23, 13), (11, 9, 26), .2, 5, 106, tone=.1)
    for x, y, w, d, yaw, sd, tn, h in ((-18, 36, 11, 12, .15, 111, -.2, 27), (-5.5, 37.5, 14, 11, -.1, 112, .1, 27), (6.5, 35.6, 15, 13, .1, 113, .4, 29), (18.2, 37, 10.5, 12, -.15, 114, -.3, 27)): m.block((x, y, 34), (w, d, h), yaw, 5, sd, .86, tone=tn)
    m.block((-18.6, 42, 34), (7, 11, 25), 0, 5, 115, tone=-.4); m.block((18.6, 42, 34), (7, 11, 25), 0, 5, 116, tone=-.4)
    m.terrace([(-23.3, 20), (-23.3, 5), (-16, 4.5), (-4, 4), (-2, 3), (9.5, 3), (11, 6.5), (23.3, 6), (23.3, 20)], 0, level(18, 18.3, 22, ((3.5, 11, 3.2),)), tongue=(3, 6))
    m.terrace([(-23.2, 36), (-23.2, 19), (-16, 18.6), (-2.5, 18.6), (-1, 21.4), (7.5, 21.4), (9, 19), (23.2, 19.5), (23.2, 36)], -.6, level(37.8, 38.2, 22, ((-9, 11, 2.6),)), grid=7, tongue=(3.2, 6.4))
    return m.terrace([(-23.1, 48), (-23.1, 32), (-11, 32), (1, 31.6), (13, 31), (23.1, 32.5), (23.1, 48)], -.6, level(58.6, 59.2, 22, ((5, 14, 2.8),)), grid=9, tongue=(3.2, 6.4))
def cliffCorner():
    m = Rocks("CliffCorner", 6, ymin=.05); Y = 12.6
    for i, (h, w, tn) in enumerate(((21, 11, .3), (21, 10, -.2), (14, 9.5, .1), (21, 11, -.1), (21, 11, .2), (21, 10, -.3), (21, 10, .3))): a = -1.75 + i * 6.28318 / 7; q = 7.0 if h > 20 else 7.6; m.block((q * math.cos(a), Y + q * math.sin(a), -.6), (w, w * .92, h), a + 1.57, 5, 121 + i, .88, tone=tn, facets=1)
    for i in range(5): a = -1.5 + i * 6.28318 / 5; m.block((3.9 * math.cos(a), Y + .6 + 3.9 * math.sin(a), 15), (9, 8.6, 27), a + 1.57, 5, 131 + i, .84, tone=(.35, -.25, .1, -.2, .2)[i], facets=1)
    ring = lambda n, r0, y, ph: [(r0 * (1 + .05 * math.sin(3 * i)) * math.cos(ph + i * 6.28318 / n), y + r0 * (1 + .05 * math.sin(3 * i)) * math.sin(ph + i * 6.28318 / n)) for i in range(n)]
    m.terrace(ring(10, 10.2, Y, .2), 0, level(19.6, 20.2, 12), closed=True, tongue=(3, 5.4), grid=0); return m.terrace(ring(8, 6.4, Y + .6, .2), 12, level(40.4, 41.2, 8, ((0, 7, .8),)), closed=True, tongue=(3, 5.4), grid=4)
def sheet_(m, prof, w0, w1, n, seed):
    """falling water: prof (y, z) from the source to the foot, w0/w1 half width at both ends, n strips with light streaks"""
    r = random.Random(seed); L = m.L.setdefault("Water", dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); cc = []; st = [(1.0, .0, .45, .0, .9, .1, .0, .7, .05)[i % 9] * r.uniform(.8, 1) for i in range(n + 1)]; ln = [0]
    for a, d in zip(prof, prof[1:]): ln.append(ln[-1] + math.dist(a, d))
    zt, zb = max(p[1] for p in prof), min(p[1] for p in prof)
    for j, (y, z) in enumerate(prof):
        u = ln[j] / ln[-1]; hw = w0 + (w1 - w0) * u; fall = min(1, max(0, (zt - z) / 2)); g = (z - zb) / max(zt - zb, .1)
        for i in range(n + 1):
            t = i / n * 2 - 1; bul = .8 * (1 - t * t) * fall; L["v"].append((t * hw, y - bul - fall * .5 * st[i], z)); base = mix(c("water"), c("water_lo"), .5 * math.sin(3.14 * min(1, g * 1.1)) * fall); cc.append(mix(mix(base, c("water_hi"), min(1, st[i] * (.15 + .85 * fall))), c("foam"), .75 * max(0, 1 - g * 2.6) * fall + (.5 if 0 < zt - z < 1.5 else 0)))
    for j in range(len(prof) - 1):
        for i in range(n): f = [b + j * (n + 1) + i, b + (j + 1) * (n + 1) + i, b + (j + 1) * (n + 1) + i + 1, b + j * (n + 1) + i + 1]; L["f"].append(f); L["c"].append([cc[k - b] for k in f]); L["s"].append(True)
def puff(m, at, r): return m.lathe([(r * 1.02, -.25 * r), (r * 1.12, .2 * r), (r * .72, .68 * r), (0, .86 * r)], at, (0, 0, m.rng.uniform(0, 6)), 7, "foam", hi="white", lo=mix(c("water_hi"), c("water"), .2), sx=m.rng.uniform(.95, 1.15))
def cliffFall():
    m = Rocks("CliffFall", 7, ymin=.05); ends(m, W=24)
    m.block((-12.6, 7.4, -.6), (13, 12, 20), .12, 6, 141, .88, (-.4, .4), tone=.35); m.block((12.8, 7.8, -.6), (13, 11, 20), -.15, 5, 142, .88, (.4, .4), tone=.1); m.block((0, 16, -.6), (20, 10, 18.6), 0, 5, 143, .97, facets=0, free=True, tone=-.45)
    m.block((-12.8, 23.8, 12), (13.5, 12, 32), -.1, 5, 144, .88, (-.4, .4), tone=.1); m.block((13, 23.4, 12), (14, 12, 32), .12, 6, 145, .88, (.4, .4), tone=.4); m.block((0, 29, 12), (20, 11, 27.4), 0, 5, 146, .97, facets=0, free=True, tone=-.45); m.box((16, 12, 39.8), (0, 39, -.6), bevel=0, col="rock_lo")
    m.stone((-8.8, 3.8, -.6), (7, 6, 6), .3, 13, .2); m.stone((8.4, 3.4, -.6), (6, 5.4, 4.4), -.4, 14, .3); m.stone((-3.2, 2.6, -.8), (3.6, 3, 2.6), .2, 15, .1); m.stone((6.6, 18.6, 17), (4.4, 4.4, 4.6), .5, 16, .1)
    for sx in (-1, 1):
        o = lambda p: p if sx < 0 else [(-x, y) for x, y in p[::-1]]
        m.terrace(o([(-25.3, 21), (-25.3, 5 if sx < 0 else 6), (-18, 4.4), (-8.6, 4), (-7.7, 12), (-7.7, 21)]), 0, level(18, 18.4, 24, ((-11, 9, 2.4), (11, 9, 2.0))), grid=6, tongue=(4.2, 7.4))
        m.terrace(o([(-25.2, 45), (-25.2, 19 if sx < 0 else 19.5), (-18, 18.8), (-8.8, 18.4), (-7.9, 26), (-7.9, 45)]), 12, level(37.7, 38.2, 24, ((-11, 14, 4.4), (11, 14, 5.2))), grid=6, tongue=(4.2, 7.4))
    m.on("Water", transparency=.12, ao=False); sheet_(m, [(45, 40.2), (27, 40.2), (24, 40.1), (22.7, 39.2), (22, 37), (21.6, 32), (21.3, 25), (21.1, 18.9)], 8.4, 7.6, 9, 1); sheet_(m, [(23, 19.1), (13, 19.05), (10.7, 18.6), (9.6, 17), (9.0, 13), (8.6, 7), (8.3, -.2)], 8.6, 7.8, 9, 2)
    m.on("Foam", ao=False)
    for x, y, r_ in ((-6.2, 7, 2.7), (-2.4, 6.4, 3.0), (1.9, 6.6, 2.6), (5.7, 7, 3.0), (-4.6, 4.3, 1.5), (.2, 3.8, 1.8), (3.9, 4.0, 1.5)): puff(m, (x, y, .1), r_)
    for x, y, r_ in ((-5.4, 19.8, 2.0), (-1.2, 19.4, 2.3), (3.2, 19.8, 1.9)): puff(m, (x, y, 19.1), r_)
    return m
def blob(m, at, r):
    for d, q in (((0, 0, 0), 1), ((r * .8 * (1 if at[0] < 0 else -1), -r * .2, -r * .3), .68)): m.ball((r * q, r * q, r * q * .85), (at[0] + d[0], at[1] + d[1], at[2] + d[2]), sub=1, col="leaf", hi="leaf_hi", lo="leaf_lo")
def far(name, seed, tiers, trees):
    """tiers: (path, bottom, height, blocks (x, y, w, d, seed, tone))"""
    m = Rocks(name, seed, ao=.35, haze=.35); m.k = 2.4; m.gap = 3; m.front = True
    for path, z0, z, bumps, bl in tiers:
        zf = level(z, z, 60, bumps); keep = m.under; m.under = []
        for x, y, w, d, sd, tn in bl: m.block((x, y, z0), (w, d, zf(x, y) - z0), 0, 5, sd, .84, tone=tn, facets=1, bevel=.07)
        m.terrace(path, z0, zf, tongue=(18, 27), drop=(1, 7), grid=15, side=60, reach=9)
    m.on("Grass", ao=True)
    for x, y, z, q in trees: blob(m, (x, y, z), q)
    return m
def farHillA(): return far("FarHillA", 8, [([(-62, 40), (-60, 16), (-34, 7), (-18, 7), (-6, 13), (14, 9), (46, 14), (61, 40)], -1, 25, ((-26, 30, 9), (44, 22, -7)), [(-44, 19, 30, 18, 1, .2), (-24, 15, 28, 18, 2, -.1), (4, 21, 30, 18, 3, -.4), (26, 18, 26, 18, 4, .3), (48, 23, 24, 18, 5, -.1)]),
    ([(-40, 56), (-36, 32), (-6, 25), (22, 28), (42, 56)], 18, 50, ((-14, 30, 12), (34, 26, -9)), [(-25, 38, 26, 18, 6, .3), (-3, 35, 26, 18, 7, -.2), (20, 38, 26, 16, 8, .2)])], [(-52, 27, 27, 9), (50, 30, 24, 10), (30, 40, 47, 9), (-24, 46, 64, 10), (-8, 48, 65, 7)])
def farHillB(): return far("FarHillB", 9, [([(-61, 40), (-52, 14), (-24, 10), (-10, 14), (20, 7), (56, 15), (62, 40)], -1, 20, ((18, 36, 8), (-50, 24, -5)), [(-40, 21, 32, 18, 11, -.1), (-14, 22, 26, 18, 12, -.4), (14, 16, 34, 20, 13, .3), (46, 22, 28, 18, 14, 0)]),
    ([(-16, 56), (-10, 30), (16, 24), (44, 30), (52, 56)], 14, 43, ((30, 32, 11),), [(2, 37, 26, 18, 15, -.2), (28, 34, 28, 18, 16, .3)])], [(-46, 29, 22, 11), (-24, 34, 25, 9), (4, 42, 47, 10), (36, 40, 56, 8)])
def farMesa():
    m = Rocks("FarMesa", 10, ao=.35, haze=.35); m.k = 2.4; m.gap = 3; m.front = True
    for x, y, w, d, h, sd, tn in ((-4, 22, 30, 26, 106, 21, .2), (20, 20, 24, 22, 74, 22, -.1), (-24, 20, 22, 22, 56, 23, .3), (6, 9, 20, 15, 38, 24, .1)):
        m.under = []; m.block((x, y, -1), (w, d, h), .2, 6, sd, .74, tone=tn, facets=2, bevel=.06); a, b = w * .33, d * .33; m.terrace([(x + a * math.cos(t), y + b * math.sin(t)) for t in np.linspace(0, 6.28318, 7)[:-1]], h - 9, h, closed=True, tongue=(12, 18), drop=(1, 7), grid=0, reach=9)
    m.on("Grass"); blob(m, (22, 21, 77), 5.5); blob(m, (-25, 20, 59), 5); return m
def boulder_(m, at, size, yaw, sd, tn): return m.block(at, size, yaw, 6, sd, .70, (size[0] * .03, size[1] * .05), .10, chop=(2.4 + sd, .9, min(size) * .16), tone=tn, bevel=.12, sq=2.5, edge=.55)
def rocks_(name, seed, L):
    def f():
        m = Rocks(name, seed)
        for a in L: boulder_(m, *a)
        return m
    return f
boulderA = rocks_("BoulderA", 11, [((0, 0, -.8), (7.4, 6.2, 5.6), .2, 31, .3)]); boulderB = rocks_("BoulderB", 12, [((0, 0, -.6), (4.9, 4, 3.5), -.3, 34, .2)]); boulderC = rocks_("BoulderC", 13, [((0, 0, -.4), (2.7, 2.3, 1.9), .3, 36, .4)])
rockPile = rocks_("RockPile", 14, [((-1, .8, -.7), (5.4, 4.6, 5), .2, 38, .3), ((2.6, -.2, -.6), (4, 3.6, 3.1), -.4, 34, 0), ((-3.4, -1.2, -.5), (2.8, 2.4, 2.1), .5, 36, .4), ((.7, -2.3, -.4), (2, 1.8, 1.4), .1, 37, .5)])
def rockMossy():
    m = Rocks("RockMossy", 15); m.block((0, 0, -.7), (6.4, 5.4, 4.6), .2, 6, 41, .76, (.1, .2), tone=.2, facets=2, bevel=.10); m.k = .42
    m.terrace([(2.2 * math.cos(t), .25 + 1.85 * math.sin(t)) for t in np.linspace(0, 6.28318, 10)[:-1]], 2.6, 4.0, closed=True, tongue=(1.2, 2.2), drop=(.15, 1.1), grid=0, reach=2); return boulder_(m, (3.1, -1.6, -.4), (2.4, 2.1, 1.7), .3, 36, .4)
def flat(m, at, w, d, h, n, col, r):
    o = []; ph = r.uniform(0, 6)
    for i in range(n): a = ph + 6.28318 * (i + r.uniform(-.22, .22)) / n; q = r.uniform(.9, 1.06); o.append((w / 2 * q * math.cos(a), d / 2 * q * math.sin(a)))
    return m.slab(o, h + .3, (at[0], at[1], -.3), (0, 0, r.uniform(0, 3)), col=col, hi=mix(c(col), c("rock_hi"), .75), lo=mix(c(col), c("rock_lo"), .5), bevel=.14)
def pebbles():
    m = Rocks("Pebbles", 16); r = random.Random(5)
    for x, y, w, h in ((0, 0, 1.5, .4), (1.5, .7, 1.0, .3), (-1.4, .6, 1.1, .32), (.6, -1.2, .8, .26), (-1.0, -1.0, .6, .22), (2.2, -.5, .65, .24)): flat(m, (x, y), w, w * .8, h, 6, mix(c("rock"), c("stone"), r.uniform(0, .5)), r)
    return m
def steppingStones(): m = Rocks("SteppingStones", 17); return flat(m, (0, 0), 4.2, 3.4, .35, 9, "stone", random.Random(8))
def pondRim():
    m = Rocks("PondRim", 18); r = random.Random(4); a = 0; ws = [r.uniform(2.6, 4.6) for _ in range(17)]; k = 6.28318 / sum(ws)
    for i, w in enumerate(ws): a += w * k / 2; d = r.uniform(2.0, 3.0); R = 9.1 + d / 2; m.block((R * math.cos(a), R * math.sin(a), -.7), (w * 1.12 * k * R, d, .7 + (r.uniform(.8, 1.3) if i % 3 else r.uniform(1.5, 2.3))), a + 1.5708, 5, 61 + i, .84, tone=r.uniform(-.3, .5), facets=0, bevel=.14); a += w * k / 2
    return m
def spireRock():
    m = Rocks("SpireRock", 19); m.block((0, .4, -.8), (7, 6.4, 17), .2, 6, 71, .62, (.7, .3), .08, chop=(-.5, 1.2, 1.5), tone=.35); m.block((-3, -.2, -.8), (5, 5, 10.6), -.3, 5, 72, .7, (.2, .3), .12, tone=0); m.block((2.6, -1.8, -.8), (4.4, 4, 6.4), .4, 5, 73, .74, (-.2, .3), .14, tone=.2); return m
MAKERS = dict(CliffA=cliffA, CliffB=cliffB, CliffC=cliffC, CliffLow=cliffLow, CliffTall=cliffTall, CliffCorner=cliffCorner, CliffFall=cliffFall, FarHillA=farHillA, FarHillB=farHillB, FarMesa=farMesa, BoulderA=boulderA, BoulderB=boulderB, BoulderC=boulderC, RockPile=rockPile, RockMossy=rockMossy, Pebbles=pebbles, SteppingStones=steppingStones, PondRim=pondRim, SpireRock=spireRock)
# ---- pictures of several models in one scene ----
def shots(fname, placed, views, px=(900, 420)):
    """placed: (objects, x, y, rotation about z); views: (camera place, look at, lens)"""
    sc = bpy.context.scene; mt = bpy.data.materials.new("vc"); mt.use_nodes = True; nt = mt.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Color"; g = nt.nodes.new("ShaderNodeGamma"); g.inputs[1].default_value = 2.2; nt.links.new(a.outputs[0], g.inputs[0]); nt.links.new(g.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .9; b.inputs["Specular IOR Level"].default_value = .1; mt.use_backface_culling = True
    try: sc.render.engine = "BLENDER_EEVEE"
    except TypeError: sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.eevee.taa_render_samples = 8; sc.view_settings.view_transform = "Standard"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs; bg[0].default_value = (.42, .66, .98, 1); bg[1].default_value = .85
    su = bpy.data.lights.new("s", "SUN"); su.energy = 2.6; su.angle = .05; su.color = (1, .94, .84); so = bpy.data.objects.new("s", su); so.rotation_euler = (.75, .25, -.6); sc.collection.objects.link(so)
    gm = bpy.data.meshes.new("g"); gm.from_pydata([(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)], [], [(0, 1, 2, 3)]); go = bpy.data.objects.new("g", gm); sc.collection.objects.link(go); q = bpy.data.materials.new("g"); q.use_nodes = True; next(n for n in q.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.15, .60, .085, 1); gm.materials.append(q)
    for obs, x, y, r in placed:
        for o in obs:
            if not o.data.materials: o.data.materials.append(mt)
            n = bpy.data.objects.new(o.name + "_c", o.data); n.location = (x, y, 0); n.rotation_euler = (0, 0, r); sc.collection.objects.link(n); o.hide_render = True
    cd = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam; cd.clip_end = 3000; sc.render.resolution_x, sc.render.resolution_y = px; T = []
    for at, to, lens in views:
        cam.location = at; cam.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler(); cd.lens = lens; p = os.path.join(HERE, "renders", "_%s_%d.png" % (fname, os.getpid())); sc.render.filepath = p; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(p); T.append(np.array(i.pixels[:], np.float32).reshape(px[1], px[0], 4)); bpy.data.images.remove(i); os.remove(p)
    A = np.concatenate(T[::-1], 0); i = bpy.data.images.new("o", A.shape[1], A.shape[0]); i.pixels.foreach_set(A.ravel()); i.filepath_raw = os.path.join(HERE, "renders", fname + ".png"); i.file_format = "PNG"; i.save(); print("SHOTS", fname, flush=True)
def row(names):
    bpy.ops.wm.read_factory_settings(use_empty=True); made = {}; placed = []; ws = [44 if n == "CliffTall" else 48 if n == "CliffFall" else 40 for n in names]; x = -sum(ws) / 2
    for n, w in zip(names, ws):
        if n not in made: made[n] = MAKERS[n]().objects()
        placed.append((made[n], x + w / 2, 0, 0)); x += w
    cv = [tuple(map(float, a[4:].split(","))) for a in ARGS if a.startswith("cam=")]
    shots("rocks_row", placed, [(q[:3], q[3:6], q[6]) for q in cv] or [((0, -170, 40), (0, 10, 18), 32), ((-x * .95, -62, 34), (x * .1, 12, 14), 30), ((-20, -60, 5), (5, 10, 15), 24)])
def probe(names):
    """prints the height of the grass (g) or rock (r) from above, to place trees"""
    for n in names:
        m = MAKERS[n](); m.prune(); T = {k: BVHTree.FromPolygons([V(v) for v in L["v"]], L["f"]) for k, L in m.L.items()}; W = 24 if n in ("CliffFall", "CliffTall") else 20 if n != "CliffCorner" else 12; print(n, "x:", list(range(-W + 2, W, 4)))
        for y in range(2, 48, 2):
            o = []
            for x in range(-W + 2, W, 4): h = {k: t.ray_cast(V((x, y, 99)), V((0, 0, -1)))[0] for k, t in T.items()}; h = {k: q.z for k, q in h.items() if q}; k = max(h, key=h.get) if h else None; o.append("%5.1f%s" % (h[k], k[0].lower()) if k else "   -  ")
            print("y%3d" % y, " ".join(o))
if "--probe" in ARGS: probe(ARGS[ARGS.index("--probe") + 1].split(","))
elif "--row" in ARGS: row(ARGS[ARGS.index("--row") + 1].split(","))
else: main("rocks", MAKERS)
