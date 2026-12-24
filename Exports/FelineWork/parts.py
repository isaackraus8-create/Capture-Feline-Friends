# The feline builder, part 3: eyes, nose, whiskers and accessories. Everything is placed by casting rays onto the
# finished body, so nothing floats or sinks in. Meshes are gathered per material in studs.
import math, random
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from anatomy import A, unit, nss
from coat import rgb

class Buf:
    """One mesh: vertices, triangles, vertex colours and skin weights ({bone: weight} or 'body' = like the fur)."""
    now = False                                                  # True while a collar or armour is made: its pieces stay together
    def __init__(s): s.v, s.f, s.c, s.w, s.n, s.held = [], [], [], [], 0, []
    def add(s, v, f, col, w, flat=False, out=None):
        v = np.array(v, float); f = [t for q in f for t in ((q[0], q[i], q[i + 1]) for i in range(1, len(q) - 1))]; f = np.array(f, int)
        col = np.array(col, float); col = np.tile(col, (len(v), 1)) if col.ndim == 1 else col
        a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; nr = np.cross(b - a, c - a); keep = np.linalg.norm(nr, axis=1) > 1e-9; f, nr = f[keep], nr[keep]; m = (a + b + c)[keep] / 3
        if out is not None:                                      # out: a centre the faces look away from, or a direction they face
            d = (m - np.array(out[1])) if out[0] == "from" else np.tile(np.array(out[1], float), (len(m), 1)); 
            fl = np.einsum('ij,ij->i', nr, d) < 0
            if out[0] == "from": f[fl] = f[fl][:, ::-1]; nr[fl] *= -1
            elif np.einsum('ij,ij->', nr, d) < 0: f = f[:, ::-1]; nr = -nr
        if flat:                                                 # facets: every triangle gets its own corners, shaded a little by direction
            nn = nr / np.linalg.norm(nr, axis=1)[:, None]; k = 1 + .26 * (nn @ unit((.35, .8, -.45))) ; cc = col[f] * k[:, None, None]; v = v[f].reshape(-1, 3); col = np.clip(cc.reshape(-1, 3), 0, 1); f = np.arange(len(v)).reshape(-1, 3)
        s.v.append(v); s.f.append(f + s.n); s.c.append(col); s.w.append((len(v), w)); s.held.append(Buf.now); s.n += len(v)
    def get(s): return np.concatenate(s.v), np.concatenate(s.f), np.concatenate(s.c)

def basis(d, up=(0, 1, 0)):
    d = unit(d); u = np.cross(up, d); u = unit(np.cross((0, 0, 1), d)) if np.linalg.norm(u) < 1e-3 else unit(u); return u, np.cross(d, u), d
def sph(c, r, su=8, sv=6, M=None):
    r = np.array(r, float) * np.ones(3); v = [A(0, 1, 0)]; f = []
    for i in range(1, sv):
        t = math.pi * i / sv; v += [A(math.sin(t) * math.cos(2 * math.pi * j / su), math.cos(t), math.sin(t) * math.sin(2 * math.pi * j / su)) for j in range(su)]
    v.append(A(0, -1, 0)); n = len(v)
    for j in range(su):
        k = (j + 1) % su; f += [(0, 1 + j, 1 + k), (n - 1, n - 1 - su + k, n - 1 - su + j)]
        for i in range(sv - 2): a = 1 + i * su; f.append((a + j, a + su + j, a + su + k, a + k))
    v = np.array(v) * r; v = v @ M.T if M is not None else v; return v + np.array(c), f
def lathe(rows, closed=True):
    """Quads between rows of points (each row a loop, or an open strip)."""
    n = len(rows[0]); f = []
    for i in range(len(rows) - 1):
        for j in range(n if closed else n - 1): k = (j + 1) % n; f.append((i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j))
    return np.concatenate(rows), f

