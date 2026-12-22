# The feline builder, part 1b: eye sockets. Each eye gets its own frame on the finished skull (looking straight at the eye), an
# almond outline, a socket carved into the bone and a shallow eyeball that sits BELOW the skin, under the brow and lids.
import math, json, os
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from anatomy import A, unit, nss
from sdf import Cone

YAW = 35
def ba(u, v): return np.stack([np.ones_like(u), u, v, u * u, u * v, v * v], -1)
class Eye:
    """u runs from the inner corner (-W) to the outer (+W), v up, w out of the face (0 = the smooth skin line)."""
    def __init__(s, cat, bvh, sx):
        a = cat.a; k = s.k = cat.hs; s.sx = sx; H = cat.H; s.er = a["eround"]
        s.W, s.HT, s.HB, s.TL = .63 * a["eye"] * k, .52 * a["eye"] * a["eyeh"] * k, .39 * a["eye"] * a["eyeh"] * k, a["eyetilt"]
        def cast(o, d, far=60):
            h, n, i, t = bvh.ray_cast(Vector(o), Vector(d), far); return None if h is None else (A(*h), A(*n) if A(*n) @ d < 0 else -A(*n), t)
        ex, ey = 1.14 * a["eyex"] * k * a["headw"] ** .6, H[1] + (-.24 + a["eyey"]) * k
        hits = [h for h in (cast(A((ex + u * s.W) * sx, ey + v * s.HT, H[2] - 12), A(0, 0, 1)) for u in (-.7, -.35, 0, .35, .7) for v in (-.6, 0, .6)) if h]
        n = unit(sum(h[1] for h in hits)); yaw = max(math.atan2(abs(n[0]), -n[2]), math.radians(YAW)); pt = min(max(n[1] * .8, 0), .30); s.n = n = unit(A(math.sin(yaw) * sx, pt, -math.cos(yaw)));   # the eyes look forward AND outward
        s.c = cast(A(ex * sx, ey, H[2] - 12), A(0, 0, 1))[0]
        U = unit(np.cross((0, 1, 0), n)); s.U = U = U if U[0] * sx > 0 else -U; V = np.cross(U, n); s.V = V if V[1] > 0 else -V
        P = np.array([(u * s.W, v * s.HT) for u in np.linspace(-1.05, 1.2, 10) for v in np.linspace(-1.2, 1.3, 8)]); d = []
        for u, v in P: h = cast(s.c + s.U * u + s.V * v + n * 1.1 * k, -n); d.append(1.1 * k - h[2] if h and h[2] < 2.6 * k else np.nan)
        d = np.array(d); g = ~np.isnan(d); M, d = ba(P[g, 0], P[g, 1]), d[g]; w = np.ones(len(d))
        for _ in range(4): s.co = np.linalg.lstsq(M * w[:, None], d * w, rcond=None)[0]; w = 1 / (1 + ((d - M @ s.co) / (.05 * k)) ** 2)
        s.co = s.co * A(1, .9, .9, 1, .9, 1) - A(.075 * k, 0, 0, 0, 0, 0)                  # the socket's own plane, keeping most of the face's roundness
    # The lid rises steeply from a low inner corner and arcs over (a slope down to the nose reads as angry); the lower lid sweeps up to the outer corner.
    def top(s, u): q = np.clip(np.asarray(u, float) / s.W, -1, 1); return s.TL * np.asarray(u) + s.HT * (1 - np.abs(q) ** 2.0) ** (np.where(q < 0, .66, .80) - .30 * s.er)
    def bot(s, u): q = np.clip(np.asarray(u, float) / s.W, -1, 1); return s.TL * np.asarray(u) - s.HB * (1 - np.abs(q) ** 2.0) ** (np.where(q < 0, .86, .80) - .30 * s.er)
    def rim(s, upper, n=24):
        """The outline as points (u, v) with outward normals, evenly spread even where it runs steeply."""
        us = -s.W * np.cos(np.pi * np.arange(n + 1) / n); Q = np.stack([us, (s.top if upper else s.bot)(us)], 1); t = np.gradient(Q, axis=0); N = np.stack([-t[:, 1], t[:, 0]], 1) * (1 if upper else -1); return Q, N / np.linalg.norm(N, axis=1, keepdims=True)
    def fit(s, u, v): return ba(np.asarray(u, float), np.asarray(v, float)) @ s.co
    def P(s, u, v, w): return s.c + s.U * u + s.V * v + s.n * (float(s.fit(u, v)) + w)
    def dome(s, u, v): m = v - s.TL * u; return s.k * (-.085 + .065 * max(0., 1 - (u / s.W) ** 2 - (m / (s.HT + .02)) ** 2))   # the eyeball: a shallow lens under the skin line
    def uvw(s, Q): q = Q - s.c; u, v = q @ s.U, q @ s.V; return u, v, q @ s.n - s.fit(u, v)
    def flat(s, u, v): return np.maximum(np.maximum(v - s.top(u), s.bot(u) - v) * .85, np.abs(u) - s.W)       # outline distance (< 0 inside)
