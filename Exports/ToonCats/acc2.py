# Accessories and coat patterns for the five new zones (owner's zone expansion, 2026-12-22): manes of flames, leaves, feathers, crystals, clouds,
# sun rays and stars, spiral galaxies, little planets, vines, horns; constellations, ancient signs and swirling manes in the coat.
import math, numpy as np
from anatomy import A, unit, nss
from coat import rgb
from parts import basis
HD = {"Head": 1}
def install(D, C_, coatm):
    def piece(s, kind, b, d, nrm, L, W, c, c2, w, i=0, glow=False):
        """one part of a mane, tail or crest, growing from b along d; nrm = the side it curls to"""
        d = unit(d); nrm = unit(np.array(nrm, float) - d * (d @ np.array(nrm, float)) + 1e-6)
        if kind == "flame":
            u = np.cross(d, nrm) * (1 if i % 2 else -1); T = (0, .22, .50, .78, 1); P = [b + d * L * t + nrm * .30 * L * t * t + u * .16 * L * math.sin(math.pi * t * 1.3) for t in T]
            s.ray("Glow" if glow else "Acc", P, [W * r for r in (.62, 1.0, .74, .36, .03)], [c * (1 - t) + c2 * t for t in T], w)
        elif kind == "leaf": s.leaf("Acc", b, d, nrm, L, W, c, w, .12, c2)
        elif kind == "feather": s.leaf("Acc", b, d, nrm, L * 1.1, W * .72, c, w, .08, c2)
        elif kind == "crystal": s.crystal("Gem", b, d, L, W * .72, c, w, 5, .5, c2)
        elif kind == "ray": s.crystal("Glow" if glow else "Acc", b, d, L, W * .80, c, w, 4, .82, c2)
        elif kind == "cloud": q = W * (1.12 if i % 2 else .92); s.ball("Acc", b + d * W * .35, (q, q, q), c if i % 3 else c2, w, 8, 5)
        elif kind == "star": s.star3(b + d * L * .7, nrm, W * 1.3, c if i % 2 else c2, w, glow)
        elif kind == "branch":
            q, e = b + d * L * .62 + nrm * .10 * L, b + d * L + nrm * .02 * L; s.ray("Acc", [b, q, e], [W * .52, W * .36, W * .10], [c, c * 1.1, c * 1.2], w); u = np.cross(d, nrm)
            for k, (p, g) in enumerate(((q, 1), (q, -1), (e, .3))): s.leaf("Glow" if glow and k == 2 else "Acc", p, d * .7 + u * g * .8, nrm, L * .50, W * .60, c2 * .8, w, .12, c2 * 1.15)
    D.piece = piece
    def star3(s, p, d, r, col, w, glow=False):
        """a thick five-pointed star, the same from both sides"""
        u, v, d = basis(d); O = [p + (u * math.sin(math.pi * k / 5) + v * math.cos(math.pi * k / 5)) * r * (1 if k % 2 == 0 else .46) for k in range(10)]
        s.buf("Glow" if glow else "Acc").add(np.array(O + [p + d * r * .32, p - d * r * .32]), [(k, (k + 1) % 10, 10) for k in range(10)] + [((k + 1) % 10, k, 11) for k in range(10)], np.array([col * .92] * 10 + [np.clip(col * 1.1 + .08, 0, 1)] * 2), w, out=("from", p))
    D.star3 = star3
    def cols_(col, n):
        c = [rgb(x) for x in (col if isinstance(col, (list, tuple)) else [col])]; return [c[i % len(c)] for i in range(n)]
    def a_ruff(s, kind="flame", col="ff7a2a", col2="ffd24a", n=11, L=1.9, W=.42, face=True, neck=True, rows=1, glow=0, lean=.45, top=1.0, m=9):
        """a mane round the face and down the chest, made of flames, leaves, feathers, crystals, clouds, rays, stars or branches. glow: every glow-th piece shines"""
        c = s.c; h = c.hs; K1, K2 = cols_(col, 60), cols_(col2, 60); q = 0; big = {"cloud": 1.85, "star": 1.7, "branch": 1.1, "ray": 1.35, "leaf": 1.75, "flame": 1.6}.get(kind, 1.6) if c.a["mane"] > .3 else 1.3; L, W = min(L * min(big, 1.75), max(4.3, L * 1.2)), W * big
        if face:
            for r in range(rows):
                for i in range(n):
                    a = 2 * math.pi * (i + .5 * (r % 2) + (.5 if n % 2 == 0 else 0)) / n; sn, cs = math.sin(a), math.cos(a)
                    if cs < -.62: continue
                    e = unit(A(sn, cs, 0)); hh = s.on("head", c.H + A(0, -.10 * h, (.95 + .75 * r) * h) + e * 9, -e); k = (top if cs > .55 else 1) * (1 if r == 0 else .9) * (1 if i % 2 == 0 else .82); q += 1
                    s.piece(kind, hh[0] - e * .14, e + A(0, .10 if kind == "flame" else 0, lean + .35 * r), A(0, .25 if kind == "flame" else 0, 1) if kind != "leaf" else A(sn * .3, cs * .3, -1), L * k, W, K1[q], K2[q], HD, q, glow and q % glow == 0)
        if neck:
            for r, (t, k) in enumerate(((.30, 1.0), (-.10, .92))[:1 + (rows > 1 or not face)]):
                _, ax, P, Dn, R = s.ring_at(t, m)
                for i in range(m):
                    x = 2 * math.pi * i / m
                    if r and math.cos(x) < -.2: continue
                    q += 1; s.piece(kind, P[i] - Dn[i] * .12, Dn[i] * .62 - ax * (.85 if kind != "cloud" else .1), Dn[i], L * k * (.95 if i else 1.15), W, K1[q], K2[q], {"Neck": .6, "Chest": .4}, q, glow and q % glow == 0)
    D.a_ruff = a_ruff
    def a_tailruff(s, kind="flame", col="ff7a2a", col2="ffd24a", n=4, L=1.4, W=.34, frm=.55, tip=True, glow=0):
        P = [np.array(p) for p in s.c.tailpts]; R = s.c.tailrad; N = len(P); K1, K2 = cols_(col, 60), cols_(col2, 60); q = 0
        for r in range(n):
            t = frm + (.96 - frm) * r / max(1, n - 1); i = min(N - 2, max(1, int(t * (N - 1)))); d = unit(P[i + 1] - P[i - 1]); u = A(1, 0, 0); v = unit(np.cross(d, u))
            for k in range(3): a = 2 * math.pi * (k + .5 * (r % 2)) / 3; e = u * math.sin(a) + v * math.cos(a); q += 1; s.piece(kind, P[i] + e * R[i] * .72, d * .85 + e * .62, e, L * (.85 + .2 * r / n), W, K1[q], K2[q], "body1", q, glow and q % glow == 0)
        if tip: d = unit(P[-1] - P[-3]); s.piece(kind, P[-1] - d * .12, d, A(0, .3, 1), L * 1.35, W * 1.15, K1[0], K2[0], {"Tail5": 1}, 0, bool(glow))
    D.a_tailruff = a_tailruff
    def a_spinerow(s, kind="flame", col="ff7a2a", col2="ffd24a", n=6, L=1.3, W=.34, us=(.06, .94), lean=.8, glow=0):
        K1, K2 = cols_(col, 40), cols_(col2, 40)
        for i in range(n): u = us[0] + (us[1] - us[0]) * i / max(1, n - 1); h = s.spine(u); k = .75 + .4 * math.sin(math.pi * (i + .6) / n); s.piece(kind, h[0] - h[1] * .10, h[1] + A(0, 0, lean), A(0, -.4, 1) if kind != "flame" else A(0, 1, .2), L * k, W, K1[i], K2[i], "body1", i, glow and i % glow == 0)
    D.a_spinerow = a_spinerow
    def a_shoulders(s, kind="crystal", col="5fe08a", col2="e0ffe0", n=4, L=1.7, W=.36, u=.10, glow=0):
        C, C2 = rgb(col), rgb(col2)
        for sx in (1, -1):
            for i in range(n): h = s.flank(u + .10 * (i % 2) + .03 * i, .86 - .13 * i, sx); s.piece(kind, h[0] - h[1] * .10, unit(h[1] * .9 + A(0, .65, .75)), h[1], L * (1 - .14 * i), W, C, C2, "body1", i, glow and i % glow == 0)
    D.a_shoulders = a_shoulders
    def a_horns(s, col="b48aff", col2="fff0ff", z=1.0):
        z = z * 1.75; c = s.c; C, C2 = rgb(col), rgb(col2)
        for sx in (1, -1):
            h = s.on("head", c.H + A(sx * 1.15 * c.hs, 12, -.9 * c.hs), (0, -1, 0)); b = h[0] - A(0, .35, 0); T = (0, .3, .6, .85, 1); P = [b + (A(sx * .55 * t, 1.75 * t, .95 * t * t)) * z for t in T]; s.ray("Acc", P, [.30 * z, .27 * z, .20 * z, .11 * z, .02], [C * (1 - t) + C2 * t for t in T], HD)
            for t in (.28, .52): p = b + A(sx * .55 * t, 1.75 * t, .95 * t * t) * z; s.bead("Glow", p + A(0, 0, -.22 * z), .09 * z, C2, HD)
    D.a_horns = a_horns
    def spiral(s, ctr, nrm, up, R, cols, w, arms=2, turn=1.15, glow=1, thick=.05):
        """a spiral galaxy: curved arms from a bright middle, seen from both sides"""
        nrm = unit(nrm); u = unit(np.cross(up, nrm)); v = np.cross(nrm, u); K = [rgb(x) for x in cols]; N = 9
        for a0 in range(arms):
            V, cc = [], []
            for i in range(N):
                t = i / (N - 1); a = 2 * math.pi * (a0 / arms + turn * t); r = R * (.16 + .84 * t); wd = R * .20 * math.sin(math.pi * min(1, .22 + .78 * t)) ** .8 + .015; x = t * (len(K) - 1); k = min(int(x), len(K) - 2); q = K[k] + (K[k + 1] - K[k]) * (x - k); e = u * math.sin(a) + v * math.cos(a)
                V += [ctr + e * (r - wd), ctr + e * r + nrm * thick * 1.6, ctr + e * (r + wd * .9)]; cc += [q * .86, np.clip(q * 1.15 + .05, 0, 1), q]
            V = np.array(V); F = [(3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3) for i in range(N - 1) for j in range(2)]
            m = "Glow" if glow and a0 % 2 else "Acc"; s.buf(m).add(V, F, np.clip(cc, 0, 1), w, out=("dir", nrm)); s.buf(m).add(V - nrm * thick, F, np.clip(np.array(cc) * .92, 0, 1), w, out=("dir", -nrm))
        s.ball("Glow", ctr, (R * .13,) * 3, np.clip(K[0] * .4 + .6, 0, 1), w, 7, 5)
    D.spiral = spiral
    def a_galaxytail(s, cols=("ffe9b0", "ff9ae0", "8a6aff", "4fc0ff"), r=1.5, arms=2):
        P = s.c.tailpts; r = r * 1.6; d = unit(np.array(P[-1]) - np.array(P[-3])); s.spiral(np.array(P[-1]) + d * r * .55, unit(A(1, 0, 0) + A(0, .15, -.35)), d, r, cols, {"Tail5": 1}, arms)
    D.a_galaxytail = a_galaxytail
    def a_galaxyhalo(s, cols=("ffe9b0", "ff9ae0", "8a6aff", "4fc0ff"), r=3.0, arms=3, y=.95, back=1.75):
        c = s.c; s.spiral(c.H + A(0, 1.6 + y, back * 1.9) * c.hs, A(0, .12, -1), (0, 1, 0), r * 2.1 * c.hs, cols, HD, arms, .85, thick=.12)
    D.a_galaxyhalo = a_galaxyhalo
    def a_planets(s, cols=("ffb46a", "8fd0ff", "ff9ae0"), n=5, r=.34, dist=3.0, ring="ffe9b0"):
        """little planets floating round the mane; every other one has a ring"""
        c = s.c; h = c.hs; K = cols_(cols, n)
        for i in range(n):
            a = -1.15 + 2.3 * i / max(1, n - 1); p = c.H + A(math.sin(a) * dist * 2.35, .3 + math.cos(a) * dist * 2.2, 1.6) * h; q = r * 1.9 * (1.15 if i % 2 else .85); s.ball("Acc", p, (q,) * 3, K[i], HD, 7, 5)
            if i % 2:
                nm = unit(A(.35, 1, -.45)); u, v, _ = basis(nm); g = [[p + (u * math.sin(x) + v * math.cos(x)) * q * f for x in (2 * math.pi * k / 10 for k in range(10))] for f in (1.35, 1.95)]; V = np.array(g[0] + g[1]); F = [(k, (k + 1) % 10, 10 + (k + 1) % 10, 10 + k) for k in range(10)]
                s.buf("Acc").add(V, F, rgb(ring), HD, out=("dir", nm)); s.buf("Acc").add(V - nm * .03, F, rgb(ring) * .85, HD, out=("dir", -nm))
    D.a_planets = a_planets
    def a_floatgem(s, col="ffe08a", col2="ffffff", z=1.0, ring="ffd24a"):
        """a big crystal floating just past the tip of the tail"""
        P = s.c.tailpts; d = unit(np.array(P[-1]) - np.array(P[-3])); z = z * 1.7; q = np.array(P[-1]) + d * 1.35 * z; w = {"Tail5": 1}; s.crystal("Gem", q - d * .1, d, 1.35 * z, .46 * z, rgb(col), w, 6, .6, rgb(col2)); s.crystal("Gem", q + d * .1, -d, .85 * z, .44 * z, rgb(col), w, 6, .7, rgb(col2))
        if ring: u, v, _ = basis(d); s.tube("Glow", [q + d * .1 + (u * math.sin(x) + v * math.cos(x)) * .86 * z for x in (2 * math.pi * k / 12 for k in range(12))], .07 * z, rgb(ring), w, 4, closed=True)
    D.a_floatgem = a_floatgem
    def a_vine(s, col="4a7a34", leaf="6fc058", flowers=("ff8fc0", "ffd24a", "b48aff"), n=8, r=.12, us=(.04, .96), glow=False):
        """a vine winding along the back, with leaves and tropical flowers"""
        P = []; C, F = rgb(col), cols_(flowers, n) if flowers else None; G = list(flowers or ())
        for i in range(2 * n - 1): t = i / (2 * n - 2); x = .95 * math.sin(t * 11); h = s.on("body", (x, 30, s.c.zf + (us[0] + (us[1] - us[0]) * t) * (s.c.zb - s.c.zf)), (0, -1, 0)); P.append((h[0] + h[1] * r * .5, h[1]))
        for a, b in ((0, n), (n - 1, 2 * n - 1)): s.tube("Acc", [p for p, _ in P[a:b]], r, C, "body", 4)
        for i in range(1, 2 * n - 1, 2):
            p, nn = P[i]; e = A(1 if i % 4 == 1 else -1, .35, .4)
            for q in (1, -1): s.leaf("Acc", p, e * q + A(0, .3, .2), nn, .95, .30, rgb(leaf) * .85, "body1", .2, rgb(leaf) * 1.2)
            if G and i % 4 == 1: s.flower("Glow" if glow else "Acc", p + nn * .16, nn, .48, G[(i // 4) % len(G)], "body1")
    D.a_vine = a_vine
    def a_maneflowers(s, cols=("ff8fc0", "ffd24a", "b48aff"), n=6, r=.50, glow=False):
        c = s.c; h = c.hs
        for i in range(n):
            a = -1.9 + 3.8 * i / (n - 1); e = unit(A(math.sin(a), math.cos(a), -.05)); q = s.on("head", c.H + A(0, -.1 * h, .55 * h) + e * 9, -e); s.flower("Glow" if glow else "Acc", q[0] + q[1] * .10, unit(q[1] + A(0, 0, -.7)), r * (1.15 if i % 2 else .9), cols[i % len(cols)], HD)
    D.a_maneflowers = a_maneflowers
    # -------------------------------------------------------- coat patterns
    old = coatm.shape2d
    def shape2d(kind, u, v):
        r = np.hypot(u, v); a = np.arctan2(u, v); e = lambda d: nss(.06, -.06, d); T = coatm.tri
        if kind == "spiral": return e(np.abs(np.mod(r * 2.1 - a / (2 * math.pi) + .5, 1) - .5) - .23) * e(r - .95)
        if kind == "leaf": return e(np.abs(u) - .52 * np.sqrt(np.clip(1 - v * v, 0, 1)) * (1 - .35 * v)) * (1 - e(np.abs(u) - .05) * (v < .7))
        if kind == "flame": t = np.clip((v + .35) / 1.35, 0, 1); hw = np.where(v < -.35, np.sqrt(np.clip(.38 - (v + .35) ** 2, 0, 1)), .616 * (1 - t) ** 1.15); return e(np.abs(u - .30 * np.sin(t * 3.0) * t) - hw) * (v > -1) * (1 - e(np.hypot(u, (v + .42) * .8) - .24))
        if kind == "eclipse": return np.maximum(e(np.abs(r - .62) - .13), e(np.abs(r - .92) - .10) * e(.45 - T(a / (2 * math.pi) * 8)))
        if kind == "glyph": q = np.abs(u) * 1.2 + np.abs(v); return np.maximum(e(np.abs(q - .92) - .11), e(q - .42))
        if kind == "fossil": return np.maximum(e(np.abs(np.mod(r * 2.1 - a / (2 * math.pi) + .5, 1) - .5) - .16) * e(r - .95), e(np.abs(r - .95) - .07))
        if kind == "cloud": return np.minimum(np.maximum.reduce([e(np.hypot(u - x, v - y) - q) for x, y, q in ((-.5, -.15, .38), (0, .12, .5), (.52, -.12, .36))]), e(-.42 - v))
        return old(kind, u, v)
    coatm.shape2d = shape2d
    def has(s, *names): return any(l[0] in names for l in s.spec["coat"])
    veins = C_.m_veins
    def m_veins(s, o, k, **kw): return 0 * o["p"][:, 0] if o["head"] and has(s, "brow", "glyph") else veins(s, o, k, **kw)
    C_.m_veins = m_veins
    def m_constel(s, o, k, seed=4, n=11, r=.17, w=.045, on_head=True):
        """constellations: stars joined by thin lines, on both sides and the forehead"""
        p = o["p"]; g = np.random.default_rng(seed); c = s.cat; sg = lambda P, a, b: np.linalg.norm(P - a - np.clip(((P - a) @ (b - a)) / max((b - a) @ (b - a), 1e-6), 0, 1)[:, None] * (b - a), axis=1)
        if o["head"]:
            if not on_head or has(s, "brow", "glyph"): return 0 * p[:, 0]
            q = o["q"][:, :2]; S = [np.array(x) for x in ((-.62, .95), (-.18, 1.30), (.25, .98), (.70, 1.32))]; m = 0
            for a, b in zip(S, S[1:]): m = np.maximum(m, nss(.035, -.01, sg(q, a, b) - w * .7))
            for a in S: m = np.maximum(m, nss(.04, -.04, np.linalg.norm(q - a, axis=1) - .10))
            return m * (o["q"][:, 2] < .3)
        q = np.stack([(p[:, 2] - c.zf) / (c.zb - c.zf) * 2.6, (p[:, 1] - c.hy) / (2.1 * c.a["girth"])], 1); S = np.stack([np.linspace(-.15, 2.75, n) + g.uniform(-.09, .09, n), .10 + .48 * np.sin(np.arange(n) * 1.25 + seed) + g.uniform(-.14, .14, n)], 1); m = 0; big = g.uniform(.7, 1.45, n)
        for i in range(n - 1):
            if i % 5 != 4: m = np.maximum(m, nss(.03, -.01, sg(q, S[i], S[i + 1]) - w * .5))
        for i in range(n): d = q - S[i]; a = np.arctan2(d[:, 0], d[:, 1]); m = np.maximum(m, nss(.03, -.03, np.linalg.norm(d, axis=1) - r * .62 * big[i] * (.55 + .75 * np.abs(np.cos(2 * a)) ** 3)))
        return m * (np.abs(o["n"][:, 0]) > .2) * (1 - o["leg"] * (p[:, 1] < c.hy * .55)) * (1 - o["tail"])
    C_.m_constel = m_constel
    def m_glyph(s, o, k, w=.17, gap=1.15, top=.62):
        """ancient signs: zigzag bands round the legs, a sign on the forehead"""
        p = o["p"]
        if o["head"]: return 0 * p[:, 0] if has(s, "brow") else s.m_brow(o, k, "glyph", .46, 1.12)
        c = s.cat; a = np.arctan2(p[:, 0] - np.sign(p[:, 0]) * c.fx, p[:, 2] - np.where(p[:, 2] < (c.zf + c.zb) / 2, c.zf, c.zb)); y = p[:, 1] / gap + .30 * (np.abs(np.mod(a / (2 * math.pi) * 5, 1) - .5) * 2)
        return nss(.03, -.03, (np.abs(np.mod(y, 1) - .5) - w)) * (o["leg"] > .5) * (p[:, 1] < c.hy * top) * (p[:, 1] > 1.75)
    C_.m_glyph = m_glyph
    def m_swirl(s, o, k, arms=3, twist=1.5, w=.5):
        """bands that swirl round the face through the mane, like the arms of a galaxy (or a storm)"""
        if s.cat.a["mane"] < .3: return 0 * o["p"][:, 0]
        q = o["q"] if o["head"] else (o["p"] - s.cat.H) / s.cat.hs; r = np.hypot(q[:, 0], q[:, 1]) + .5 * q[:, 2]; a = np.arctan2(q[:, 0], q[:, 1]) / (2 * math.pi); return nss(-.05, .05, w - coatm.tri(a * arms + r * twist * .32)) * (s.m_mane(o, k) > .5)
    C_.m_swirl = m_swirl
    def a_earfeathers(s, col="c4aef0", col2="fff4d0"):
        for sx in (1, -1):
            b, a, F_ = s.c.EARS[sx]
            for k, e in enumerate((-.35, 0, .4)): s.leaf("Acc", b + a * s.c.EL * (.86 - .10 * abs(k - 1)), unit(a + A(sx * (.15 + e * .5), 0, .25 + .3 * k)), A(0, 0, -1), 1.9 - .3 * abs(k - 1), .26, rgb(col), HD, .10, rgb(col2))
    D.a_earfeathers = a_earfeathers
    def a_lowwings(s, col="ffffff", col2="ffd86a", z=1.0, u=.5):
        """a second, smaller pair of feathered wings behind the first (they ride on the same wing bones)"""
        C, C2 = rgb(col), rgb(col2)
        for sx in (1, -1):
            h = s.flank(u, .84, sx); b = h[0] - h[1] * .12; w = "body1"
            for r, (n, L, W) in enumerate(((7, 5.4, .74), (5, 3.3, .66))):
                for i in range(n): t = i / (n - 1); d = unit(A(sx * (.75 - .25 * t), .95 - 1.05 * t, .55 + .35 * t)); s.leaf("Acc", b + A(sx * .08 * r, 0, .05 * i), d, A(sx * .4, .5, -.6), L * z * (1 - .25 * t), W * z, C, w, .08, C2 if r == 0 else C)
    D.a_lowwings = a_lowwings
    def a_rayhalo(s, col="ffd24a", col2="fff8d0", n=12, r=2.7, back=1.9, y=1.0):
        c = s.c; r = r * 2.6 * c.hs; q = c.H + A(0, y * 1.6, back * 1.9) * c.hs
        for i in range(n): a = 2 * math.pi * i / n; e = A(math.sin(a), math.cos(a), 0); s.crystal("Glow" if i % 2 else "Acc", q + e * r * .80, e, r * (.50 if i % 2 else .34), .36, rgb(col), HD, 4, .8, rgb(col2))
        s.tube("Glow", [q + A(math.sin(x), math.cos(x), 0) * r * .80 for x in (2 * math.pi * k / 18 for k in range(18))], .17, rgb(col), HD, 5, closed=True)
    D.a_rayhalo = a_rayhalo
    def a_maneorbs(s, cols=("ffffff", "ffe88a"), n=7, r=.20, dist=2.75):
        c = s.c; K = cols_(cols, n)
        for i in range(n): a = -1.7 + 3.4 * i / (n - 1); k = dist * (1 + .16 * (i % 2)); s.star3(c.H + A(math.sin(a) * k * 2.3, .2 + math.cos(a) * k * 2.15, .75 + .5 * (i % 3)) * c.hs, A(0, 0, -1), r * (3.2 if i % 2 else 2.3), K[i], HD, True)
    D.a_maneorbs = a_maneorbs
    def a_moonhalo(s, col="e8eeff", z=1.0):
        """a big crescent standing behind the ears"""
        c = s.c; q = c.H + A(0, 2.6, 1.7) * c.hs; C = rgb(col); N = 13; R = 4.2 * z * c.hs; V = []
        for i in range(N): t = i / (N - 1); a = math.radians(-128 + 256 * t); wd = R * .30 * math.sin(math.pi * t) ** .8 + .01; e = A(math.sin(a), math.cos(a), 0); V += [q + e * (R - wd), q + e * (R - wd * .4) + A(0, 0, -.20), q + e * R]
        V = np.array(V); F = [(3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3) for i in range(N - 1) for j in range(2)]; s.buf("Glow").add(V, F, C, HD, out=("dir", A(0, 0, -1))); s.buf("Glow").add(V + A(0, 0, .16), F, C * .9, HD, out=("dir", A(0, 0, 1)))
    D.a_moonhalo = a_moonhalo
    def a_dragonwings(s, col="3f4ab0", col2="ff9ae0", z=1.0, u=.20):
        """small webbed wings on the wing bones: a skin between three fingers"""
        C, C2 = rgb(col), rgb(col2)
        for sx in (1, -1):
            h = s.flank(u, .90, sx); b = h[0] - h[1] * .15; bone = "WingL" if sx > 0 else "WingR"; s.extra[bone] = (b, b + A(sx * 1.2, 1.5, 1.2), "Chest"); rays = []
            for d, L in ((A(sx * .75, 1.1, .25), 8.6), (A(sx * .85, .75, .75), 9.0), (A(sx * .80, .30, 1.0), 7.6), (A(sx * .55, -.10, 1.0), 5.0)): d = unit(d); rays.append([b + d * L * z * t + A(0, .35 * z * math.sin(math.pi * t), 0) for t in (0, .35, .7, 1)])
            s.webbed("Acc", rays, C, C2, [{bone: 1}] * 4, .13 * z, .20, .92)
    D.a_dragonwings = a_dragonwings
    def m_scales(s, o, k, f=1.25, w=.10):
        """rows of round overlapping scales over the back, the tail and the brow"""
        p = o["p"]; a = np.arctan2(p[:, 0], p[:, 1] - s.cat.hy) * 2.4 if not o["head"] else o["q"][:, 0] * 1.6; b = p[:, 2] * f if not o["head"] else -o["q"][:, 1] * 2.0; r = np.floor(b); x = np.mod(a + .5 * np.mod(r, 2), 1) - .5; y = np.mod(b, 1); d = np.hypot(x * 1.5, y - .15)
        return nss(w + .05, w - .03, np.abs(d - .72)) * ((o["q"][:, 1] > .55) if o["head"] else 1)
    C_.m_scales = m_scales
