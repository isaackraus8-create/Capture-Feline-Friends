# The feline builder: layered fur. Soft leaf-shaped tufts laid over the finished skin along the hair, each row over the
# root of the next, as on the owner's Clover Kitten sheet (Screenshots/clover_target_sheet.webp). Studs.
import math, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from anatomy import A, unit, nss, field
from coat import rgb
UP = A(0, 1, 0)
ROWS = ((0, .40, -.05), (.34, 1.0, .07), (.66, .66, .08), (.88, .27, .05), (1, 0, .02))   # along the tuft: how far, how wide, how thick

class Fluff:
    def __init__(s, cat, spec, hv, hf, bv, bf, coat):
        s.c, s.spec, s.coat = cat, spec, coat; s.V, s.F, s.N, s.P, s.T, s.K, s.H = [], [], [], [], [], [], []; s.n = 0; s.rnd = np.random.RandomState(5)
        s.tr = {h: BVHTree.FromPolygons([Vector(q) for q in v], f.tolist()) for h, v, f in ((True, hv, hf), (False, bv, bf))}; s.m = {True: (hv, hf), False: (bv, bf)}; s.vn = {}
        for h, (v, f) in s.m.items():                            # smooth normals, so a tuft is lit like the fur under it
            g = -np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); q = np.zeros_like(v); [np.add.at(q, f[:, k], g) for k in range(3)]; s.vn[h] = q / np.maximum(np.linalg.norm(q, axis=1), 1e-9)[:, None]
    def near(s, h, p): l, n, i, d = s.tr[h].find_nearest(Vector(p)); l = A(*l); f = s.m[h][1][i]; w = 1 / (np.linalg.norm(s.m[h][0][f] - l, axis=1) + 1e-4); return l, unit(w @ s.vn[h][f]), d            # (the skins are wound for Blender's mirrored axes)
    def tuft(s, h, p, flow, L, W, lift, free=.3, bend=0.0, col=None, shade=.94, to=None, fat=1.7, rnd=.05, curl=.25):
        """h: on the head? free: how much the tip leaves the skin's curve and goes straight on."""
        l, n, _ = s.near(h, p); f = np.array(flow, float); f = f - n * (f @ n)
        if np.linalg.norm(f) < .05: return
        f = unit(f); f = unit(f + np.cross(n, f) * bend); p0, f0, n0 = l, f, n; rows = []; pos, at = l, 0
        if to is not None:                                       # straight from p to `to`, bulging a little towards the face's front
            f0 = unit(to - p); n = unit(A(0, 0, -1) - f0 * -f0[2]); sd = unit(np.cross(n, f0)); L = np.linalg.norm(to - p); rows = [(p + f0 * L * t + n * (.02 + .16 * math.sin(math.pi * min(1, t + .1)) + lift * t), n, sd, w * W, th * W * 2.6, l, t) for t, w, th in ROWS]; n0 = n
        for t, w, th in (ROWS if to is None else ()):
            for _ in range(3 if t > at else 0): pos, n, _d = s.near(h, pos + f * L * (t - at) / 3); f = unit(f - n * (f @ n))
            at = t; q = pos * (1 - free * t) + (p0 + f0 * L * t) * free * t; nn = unit(n * (1 - .5 * free * t) + n0 * .5 * free * t); sd = unit(np.cross(nn, f)); rows.append((q + nn * (lift * L * (t ** 1.2 - curl * t ** 4) + .012 - .06 * (t == 0)), nn, sd, w * W, th * W * fat, pos, t))
        i = s.n; V, F, N, P, T = [], [], [], [], []
        for q, nn, sd, w, th, c, t in rows[:-1]:
            for e in (-1, 0, 1): V.append(q + sd * e * w + nn * (th if e == 0 else th * .1 - .02)); N.append(unit(nn + sd * e * rnd)); P.append(c + sd * e * w * .6); T.append(t)
        q, nn, sd, w, th, c, t = rows[-1]; V.append(q); N.append(nn); P.append(c); T.append(t); tip = 9
        m = len(rows) - 1; tip = 3 * m; nt = 4 * (m - 1) + 2
        for r in range(0, 3 * (m - 1), 3): F += [(r, r + 1, r + 4), (r, r + 4, r + 3), (r + 1, r + 2, r + 5), (r + 1, r + 5, r + 4)]
        F += [(tip - 3, tip - 2, tip), (tip - 2, tip - 1, tip)]
        if free > .22 or to is not None:                         # underside, only where the tuft stands off the skin
            u = len(V)
            for k in [j for r in range(1, m) for j in (3 * r, 3 * r + 2)] + [tip]: V.append(V[k]); N.append(-N[k] * .3 + UP * .2 + N[k] * .6); P.append(P[k]); T.append(.25)
            for j in range(m - 2): e = u + 2 * j; F += [(e + 1, e, e + 2), (e + 1, e + 2, e + 3)]
            e = u + 2 * (m - 2); F += [(e + 1, e, e + 2)]
        V = np.array(V); F = np.array(F)
        g = np.cross(V[F[:nt, 1]] - V[F[:nt, 0]], V[F[:nt, 2]] - V[F[:nt, 0]]).sum(0)
        if g @ n0 < 0: F = F[:, ::-1]
        T = np.array(T); s.V.append(V); s.F.append(F + i); s.N.append(np.array([unit(q) for q in N])); s.P.append(np.array(P)); s.T.append((shade + (1.075 - shade) * nss(.1, .8, T)) * s.rnd.uniform(.97, 1.03)); s.K.append(np.tile([np.nan] * 3 if col is None else col, (len(V), 1))); s.H.append(np.full(len(V), h)); s.n += len(V)
    def cover(s, h, rule, count=9000):
        """Scatter tufts: rule(points, normals) -> size, spacing, lift, free (size 0 = none) and hair direction. Mirrored left and right."""
        v, f = s.m[h]; a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1); i = s.rnd.choice(len(f), count, p=ar / ar.sum()); r = s.rnd.rand(count, 2); r = np.where(r.sum(1, keepdims=True) > 1, 1 - r, r)
        p = a[i] + (b - a)[i] * r[:, :1] + (c - a)[i] * r[:, 1:]; k = p[:, 0] > 0; p = p[k]; nr = np.array([s.near(h, q)[1] for q in p]); L, sp, li, fr, fl = rule(p, nr); got = np.zeros((0, 3)); gs = np.zeros(0)
        for j in np.nonzero(L > .05)[0]:
            q = p[j]
            if len(got) and (np.linalg.norm(got - q, axis=1) < np.minimum(gs, sp[j])).any(): continue
            if 2 * q[0] < sp[j] * .7: 
                if q[0] > .12: continue
                q = q * A(0, 1, 1)
            o, on, d = s.near(not h, q)
            if (q - o) @ on < .0 and d < 2.5: continue           # hidden inside the other piece
            got = np.concatenate([got, [q]]); gs = np.append(gs, sp[j]); z = s.rnd.uniform(.92, 1.10); bd = s.rnd.uniform(-.09, .09)
            for sx in ((1, -1) if q[0] > 0 else (1,)): M = A(sx, 1, 1); s.tuft(h, q * M, fl[j] * M, L[j] * z, L[j] * (.36 if h else .29), li[j], fr[j], bd * sx, **(dict(shade=.93, fat=3.0, rnd=.12, curl=.30) if h else dict(shade=.95, fat=2.0, rnd=.07)))
    def head(s):
        c = s.c; h = c.hs
        # (the cheeks and the back of the head are sculpted: see ruff in anatomy.py)
        w = rgb(s.spec.get("innerfur", "f6e9e4"))                  # long pale fur out of the inner edge of each ear
        for sx in (1, -1):
            for x0, y0, x1, y1, W in ((198, 124, 166, 84, .13), (176, 170, 128, 192, .16), (184, 160, 116, 168, .18), (190, 150, 114, 142, .19), (196, 140, 124, 116, .18), (199, 131, 142, 96, .16), (192, 158, 140, 158, .15), (198, 142, 146, 126, .15)):
                pt = []                                          # (in pixels of the front view beside the sheet, see headcmp.py)
                for x, y in ((x0, y0), (x1, y1)):
                    hit = s.tr[True].ray_cast(Vector((sx * (300 - x) * .01191 * h, c.H[1] - h + (400 - y) * .01191 * h, c.H[2] - 9)), Vector((0, 0, 1)), 14)[0]; pt.append(None if hit is None else A(*hit))
                if pt[0] is not None and pt[1] is not None: s.tuft(True, pt[0] + A(0, 0, .16), UP + A(.1, 0, .1), 1, W, .05, col=w, shade=.90, to=pt[1])
    def body(s):
        c = s.c; T = np.array(c.tailpts); td = np.gradient(T, axis=0)
        def rule(p, n):
            o = s.coat.ctx(p, n, False); hy = c.hy; y = p[:, 1] / hy; z = p[:, 2]; k = len(p); L, sp, li, fr = np.zeros(k), np.ones(k), np.full(k, .1), np.full(k, .3); fl = np.tile(A(0, -.35, 1), (k, 1)); tail = o["tail"] > .5; leg = o["leg"] > .5
            def put(m, l, s_, u, r, f=None):
                L[m], sp[m], li[m], fr[m] = l, s_, u, r
                if f is not None: fl[m] = f[m] if f.ndim == 2 else f
            put(~leg & ~tail, 1.35, 1.15, .05, .15); put(~leg & ~tail & (n[:, 1] < -.45), 1.05, .62, .13, .3); put(leg & (y > .52), .95, .95, .05, .15, A(0, -1, .35)); put(leg & (y > .36) & (n[:, 2] > .35), .95, .50, .17, .4, A(0, -1, .55))
            put(leg & (y > .56) & (z < c.zf + .6), .9, .55, .08, .2, A(0, -1, .2))
            put((o["nk"] > .25) & ~leg, .78, .44, .10, .3, A(0, -1, .1)); put(~leg & ~tail & (n[:, 2] < -.2) & (z < c.zf + .4) & (p[:, 1] > hy - 2.0), 1.55, .54, .17, .5, A(0, -1, -.05) + 0 * p)
            t = (p - c.NB) @ (c.NT - c.NB) / ((c.NT - c.NB) @ (c.NT - c.NB)); L[(t - s.col > -.17) & (t - s.col < .34) & (z < c.zf + 3) & (o["nk"] > 0)] = 0
            i = ((p[:, None] - T[None]) ** 2).sum(2).argmin(1); tt = o["tt"]; put(tail & (tt > .1), .85, .62, .08, .3, td[i]); put(tail & (tt > .74), 1.05, .46, .12, .6, td[i])
            return L, sp, li, fr, fl
        s.col = .52; s.cover(False, rule, 12000); hy = c.hy; gi = c.a["girth"] * c.a["chest"]
        # and on the body: a ruff under the collar over the shoulders, and long locks down the chest
        for y, z, L in ((1.55, -.75, 1.45), (1.35, .15, 1.45), (.75, -1.15, 1.45), (.55, -.35, 1.35)):
            for sx in (1, -1): s.tuft(False, A(3.2 * sx, hy + y, c.zf + z), A(.25 * sx, -1, .35), L, .46, .24, .65, shade=.92, fat=3.0, rnd=.12, curl=.2)
        for y, xs, L in ((-1.05, (.0, .62), 1.25), (-.35, (.32, .98), 1.4), (.45, (0, .66), 1.45), (1.15, (.34, 1.05), 1.4)):
            for x in xs:
                for sx in ((1, -1) if x else (1,)): s.tuft(False, A(x * sx, hy + y, c.zf - 4), A(.12 * sx * x, -1, -.12), L, .42, .34, .75, shade=.92, fat=3.0, rnd=.12, curl=.2)
    def get(s): c = np.concatenate; return c(s.V), c(s.F), c(s.N), c(s.P), c(s.T), c(s.K), c(s.H)
