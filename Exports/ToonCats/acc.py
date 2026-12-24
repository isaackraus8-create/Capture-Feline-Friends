# Simplified versions of accessories (parts.py) for the toon cats: the same calls, far fewer triangles, all in one mesh.
import math, random, numpy as np
from mathutils import Vector
from anatomy import A, unit, nss
from coat import rgb
from parts import lathe, basis
W_N = {"Neck": .7, "Chest": .3}
def install(D):
    # the shared pieces every accessory is made of
    def leaf(s, m, b, d, nrm, L, W, col, w, curl=.15, col2=None):
        """a feather or leaf: a folded kite, seen from both sides"""
        d = unit(d); nrm = unit(np.array(nrm) - d * (d @ np.array(nrm))); u = np.cross(d, nrm); q = b + d * L * .52 + nrm * curl * L; e = .06 * L; W = W * 1.18; c1 = np.array(col, float); c2 = np.array(col2, float) if col2 is not None else c1
        V = [b - u * W * .35, b + u * W * .35, q - u * W, q + u * W, b + d * L * .82 + nrm * curl * L * .6 - u * W * .72, b + d * L * .82 + nrm * curl * L * .6 + u * W * .72, b + d * L, b + d * L * .45 + nrm * (curl * L + e)]; f = [(0, 1, 7), (1, 3, 7), (3, 5, 7), (5, 6, 7), (6, 4, 7), (4, 2, 7), (2, 0, 7)]; cc = [c1, c1, c1 * .6 + c2 * .4, c1 * .6 + c2 * .4, c1 * .3 + c2 * .7, c1 * .3 + c2 * .7, c2, c1 * .55 + c2 * .5]
        s.buf(m).add(V, f, np.clip(np.array(cc), 0, 1), w, out=("dir", nrm)); V2 = [v - nrm * .02 for v in V[:7]]; s.buf(m).add(V2, [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 6)], np.clip(np.array(cc[:7]) * .86, 0, 1), w, out=("dir", -nrm))
    D.leaf = leaf
    def flower(s, m, p, d, r, col, w, n=5, center="ffd24a", col2=None):
        u, v, d = basis(d); C = rgb(col); C2 = rgb(col2) if col2 else np.clip(C * .8, 0, 1); n = min(n, 7); w1 = math.pi / n * .92
        for k in range(n):
            a = 2 * math.pi * k / n; e = lambda t, x, h: p + (u * math.cos(a + x) + v * math.sin(a + x)) * t * r + d * h * r; s.buf(m).add([p + d * .05 * r, e(.62, -w1, .16), e(1.0, -w1 * .42, .10), e(1.0, w1 * .42, .10), e(.62, w1, .16)], [(0, 1, 2), (0, 2, 3), (0, 3, 4)], np.array([C2, C, C, C, C]), w, out=("dir", d))
        s.buf(m).add([p - d * .04 * r] + [p + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n)) * .9 * r + d * .06 * r for k in range(n)], [(0, 1 + k, 1 + (k + 1) % n) for k in range(n)], C * .8, w, out=("dir", -d)); s.bead(m, p + d * .10 * r, .27 * r, rgb(center), w)
    D.flower = flower
    tube0, sheet0, ring0 = D.tube, D.sheet, D.ring_at
    def tube(s, m, pts, r, col, w, n=6, **k):
        N = len(pts); r = np.array(r, float) * np.ones(N); lim = 14 if k.get("closed") else 7
        if N > lim: i = [int(round(x)) for x in (np.linspace(0, N, lim, endpoint=False) if k.get("closed") else np.linspace(0, N - 1, lim))]; pts = [pts[j] for j in i]; r = r[i]
        return tube0(s, m, pts, r, col, w, min(n, 5 if r.max() > .2 else 4), **k)
    D.tube = tube
    def ring_at(s, t, n=40, grow=0.0, tilt=0.0, which="body"):
        """on a long coat the ring lies over the tufts as a smooth oval, instead of dipping in and out between them"""
        q, ax, P, D_, R = ring0(s, t, n, grow, tilt, which)
        if s.c.a["mane"] >= .3 or s.c.a["hair"] >= 2:
            f = np.fft.rfft(R); f[3:] = 0; S = np.fft.irfft(f, len(R)); R = S + np.clip(np.percentile(R - S, 80), 0, .3); P = [q + d * r for d, r in zip(D_, R)]
        return q, ax, P, D_, R
    D.ring_at = ring_at
    def sheet(s, m, rows, col, w, thick=.05, col2=None, colf=None):
        g = np.array(rows, float)
        if m != "Cloth": pick = lambda n: list(range(n)) if n <= 7 else sorted({int(round(x)) for x in np.linspace(0, n - 1, 7)}); i, j = pick(g.shape[0]), pick(g.shape[1]); g = g[i][:, j]; colf = np.array(colf)[i][:, j] if colf is not None else None
        return sheet0(s, m, g, col, w, thick, col2, colf)
    D.sheet = sheet
    # Fins (owner, 2026-12-22: they looked like random lumps). Every fin is a thin skin stretched between stiff rays that stick out past
    # its scalloped edge. rays: rows of points from root to tip, each with its own weights, so a ray bends with the back it grows from.
    def webbed(s, m, rays, C, C2, W, r0, dip=.24, web=.86, ray=None, tip=None, thick=.05):
        n, K = len(rays), len(rays[0]); R = np.array(rays, float); ray = C * .62 if ray is None else ray; tip = np.clip(C2 * .5 + .5, 0, 1) if tip is None else tip
        def along(i, t): x = np.clip(t, 0, 1) * (K - 1); k = min(int(x), K - 2); return R[i, k] + (R[i, k + 1] - R[i, k]) * (x - k)
        ts = (0, .30, .62, 1.0); shade = [np.clip(q, 0, 1) for q in (C * .80, C * .62 + C2 * .38, C * .22 + C2 * .78, np.clip(C2 * 1.08 + .04, 0, 1))]
        for i in range(n - 1):
            V, cc = [], []
            for q in (0, .5, 1):
                for t, c_ in zip(ts, shade): e = web - dip * (1 - (2 * q - 1) ** 2); V.append(along(i, t * e) * (1 - q) + along(i + 1, t * e) * q); cc.append(c_ * (1 if q == .5 else .84))
            V = np.array(V); nm = unit(np.cross(V[11] - V[0], V[3] - V[8])); w = W[i] if isinstance(W, list) and W[i] is W[i + 1] else {a: np.repeat([(1 - q) * W[i].get(a, 0) + q * W[i + 1].get(a, 0) for q in (0, .5, 1)], 4) for a in set(W[i]) | set(W[i + 1])}
            F = [(4 * a + k, 4 * a + k + 1, 4 * a + k + 5, 4 * a + k + 4) for a in range(2) for k in range(3)]
            for q in (1, -1): s.buf(m).add(V + nm * q * thick * .5, F, np.clip(cc, 0, 1), w, out=("dir", nm * q))
        for i in range(n): r = r0 * (.75 + .25 * min(1, np.linalg.norm(R[i, -1] - R[i, 0]) / 1.2)); s.ray(m, R[i], [r * (1 - .88 * (k / (K - 1)) ** 1.3) for k in range(K)], [ray * (1 - (k / (K - 1)) ** 2) + tip * (k / (K - 1)) ** 2 for k in range(K)], W[i])
    D.webbed = webbed
    def ray(s, m, P, rad, cols, w):                               # a stiff tapering spine of four sides
        P = np.array(P); K = len(P); V, cc = [], []; up = unit(P[-1] - P[0]); sd = unit(np.cross(up, A(.13, .21, 1)))
        for k, p in enumerate(P): d = unit(P[min(k + 1, K - 1)] - P[max(k - 1, 0)]); u = unit(sd - d * (sd @ d)); v = np.cross(d, u); V += [p + (u * a + v * b) * rad[k] for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1))]; cc += [np.clip(cols[k], 0, 1)] * 4
        mid = P.mean(0); F = [(4 * k + j, 4 * k + (j + 1) % 4, 4 * k + 4 + (j + 1) % 4, 4 * k + 4 + j) for k in range(K - 1) for j in range(4)]; V = np.array(V)
        for k in range(K - 1): s.buf(m).add(V[4 * k:4 * k + 8], [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j) for j in range(4)], np.array(cc[4 * k:4 * k + 8]), w, out=("from", (P[k] + P[k + 1]) / 2))
    D.ray = ray
    def fan(s, m, b, d, nrm, L, arc, C, C2, w, n=5, thick=.05, fork=0.0, cup=.14, r0=None):
        """a round fin on one spot (cheeks, tail). fork > 0: the outer rays are the longest, like a fish's tail"""
        d = unit(d); nrm = unit(nrm - d * (d @ nrm)); u = unit(np.cross(d, nrm)); rays = []
        for i in range(n):
            x = i / (n - 1) * 2 - 1; a = x * arc; l = L * ((1 - fork) + fork * abs(x) ** 1.2 if fork else 1 - .26 * abs(x) ** 2); e = d * math.cos(a) + u * math.sin(a); back = d if fork else -d * .3
            rays.append([b + (e + (back - e) * .28 * t * abs(x)) * l * t + nrm * cup * L * t * t + u * x * .10 * L * (1 - t) for t in (0, .35, .7, 1)])
        s.webbed(m, rays, C, C2, [w] * n, r0 or .05 * L ** .5, .13, .93)
    D.fan = fan
    # the back fin of each sea cat: (from, to along the back, rays, height, sweep back, profile, how deep the edge dips)
    SAIL = dict(StarfishCat=(.10, .80, 6, 1.75, .40, "round", .13), AngelfishCat=(.12, .84, 7, 3.1, .60, "sail", .12), AbyssCat=(.10, .90, 7, 2.0, .80, "wave", .17), LanternLeviathan=(.08, .98, 8, 2.6, .66, "spiny", .20), AbyssShadow=(.08, .98, 8, 2.4, .85, "spiny", .24), Mother_CoralLagoon=(.10, .94, 8, 2.7, .58, "sail", .12))
    def a_fins(s, col="ff9a6c", col2=None, z=1.0, back=True, cheeks=True):
        C, C2 = rgb(col), rgb(col2 or col); u0, u1, n, H, sweep, kind, dip = SAIL.get(s.c.id, (.04, .8, 7, 1.4, .7, "sail", .24)); held = type(s.buf("Acc")).now
        if back:
            rays, W = [], []; type(s.buf("Acc")).now = True
            for i in range(n):
                t = i / (n - 1); h = s.spine(u0 + (u1 - u0) * t)[0]; l = H * dict(sail=.34 + .66 * math.sin(math.pi * min(1, .20 + .86 * t)) ** .9 if t < .36 else 1 - .72 * ((t - .36) / .64) ** 1.2, round=.45 + .55 * math.sin(math.pi * (.12 + .76 * t)), wave=(.42 + .58 * math.sin(math.pi * (.10 + .74 * t))) * (1 if i % 2 else .86), spiny=(.40 + .60 * math.sin(math.pi * (.14 + .72 * t))) * (1.12 if i % 2 else .80))[kind]
                a = sweep * (.55 + .60 * t); e = A(0, math.cos(a), math.sin(a)); rays.append([h + A(0, -.16, 0) + (e * q + A(0, -.10, .20) * q * q) * l for q in (0, .36, .7, 1)]); nn, ww = s.c.weights(np.array([h])); W.append({a_: float(b_[0]) for a_, b_ in zip(nn, ww) if b_[0] > .01})
            s.webbed("Acc", rays, C, C2, W, .095 if kind != "spiny" else .11, dip, .93 if kind != "spiny" else .86); type(s.buf("Acc")).now = held
        if cheeks:
            for sx in (1, -1): h = s.on("head", s.c.H + A(sx * 9, -.30 * s.c.hs, .55), (-sx, 0, 0)); s.fan("Acc", h[0] - A(sx * .16, 0, 0), unit(A(sx, .22, .75)), A(sx * .5, .1, -1), 2.0 * z ** .5, 1.0, C, C2, {"Head": 1})
    D.a_fins = a_fins
    def a_tailfin(s, col="ff9a6c", col2=None, z=1.0): P = s.c.tailpts; d = unit(P[-1] - P[-3]); s.fan("Acc", P[-1] - d * .35, d, A(1, 0, 0), 3.0 * z ** .6, 1.0, rgb(col), rgb(col2 or col), {"Tail5": 1}, 7, fork=.40, cup=.05)
    D.a_tailfin = a_tailfin
    def a_pearls(s, t=.38, col="fff6fb", r=.17, n=22, rows=1, gem=None, sag=0.0):
        n = 15; r = r * 1.45
        for k in range(min(rows, 2)):
            m = n + 3 * k; q, ax, P, D_, R = s.ring_at(t - .30 * k, m, r * .7)
            for i in range(m): s.bead("Gem", P[i] - ax * sag * max(0, math.cos(2 * math.pi * i / m)) * (k + 1), r * (1 + .4 * (i == 0)), rgb(col), {"Neck": .6, "Chest": .4})
        if gem: s.pendant("gem", P[0] - ax * r, D_[0], ax, rgb(gem), None, 1, {"Neck": .5, "Chest": .5})
    D.a_pearls = a_pearls
    def fang(s, m, x, y, l, w, lift=0.0, col="fffdf4"):
        """a rounded tooth standing on the lip at (x, y) and lying against the face; l < 0 points up"""
        k = s.c.hs; n = 7; C = rgb(col); rows = []
        for t, r, o in ((0, 1, .030), (.38, .86, .070), (.75, .46, .062)):
            c0 = s.lay(x * (1 - .04 * t), y - l * t, o + lift); rows.append([c0 + A(math.sin(a) * w * r, 0, -math.cos(a) * w * r * .62) * k for a in np.linspace(-math.pi * .62, math.pi * .62, n)])
        tip = s.lay(x * .93, y - l, .045 + lift); V = np.array([p for r_ in rows for p in r_] + [tip]); F = [(q * n + i, q * n + i + 1, q * n + n + i + 1, q * n + n + i) for q in range(2) for i in range(n - 1)] + [(2 * n + i, 2 * n + i + 1, 3 * n) for i in range(n - 1)]
        s.buf(m).add(V, F, np.array([C * .90] * n + [C] * n + [np.clip(C * 1.02, 0, 1)] * n + [C]), {"Head": 1}, out=("from", np.mean(rows[1], 0) + A(0, 0, w * k)))
    D.fang = fang
    def a_fangs(s, L=1.0, col="fffdf4"):
        """two short fangs that come out from under the lip where the mouth line dips, and lie against the chin. Only the fierce cats (Secret and up)"""
        if s.c.a["kind"] == "FIERCE": [s.fang("Trim", sx * .285, s.ny - .452, .24 + .13 * L, .098 + .018 * L, col=col) for sx in (1, -1)]
    D.a_fangs = a_fangs
    old_pendant = D.pendant
    def bead(s, m, c, r, col, w):                                 # a round bead of 20 triangles
        p = (1 + 5 ** .5) / 2; V = np.array([(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p), (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)], float); V = V / np.linalg.norm(V[0]) * r + c
        F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]; s.buf(m).add(V, F, col, w, out=("from", A(*c)))
    D.bead = bead
    def pendant(s, kind, p, d, ax, c, c2, z, w, mat=None):
        if kind != "clover": return old_pendant(s, kind, p, d, ax, c, c2, z, w, mat)
        dn = -unit(ax - d * (ax @ d)); b = p + dn * .60 * z + d * .09
        for k in range(4):
            a = math.pi / 4 + k * math.pi / 2; u = np.cross(d, dn); q = u * math.cos(a) + dn * math.sin(a); t = np.cross(d, q); C = b + q * .30 * z; n = 9
            pts = [(.31 * z * math.sin(e) * (1 - .25 * (math.cos(e) < 0)), (.30 * math.cos(e) - (.10 if i == 0 else 0)) * z) for i, e in enumerate(2 * math.pi * i / n for i in range(n))]; V = [C + d * .13 * z] + [C + q * y + t * x for x, y in pts]
            s.buf("Acc").add(V, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], np.array([np.clip(c * 1.22, 0, 1)] + [c] * n), w, out=("dir", d))
            s.buf("Acc").add([C - d * .02 * z] + V[1:], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], c * .7, w, out=("dir", -d))
        s.bead("Acc", b + d * .13 * z, .08 * z, np.clip(c * .5 + .5, 0, 1), w)
    D.pendant = pendant
    def a_collar(s, col="c23b4a", t=.42, h=.42, mat="Acc", pend=None, pcol="ffcf4a", pcol2=None, psize=1.0, studs=None, edge=None, tilt=0.0, pmat=None):
        n = 16; q, ax, P, Dn, R = s.ring_at(t, n, .02, tilt or -.12); th = .14; C = rgb(col); h = max(h, .40)
        rows = [[p + ax * y + d * o for p, d in zip(P, Dn)] for y, o in ((-h / 2, -.12), (-h / 2, th), (h / 2, th), (h / 2, -.12))]; V, f = lathe(rows); s.fix(mat, V, f, C if not edge else np.concatenate([np.tile(x, (n, 1)) for x in (rgb(edge), rgb(edge), C, C)]), W_N, P)
        if studs:
            for i in range(2, n, 3): s.gem("Gem", P[i] + Dn[i] * (th + .01), Dn[i], .14, .14, rgb(studs[(i // 3) % len(studs)] if isinstance(studs, list) else studs), W_N, up=ax)
        if pend:
            p0 = P[0] + Dn[0] * (th + .02) - ax * h * .35; dn = A(0, -1, 0); push = 0; fd = unit(A(Dn[0][0], 0, Dn[0][2]))
            for y in (.2, .5, .8, 1.1):
                hh = s.cast("body", p0 + dn * y * psize + fd * 6, -fd)
                if hh: push = max(push, (hh[0] - p0) @ fd + .04)
            s.pendant(pend, p0 + fd * push * .8, unit(fd + A(0, .12, 0)), A(0, 1, 0), rgb(pcol), rgb(pcol2) if pcol2 else None, psize, W_N, pmat)
    D.a_collar = a_collar
    def a_crown(s, col="f2c14e", gem="ff4d6d", z=1.0, n=7, velvet="b02040", pearls=True, tall=1.0, h0=.42, lean=.12):
        c = s.c; t = s.top(0, -.35 * c.hs)[0]; ax = unit(A(0, 1, -.06)); u, v, _ = basis(ax, (0, 0, -1)); Dr = lambda a: u * math.sin(a) + v * math.cos(a); n = min(n, 5); R = .86 * z * c.hs ** .5; W = {"Head": 1}; C = rgb(col); a0 = math.pi if (v @ A(0, 0, -1)) < 0 else 0; N = 2 * n
        b = t - ax * .12; ang = [a0 + 2 * math.pi * i / N for i in range(N)]; low = [min(0, (s.on("head", b + Dr(a) * R + ax * 6, -ax)[0] - b) @ ax + .02) - .12 for a in ang]; hi = [h0 * z + (.72 * z * tall * (1.3 if i == 0 else 1) if i % 2 == 0 else .05) for i in range(N)]; tip = [R + (lean * 1.6 * z if i % 2 == 0 else .02) for i in range(N)]
        rows = [[b + Dr(a) * (R + .02) + ax * low[i] for i, a in enumerate(ang)], [b + Dr(a) * tip[i] + ax * hi[i] for i, a in enumerate(ang)], [b + Dr(a) * (R - .16) + ax * low[i] for i, a in enumerate(ang)]]; V, f = lathe(rows); s.fix("Metal", V, f, np.concatenate([np.tile(x, (N, 1)) for x in (C * .92, np.clip(C * 1.06, 0, 1), C * .72)]), W, rows[0])
        band = [[b + Dr(a) * (R + o) + ax * (low[i] * .4 + y) for i, a in enumerate(ang)] for y, o in ((0, .05), (0, .13), (.28 * z, .13), (.28 * z, .02))]; V, f = lathe(band); s.fix("Metal", V, f, C, W, band[0]); g = gem if isinstance(gem, (list, tuple)) else [gem]
        for k in range(n):
            i = 2 * k; d = Dr(ang[i]); q = rgb(g[k % len(g)])
            if pearls: s.bead("Gem", rows[1][i] + ax * .10 * z, .17 * z * (1.15 if k == 0 else 1), q, W)
            s.gem("Gem", b + d * (R + .12) + ax * (low[i] * .4 + .15 * z), d, .14 * z, .20 * z, q, W, .6, 4, ax)
        if velvet: P = [b + Dr(a) * R * .9 + ax * .20 * z for a in ang]; s.buf("Acc").add([b + ax * .62 * z] + P, [(0, 1 + i, 1 + (i + 1) % N) for i in range(N)], rgb(velvet), W, out=("dir", ax))
    D.a_crown = a_crown
    def a_cape(s, col="7a1f34", trim="f2c14e", us=(-.02, 1.02), drop=1.25, ermine=False, clasp=None, stars=None, lining=None, grow=.17, motif=None, pearls=None):
        """a short cloak over the shoulders and back, its sides dropping to a soft point, held by two straps across the chest"""
        c = s.c; NU, NV = 8, 13; C = rgb(col); g = np.zeros((NU, NV, 3)); u0, u1 = .15, min(us[1], .92); grow = .30
        for i in range(NU):
            t = i / (NU - 1); z = c.zf + (u0 + (u1 - u0) * t) * (c.zb - c.zf); a1 = drop * (.74 + .62 * max(0, 1 - abs(t - .42) / .58)); q0 = A(0, c.hy - .2, z)
            for j in range(NV): a = (j / (NV - 1) * 2 - 1) * a1; d = A(math.sin(a), math.cos(a), 0); h = s.cast("body", q0 + d * 9, -d); g[i, j] = q0 + d * (min(np.linalg.norm(h[0] - q0), 3.1 * c.a["girth"]) + grow if h else 2.6)
        for _ in range(2): q = g.copy(); q[1:-1] = .5 * g[1:-1] + .25 * (g[2:] + g[:-2]); g = np.maximum(np.linalg.norm(q[..., :2] - A(0, c.hy - .2), axis=2), np.linalg.norm(g[..., :2] - A(0, c.hy - .2), axis=2) - .1)[..., None] * (lambda e: e / np.linalg.norm(e, axis=2, keepdims=True))(np.concatenate([g[..., :2] - A(0, c.hy - .2), 0 * g[..., :1]], 2)) + np.concatenate([np.broadcast_to(A(0, c.hy - .2), g[..., :2].shape), g[..., 2:]], 2)
        s.sheet("Cloth", g, C, "body", .10); rim = [g[i, 0] for i in range(NU)] + [g[-1, j] for j in range(1, NV)] + [g[i, -1] for i in range(NU - 2, -1, -1)] + [g[0, j] for j in range(NV - 2, 0, -1)]; T = rgb(trim)
        if pearls:
            Q = np.array(rim + rim[:1]); L_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); N_ = int(L_[-1] / .62)
            for x in np.arange(N_) * L_[-1] / N_: p = A(*(np.interp(x, L_, Q[:, e]) for e in range(3))); s.bead("Acc", p + unit(p - A(0, c.hy - .4, p[2])) * .05, .25, rgb(pearls), "body")
        else: s.tube("Acc", rim, .24 if ermine else .15, T, "body", 4 if not ermine else 5, closed=True)
        if ermine:
            for i, p in enumerate(rim):
                if i % 3 == 0: o = unit(p - A(0, c.hy - .4, p[2])); u, v, o = basis(o); s.buf("Acc").add([p + o * .27 + (u * math.sin(e) + v * math.cos(e)) * .09 for e in (0, 1.57, 3.14, 4.71)], [(0, 1, 2, 3)], rgb("2a2230"), "body", out=("dir", o))
        if stars:
            r = random.Random(5); st = rgb(stars)
            for k in range(16): i, j = 1 + k % (NU - 2), r.randrange(1, NV - 1); p = (g[i, j] + g[i, j + (1 if j < NV - 2 else -1)] * r.random()) / 1 if False else g[i, j]; o = unit(p - A(0, c.hy - .4, p[2])); z = r.choice((.20, .27, .34)); u, v, o = basis(o); tw = r.random() * 1.2; O = [p + o * .10 + (u * math.sin(math.pi * q / 5 + tw) + v * math.cos(math.pi * q / 5 + tw)) * z * (1 if q % 2 == 0 else .42) for q in range(10)]; s.buf("Acc").add(np.array(O + [p + o * .13]), [(10, q, (q + 1) % 10) for q in range(10)], st, "body", out=("dir", o))
        # the straps: flat bands from the cloak's front corners to the middle of the chest
        q, ax, P, Dn, R = s.ring_at(-.10, 24, .06); F = [P[k % 24] for k in range(-7, 8)]; O = [Dn[k % 24] for k in range(-7, 8)]; sc = rgb(pearls) if pearls else rgb("f2c14e") if ermine else T; hw = .20
        V, f = lathe([[p + ax * y + o * e for p, o in zip(F, O)] for y, e in ((-hw, -.05), (-hw, .10), (hw, .10), (hw, -.05))], False); s.fix("Acc", V, f, sc, "body", F)
        if clasp: s.gem("Gem", P[0] + Dn[0] * .16, Dn[0], .34, .40, rgb(clasp), "body", up=ax)
    D.a_cape = a_cape
    def a_anklets(s, col="f2c14e", gem=None, h=.36, y=1.55, front=True, back=True, mat="Metal"):
        c = s.c; n = 10
        for sx in (1, -1):
            for on, bone, x, z in ((front, "Forearm", c.fx, c.F["wr"][1] + .03), (back, "Hock", c.bx, c.B["an"][1] + .05)):
                if not on: continue
                q = A(x * sx, y * c.a["paw"] ** .5, z); Dn = [A(math.sin(2 * math.pi * i / n), 0, -math.cos(2 * math.pi * i / n)) for i in range(n)]; P = []
                for d in Dn: hh, nn, i, t = s.bb.ray_cast(Vector(q), Vector(d), 2.0); P.append(q + d * min(1.35, t if hh is not None else .8))
                w = {bone + ("L" if sx > 0 else "R"): 1}; V, f = lathe([[p + A(0, yy, 0) + d * o for p, d in zip(P, Dn)] for yy, o in ((-h / 2, -.10), (-h / 2, .13), (h / 2, .13), (h / 2, -.10))]); s.fix(mat, V, f, rgb(col), w, P)
                if gem: s.gem("Gem", P[0] + Dn[0] * .13, Dn[0], .19, .25, rgb(gem), w, .6, 4)
    D.a_anklets = a_anklets