class _Box:
    def __init__(s, e, r): s.e, s.r = e, r
    def bbox(s): return s.e.c - s.r, s.e.c + s.r
class Pad(_Box):                                                 # brings the flesh round the eye up to one smooth line: the orbital rim
    def d(s, Q): u, v, w = s.e.uvw(Q); k = s.e.k; return np.maximum(np.maximum(s.e.flat(u, v) - .20 * k, w + .015 * k), -w - .7 * k)
class Facet(_Box):                                               # clears the temple beside the eye, so it can be seen from the side
    def d(s, Q): u, v, w = s.e.uvw(Q); k = s.e.k; return np.maximum(np.maximum(s.e.flat(u, v) - .16 * k, w - .8 * k), .02 * k - w)
class Socket(_Box):                                              # the hole
    def d(s, Q): u, v, w = s.e.uvw(Q); k = s.e.k; return np.maximum(np.maximum(s.e.flat(u, v) - .03 * k, -w - .27 * k), w - .7 * k)
def carve(sc, cat):
    for e in cat.EYES.values():
        k = e.k; sc.cut(Facet(e, 1.6 * k), .40 * k); sc.add(Pad(e, 1.6 * k), .42 * k)
        us = np.linspace(-.75, 1.12, 6) * e.W; pts = [e.P(u, float(e.top(u)) + (.25 - .05 * abs(u / e.W)) * k, -.085 * k) for u in us]; r = [.05, .07, .08, .08, .07, .05]      # the brow ridge
        for i in range(5): sc.add(Cone(tuple(pts[i]), tuple(pts[i + 1]), r[i] * k * cat.a["brow"] ** .4, r[i + 1] * k * cat.a["brow"] ** .4), .36 * k)
        us = np.linspace(-.55, 1.0, 4) * e.W; pts = [e.P(u, float(e.bot(u)) - .20 * k, -.05 * k) for u in us]                                                                 # the soft lower lid
        for i in range(3): sc.add(Cone(tuple(pts[i]), tuple(pts[i + 1]), .09 * k, .09 * k), .22 * k)
    for e in cat.EYES.values(): sc.cut(Socket(e, 1.5 * e.k), .05 * e.k)
def place(cat):
    lk = os.path.join(os.path.dirname(os.path.abspath(__file__)), "eyes_lock.json"); L = json.load(open(lk)).get(getattr(cat, "id", ""), None) if os.path.exists(lk) else None
    if L:                                                        # approved by the owner: these eyes stay exactly where they are, whatever happens to the head
        cat.EYES = {}
        for sx in (1, -1): e = Eye.__new__(Eye); e.__dict__.update({k: (np.array(v) if isinstance(v, list) else v) for k, v in L[str(sx)].items()}); e.sx = sx; cat.EYES[sx] = e
        for e in cat.EYES.values():                              # they grow with the head, so on the face they never change
            r = cat.hs / e.k; e.c = cat.H + (e.c - (np.array(L.get("NT", cat.NT)) + e.k * np.array([0, 1.16, -.72]))) * r; e.k *= r; e.W *= r; e.HT *= r; e.HB *= r; e.co = np.asarray(e.co) * np.array([r, 1, 1, 1 / r, 1 / r, 1 / r])
        return
    cat.EYES = {}; v, q = cat.head_sculpt(.085).mesh(); b = BVHTree.FromPolygons([Vector(x) for x in v], q.tolist()); E_ = {sx: Eye(cat, b, sx) for sx in (1, -1)}; cat.EYES = E_