class Dresser:
    def __init__(s, cat, spec, head, body):
        s.c, s.spec = cat, spec; s.bufs = {}; s.extra = {}      # extra bones
        s.hb = BVHTree.FromPolygons([Vector(v) for v in head[0]], [tuple(f) for f in head[1].tolist()]); s.bb = BVHTree.FromPolygons([Vector(v) for v in body[0]], [tuple(f) for f in body[1].tolist()])
        s.ctr = {"head": cat.H, "body": A(0, cat.hy, 0)}
    def buf(s, m): return s.bufs.setdefault(m, Buf())
    def cast(s, which, o, d, far=60):
        d = unit(d); best = None
        for w in (("head", "body") if which == "both" else (which,)):
            h, n, i, t = (s.hb if w == "head" else s.bb).ray_cast(Vector(o), Vector(d), far)
            if h is not None and (best is None or t < best[2]): best = (A(*h), A(*n), t)
        if best is None: return None
        h, n, t = best; return h, (n if n @ d < 0 else -n), t
    # ------------------------------------------------------------------ basic pieces
    def tube(s, m, pts, r, col, w, n=6, flat=False, closed=False, squash=1.0, col2=None):
        pts = [np.array(p, float) for p in pts]; N = len(pts); r = np.array(r, float) * np.ones(N); rows = []; u = None
        for i, p in enumerate(pts):
            d = unit(pts[(i + 1) % N] - pts[i - 1]) if closed else unit(pts[min(i + 1, N - 1)] - pts[max(i - 1, 0)])
            u = unit(np.cross(d, (.31, .2, .93))) if u is None else unit(u - d * (u @ d)); v = np.cross(d, u)
            rows.append(np.array([p + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n) * squash) * max(r[i], .004) for k in range(n)]))
        if closed: rows.append(rows[0])
        V, f = lathe(rows)
        if not closed: a = len(V); V = np.concatenate([V, [pts[0]], [pts[-1]]]); f += [(a, (j + 1) % n, j) for j in range(n)] + [(a + 1, a - n + j, a - n + (j + 1) % n) for j in range(n)]
        cc = np.array(col, float); 
        if col2 is not None: t = np.repeat(np.linspace(0, 1, len(rows)), n); t = t if closed else np.concatenate([t, [0, 1]]); cc = cc * (1 - t[:, None]) + np.array(col2) * t[:, None]
        # outward: away from the nearest centre point
        ff = [t for q in f for t in ((q[0], q[i], q[i + 1]) for i in range(1, len(q) - 1))]; ff = np.array(ff); M = V[ff].mean(1); P = np.array(pts); near = P[((M[:, None] - P[None]) ** 2).sum(2).argmin(1)]
        nr = np.cross(V[ff[:, 1]] - V[ff[:, 0]], V[ff[:, 2]] - V[ff[:, 0]]); bad = np.einsum('ij,ij->i', nr, M - near) < 0; ff[bad] = ff[bad][:, ::-1]; s.buf(m).add(V, ff.tolist(), cc, w, flat)
    def ball(s, m, c, r, col, w, su=8, sv=6, M=None): v, f = sph(c, r, su, sv, M); s.buf(m).add(v, f, col, w, out=("from", c))
    def gem(s, m, c, d, r, h, col, w, thick=.55, n=6, up=(0, 1, 0)):
        """A cut gem lying on a surface: n-sided, pointing along d."""
        u, v, d = basis(d, up); ring = [c + (u * math.cos(2 * math.pi * k / n + math.pi / 2) * r + v * math.sin(2 * math.pi * k / n + math.pi / 2) * h) for k in range(n)]; tab = [c + (q - c) * .55 + d * r * thick for q in ring]
        V = np.array(ring + tab + [c - d * r * .5]); f = [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)] + [tuple(range(n, 2 * n))] + [(2 * n, (k + 1) % n, k) for k in range(n)]; s.buf(m).add(V, f, col, w, True, ("from", c))
    def crystal(s, m, b, d, L, r, col, w, n=5, tip=.32, col2=None):
        """A pointed crystal prism growing from b along d, paler toward the tip."""
        u, v, d = basis(d); k0 = random.Random(int(abs(b[0] * 977 + b[1] * 131 + b[2] * 17) * 10)).random() * 6; ang = [k0 + 2 * math.pi * k / n for k in range(n)]
        R = lambda h, q: [b + d * h + (u * math.cos(a) + v * math.sin(a)) * q for a in ang]; V = np.array(R(-.25 * r, r * .72) + R(L * (1 - tip) * .55, r) + R(L * (1 - tip), r * .9) + [b + d * L]); f = []
        for i in range(2): f += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
        f += [(2 * n + k, 2 * n + (k + 1) % n, 3 * n) for k in range(n)]; c1 = np.array(col); c2 = np.array(col2) if col2 is not None else c1 * .45 + .55
        cc = np.concatenate([np.tile(c1 * .82, (n, 1)), np.tile(c1, (n, 1)), np.tile(c1 * .5 + c2 * .5, (n, 1)), [c2]]); s.buf(m).add(V, f, cc, w, True, ("from", b + d * L * .4))
    def cluster(s, m, b, d, L, col, w, n=3, spread=.55, r=.2, seed=1, col2=None):
        rr = random.Random(seed); u, v, d = basis(d); s.crystal(m, b, d, L, r * L ** .5, col, w, 6, col2=col2)
        for k in range(n - 1): a = 2 * math.pi * k / max(1, n - 1) + rr.random(); q = u * math.cos(a) + v * math.sin(a); s.crystal(m, b + q * r * 1.1 * L ** .5, unit(d + q * spread), L * rr.uniform(.5, .72), r * .78 * L ** .5, col, w, 5, col2=col2)
    def leaf(s, m, b, d, nrm, L, W, col, w, curl=.15, col2=None):
        d = unit(d); nrm = unit(np.array(nrm) - d * (d @ np.array(nrm))); u = np.cross(d, nrm); rows = []; N = 6
        for i in range(N + 1): t = i / N; h = W * math.sin(math.pi * min(1, t * .92 + .06)) ** .8 * (1 - .25 * t); c = b + d * L * t + nrm * curl * L * math.sin(math.pi * t); rows.append([c - u * h, c + nrm * -.05 * L, c + u * h])
        s.sheet(m, rows, col, w, .035 * L + .02, col2)
    def sheet(s, m, rows, col, w, thick=.05, col2=None, colf=None):
        """A thin two-sided surface from a grid of points."""
        g = np.array(rows, float); R, C = g.shape[:2]; du = np.gradient(g, axis=0); dv = np.gradient(g, axis=1); n = np.cross(du, dv); n /= np.maximum(np.linalg.norm(n, axis=2), 1e-9)[..., None]
        t = np.linspace(0, 1, R)[:, None, None]; cc = np.array(col) * (1 - t) + np.array(col2 if col2 is not None else col) * t; cc = np.tile(cc, (1, C, 1)) if colf is None else colf
        top, bot = g + n * thick / 2, g - n * thick / 2; V = np.concatenate([top.reshape(-1, 3), bot.reshape(-1, 3)]); k = R * C; f = []
        for i in range(R - 1):
            for j in range(C - 1): a = i * C + j; f += [(a, a + C, a + C + 1, a + 1), (k + a, k + a + 1, k + a + C + 1, k + a + C)]
        rim = [i * C for i in range(R)] + [(R - 1) * C + j for j in range(1, C)] + [i * C + C - 1 for i in range(R - 2, -1, -1)] + [j for j in range(C - 2, 0, -1)]
        for a, b in zip(rim, rim[1:] + rim[:1]): f.append((a, k + a, k + b, b))
        # check which way the top faces wind
        a, b_, c_ = V[f[0][0]], V[f[0][1]], V[f[0][2]]; nn = sum(np.cross(V[q[1]] - V[q[0]], V[q[2]] - V[q[0]]) @ n.reshape(-1, 3)[q[0]] for q in f[:2 * (R - 1) * (C - 1):2])
        if nn < 0: f = [q[::-1] for q in f]
        s.buf(m).add(V, f, np.concatenate([cc.reshape(-1, 3)] * 2), w)
    def flower(s, m, b, d, r, col, w, n=5, center="ffd24a", col2=None, cup=.25):
        u, v, d = basis(d); c2 = rgb(col2) if col2 else rgb(col) * .85
        for k in range(n):
            a = 2 * math.pi * k / n; q = u * math.cos(a) + v * math.sin(a); t = np.cross(d, q); M = np.stack([unit(q + d * cup), unit(np.cross(unit(q + d * cup), t)), t], 1)
            V, f = sph(b + q * r * .56 + d * r * (.08 + cup * .3), (r * .5, r * .11, r * .36), 7, 5, M); tt = np.clip(np.linalg.norm(V - b, axis=1) / r, 0, 1); s.buf(m).add(V, f, c2 * (1 - tt[:, None]) + rgb(col) * tt[:, None], w, out=("from", b + q * r * .56 + d * r * (.08 + cup * .3)))
        s.ball(m, b + d * r * .14, r * .26, rgb(center), w, 7, 5)
    # ------------------------------------------------------------------ the face
    def face(s):
        c, a, sp = s.c, s.c.a, s.spec; H, h = c.H, c.hs; HD = {"Head": 1}; B = s.buf("Eye"); T = s.buf("Trim"); FW = A(0, 0, -1)
        def lay(x, y, off):
            t = s.cast("head", A(x, y, H[2] - 12), A(0, 0, 1))
            if t is None: t = (A(x, y, H[2] - 1.2 * h), FW, 0)
            return t[0] + unit(t[1] + FW * 1.2) * off
        k = h; e = sp.get("eye", "4fae3f"); e1, e2 = (rgb(e[0]), rgb(e[1])) if isinstance(e, (list, tuple)) else (rgb(e), np.clip(rgb(e) * .5 + .5 * A(1, 1, .75) * rgb(e).max(), 0, 1))
        ink = rgb(sp.get("liner", "15101c")); slit = min(.66, sp.get("pupil", .42) * 1.0); s.lids = []; C = s.buf("EyeClosed")
        for sx in (1, -1):
            E = c.EYES[sx]; W_, HT, HB, TL = E.W, E.HT, E.HB, E.TL; top, bot, P, dome = (lambda u: float(E.top(u))), (lambda u: float(E.bot(u))), E.P, E.dome; out = ("dir", E.n)
            def skin(u, v, off):                                 # a point on the finished head (round the socket, not in it)
                f = float(E.fit(u, v)); t = s.cast("head", E.P(u, v, 1.0 * k), -E.n, 1.6 * k); w = 1.0 * k - t[2] if t else 0.0; return E.P(u, v, min(max(w, -.12 * k), .30 * k) + off)
            # the eyeball: bright below, deeper at the top (the lid's shadow) and round the rim
            rows, cols = [], []; us = [-1.03 * W_ * math.cos(math.pi * i / 16) for i in range(17)]
            for j in range(9):
                t = -.10 + 1.20 * j / 8; row, cc = [], []
                for u in us:
                    v = bot(u) + (top(u) - bot(u)) * t; row.append(P(u, v, dome(u, v))); m = v - TL * u; r = math.hypot(u / W_, m / max(HT, HB)); tt = min(1, max(0, t))
                    cc.append(((e2 * .9 + e1 * .1) * (1 - tt) + e1 * .92 * tt) * (1 - .40 * nss(.72, 1.0, np.array(r))) * (1 - .50 * nss(.66, .98, np.array(tt))))
                rows.append(row); cols.append(cc)
            V, f = lathe(rows, False); B.add(V, f, np.array(cols).reshape(-1, 3), HD, out=out)
            on_ = lambda u, v, up: P(u, v, dome(u, v) + up * k)
            ph = (HT + HB) * .5 * .94; pw = ph * slit; pu = -.09 * W_; pv = (HT - HB) * .5 + TL * pu
            ring = [[on_(pu + pw * r * math.cos(q) * (1 - (.38 if slit < .42 else .10) * abs(math.sin(q)) ** 2), pv + ph * r * math.sin(q), .024) for q in (2 * math.pi * i / 18 for i in range(18))] for r in (.002, .5, 1.)]
            V, f = lathe(ring); B.add(V, f, rgb(sp.get("pupilcol", "0d0a14")), HD, out=out)
            for gu, gv, gr in ((-.20 * sx, .36, .085), (.20 * sx, -.30, .030)):   # catchlights, on the same side of both eyes
                gu, gv, gr = gu * W_, gv * HT, gr * W_ * 1.25; V, f = lathe([[on_(gu + gr * r * math.cos(q), gv + gr * r * math.sin(q), .030) for q in (2 * math.pi * i / 10 for i in range(10))] for r in (.02, 1.)]); B.add(V, f, A(1, 1, 1), HD, out=out)
            # upper lid: dark lash line lying over the top of the eye, running out into the wing
            lash = sp.get("lash", 1.0); us = [-W_ + 2 * W_ * i / 16 for i in range(17)]; wd = lambda u: (.055 + .060 * max(0., (u / W_ + 1) / 2) ** 1.5) * k * lash; ov = lambda u: (.015 + (.075 + a["lid"]) * (1 - (u / W_) ** 2)) * k
            clear = lambda u, v, up: max((skin(u, v, up * k) - s.c.H) @ E.n, (P(u, v, up * k) - s.c.H) @ E.n)      # always in front of both the skin and the socket's rim
            def over(u, v, up): p = P(u, v, 0); return p + E.n * (clear(u, v, up) - (p - s.c.H) @ E.n)
            # both lash lines follow the outline itself (offset along its normal), so there are no gaps at the corners
            def band(upper, inner, width):
                Q, N = E.rim(upper); n = len(Q)
                def row(d, up):                                  # a smooth line that clears the skin everywhere: highest neighbour, then averaged
                    p = [q + m * d(q[0]) for q, m in zip(Q, N)]; h = np.array([(over(u, v, up) - P(u, v, 0)) @ E.n for u, v in p]); h = np.array([h[max(0, i - 2):i + 3].max() for i in range(n)]); h = np.array([h[max(0, i - 2):i + 3].mean() for i in range(n)]); return [P(u, v, float(w)) for (u, v), w in zip(p, h)]
                R = [[P(*(q + m * -inner(q[0])), -.055 * k) for q, m in zip(Q, N)], row(lambda u: -inner(u) * .15, .024), row(lambda u: width(u) * .55, .045), row(width, .030)]
                V, f = lathe(R, False); B.add(V, f, ink, HD, out=out)      # part of the open eye: it goes away when the cat blinks
            wb = lambda u: (.022 + .012 * (u / W_ + 1) / 2) * k; band(True, ov, wd); band(False, lambda u: .02 * k, wb)
            # the flick: grows out of the outer end of the lash line and sweeps up to a point
            fl_ = .40 * k * sp.get("wing", a["wing"]); tip = A(W_ + fl_, top(W_) + .62 * fl_); lo = A(W_ * .995, top(W_) - .02 * k); hi = A(W_ * .72, top(W_ * .72) + wd(W_ * .72) * .8); R = [[], [], []]
            for i in range(7):
                t = i / 6; p0 = lo + (tip - lo) * t + A(.10, -.06) * fl_ * math.sin(math.pi * t); p1 = hi + (tip - hi) * t + A(.10, -.16) * fl_ * math.sin(math.pi * t)
                R[0].append(over(*p0, .030)); R[1].append(over(*((p0 + p1) / 2), .046)); R[2].append(over(*p1, .022))
            V, f = lathe(R, False); B.add(V, f, ink, HD, out=out)
            # closed: a lid of fur over the socket and the lash line along its lower edge
            shut = lambda u, v: .066 * k + .040 * k * max(0., 1 - (u / W_) ** 2 - ((v - TL * u) / HT) ** 2); us = [-1.02 * W_ * math.cos(math.pi * i / 12) for i in range(13)]
            V, f = lathe([[P(u, bot(u) - wb(u) - .02 * k + (top(u) + wd(u) - bot(u) + wb(u) + .04 * k) * j / 6, shut(u, bot(u) + (top(u) - bot(u)) * j / 6)) for u in us] for j in range(7)], False); s.lids.append(("EyeClosed", len(C.c), V, E.n, 1.05)); C.add(V, f, ink, HD, out=out)
            us = [-W_ + 2 * W_ * i / 12 for i in range(13)]; arc = lambda u: TL * u - .62 * HB * (1 - (u / W_) ** 2); lw = lambda u: .062 * k * (1 - .6 * (u / W_) ** 2)
            V, f = lathe([[P(u, arc(u) + lw(u), shut(u, arc(u)) + .02 * k) for u in us], [P(u, arc(u), shut(u, arc(u)) + .035 * k) for u in us], [P(u, arc(u) - lw(u), shut(u, arc(u)) + .02 * k) for u in us]], False); C.add(V, f, ink, HD, out=out)
            tip = A(W_ + .30 * k, TL * W_ + .10 * k); R = [[], [], []]                                                     # and its lashes, sweeping out from the corner
            for i in range(5): t = i / 4; p = A(W_ * .90, arc(W_ * .90)) * (1 - t) + tip * t - A(0, .05) * k * math.sin(math.pi * t); [R[j].append(over(p[0], p[1] + g * (.045 * (1 - t) ** .8 + .002) * k, .07 + .015 * (g == 0))) for j, g in enumerate((-1, 0, 1))]
            V, f = lathe(R, False); C.add(V, f, ink, HD, out=out)
            # expressions: thin pieces lying over the open eye that the game shows one at a time (Shared.CatEyes)
            def lid(name, edge, thick=1.0, low=None):            # skin from the lash line down to edge(u), with a dark line along it
                D_ = s.buf(name); us = [-1.02 * W_ * math.cos(math.pi * i / 14) for i in range(15)]; e_ = lambda u: min(max(edge(u), bot(u) - wb(u)), top(u) + .5 * wd(u))
                V, f = lathe([[P(u, e_(u) + (top(u) + wd(u) + .03 * k - e_(u)) * j / 5, shut(u, e_(u) + (top(u) - e_(u)) * j / 5)) for u in us] for j in range(6)], False); s.lids.append((name, len(D_.c), V, E.n, 1.0)); D_.add(V, f, ink, HD, out=out)
                lw = lambda u: .058 * k * thick * (1 - .45 * (u / W_) ** 2); us = [-W_ + 2 * W_ * i / 14 for i in range(15)]
                V, f = lathe([[P(u, e_(u) + g * lw(u), shut(u, e_(u)) + (.035 if g == 0 else .02) * k) for u in us] for g in (1, 0, -1)], False); D_.add(V, f, ink, HD, out=out)
            lid("LidAngry", lambda u: TL * u + HT * (.36 + .52 * u / W_), 1.35)
            lid("LidHalf", lambda u: TL * u * .8 + HT * .08)
            D_ = s.buf("EyeHappy"); us = [-1.02 * W_ * math.cos(math.pi * i / 12) for i in range(13)]       # eyes squeezed shut in a smile: the line arches up
            V, f = lathe([[P(u, bot(u) - wb(u) - .02 * k + (top(u) + wd(u) - bot(u) + wb(u) + .04 * k) * j / 6, shut(u, bot(u) + (top(u) - bot(u)) * j / 6)) for u in us] for j in range(7)], False); s.lids.append(("EyeHappy", len(D_.c), V, E.n, 1.05)); D_.add(V, f, ink, HD, out=out)
            us = [-W_ + 2 * W_ * i / 14 for i in range(15)]; ha = lambda u: TL * u - .42 * HB + .80 * HT * (1 - abs(u / W_) ** 2.2); hw = lambda u: .078 * k * (1 - .65 * (u / W_) ** 2)
            V, f = lathe([[P(u, ha(u) + g * hw(u), shut(u, ha(u)) + (.035 if g == 0 else .02) * k) for u in us] for g in (1, 0, -1)], False); D_.add(V, f, ink, HD, out=out)
            D_ = s.buf("EyeWide"); wp = min(ph * .96, W_ * .74); V, f = lathe([[on_(pu + wp * r * math.cos(q), pv + ph * .97 * r * math.sin(q), .040) for q in (2 * math.pi * i / 20 for i in range(20))] for r in (.002, .5, 1.)]); D_.add(V, f, rgb(sp.get("pupilcol", "0d0a14")), HD, out=out)      # playful or surprised: a big round pupil
            for gu, gv, gr in ((-.20 * sx, .36, .13), (.22 * sx, -.30, .055)):
                gu, gv, gr = gu * W_, gv * HT, gr * W_ * 1.25; V, f = lathe([[on_(gu + gr * r * math.cos(q), gv + gr * r * math.sin(q), .052) for q in (2 * math.pi * i / 10 for i in range(10))] for r in (.02, 1.)]); D_.add(V, f, A(1, 1, 1), HD, out=out)
        # nose, mouth
        ny = H[1] - 1.00 * k; ns = a["nose"] * k; nc = rgb(sp.get("nose", "e88a98")); pt = lambda q: (.31 * a["nosew"] * math.cos(q) * (.62 + .38 * math.sin(q)) * ns, .19 * math.sin(q) * ns)
        rr = (.02, .4, .75, 1.); V, f = lathe([[lay(pt(q)[0] * r, ny + pt(q)[1] * r, .012 * k + .085 * ns * math.sqrt(max(0, 1 - r * r))) for q in (2 * math.pi * i / 18 for i in range(18))] for r in rr]); T.add(V, f, np.concatenate([np.tile(np.clip(nc * q, 0, 1), (18, 1)) for q in (1.10, 1.06, 1., .86)]), HD, out=("dir", FW))
        for q in (1, -1): s.tube("Trim", [lay(x * q * a["nosew"] * ns, ny + y * ns, .055 * k) for x, y in ((.085, -.045), (.13, -.060), (.175, -.040), (.20, -.005))], [r * ns for r in (.006, .016, .015, .005)], np.clip(nc * .55, 0, 1), HD, 6)      # nostrils
        mc = rgb(sp.get("mouth", "5a3038")); L = lambda pts, r: s.tube("Trim", pts, [q * .030 * k for q in r], mc, HD, 6); sm = .10 * a["smile"]
        L([lay(0, ny + y * k, .006 * k) for y in (-.14 * a["nose"], -.24, -.34, -.44)], (.9, 1, 1, 1))
        def wrap(th, y, off=.018):                               # a point on the muzzle at angle th from straight ahead, so the mouth follows it round to the side
            d = A(math.sin(th), 0, -math.cos(th)); o = A(0, ny + y * k, H[2] - 1.75 * k); t = s.cast("head", o + d * 5 * k, -d, 6 * k); return (t[0] + d * off * k) if t else o + d * .8 * k
        for q in (1, -1): L([wrap(q * math.radians(th), y) for th, y in ((0, -.44), (3, -.515), (6, -.58), (9, -.612), (13, -.615), (18, -.595), (23, -.565), (27, -.545), (29, -.545), (33, -.53), (39, -.505), (45, -.46))], (1, 1, 1, 1, 1, .95, .9, .85, .8, .72, .55, .25))
        # an open mouth (a meow, a yawn, a pant) and, for the Mother Cats, a snarl
        def gape(name, hw_, y0, y1, sag, teeth, tongue):         # hw_ half width, y0 the lip, y1 the bottom (in head units below the nose)
            D_ = s.buf(name); N_ = 13; q_ = [i / (N_ - 1) * 2 - 1 for i in range(N_)]; up_ = lambda x: y0 + sag * abs(math.sin(math.pi * x)) ** 1.0 * -.5 + .03 * x * x; lo_ = lambda x: y0 - .03 + (y1 - y0) * (1 - abs(x) ** 2.4) ** .62
            pt_ = lambda x, y, off: wrap(math.asin(max(-.99, min(.99, x * hw_ / 1.25))), y, off)
            rows = [[pt_(x, up_(x) + (lo_(x) - up_(x)) * j / 5, .035) for x in q_] for j in range(6)]; V, f = lathe(rows, False); D_.add(V, f, np.repeat(np.array([rgb("7c2c40") * (1 - .45 * math.sin(math.pi * min(1, j / 4))) for j in range(6)]), N_, axis=0), HD, out=("dir", FW))
            edge = rows[0] + rows[-1][::-1][1:-1]; s.tube(name, edge, [.030 * k] * len(edge), mc, HD, 5, closed=True)
            ty = y0 + (y1 - y0) * .66; R_ = [[pt_(.52 * r * math.cos(a_), ty + .30 * abs(y1 - y0) * r * math.sin(a_), .055 + .03 * (1 - r)) for a_ in (2 * math.pi * i / 14 for i in range(14))] for r in (.02, .6, 1.)]; V, f = lathe(R_); D_.add(V, f, rgb("ee8a9c"), HD, out=("dir", FW))
            for x, w_, l_, dn in teeth: a_ = up_(x) - .01 if dn > 0 else lo_(x) + .02; V, f = lathe([[pt_(x - w_, a_, .045), pt_(x, a_ - .02 * dn, .085), pt_(x + w_, a_, .045)], [pt_(x - w_ * .55, a_ - dn * l_ * .6, .055), pt_(x, a_ - dn * l_ * .6, .085), pt_(x + w_ * .55, a_ - dn * l_ * .6, .055)], [pt_(x, a_ - dn * l_, .06)] * 3], False); D_.add(V, f, rgb("fffaf0"), HD, out=("dir", FW))
        gape("MouthOpen", .36, -.46, -.98, .16, ((-.55, .10, .11, 1), (.55, .10, .11, 1)), 1)
        if s.c.id.startswith("Mother_"):
            gape("MouthSnarl", .62, -.42, -.98, .22, ((-.60, .13, .27, 1), (.60, .13, .27, 1), (-.24, .07, .09, 1), (0, .07, .09, 1), (.24, .07, .09, 1), (-.44, .09, .17, -1), (.44, .09, .17, -1)), 1)
            for q in (1, -1):
                for j in range(2): s.tube("MouthSnarl", [lay(q * x * k, ny + (y + .15 * j) * k, .015 * k) for x, y in ((.16, .20), (.30, .27), (.44, .25))], [r * k for r in (.008, .024, .006)], mc, HD, 5)      # the wrinkled nose
        wc = rgb(sp.get("whisker", "ffffff"))
        for sx in (1, -1):                                       # long, thin and gently curved: out from the muzzle, then drooping
            for dy, up, drop, LL in ((-.06, .46, .30, 2.75), (-.22, .36, .62, 2.85), (-.36, .20, 1.10, 2.6)) + (((-.30, .30, .95, 3.0),) if a["tufts"] else ()):
                b = lay(.60 * sx * a["muzzlew"] * k, ny + dy * k, 0); LL = LL * k * sp.get("whisk", 1.0); n = 8
                s.tube("Trim", [b + A(sx * LL * t, (up * math.sin(t * 2.2) - drop * t ** 2.2) * k, .40 * k * t) for t in (i / (n - 1) for i in range(n))], [.017 * k * (1 - .8 * i / (n - 1)) for i in range(n)], wc, HD, 4)
        if a["tufts"]:                                           # two fine whiskers over each eye
            for sx in (1, -1):
                for x, y, out, LL in ((.78, .86, .95, 1.5), (.98, .92, 1.25, 1.35)):
                    b = lay(x * sx * k, H[1] + (y - .1) * k, 0); n = 7; s.tube("Trim", [b + A(sx * out * LL * (t ** 1.5) * .62, LL * (.62 * t - .18 * t * t), -.30 * t * (1 - .5 * t) * LL * .6) * k for t in (i / (n - 1) for i in range(n))], [.014 * k * (1 - .8 * i / (n - 1)) for i in range(n)], wc, HD, 4)
    # ------------------------------------------------------------------ places on the cat
    def ring_at(s, t, n=40, grow=0.0, tilt=0.0, which="body"):
        """The outline of the neck at t (0 base .. 1 head): centre, axis, points on the fur, outward directions (first = front)."""
        c = s.c; ax = unit(unit(c.NT - c.NB) + A(0, 0, tilt)); q = c.NB + (c.NT - c.NB) * t; back = unit(np.cross((1, 0, 0), ax)); back = back if back[2] > 0 else -back; R = []
        dirs = [A(1, 0, 0) * math.sin(2 * math.pi * i / n) - back * math.cos(2 * math.pi * i / n) for i in range(n)]
        for d in dirs:
            h = s.cast("body", q + d * 9, -d); r = np.linalg.norm(h[0] - q) if h and h[2] < 9 else 1.8; R.append(min(r, 3.9))
        R = np.array(R)
        for _ in range(4): R = np.maximum(R * .5 + (np.roll(R, 1) + np.roll(R, -1)) * .25, R * .97)
        R += grow; return q, ax, [q + d * r for d, r in zip(dirs, R)], dirs, R
    def on(s, which, frm, d): h = s.cast(which, frm, d); return h if h else (np.array(frm), -unit(d), 0)
    def top(s, x=0, z=-.2): return s.on("head", s.c.H + A(x, 9, z) * 1.0, (0, -1, 0))
    def flank(s, u, h, sx):
        c = s.c
        for k in range(40):                                      # (above the back or below the belly: slide towards the middle until it hits)
            q = s.cast("body", (sx * 12, c.hy - 2.1 * c.a["girth"] + (h + (.5 - h) * k / 40) * 4.4 * c.a["girth"], c.zf + u * (c.zb - c.zf)), (-sx, 0, 0))
            if q and q[0][0] * sx > .15: return q
        return s.on("body", (sx * 12, c.hy, c.zf + u * (c.zb - c.zf)), (-sx, 0, 0))
    def spine(s, u): return s.on("body", (0, 30, s.c.zf + u * (s.c.zb - s.c.zf)), (0, -1, 0))
    # ------------------------------------------------------------------ accessories (called from the cat's list)
    def a_collar(s, col="c23b4a", t=.42, h=.42, mat="Acc", pend=None, pcol="ffcf4a", pcol2=None, psize=1.0, studs=None, edge=None, tilt=0.0, pmat=None):
        if s.c.a["plush"] and not tilt: tilt = -.30
        w = {"Neck": .7, "Chest": .3}; q, ax, P, D, R = s.ring_at(t, 36, .02, tilt); th = .13; C = rgb(col)
        rows = [[p + ax * y + d * o for p, d in zip(P, D)] for y, o in ((-h / 2, -.1), (-h / 2, th * .7), (-h * .3, th), (h * .3, th), (h / 2, th * .7), (h / 2, -.1))]; V, f = lathe(rows); s.fix(mat, V, f, C, w, P)
        if edge:
            for y in (-h / 2, h / 2): s.tube("Metal", [p + ax * y + d * th * .6 for p, d in zip(P, D)], .055, rgb(edge), w, 5, closed=True)
        if studs:
            for i in range(0, 36, 4):
                if i: s.gem("Gem", P[i] + D[i] * (th + .01), D[i], .12, .12, rgb(studs[(i // 4) % len(studs)] if isinstance(studs, list) else studs), w, up=ax)
        if pend:
            p0 = P[0] + D[0] * (th + .02) - ax * h * .5; dn = A(0, -1, 0); push = 0; fd = unit(A(D[0][0], 0, D[0][2]))   # hang it clear of the chest
            for y in (.2, .5, .8, 1.1):
                hh = s.cast("body", p0 + dn * y * psize + fd * 6, -fd)
                if hh: push = max(push, (hh[0] - p0) @ fd + .04)
            s.pendant(pend, p0 + fd * push * .8, unit(fd + A(0, .12, 0)), A(0, 1, 0), rgb(pcol), rgb(pcol2) if pcol2 else None, psize, w, pmat)
        if False: s.pendant(pend, P[0] + D[0] * (th + .02) - ax * h * .5, D[0], ax, rgb(pcol), rgb(pcol2) if pcol2 else None, psize, w, pmat)
    def fix(s, m, V, f, C, w, P):                                # wind faces away from the ring's own body
        P = np.array(P); ff = np.array([t for q in f for t in ((q[0], q[i], q[i + 1]) for i in range(1, len(q) - 1))]); M = V[ff].mean(1); ctr = V.reshape(-1, len(P), 3).mean(0); near = ctr[((M[:, None] - ctr[None]) ** 2).sum(2).argmin(1)]
        nr = np.cross(V[ff[:, 1]] - V[ff[:, 0]], V[ff[:, 2]] - V[ff[:, 0]]); bad = np.einsum('ij,ij->i', nr, M - near) < 0; ff[bad] = ff[bad][:, ::-1]; s.buf(m).add(V, ff.tolist(), C, w)
    def pendant(s, kind, p, d, ax, c, c2, z, w, mat=None):
        dn = -unit(ax - d * (ax @ d)); front = d
        if kind == "bell": b = p + dn * .30 * z + d * .16 * z; s.ball("Metal", b, .36 * z, c, w, 10, 7); s.tube("Metal", [b + np.cross(d, dn) * x * .34 * z + dn * .05 * z + d * math.sqrt(max(0, 1 - x * x * .9)) * .35 * z for x in (-1, -.5, 0, .5, 1)], .03 * z, c * .45, w, 4)
        elif kind == "gem": s.gem(mat or "Gem", p + dn * .34 * z + d * .05, d, .27 * z, .38 * z, c, w, up=-dn); s.gem("Metal", p + dn * .34 * z - d * .01, d, .34 * z, .46 * z, rgb("f2c14e") if c2 is None else c2, w, .2, up=-dn)
        elif kind == "clover":
            b = p + dn * .56 * z + d * .09                       # four plump heart-shaped leaves and a little stud
            for k in range(4):
                a = math.pi / 4 + k * math.pi / 2; u = np.cross(d, dn); q = u * math.cos(a) + dn * math.sin(a); t = np.cross(d, q); n = 16
                out = [(.52 * z * (1 - .30 * abs(math.cos(e / 2)) ** 9 if True else 1) * (.5 - .5 * math.cos(2 * math.pi * .5 + e * 0)) , e) for e in (2 * math.pi * j / n for j in range(n))]
                pts = []
                for _, e in out:                                  # a heart: point at the middle of the clover, notch at the far edge
                    x = .255 * z * math.sin(e) ** 3 * 1.08; y = (.05 + .0195 * (13 * math.cos(e) - 5 * math.cos(2 * e) - 2 * math.cos(3 * e) - math.cos(4 * e)) - .02) * z; pts.append((x, y))
                C = b + q * .275 * z; rows = [[C + (q * y + t * x) * r + d * h * z for x, y in pts] for r, h in ((.04, .125), (.55, .115), (.88, .07), (1.0, 0), (.85, -.05), (.04, -.06))]
                V, f = lathe(rows); s.buf("Acc").add(V, f, np.concatenate([np.tile(np.clip(c * g, 0, 1), (n, 1)) for g in (.90, 1.02, 1.12, 1.0, .8, .8)]), w, out=("from", C))
            s.ball("Acc", b + d * .13 * z, .055 * z, np.clip(c * .5 + .5, 0, 1), w, 8, 5)
        elif kind == "flower": s.flower("Acc", p + dn * .4 * z + d * .05, d, .55 * z, tuple((c * 255).tolist()), w, 5, "ffd24a")
        elif kind == "star":
            b = p + dn * .42 * z; u = np.cross(d, dn); o = [b + (u * math.sin(math.pi * k / 5) - dn * math.cos(math.pi * k / 5)) * z * (.44 if k % 2 == 0 else .2) for k in range(10)]; s.buf("Metal").add(np.array(o + [b + d * .16 * z, b - d * .08]), [(10, k, (k + 1) % 10) for k in range(10)] + [(11, (k + 1) % 10, k) for k in range(10)], c, w, True, ("from", b))
        elif kind == "shell":
            b = p + dn * .1 * z; u = np.cross(d, dn)
            for k in range(-2, 3): a = k * .33; q = dn * math.cos(a) + u * math.sin(a); s.ball("Acc", b + q * .38 * z + d * .06, (.13 * z, .10 * z, .36 * z), c * (1 - .08 * (k % 2)), w, 6, 5, np.stack([np.cross(q, d), d, q], 1))
        elif kind == "pearl": s.ball("Gem", p + dn * .3 * z + d * .12, .3 * z, c, w, 10, 7)
        elif kind == "acorn": b = p + dn * .42 * z + d * .12; s.ball("Acc", b, (.27 * z, .36 * z, .27 * z), c, w, 8, 6); s.ball("Acc", b - dn * .22 * z, (.32 * z, .17 * z, .32 * z), c * .6, w, 8, 5)
        elif kind == "drop": s.crystal("Gem", p + d * .06, dn, .85 * z, .17 * z, c, w, 6, .4)
        elif kind == "snow":
            b = p + dn * .45 * z + d * .06; u = np.cross(d, dn)
            for k in range(3): q = u * math.cos(k * math.pi / 3) + dn * math.sin(k * math.pi / 3); s.tube("Metal", [b - q * .42 * z, b + q * .42 * z], .055 * z, c, w, 5)
    def a_dangles(s, t=.3, n=7, col="f0b840", z=.55, grow=.2, arc=.62, drop=.12):    # gold drops hanging round the front of the neck
        q, ax, P, D, R = s.ring_at(t, 48, grow)
        if s.c.a.get("plush", 0) > 0:                            # the drops hang from a fine chain that lies on the fur
            W = {"Neck": .4, "Chest": .6}; chain = []; m = 44; dn = A(0, -1, 0)
            for i in range(m + 1):
                u = i / m * 2 - 1; f_ = u * 24 * arc; k = int(math.floor(f_)); fr = f_ - k; b = P[k % 48] * (1 - fr) + P[(k + 1) % 48] * fr; d = unit(D[k % 48] * (1 - fr) + D[(k + 1) % 48] * fr); b = b - ax * drop - A(0, 1.25, 0) * (1 - u * u); d = unit(A(d[0], 0, d[2])); hh = s.cast("body", b + d * 6, -d); chain.append((hh[0] + d * .10 if hh else b, d))
            for _ in range(2): chain = [chain[0]] + [((chain[i - 1][0] + 2 * chain[i][0] + chain[i + 1][0]) / 4 + chain[i][1] * .015, chain[i][1]) for i in range(1, m)] + [chain[-1]]
            s.tube("Metal", [p for p, _ in chain], .075, rgb(col) * .92, W, 5)
            for i in range(n):
                p, d = chain[int(round((i + .5) / n * m))]; big = 1.35 if i == n // 2 else 1; o = p + dn * (z * .55 * big + .05); hh = s.cast("body", o + d * 6, -d); o = o + d * (max(0, (hh[0] - o) @ d + .08) if hh else 0); s.gem("Metal", o, d, z * .40 * big, z * .62 * big, rgb(col), W, .6, 4, -dn); s.ball("Metal", p, z * .15, rgb(col), W, 6, 4)
            return
        for i in range(n): k = int(round((i - (n - 1) / 2) / max(1, n - 1) * 48 * arc)) % 48; b = P[k] - ax * drop; hh = s.cast("body", b - ax * z * .7 + D[k] * 6, -D[k]); b = b + D[k] * (max(0, (hh[0] - b) @ D[k] + .06) if hh else 0); s.gem("Metal", b - ax * z * .5, D[k], z * .42, z * .74, rgb(col), {"Neck": .5, "Chest": .5}, .6, 4, ax); s.ball("Metal", b, z * .13, rgb(col), {"Neck": .5, "Chest": .5}, 6, 4)
    def a_scarf(s, col="8e2f33", t=.42, thick=.42, tails=0, col2=None, stripes=None):                # wrapped folds of cloth
        w = {"Neck": .65, "Chest": .35}; C = rgb(col)
        for j, (dt, g, r) in enumerate(((.19, .02, .95), (0, .10, 1.1), (-.18, .10, 1.0))):
            q, ax, P, D, R = s.ring_at(t + dt, 32, g); s.tube("Acc", [p + ax * .10 * math.sin(i * 2 * math.pi / 32 * 2 + j) for i, p in enumerate(P)], thick * r * .86, C * (1 - .07 * (j == 1)), w, 7, closed=True)
        q, ax, P, D, R = s.ring_at(t - .3, 32, .28)
        for k in range(tails):
            b = P[3 + 2 * k]; d = D[3 + 2 * k]; dn = unit(A(.1 * k, -1, -.05)); rows = []; cs = []
            for i in range(7):
                y = i / 6 * (2.2 - .4 * k); o = b + dn * y; h = s.cast("body", o + d * 5, -d); o = h[0] + h[1] * .16 if h and h[2] < 6.5 else o; u = unit(np.cross(d, dn)); rows.append([o - u * .42, o, o + u * .42]); cc = rgb(stripes) if stripes and i in (4, 5) else C * .92; cs.append([cc] * 3)
            s.sheet("Acc", rows, C, w, .12, colf=np.array(cs))
    def a_flowerear(s, side=1, r=.62, col="ffffff", center="ffd24a", n=5, leaves=2, leafcol="6fae52", col2=None, more=()):
        c = s.c; b, a, F = c.EARS[side]; f = F[:, 2]; p0 = b + a * .32 + F[:, 0] * -np.sign(F[0, 0]) * side * .75
        def put(p, r, col, n):
            h = s.cast("head", p + f * 5, -f)
            if h is None: return p, f
            q = h[0]; d = unit(h[1] + f * 1.0 + A(0, .25, 0)); s.flower("Acc", q + d * .1, d, r, col, {"Head": 1}, n, center, col2); return q, d
        q, d = put(p0, r, col, n); u, v, _ = basis(d)
        for k in range(leaves): an = 2.4 + k * 1.5; s.leaf("Acc", q + d * .05, u * math.cos(an) + v * math.sin(an), d, r * 1.5, r * .36, rgb(leafcol), {"Head": 1}, .1, rgb(leafcol) * 1.25)
        for dx, dy, rr, cc in more: put(p0 + F[:, 0] * -np.sign(F[0, 0]) * side * dx + a * dy, rr, cc, n)
    def a_wreath(s, cols=("ff8fb0", "ffffff", "ffb7cf"), r=.42, n=9, leafcol="6fae52", petals=5):    # flowers round the crown of the head
        c = s.c; W = {"Head": 1}; ctr = c.H + A(0, .6, .1) * c.hs; pts = []
        for i in range(n):
            a = (i - (n - 1) / 2) / n * 2 * math.pi * .82; d = unit(A(math.sin(a) * .95, .95 + .1 * math.cos(a), -math.cos(a) * .78)); sk = c.skullshape(); k = 1 / np.linalg.norm(d / sk.r); p = sk.c + d * (k * 1.02 + .02); pts.append((p, unit((p - sk.c) / sk.r ** 2)))
        if c.a.get("plush", 0) > 0:                              # a whole ring: the vine runs on behind the ears, flowers all the way round
            sk = c.skullshape(); vine = []; m = 60
            for i in range(m):
                t = 2 * math.pi * i / m; d = unit(A(math.sin(t) * .95, .95 + .1 * math.cos(t), -math.cos(t) * .78)); q = sk.c + d * (1.02 / np.linalg.norm(d / sk.r) + .02); nr = unit((q - sk.c) / sk.r ** 2); hh = s.cast("head", q + nr * 4, -nr); near = min(np.linalg.norm(q - c.EARS[e][0]) for e in (1, -1)) < 1.15 * c.a["earw"]; far = hh is not None and np.linalg.norm(hh[0] - q) < .8
                vine.append((hh[0] + nr * .04 if far else q, nr, near or not far))
            for i in range(2): vine = [(((vine[j - 1][0] + 2 * v[0] + vine[(j + 1) % m][0]) / 4), v[1], v[2]) for j, v in enumerate(vine)]
            s.tube("Acc", [q + d * .10 for q, d, _ in vine], .11, rgb(leafcol) * .8, W, 5, closed=True); k = 0; last = None
            free = [i for i in range(-m // 2, m // 2) if not vine[i][2]]; front = [i for i in free if abs(i) < m // 4]; back = [i for i in free if abs(i) >= m // 4]
            back = sorted(i % m for i in back); step = 4; pick = [i for i in range(-m // 4 + 3, m // 4, step) if i in front]; pick += [i for i in range(m // 2 - 5 * step, m // 2 + 5 * step + 1, step) if i in back]
            for i in pick:
                q, d, _ = vine[i % m]; s.flower("Acc", q + d * .14, d, r * (1.15 if i == 0 else 1 - .12 * (k % 2)), cols[k % len(cols)], W, petals); u, v, _ = basis(d); k += 1
                for e in (1, -1): s.leaf("Acc", q + d * .06, u * e + v * .5, d, r * 1.1, r * .28, rgb(leafcol), W)
            return
        if c.a["tufts"] > 0:                                     # laid on the real head, not on the plain dome under it
            for i, (p, d) in enumerate(pts):
                hh = s.cast("head", p + d * 4, -d)
                if hh and np.linalg.norm(hh[0] - p) < .8: pts[i] = (hh[0] + d * .04, d)
        s.tube("Acc", [p + d * .08 for p, d in pts], .10, rgb(leafcol) * .8, W, 5)
        for i, (p, d) in enumerate(pts):
            if min(np.linalg.norm(p - c.EARS[e][0] - A(0, .3, 0)) for e in (1, -1)) < 1.05 * c.a["earw"]: continue   # behind an ear
            s.flower("Acc", p + d * .12, d, r * (1.15 if i == n // 2 else 1 - .12 * (i % 2)), cols[i % len(cols)], W, petals); u, v, _ = basis(d)
            for e in (1, -1): s.leaf("Acc", p + d * .05, u * e + v * .5, d, r * 1.25, r * .3, rgb(leafcol), W)
    def a_bow(s, side=1, col="58b368", z=.7):
        c = s.c; b, a, F = c.EARS[side]; f = F[:, 2]; h = s.on("head", b + a * .3 + f * 5 + F[:, 0] * 0, -f); s.bowat(h[0] + unit(h[1] + f) * .1, unit(h[1] + f), rgb(col), z, {"Head": 1})
    def bowat(s, p, d, C, z, w):
        u, v, d = basis(d)
        for e in (1, -1): q = unit(u * e + v * .22); s.ball("Acc", p + q * .55 * z, (.52 * z, .16 * z, .36 * z), C, w, 8, 6, np.stack([q, d, np.cross(q, d)], 1)); s.leaf("Acc", p, unit(u * e * .55 - v), d, .95 * z, .19 * z, C * .85, w)
        s.ball("Acc", p + d * .08 * z, .2 * z, C * .8, w, 7, 5)
    def a_tuftleaves(s, col="6fae52", z=.9):                      # leaves growing at the ear tips
        for sx in (1, -1):
            b, a, F = s.c.EARS[sx]; t = b + a * s.c.EL * .78
            for e in (-.5, 0, .5): s.leaf("Acc", t + F[:, 2] * -.05, unit(a + F[:, 0] * e), F[:, 2], z * (1 - .2 * abs(e)), .2 * z, rgb(col), {"EarL" if sx > 0 else "EarR": 1}, .1, rgb(col) * 1.3)
    def a_earring(s, side=1, col="f2c14e", gem="5fd0e0", t=.42):
        b, a, F = s.c.EARS[side]; o = F[:, 0] * np.sign(F[0, 0]) * side; w = {"EarL" if side > 0 else "EarR": 1}; p = b + a * s.c.EL * t + o * 1.15 * s.c.a["earw"] * s.c.a["ear"] ** .3 * (1 - t) * 1.0; s.tube("Metal", [p + A(0, -.22, 0) + (o * math.cos(q) + A(0, 1, 0) * math.sin(q)) * .27 for q in (2 * math.pi * i / 12 for i in range(12))], .06, rgb(col), w, 5, closed=True)
        if gem: s.gem("Gem", p + A(0, -.66, 0), F[:, 2], .15, .2, rgb(gem), w)
    def a_crown(s, col="f2c14e", gem="ff4d6d", z=1.0, n=7, velvet="b02040", pearls=True, tall=1.0, h0=.42, lean=.12):
        c = s.c; t = s.top(0, -.15 * c.hs)[0]; ax = unit(A(0, 1, .10)); u, v, _ = basis(ax, (0, 0, -1)); D = lambda a: u * math.sin(a) + v * math.cos(a); R = .92 * z * c.hs ** .5; W = {"Head": 1}; C = rgb(col); a0 = math.pi if (v @ A(0, 0, -1)) < 0 else 0; N = n * 4
        b = t - ax * .16; low = [min(0, (s.on("head", b + D(a0 + 2 * math.pi * i / N) * R + ax * 6, -ax)[0] - b) @ ax + .02) for i in range(N)]
        prof = lambda i: h0 * z + (.62 * z * tall * (1.25 if (i // 4) % n == 0 and i % 4 == 0 else 1)) * max(0, 1 - abs((i % 4) - (0 if i % 4 < 2 else 4)) / 1.45)
        rows = []
        for k, (r, top) in enumerate(((R, 0), (R + .03, 1), (R - .10, 1), (R - .10, 0))): rows.append([b + D(a0 + 2 * math.pi * i / N) * (r + (lean * z * prof(i) if top else 0)) + ax * (prof(i) if top else low[i] - .12) for i in range(N)])
        rows.append(rows[0]); V, f = lathe(rows); s.fix("Metal", V, f, C, W, rows[0]); s.tube("Metal", [b + D(a0 + 2 * math.pi * i / 24) * (R + .03) + ax * (.10 + min(low)) for i in range(24)], .07 * z, C * .88, W, 5, closed=True)
        g = gem if isinstance(gem, (list, tuple)) else [gem]
        for k in range(n):
            a = a0 + 2 * math.pi * k / n; d = D(a); H = prof(4 * k)
            if pearls: s.ball("Gem", b + d * (R + .03 + lean * z * H) + ax * (H + .05), .11 * z * (1.3 if k == 0 else 1), rgb(g[k % len(g)]), W, 7, 5)
            s.gem("Gem", b + d * (R + .05) + ax * (h0 * .5 * z), d, .13 * z, .17 * z, rgb(g[k % len(g)]), W, .6, 4, ax)
        if velvet: s.ball("Acc", b + ax * .22 * z, (R * .88, .52 * z, R * .88), rgb(velvet), W, 12, 6)
    def a_tiara(s, col="f4f0ff", gem="9fe0ff", z=1.0, n=5):
        c = s.c; ctr = c.H + A(0, .3, .1) * c.hs; W = {"Head": 1}; P = []
        for i in range(17): a = (i / 16 - .5) * 2.3; d = unit(A(math.sin(a), 1.02, -math.cos(a) * .72)); h = s.on("head", ctr + d * 9, -d); P.append((h[0], unit(h[1] * .6 + d)))
        s.tube("Metal", [p + d * .06 for p, d in P], .085 * z, rgb(col), W, 6)
        for k in range(n):
            i = int(round(8 + (k - (n - 1) / 2) * 2.6)); p, d = P[i]; up = unit(d + A(0, .9, 0)); L = (1.15 - .28 * abs(k - (n - 1) / 2)) * z; s.crystal("Metal", p + d * .02, up, L, .13 * z, rgb(col), W, 4, .7); s.gem("Gem", p + up * L * .45 + A(0, 0, -.1), unit(A(0, .2, -1)), .15 * z, .22 * z, rgb(gem), W)
        p, d = P[8]; s.gem("Gem", p + d * .1 + A(0, -.18, 0), unit(d + A(0, -.3, -1)), .2 * z, .3 * z, rgb(gem), W)
    def a_browgem(s, col="8a5cff", z=1.0, y=.95, setting="f2c14e", n=6, mat="Gem"):
        c = s.c; h = s.on("head", A(0, c.H[1] + y * c.hs, c.H[2] - 9), (0, 0, 1)); s.gem(mat, h[0] + h[1] * .05, h[1], .24 * z, .34 * z, rgb(col), {"Head": 1}, .8, n)
        if setting: s.gem("Metal", h[0] + h[1] * .0, h[1], .32 * z, .43 * z, rgb(setting), {"Head": 1}, .3, n)
    def a_crest(s, col="8fa0ff", col2=None, z=1.0, mat="Gem"):    # a crown of crystals growing from the forehead (Crystal Lion)
        c = s.c; W = {"Head": 1}; ctr = c.H + A(0, .2, .1) * c.hs; C, C2 = rgb(col), rgb(col2) if col2 else None
        for i, (a, L, r) in enumerate(((0, 1.9, .42), (.36, 1.6, .36), (-.36, 1.6, .36), (.72, 1.15, .3), (-.72, 1.15, .3))):
            d = unit(A(math.sin(a) * .8, 1.0, -.62 * math.cos(a))); h = s.on("head", ctr + d * 9, -d); s.crystal(mat, h[0], unit(A(math.sin(a) * .7, 1, -.12)), L * z, r * z, C, W, 5, .45, C2)
        h = s.on("head", A(0, c.H[1] + .95 * c.hs, c.H[2] - 9), (0, 0, 1)); s.gem(mat, h[0] + h[1] * .06, h[1], .34 * z, .74 * z, C * .6 + .4, W, 1.0, 4)
    def a_cheekcrystals(s, col="8fa0ff", col2=None, z=1.0, mat="Gem"):
        c = s.c; C, C2 = rgb(col), rgb(col2) if col2 else None
        for sx in (1, -1):
            for y, z0, dy, L in ((.6, .5, .75, 1.5), (-.35, .45, .0, 1.25), (-1.2, .3, -.65, 1.35)): h = s.on("head", c.H + A(sx * 9, y * c.hs, z0), (-sx, 0, 0)); s.crystal(mat, h[0] - A(sx * .35, 0, 0), unit(A(sx, dy, .35)), (L + .35) * z, .30 * z, C, {"Head": 1}, 5, .5, C2)
    def a_legcrystals(s, col="8fa0ff", col2=None, z=1.0, mat="Gem", front=True, back=True):
        c = s.c; C, C2 = rgb(col), rgb(col2) if col2 else None
        for sx in (1, -1):
            S = "L" if sx > 0 else "R"
            for on, bone, x, y, zz in ((front, "Forearm", c.fx, (c.F["el"][0] + c.F["wr"][0]) * .47, c.F["wr"][1] + .1), (back, "Hock" if 0 else "Shin", c.bx, c.B["kn"][0] * .82, c.B["kn"][1] + .5)):
                if not on: continue
                for dx, L, dy in ((0, 1.8, 0), (.42, 1.25, -.35), (-.42, 1.25, -.35)):
                    h = s.on("body", (x * sx + dx * .8, y + dy, zz - 6), (0, 0, 1)); s.crystal(mat, h[0] - h[1] * .08, unit(A(dx * .8, 1.0, -.38)), L * z, .29 * z, C, {bone + S: 1}, 5, .5, C2)
    def a_backcrystals(s, col="8fa0ff", col2=None, z=1.0, n=5, mat="Gem", us=(.0, .95), lean=.55):
        for i in range(n):
            u = us[0] + (us[1] - us[0]) * i / max(1, n - 1); h = s.spine(u); k = 1.0 - .35 * abs(i / max(1, n - 1) - .35); 
            s.cluster(mat, h[0] - h[1] * .1, unit(h[1] + A(0, 0, lean)), 1.7 * z * k, rgb(col), "body1", 3, .6, .2 * z, i + 3, rgb(col2) if col2 else None)
    def a_shouldercrystals(s, col="8fa0ff", col2=None, z=1.0, mat="Gem"):
        for sx in (1, -1): h = s.flank(.10, .82, sx); s.cluster(mat, h[0] - h[1] * .12, unit(h[1] * .8 + A(0, .7, .8)), 1.7 * z, rgb(col), "body1", 4, .5, .22 * z, 5, rgb(col2) if col2 else None)
    def a_tailcrystal(s, col="8fa0ff", col2=None, z=1.0, n=5, mat="Gem"):
        P = s.c.tailpts; d = unit(P[-1] - P[-3]); s.cluster(mat, np.array(P[-1]) - d * .15, d, 2.1 * z, rgb(col), {"Tail5": 1}, n, .55, .24 * z, 8, rgb(col2) if col2 else None)
    def a_tailball(s, col="fff0a0", r=.6, mat="Glow"): P = s.c.tailpts; d = unit(P[-1] - P[-3]); s.ball(mat, P[-1] + d * r * .7, r, rgb(col), {"Tail5": 1}, 12, 8)
    def a_tailleaf(s, col="6fae52", z=1.0, n=3):
        P = s.c.tailpts; d = unit(P[-1] - P[-3])
        for k in range(n): e = (k - (n - 1) / 2) * .7; s.leaf("Acc", P[-1] - d * .1, unit(d + A(e, 0, 0)), unit(A(0, .3, 1)), 1.6 * z, .34 * z, rgb(col), {"Tail5": 1}, .15, rgb(col) * 1.3)
    def a_tailfin(s, col="ff9a6c", col2=None, z=1.0): P = s.c.tailpts; d = unit(P[-1] - P[-3]); s.fan("Acc", P[-1] - d * .3, d, A(1, 0, 0), 2.3 * z, 1.25, rgb(col), rgb(col2 or col), {"Tail5": 1})
    def fan(s, m, b, d, nrm, L, arc, C, C2, w, n=7, thick=.07):
        """A ribbed fin or fan: scalloped edge, spreading in the plane at right angles to nrm."""
        d = unit(d); u = unit(np.cross(d, nrm)); R = []; cs = []
        for i in range(5):
            t = i / 4; row = []; cc = []
            for j in range(2 * n + 1): a = (j / (2 * n) - .5) * 2 * arc; k = 1 if j % 2 == 0 else .88; r = L * t * k * (1 - .22 * abs(a / arc) ** 2); row.append(b + (d * math.cos(a) + u * math.sin(a)) * max(r, .02) + unit(nrm) * (.06 if j % 2 == 0 else -.03) * t); cc.append((C * (1 - t) + C2 * t) * (1.0 if j % 2 == 0 else .86))
            R.append(row); cs.append(cc)
        s.sheet(m, R, C, w, thick, colf=np.array(cs))
    def a_fins(s, col="ff9a6c", col2=None, z=1.0, back=True, cheeks=True):
        C, C2 = rgb(col), rgb(col2 or col)
        if back:
            rows = []; cs = []; N = 13
            for i in range(N):
                u = -.02 + .95 * i / (N - 1); h = s.spine(u); H = 1.75 * z * math.sin(math.pi * min(1, (i + .6) / N)) ** .8 * (1 if i % 2 == 0 else .82); rows.append([h[0] - A(0, .15, 0), h[0] + A(0, H * .5, .25 * H), h[0] + A(0, H, .6 * H)]); cs.append([C, C * .5 + C2 * .5, C2])
            s.sheet("Acc", rows, C, "body", .10, colf=np.array(cs))
        if cheeks:
            for sx in (1, -1): h = s.on("head", s.c.H + A(sx * 9, -.35 * s.c.hs, .5), (-sx, 0, 0)); s.fan("Acc", h[0] - A(sx * .3, 0, 0), unit(A(sx, .15, .55)), A(0, .25, -1), 1.75 * z, .85, C, C2, {"Head": 1})
    def a_wings(s, style="feather", col="ffffff", col2=None, z=1.0, u=.18):
        """Wings on their own bones (WingL, WingR), so they can flutter."""
        C, C2 = rgb(col), rgb(col2 or col)
        for sx in (1, -1):
            h = s.flank(u, .90, sx); b = h[0] - h[1] * .15; bone = "WingL" if sx > 0 else "WingR"; w = {bone: 1}; z = z * (1.22 if style in ("feather", "angel") else 1); s.extra[bone] = (b, b + A(sx * 1.2, 1.5, 1.2), "Chest"); out = unit(A(sx * .75, .62, .5)); 
            if style in ("feather", "angel"):
                arm = [b, b + A(sx * 1.0, 1.5, .5) * z, b + A(sx * 1.7, 2.6, 1.5) * z, b + A(sx * 2.0, 2.9, 2.8) * z]; s.tube("Acc", arm, [.30 * z, .32 * z, .26 * z, .12 * z], C, w, 7)
                for layer, (n, L0, W0) in enumerate(((8, 3.1, .42), (7, 1.9, .40), (6, 1.1, .38))):
                    for i in range(n):
                        t = i / (n - 1); k = t * 3; j = min(2, int(k)); p = arm[j] + (arm[j + 1] - arm[j]) * (k - j); d = unit(A(sx * (.10 + .55 * t), -.62 + 1.15 * t, 1.0)); off = unit(np.cross(d, A(0, 1, 0)) * sx) * (.10 * layer)
                        s.leaf("Acc", p - off + A(sx * .04 * i, 0, 0), d, A(sx, .5, -.1), L0 * z * (.72 + .4 * t), W0 * z, (C if layer else C * .6 + C2 * .4), w, .06, C2 if layer == 0 else C)
            elif style in ("butterfly", "bee", "crystal"):
                dark = rgb("2a1a16") if style == "butterfly" else C * .8
                for up, L, arc in ((1, 5.4, .62), (-1, 3.7, .58)):
                    d = unit(A(sx * .72, .95 if up > 0 else -.02, .72)); nrm = unit(np.cross(d, A(sx * .3, -1, .8))); v = unit(np.cross(nrm, d)); rows = []; cs = []; L *= z * (.80 if style == "bee" else 1.12 if style == "crystal" else 1)
                    for i in range(7):
                        t = i / 6; r = []; cc = []; wd = L * .42 * math.sin(math.pi * min(1, t * .80 + .06)) ** .7
                        for j in range(7): e = (j - 3) / 3; q = b + d * L * t + v * wd * e + nrm * .10 * L * math.sin(math.pi * t); r.append(q); edge = max(abs(e), nss(.72, 1, np.array(t))); vein = abs(e * 3 % 1.5 - .75) < .12; cc.append(dark if style == "butterfly" and (edge > .82) else (C * (1 - t) + C2 * t))
                        rows.append(r); cs.append(cc)
                    if style == "crystal":
                        for e in (-.5, 0, .5): s.crystal("Gem", b, unit(d + v * e * .8), L * (1.05 - .28 * abs(e)), .27 * z, C, w, 4, .55, C2)
                    else: s.sheet("Acc" if style == "butterfly" else "Glass", rows, C, w, .06, colf=np.array(cs))
                    if style == "butterfly":
                        for e, t in ((-.45, .86), (.1, .92), (.55, .84)): i = 6 * t; q = b + d * L * t + v * L * .42 * math.sin(math.pi * min(1, t * .8 + .06)) ** .7 * e + nrm * .1 * L * math.sin(math.pi * t); s.ball("Acc", q, (.11 * z, .11 * z, .11 * z), A(1, 1, .95), w, 6, 4)
    def a_cape(s, col="7a1f34", trim="f2c14e", us=(-.02, 1.02), drop=1.25, ermine=False, clasp=None, stars=None, lining=None, grow=.17, motif=None, pearls=None):
        """A cloak lying over the back: a grid of rays from inside the body, so it follows the fur exactly."""
        c = s.c; NU, NV = 13, 17; C = rgb(col); rows, cs = [], []
        soft = c.a["plush"] > 0; us = (max(us[0], .10), us[1]) if soft else us; y5 = s.spine(.5)[0][1]; cap = lambda t: y5 + .25 + 1.1 * max(0, .5 - t)      # (the neck comes up through the front of the cloak instead of lifting it)
        for i in range(NU):
            t = i / (NU - 1); z = c.zf + (us[0] + (us[1] - us[0]) * t) * (c.zb - c.zf); a1 = drop * (.80 + .28 * math.sin(math.pi * min(1, t * .8 + .22))); r = []; q0 = A(0, c.hy - .2, z)
            for j in range(NV): a = (j / (NV - 1) * 2 - 1) * a1; d = A(math.sin(a), math.cos(a), 0); h = s.cast("body", q0 + d * 9, -d); r.append(h[0] + (h[1] * .4 + d * .6) * (grow + .05 * math.sin(j * 1.9 + i * .2) * abs(j / (NV - 1) * 2 - 1)) if h else q0 + d * 2.3)
            if soft: r = [p if p[1] <= cap(t) else A(p[0], cap(t) + .15 * min(1, p[1] - cap(t)), p[2]) for p in r]
            rows.append(r)
        g = np.array(rows)
        for _ in range(2): q = g.copy(); q[1:-1] = .5 * g[1:-1] + .25 * (g[2:] + g[:-2]); q[:, 1:-1] = .5 * q[:, 1:-1] + .25 * (q[:, 2:] + q[:, :-2]); g = np.where(np.linalg.norm(q - A(0, c.hy, 0) * A(1, 1, 0) - g * A(0, 0, 1), axis=2)[..., None] > 0, q, g)
        s.sheet("Cloth", g, C, "body", .10); rim = [g[i, 0] for i in range(NU)] + [g[-1, j] for j in range(1, NV)] + [g[i, -1] for i in range(NU - 2, -1, -1)] + [g[0, j] for j in range(NV - 2, 0, -1)]
        T = rgb(trim); s.tube("Acc" if ermine else "Metal", rim, .24 if ermine else .11, T, "body", 6, closed=True)
        if pearls:                                               # a string of pearls along the hem
            Q = np.array(rim + rim[:1]); L_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); N_ = int(L_[-1] / .50)
            for x in np.arange(N_) * L_[-1] / N_: p = A(*(np.interp(x, L_, Q[:, e]) for e in range(3))); o = unit(p - A(0, c.hy - .4, p[2])); s.ball("Acc", p + o * .06, .20, rgb(pearls), "body", 6, 4)
        if ermine:
            for i, p in enumerate(rim):
                if i % 3 == 0: o = unit(p - A(0, c.hy - .4, p[2])); s.ball("Acc", p + o * .2, (.07, .07, .11), rgb("2a2230"), "body", 5, 4)
        if stars:
            r = random.Random(5); st = rgb(stars)
            for k in range(26): i, j = r.randrange(1, NU - 1), r.randrange(1, NV - 1); p = g[i, j]; o = unit(p - A(0, c.hy - .4, p[2])); z = r.choice((.12, .17, .23)); u, v, o = basis(o); O = [p + o * .09 + (u * math.sin(math.pi * q / 5) + v * math.cos(math.pi * q / 5)) * z * (1 if q % 2 == 0 else .42) for q in range(10)]; s.buf("Glow").add(np.array(O + [p + o * .11]), [(10, q, (q + 1) % 10) for q in range(10)], st, "body", out=("dir", o))
        q, ax, P, D, R = s.ring_at(-.05, 32, .10); F = [k for k in range(-9, 10)]; s.tube("Metal", [P[k % 32] for k in F], .12, T if not ermine else rgb("f2c14e"), "body", 6)
        if clasp: s.gem("Gem", P[0] + D[0] * .14, D[0], .30, .36, rgb(clasp), "body", up=ax); s.gem("Metal", P[0] + D[0] * .08, D[0], .40, .46, rgb("f2c14e"), "body", .2, up=ax)
    def a_usekh(s, cols=("2e62c9", "f2c14e", "3fc1b0", "f2c14e"), t0=.42, dt=.17, gem=None):                # a broad Egyptian collar
        for k, col in enumerate(cols):
            q, ax, P, D, R = s.ring_at(t0 - dt * k, 40, .05 + .03 * k); q2, ax2, P2, D2, R2 = s.ring_at(t0 - dt * (k + 1), 40, .08 + .03 * k); w = {"Neck": .35, "Chest": .65}; V, f = lathe([[p + d * .02 for p, d in zip(P, D)], [p + d * .10 for p, d in zip(P, D)], [p + d * .10 for p, d in zip(P2, D2)], [p - d * .05 for p, d in zip(P2, D2)]]); s.fix("Metal" if k % 2 else "Acc", V, f, rgb(col), w, P)
        for i in range(-8, 9, 2): s.gem("Metal", P2[i % 40] - ax * .12 + D2[i % 40] * .12, D2[i % 40], .13, .24, rgb("f2c14e"), {"Neck": .2, "Chest": .8}, .5, 4, ax)
        if gem: q, ax, P, D, R = s.ring_at(t0 - dt * 1.5, 40, .2); s.gem("Gem", P[0], D[0], .3, .38, rgb(gem), {"Neck": .3, "Chest": .7}, up=ax)
    def a_nemes(s, c1="2e55c0", c2="f2c14e"):                      # the striped royal head cloth
        c = s.c; H, h = c.H, c.hs; W = {"Head": 1}; N, M = 13, 21; rows, cs = [], []
        for i in range(N):
            th = -.62 + 2.05 * i / (N - 1); r = []; cc = []
            for j in range(M): ph = (j / (M - 1) * 2 - 1) * 1.42; d = unit(A(math.sin(ph) * 1.0, math.cos(ph) * math.cos(th), math.cos(ph) * math.sin(th))); q = s.c.skullshape(); k = 1 / np.linalg.norm(d / q.r); r.append(q.c + d * (k * 1.06 + .05)); cc.append(rgb(c1) if (i // 1) % 2 else rgb(c2))
            rows.append(r); cs.append(cc)
        s.sheet("Cloth", rows, rgb(c1), W, .10, colf=np.array(cs)); s.tube("Metal", rows[0], .13, rgb(c2), W, 6)
        for sx in (1, -1):
            R, CC = [], []
            for i in range(8): t = i / 7; p = H + A(sx * (2.35 - .5 * t) * c.a["headw"], .1 - 2.9 * t, .45 - .35 * t) * h; R.append([p + A(0, 0, -.55) * h + A(-sx * .12, 0, 0), p, p + A(0, 0, .55) * h + A(-sx * .12, 0, 0)]); CC.append([rgb(c1) if i % 2 else rgb(c2)] * 3)
            s.sheet("Cloth", R, rgb(c1), {"Head": .8, "Neck": .2}, .12, colf=np.array(CC))
        p = s.on("head", A(0, H[1] + 1.3 * h, H[2] - 9), (0, 0, 1)); s.tube("Metal", [p[0] + A(0, -.1, -.1), p[0] + A(0, .45, -.35), p[0] + A(0, .85, -.15), p[0] + A(0, 1.0, -.45)], [.15, .17, .2, .07], rgb(c2), W, 7)
    def a_pearls(s, t=.38, col="fff6fb", r=.17, n=22, rows=1, gem=None, sag=0.0):
        for k in range(rows):
            q, ax, P, D, R = s.ring_at(t - .22 * k, n + 4 * k, r * .7); m = n + 4 * k
            for i in range(m): s.ball("Gem", P[i] - ax * sag * max(0, math.cos(2 * math.pi * i / m)) * (k + 1), r * (1 + .5 * (i == 0)), rgb(col), {"Neck": .6, "Chest": .4}, 7, 5)
        if gem: s.pendant("gem", P[0] - ax * r, D[0], ax, rgb(gem), None, 1, {"Neck": .5, "Chest": .5})
    def a_anklets(s, col="f2c14e", gem=None, h=.36, y=1.55, front=True, back=True, mat="Metal"):
        c = s.c
        for sx in (1, -1):
            for on, bone, x, z in ((front, "Forearm", c.fx, c.F["wr"][1] + .03), (back, "Hock", c.bx, c.B["an"][1] + .05)):
                if not on: continue
                q = A(x * sx, y, z); D = [A(math.sin(2 * math.pi * i / 16), 0, -math.cos(2 * math.pi * i / 16)) for i in range(16)]; P = []
                for d in D: hh, n, i, t = s.bb.ray_cast(Vector(q), Vector(d), 2.0); P.append(q + d * min(1.25, t if hh is not None else .8))
                w = {bone + ("L" if sx > 0 else "R"): 1}; V, f = lathe([[p + A(0, yy, 0) + d * o for p, d in zip(P, D)] for yy, o in ((-h / 2, -.08), (-h / 2, .09), (h / 2, .09), (h / 2, -.08))]); s.fix(mat, V, f, rgb(col), w, P)
                if gem: s.gem("Gem", P[0] + D[0] * .1, D[0], .17, .2, rgb(gem), w)
    def plate(s, m, us, hs, sx, col, w, grow=.16, edge=None, n=(6, 6), bulge=.1):
        g = [[None] * n[1] for _ in range(n[0])]
        for i in range(n[0]):
            for j in range(n[1]):
                a, b = i / (n[0] - 1), j / (n[1] - 1); k = .5 - .5 * math.cos(math.pi * b); wd = 1 - .35 * abs(b * 2 - 1) ** 2; h = s.flank((us[0] + us[1]) / 2 + (us[1] - us[0]) * (a - .5) * wd, hs[0] + (hs[1] - hs[0]) * b, sx); g[i][j] = h[0] + unit(h[1] + A(sx, .2, 0)) * (grow + bulge * math.sin(math.pi * a) * math.sin(math.pi * b))
        s.sheet(m, g, rgb(col), w, .12)
        if edge: G = np.array(g); rim = list(G[:, 0]) + list(G[-1, 1:]) + list(G[-2::-1, -1]) + list(G[0, -2:0:-1]); s.tube("Metal", rim, .085, rgb(edge), w, 5, closed=True)
    def a_armor(s, col="b9bfcc", trim="f2c14e", emblem=None, plume=None, gem=None, helm=True):
        c = s.c; M = "Metal"
        for sx in (1, -1):
            S = "L" if sx > 0 else "R"; s.plate(M, (-.16, .30), (.52, 1.0), sx, col, {"Chest": .6, "Shoulder" + S: .4}, .22, trim, bulge=.22); s.plate(M, (.36, .62), (.42, .98), sx, col, "body", .14, trim, (5, 6)); s.plate(M, (.68, 1.02), (.55, 1.0), sx, col, {"Hips": 1}, .2, trim, bulge=.15)
        s.a_usekh((col, trim), .32, .28); q, ax, P, D, R = s.ring_at(-.12, 40, .24)
        if emblem: s.gem("Metal", P[0], D[0], .52, .66, rgb(trim), {"Chest": 1}, .2, 5, ax); s.gem("Gem", P[0] + D[0] * .1, D[0], .34, .44, rgb(emblem), {"Chest": 1}, .4, 5, ax)
        s.a_anklets(col, None, 1.15, 2.3, True, True)
        if helm:
            W = {"Head": 1}; H, h = c.H, c.hs; rows = []
            for i in range(8):
                t = i / 7; r = []
                for j in range(7): x = (j / 6 * 2 - 1) * (.42 + .62 * t ** 1.4) * h; y = (.15 + 1.75 * t) * h; q = s.on("head", A(x, H[1] + min(y, 1.35 * h), H[2] - 9), (0, 0, 1)) if y < 1.3 * h else s.on("head", A(x, H[1] + 9, H[2] - .9 * h + (y - 1.3 * h) * 2.6), (0, -1, 0)); r.append(q[0] + q[1] * .13)
                rows.append(r)
            s.sheet(M, rows, rgb(col), W, .12); G = np.array(rows); s.tube(M, list(G[:, 0]) + list(G[-1, 1:]) + list(G[-2::-1, -1]) + list(G[0, -2:0:-1]), .08, rgb(trim), W, 5, closed=True)
            if plume:
                for k in range(7): b = s.top(0, (-.9 + .33 * k) * h); s.leaf("Acc", b[0] + A(0, .05, 0), unit(A(0, 1.0 - .05 * k, .35 + .16 * k)), A(1, 0, 0), (1.5 - .07 * k) * h, .26, rgb(plume), W, .02, rgb(plume) * 1.25)
    def a_lantern(s, col="96ffe1", stalk="1a6478"):                # an anglerfish's lamp
        c = s.c; h = s.on("head", A(0, c.H[1] + 9, c.H[2] - .7), (0, -1, 0)); P = [h[0] - A(0, .15, 0), h[0] + A(0, 1.5, .1), h[0] + A(0, 2.6, -.9), h[0] + A(0, 2.5, -2.3), h[0] + A(0, 1.75, -2.9)]; from anatomy import catmull; q, r = catmull(P, [.2, .16, .13, .11, .1], 4); s.tube("Acc", q, r, rgb(stalk), {"Head": 1}, 6); s.ball("Glow", P[-1] - A(0, .42, 0), .5, rgb(col), {"Head": 1}, 12, 8)
        for k in range(3): s.leaf("Acc", P[-1] - A(0, .05, 0), unit(A(math.sin(k * 2.1), .2, math.cos(k * 2.1))), (0, 1, 0), .6, .14, rgb(stalk), {"Head": 1})
    def a_halo(s, col="ffe27a", r=1.5, y=1.7): c = s.c; q = s.top()[0] + A(0, y, .2); s.tube("Glow", [q + A(math.cos(a) * r, 0, math.sin(a) * r) for a in (2 * math.pi * i / 28 for i in range(28))], .15, rgb(col), {"Head": 1}, 6, closed=True)
    def a_orbit(s, cols=("f2c14e",), n=5, r=5.2, z=.42, y=.9, mat="Gem", kind="gem"):
        c = s.c; q = A(0, c.hy + y, .2); s.extra["Orbit"] = (q, q + A(0, 1, 0), "Root")
        for i in range(n):
            a = 2 * math.pi * i / n + .4; p = q + A(math.cos(a) * r * .82, .5 * math.sin(a * 2), math.sin(a) * r * 1.15); C = rgb(cols[i % len(cols)])
            if kind == "gem": s.crystal(mat, p - A(0, z, 0), (0, 1, 0), z * 2, z * .55, C, {"Orbit": 1}, 5, .45); s.crystal(mat, p - A(0, z * .4, 0), (0, -1, 0), z * 1.1, z * .5, C, {"Orbit": 1}, 5, .6)
            else: s.pendant("star", p, A(math.cos(a), 0, math.sin(a)), A(0, 1, 0), C, None, z * 2.4, {"Orbit": 1})
    def a_strands(s, col="46874a", n=7, L=2.4, col2=None, where="flank"):   # kelp fronds growing in the coat
        for sx in (1, -1):
            for i in range(n):
                u = .02 + .95 * i / (n - 1); h = s.flank(u, .92 - .12 * (i % 2), sx); b = h[0] - h[1] * .05; R = []
                LL = L * (.75 + .25 * ((i * 7) % 3) / 2)
                for k in range(6):
                    t = k / 5; q = b + A(0, -LL * t, LL * .30 * t); f = s.cast("body", A(sx * 12, q[1], q[2]), (-sx, 0, 0)); x = f[0][0] if f and abs(f[0][0]) > .8 else b[0]; q = A(x + sx * (.08 + .22 * t), q[1], q[2] + .18 * math.sin(t * 5 + i)); wd = .30 * (1 - t) ** .6 + .03; R.append([q + A(0, 0, -wd), q + A(sx * .05, 0, 0), q + A(0, 0, wd)])
                s.sheet("Acc", R, rgb(col), "body", .06, rgb(col2 or col))
    def a_tentacles(s, col="dcb4ff", col2="ff96e6", n=6, L=3.2, r=.16, on="tail", mat="Acc"):
        P = s.c.tailpts; d = unit(P[-1] - P[-3]); b = np.array(P[-1])
        for k in range(n):
            a = 2 * math.pi * k / n; u, v, _ = basis(d); q = u * math.cos(a) + v * math.sin(a); pts = [b + q * .3 + (d * .25 * math.sin(math.pi * t) + q * (.5 * t + .3 * math.sin(math.pi * t)) + A(0, -1, .25) * t * t * L * .62 + d * t * L * .35) + q * .15 * math.sin(t * 9 + k) for t in (i / 8 for i in range(9))]; s.tube(mat, pts, [r * (1 - .7 * i / 8) for i in range(9)], rgb(col), {"Tail5": 1}, 5, col2=rgb(col2)); s.ball("Glow", pts[-1], r * .9, rgb(col2), {"Tail5": 1}, 6, 4)
    def a_stinger(s, col="5f4128", col2="2a1a12", z=1.0):
        P = s.c.tailpts; R = s.c.tailrad; n = len(P)
        for i in range(4, n - 2, 6): d = unit(P[i + 1] - P[i]); s.tube("Acc", [P[i] - d * .28, P[i], P[i] + d * .28], [R[i] * .98, R[i] * 1.13, R[i] * .98], rgb(col), {"Tail%d" % min(5, 1 + i * 5 // n): 1}, 10)
        d = unit(P[-1] - P[-3]); b = P[-1]; s.ball("Acc", b + d * .25 * z, (.62 * z, .62 * z, .62 * z), rgb(col), {"Tail5": 1}, 10, 7); s.tube("Acc", [b + d * .6 * z, b + d * 1.1 * z + A(0, .05, -.1), b + d * 1.5 * z + A(0, -.25, -.2), b + d * 1.7 * z + A(0, -.7, -.2)], [.34 * z, .24 * z, .13 * z, .01], rgb(col2), {"Tail5": 1}, 7)
    def a_shell(s, side=1, col="ffd9c4", z=.9):
        b, a, F = s.c.EARS[side]; f = F[:, 2]; h = s.on("head", b + a * .25 + f * 5, -f); s.pendant("shell", h[0] + A(0, .45 * z, 0) + f * .12, unit(f + A(0, .1, 0)), A(0, 1, 0), rgb(col), None, z * 1.5, {"Head": 1})
    def a_coralhorns(s, col="f05a6e", z=1.0, side=(1, -1)):
        for sx in side:
            h = s.on("head", s.c.H + A(sx * .62 * s.c.hs, 9, -.1), (0, -1, 0)); b = h[0] - A(0, .1, 0); C = rgb(col); t = b + A(sx * .25, 1.0, 0) * z; s.tube("Acc", [b, b + A(sx * .1, .5, 0) * z, t], [.2 * z, .17 * z, .14 * z], C, {"Head": 1}, 6)
            for e, L in ((.7, .8), (-.45, .75), (.15, .95)): q = t + unit(A(sx * e, 1, .15 * e)) * L * z; s.tube("Acc", [t, (t + q) / 2 + A(sx * e * .1, 0, 0), q], [.14 * z, .12 * z, .10 * z], C, {"Head": 1}, 6, col2=C * .6 + .4); s.ball("Acc", q, .13 * z, C * .6 + .4, {"Head": 1}, 6, 4)
    def a_starfish(s, side=1, col="f5785a", z=.8):
        b, a, F = s.c.EARS[side]; f = F[:, 2]; h = s.on("head", b + a * .2 + f * 5, -f); p = h[0] + f * .12; u, v, d = basis(unit(h[1] + f)); C = rgb(col)
        for k in range(5): q = u * math.sin(2 * math.pi * k / 5) + v * math.cos(2 * math.pi * k / 5); s.tube("Acc", [p, p + q * .45 * z, p + q * .85 * z], [.26 * z, .2 * z, .06 * z], C, {"Head": 1}, 6, col2=C * .7 + .3)
    def a_antenna(s, col="2a1a16", tip="f0a030"):
        for sx in (1, -1): h = s.on("head", s.c.H + A(sx * .45, 9, -.7), (0, -1, 0)); P = [h[0] - A(0, .1, 0), h[0] + A(sx * .2, .8, -.35), h[0] + A(sx * .6, 1.5, -.55), h[0] + A(sx * 1.05, 1.75, -.75)]; s.tube("Acc", P, [.075, .065, .06, .05], rgb(col), {"Head": 1}, 5); s.ball("Acc", P[-1], .16, rgb(tip), {"Head": 1}, 7, 5)
    def a_icicles(s, t=.3, col="bfe4ff", n=9, L=.9):
        q, ax, P, D, R = s.ring_at(t, 40, .1)
        for i in range(n): k = int(round((i - (n - 1) / 2) / n * 40 * .8)) % 40; s.crystal("Gem", P[k], unit(-ax + D[k] * .25), L * (1 - .3 * (i % 2)), .13, rgb(col), {"Neck": .5, "Chest": .5}, 5, .75)
    def a_smoke(s, col="6a3cff", n=5, z=1.0):                       # wisps rising from a shadow cat's back and tail
        for i in range(n):
            h = s.spine(.05 + .85 * i / (n - 1)); p = h[0] - A(0, .1, 0); P = [p + A(.25 * math.sin(k * 1.4 + i * 2), .38 * k, .30 * k) * z for k in range(6)]; s.tube("Glow", P, [.22 * z, .24 * z, .19 * z, .13 * z, .07 * z, .01], rgb(col), "body", 5)
    def a_fangs(s, L=1.0, col="fff8ea"):                          # sabre teeth
        c = s.c; k = c.hs
        for sx in (1, -1):
            h = s.on("head", A(sx * .34 * k * c.a["muzzlew"], c.H[1] - 1.34 * k, c.H[2] - 12), (0, 0, 1)); b = h[0] + A(0, .06, .10); s.tube("Trim", [b, b + A(0, -.42 * L, -.10), b + A(-sx * .02, -.85 * L, .02)], [.13 * k, .10 * k, .01], rgb(col), {"Head": 1}, 6)
    def a_earcrystals(s, col="bfe4ff", col2=None, z=1.0, mat="Gem"):
        for sx in (1, -1):
            b, a, F = s.c.EARS[sx]; w = {"EarL" if sx > 0 else "EarR": 1}; t = b + a * s.c.EL * .74; s.crystal(mat, t, a, 1.35 * z, .26 * z, rgb(col), w, 5, .6, rgb(col2) if col2 else None)
            for e in (1, -1): s.crystal(mat, t - a * .35 + F[:, 0] * e * .25, unit(a + F[:, 0] * e * .45), .85 * z, .17 * z, rgb(col), w, 5, .6, rgb(col2) if col2 else None)
    def a_glowdots(s, col="5ff0ff", n=9, r=.17, us=(0, 1)):      # small lights lying in the coat along each side
        for sx in (1, -1):
            for i in range(n):
                t = i / (n - 1); h = s.flank(us[0] + (us[1] - us[0]) * t, .62 + .16 * math.sin(i * 2.2), sx); q = r * (1 + .35 * math.sin(i * 1.7)); u, v, d = basis(h[1]); s.ball("Glow", h[0], (q, q, q * .45), rgb(col), "body1", 8, 5, np.stack([u, v, d], 1))
        for k in range(3): h = s.on("head", A((k - 1) * .42 * s.c.hs, s.c.H[1] + (1.0 + .18 * (k == 1)) * s.c.hs, s.c.H[2] - 9), (0, 0, 1)); s.ball("Glow", h[0], r * .75, rgb(col), {"Head": 1}, 7, 5)
    def a_studs(s, cols=("ff8ab0", "8fe0ff", "c6ff9a", "ffd98a"), n=6, r=.22):   # small gems lying in the coat
        for sx in (1, -1):
            for i in range(n): h = s.flank(.05 + .9 * i / (n - 1), .70 + .13 * (-1) ** i, sx); s.gem("Gem", h[0] + h[1] * .02, h[1], r, r * 1.2, rgb(cols[i % len(cols)]), "body1", .6, 6)
