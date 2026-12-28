# Accessories and coat patterns for the cave, space and jungle cats of the second redesign (owner request 2026-12-23: no crystals outside the
# crystal zone, every zone its own theme): moth, bat and spider parts, snail and tortoise shells, mushrooms, gold, a miner's helmet, planet rings,
# a flying saucer, solar panels, a feather headdress, standing stones... Installed after acc2.py by toon.py.
import math, numpy as np
from anatomy import A, unit, nss
from coat import rgb
from parts import basis, sph
HD = {"Head": 1}; T5 = {"Tail5": 1}; PI = math.pi; TAU = 2 * PI
class Rigid(dict):
    """bone weights that a whole item shares: toon.py never swaps them for those of the fur below (or the item falls apart when the cat sits)"""
def install(D, C_, coatm):
    add = lambda n, f: setattr(D, n, f)
    def rigid(s, p): nn, ww = s.c.weights(np.array([p], float)); ww = np.asarray(ww).reshape(len(nn), -1).mean(1); return Rigid({n: float(w) for n, w in zip(nn, ww) if w > .02})
    add("rigid", rigid)
    def pipe(s, m, P, rad, cols, w, n=7):
        """a round tapering tube with any number of points; every point has its own colour"""
        P = [np.array(p, float) for p in P]; K = len(P); u = None; R = []; w = s.rigid(P[0]) if isinstance(w, str) else Rigid(w) if isinstance(w, dict) else w
        for i, p in enumerate(P):
            d = unit(P[min(i + 1, K - 1)] - P[max(i - 1, 0)]); u = unit(np.cross(d, (.31, .2, .93))) if u is None else unit(u - d * (u @ d)); v = np.cross(d, u); R.append([p + (u * math.cos(TAU * k / n) + v * math.sin(TAU * k / n)) * max(rad[i], .01) for k in range(n)])
        for i in range(K - 1): s.buf(m).add(np.array(R[i] + R[i + 1]), [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], np.clip(np.array([cols[i]] * n + [cols[i + 1]] * n), 0, 1), w if not isinstance(w, list) else w[i])      # (these faces look outward by the order of their corners: "away from the middle" fails on tight bends)
        for i, q in ((0, 1), (K - 1, K - 2)): s.buf(m).add(np.array(R[i] + [P[i]]), [(k, (k + 1) % n, n) for k in range(n)], np.clip(cols[i], 0, 1), w if not isinstance(w, list) else w[min(i, K - 2)], out=("dir", P[i] - P[q]))
    add("pipe", pipe)
    def box(s, m, c, X, Y, Z, col, w):
        """a block with half sizes X, Y, Z (vectors)"""
        c, X, Y, Z = (np.array(q, float) for q in (c, X, Y, Z)); V = np.array([c + X * a + Y * b + Z * e for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]); cc = np.clip(np.array([np.array(col) * (1.08 if b > 0 else .84) for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]), 0, 1)
        s.buf(m).add(V, [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)], cc, w, True, out=("from", c))
    add("box", box)
    def disc(s, m, c, nrm, r0, r1, cols, w, n=16, thick=.10):
        """a flat ring, seen from both sides; cols from the inner to the outer edge"""
        u, v, d = basis(nrm); K = [rgb(x) for x in cols]; R = [r0 + (r1 - r0) * i / (len(K) - 1) for i in range(len(K))]; V = [c + (u * math.sin(TAU * k / n) + v * math.cos(TAU * k / n)) * r for r in R for k in range(n)]; cc = [q for q in K for _ in range(n)]; F = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(K) - 1) for k in range(n)]
        for q in (1, -1): s.buf(m).add(np.array(V) + d * q * thick / 2, F, np.clip(np.array(cc) * (1 if q > 0 else .9), 0, 1), w, out=("dir", d * q))
    add("disc", disc)
    def cap(s, m, b, d, r, h, col, w, dots=None, n=9, under=None):
        """a mushroom's cap: a dome with a paler rim and dots"""
        u, v, d = basis(d); C = rgb(col); prof = ((1.0, 0, .92), (.86, .42, 1.0), (.52, .80, 1.08)); V, cc = [], []
        for q, y, k in prof: V += [b + (u * math.cos(TAU * i / n) + v * math.sin(TAU * i / n)) * r * q + d * h * y for i in range(n)]; cc += [np.clip(C * k, 0, 1)] * n
        V.append(b + d * h); cc.append(np.clip(C * 1.15 + .04, 0, 1)); s.buf(m).add(np.array(V), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)] + [(2 * n + i, 2 * n + (i + 1) % n, 3 * n) for i in range(n)], np.array(cc), w, out=("from", b))
        s.buf("Acc").add(np.array([b + d * h * .22] + V[:n]), [(0, 1 + (i + 1) % n, 1 + i) for i in range(n)], rgb(under or "f0dcc0"), w, out=("dir", -d))
        if dots:
            for i in range(4): a = TAU * i / 4 + .5; e = u * math.cos(a) + v * math.sin(a); s.bead("Acc", b + e * r * .72 + d * h * .62, r * .15, rgb(dots), w)
            s.bead("Acc", b + d * h * 1.0, r * .16, rgb(dots), w)
    add("cap", cap)
    def shroom(s, b, d, H, r, col, w, glow=True, stem="f0e2cc", dots="ffffff", bell=1.0): d = unit(d); s.ray("Acc", [b - d * .15, b + d * H * .5 + A(.06, 0, 0), b + d * H], [r * .27, r * .22, r * .19], [rgb(stem) * .85, rgb(stem), rgb(stem)], w); s.cap("Glow" if glow else "Acc", b + d * H * .92, d, r, r * .85 * bell, col, w, dots)
    add("shroom", shroom)
    # ------------------------------------------------------------------------------------------------ cave
    def a_clawnecklace(s, col="fff0d0", cord="4a2e20", n=7):
        q, ax, P, Dn, R = s.ring_at(.22, 24, .05); w = {"Neck": .5, "Chest": .5}; s.tube("Acc", P, .13, rgb(cord), w, 4, closed=True)
        for i in range(n): k = (i - n // 2) * 2 % 24; L = 1.55 - .13 * abs(i - n // 2); b = P[k] + Dn[k] * .12; s.ray("Acc", [b, b - ax * L * .55 + Dn[k] * .30, b - ax * L + Dn[k] * .16], [.27, .20, .02], [rgb(cord), rgb(col), rgb(col)], w)
    add("a_clawnecklace", a_clawnecklace)
    def a_minerhelmet(s, col="ffc42a", band="5a4a48", lamp="fff4b0"):
        c = s.c; h = c.hs; C = rgb(col); n = 12; T_ = s.top(0, -.2)[0]; V, cc = [], []; rx, ry, rz = 2.45 * h, 1.95 * h, 2.65 * h; q = A(0, T_[1] - .75 * h, c.H[2] - .15 * h)
        for t in (0, .35, .68): V += [q + A(math.cos(TAU * i / n) * rx * math.cos(t * PI / 2), ry * math.sin(t * PI / 2), math.sin(TAU * i / n) * rz * math.cos(t * PI / 2)) for i in range(n)]; cc += [C * (.88 + .18 * t)] * n
        V.append(q + A(0, ry, 0)); cc.append(np.clip(C * 1.12, 0, 1)); s.buf("Acc").add(np.array(V), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)] + [(2 * n + i, 2 * n + (i + 1) % n, 3 * n) for i in range(n)], np.clip(np.array(cc), 0, 1), HD, out=("from", q))
        R = lambda k, y: [q + A(math.cos(TAU * i / n) * rx * k, y, math.sin(TAU * i / n) * rz * (k + (.14 if math.sin(TAU * i / n) < 0 else 0))) for i in range(n)]
        s.buf("Acc").add(np.array(R(1.0, .18 * h) + R(1.26, -.10 * h)), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], C * .96, HD, out=("dir", A(0, 1, 0))); s.buf("Acc").add(np.array(R(.92, -.16 * h) + R(1.26, -.14 * h)), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], C * .72, HD, out=("dir", A(0, -1, 0)))
        s.pipe("Acc", [q + A(0, math.sin(a) * (ry + .10 * h), -math.cos(a) * (rz + .10 * h)) for a in (PI * k / 8 for k in range(1, 8))], [.20 * h] * 7, [C * .80] * 7, HD, 5)
        f = q + A(0, 1.05 * h, -2.55 * h); d = unit(A(0, .12, -1)); s.pipe("Metal", [f + d * -.5 * h, f + d * .55 * h, f + d * .75 * h], [.72 * h, .78 * h, .90 * h], [rgb(band)] * 3, HD, 9); s.ball("Glow", f + d * .74 * h, (.74 * h, .74 * h, .36 * h), rgb(lamp), HD, 9, 5)
    add("a_minerhelmet", a_minerhelmet)
    def a_snailshell(s, col="f0a04a", col2="fff0c8", band="c8702c", z=1.0, u=.52):
        """a full, closed snail shell: a fat winding tube whose mouth sits in the fur of the back; darker growth rings, a button in the middle"""
        h = s.spine(u); w = s.rigid(h[0]); C, C2, B = rgb(col), rgb(col2), rgb(band); R = 3.5 * z; ctr = h[0] + A(0, R * .70, .5 * z); N = 34; P, rad, cc = [], [], []
        for i in range(N):
            t = i / (N - 1); a = -1.75 + t * TAU * 2.0; r = R * .62 * (1 - t) ** .95; P.append(ctr + A(0, math.sin(a) * r, math.cos(a) * r)); rad.append(R * (.34 * (1 - t) ** .75 + .11))
            k = C * (1 - t) ** .7 + C2 * (1 - (1 - t) ** .7); cc.append(k * .45 + B * .55 if i % 4 == 0 and i < N - 5 else k)
        s.pipe("Acc", P, rad, cc, w, 9)
        for sx in (1, -1): s.ball("Acc", ctr + A(sx * R * .13, 0, 0), (R * .11, R * .15, R * .15), C2, w, 8, 5)
    add("a_snailshell", a_snailshell)
    def a_domeshell(s, col="3a2f38", seam="ff8a2a", rim="6a5660", z=1.0, glow=True, top=None):
        """a tortoise's shell: plates of rock over a bright seam"""
        h = s.spine(.52); w = s.rigid(h[0]); c = s.c; L = (c.zb - c.zf) * .66 * z; W = 2.75 * c.a["girth"] * z; H = 3.1 * z; q = h[0] - A(0, .95 * z, -.3); m = 14
        ell = lambda a, t, k=1: q + A(math.cos(a) * W * math.cos(t) * k, H * math.sin(t) * k, math.sin(a) * L * math.cos(t) * k); V = [ell(TAU * i / m, t) for t in (0, .5, 1.0) for i in range(m)] + [ell(0, PI / 2)]
        s.buf("Glow" if glow else "Acc").add(np.array(V), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(2) for i in range(m)] + [(2 * m + i, 2 * m + (i + 1) % m, 3 * m) for i in range(m)], rgb(seam), w, out=("from", q))
        C = rgb(col)
        def plate(a, t, r, k): p = ell(a, t, .97); n = unit((p - q) / np.array([W * W, H * H, L * L])); s.gem("Acc", p, n, r, r * k, np.clip(C * (1 + .12 * math.sin(a * 5 + t * 9)), 0, 1), w, .42, 6)
        plate(0, PI / 2 - .001, 1.18 * z, 1.0); [plate(TAU * i / 6 + .5, .86, .98 * z, 1.05) for i in range(6)]; [plate(TAU * i / 10, .28, .80 * z, .95) for i in range(10)]
        s.pipe("Acc", [q + A(math.cos(TAU * i / 16) * W * 1.03, -.02, math.sin(TAU * i / 16) * L * 1.03) for i in range(17)], [.30 * z] * 17, [rgb(rim)] * 17, w, 5)
        if top:
            for i, (x, zz) in enumerate(((0, 0), (.9, .8), (-.8, .6), (.5, -1.1))): s.ray("Glow", [ell(PI / 2, 1.3) + A(x, -.1, zz), ell(PI / 2, 1.3) + A(x, 1.1, zz + .2), ell(PI / 2, 1.3) + A(x, 1.8, zz + .5)], [.34, .30, .02], [rgb(top)] * 3, w)
    add("a_domeshell", a_domeshell)
    def fanwing(s, u, up, low, C, C2, edge, spots=None, z=1.0, h0=.90):
        """moth or butterfly wings on the wing bones: two rounded panels each side, with a coloured edge and round eye spots"""
        for sx in (1, -1):
            h = s.flank(u, h0, sx); b = h[0] - h[1] * .15; bone = "WingL" if sx > 0 else "WingR"; w = {bone: 1}; s.extra[bone] = (b, b + A(sx * 1.2, 1.5, 1.2), "Chest"); X, Y = unit(A(sx * .80, .22, .56)), unit(A(-sx * .10, .95, .20)); N_ = unit(np.cross(X, Y))
            for q, pts in enumerate((up, low)):
                O = [b + (X * x + Y * y) * z + N_ * .10 * q for x, y in pts]; g = b + sum(o - b for o in O) / len(O) * .62; n = len(O); V = [b, g] + [b + (o - b) * .80 for o in O] + O; cc = [rgb(C) * .8, rgb(C)] + [rgb(C2)] * n + [rgb(edge)] * n
                F = [(1, 2 + i, 3 + i) for i in range(n - 1)] + [(0, 1, 2), (0, 1, 1 + n)] + [(2 + i, 3 + i, 3 + n + i, 2 + n + i) for i in range(n - 1)]
                for k in (1, -1): s.buf("Acc").add(np.array(V) + N_ * k * .05, F, np.clip(np.array(cc) * (1 if k > 0 else .92), 0, 1), w, out=("dir", N_ * k))
                if spots: p = g + (O[n // 2] - g) * .30; [s.disc("Acc" if i else "Glow", p + N_ * k * (.09 + .03 * (1 - i)), N_, 0.01, r * z * (.9 if q else 1.1), (c_, c_), w, 9, .02) for k in (1, -1) for i, (r, c_) in enumerate(((.36, spots[1]), (.72, spots[0])))]
    add("fanwing", fanwing)
    def a_mothwings(s, col="d8f4c0", col2="a8e0a0", edge="6a4a8a", spots=("6a4a8a", "fff0a0"), z=1.0, tails=True):
        s.fanwing(.18, ((.6, 3.6), (2.6, 5.6), (5.0, 6.2), (6.6, 5.2), (6.4, 3.4), (4.6, 1.6)), ((4.4, 1.4), (5.0, 0.0), (4.6, -1.6), (4.9, -3.4) if tails else (4.0, -2.2), (3.4, -2.2), (1.8, -1.4)), col, col2, edge, spots, z)
    add("a_mothwings", a_mothwings)
    def a_batwings(s, col="5a3a5c", col2="9a6a8e", z=.8): s.a_dragonwings(col, col2, z)
    add("a_batwings", a_batwings)
    def a_mothantennae(s, col="fff0c8", col2="b89a6a", z=1.0):
        h = s.c.hs
        for sx in (1, -1):
            b = s.on("head", s.c.H + A(sx * .9, 12, -1.6) * h, (0, -1, 0))[0]; P = [b + A(sx * (.2 + 1.9 * t ** 1.2), 2.7 * t - .5 * t * t, -1.0 * t) * h * z for t in (0, .33, .66, 1)]; s.ray("Acc", P, [.13 * h, .11 * h, .09 * h, .03], [rgb(col2)] * 4, HD)
            for t in (.22, .34, .46, .58, .70, .82, .94):
                p = b + A(sx * (.2 + 1.9 * t ** 1.2), 2.7 * t - .5 * t * t, -1.0 * t) * h * z
                for k in (1, -1): s.leaf("Acc", p, A(sx * .5 - sx * k * .9, .5 + k * .55, 0), A(0, 0, -1), 1.0 * h * z * (1.15 - .6 * t), .085 * h, rgb(col), HD, .05, rgb(col))
    add("a_mothantennae", a_mothantennae)
    def a_gills(s, col="ff7aa8", col2="ffd0e0", z=1.0):
        c = s.c; h = c.hs
        for sx in (1, -1):
            for i, (y, up) in enumerate(((1.0, .75), (-.35, .25), (-1.6, -.25))):
                p = s.on("head", c.H + A(sx * 12, y, .9) * h, (-sx, 0, 0))[0]; d = unit(A(sx, up, .35)); L = (3.0 - .35 * i) * h * z; P = [p - d * .3 * h, p + d * L * .5 + A(0, .10, 0) * L, p + d * L + A(0, .32, 0) * L]; s.ray("Acc", P, [.42 * h, .32 * h, .06], [rgb(col) * .9, rgb(col), rgb(col2)], HD)
                for t in (.30, .52, .74, .94):
                    q = p + d * L * t + A(0, .32 * t * t, 0) * L
                    for k in (1, -1): s.leaf("Acc", q, d * .45 + A(0, k, 0), A(0, 0, -1), .95 * h * z * (1.2 - .5 * t), .20 * h, rgb(col), HD, .05, rgb(col2))
    add("a_gills", a_gills)
    def a_spiderlegs(s, col="2a2036", col2="a86ae0", z=1.0):
        for sx in (1, -1):
            for i in range(4):
                h = s.flank(.12 + .20 * i, .86, sx); f = (i - 1.5) * .72; b = h[0] - h[1] * .15; k = b + A(sx * 2.4, 2.3 - .2 * abs(i - 1.5), f * 1.8) * z; e = k + A(sx * 2.0, -1.8, f * 1.3) * z; t = e + A(sx * .5, -1.7, f * .5) * z
                s.pipe("Acc", [b, k, e, t], [.24 * z, .28 * z, .20 * z, .03], [rgb(col), rgb(col) * 1.1, rgb(col2) * .8, rgb(col2)], s.rigid(b), 5); s.bead("Glow", k, .30 * z, rgb(col2), s.rigid(b))
    add("a_spiderlegs", a_spiderlegs)
    def a_mushrooms(s, cols=("35d8d0", "ffb03a"), n=5, z=1.0, back=True, head=0, glow=True, crown=False):
        c = s.c; h = c.hs
        if back:
            for i in range(n):
                u = .08 + .84 * i / max(1, n - 1); sx = (1, -1)[i % 2]; q = s.on("body", (sx * .75, 30, c.zf + u * (c.zb - c.zf)), (0, -1, 0)); k = z * (1.0 if i % 2 else .72); s.shroom(q[0], q[1] + A(0, .8, .1), 1.5 * k, .85 * k, cols[i % len(cols)], "body1", glow)
        if crown:
            for i in range(7): a = -1.35 + 2.7 * i / 6; q = s.on("head", c.H + A(math.sin(a) * 2.2, 12, -1.2 + .9 * abs(a)) * h, (0, -1, 0)); k = z * (1.25 if i == 3 else .95 if i % 2 else .75) * h; s.shroom(q[0], A(math.sin(a) * .5, 1, -.12), 1.15 * k, 1.0 * k, cols[i % len(cols)], HD, glow, bell=1.15)
        for i in range(head): sx = (1, -1, 0)[i]; q = s.on("head", c.H + A(sx * .55 + .15, 12, -.4 + .5 * i) * h, (0, -1, 0)); k = z * (1.15 if i == 0 else .8) * h; s.shroom(q[0], A(sx * .22, 1, 0), 1.5 * k, .95 * k, cols[i % len(cols)], HD, glow)
    add("a_mushrooms", a_mushrooms)
    def a_nuggets(s, col="ffc83a", col2="fff0a0", n=6, z=1.0, back=True, mat="Metal", flank=True, moss=None):
        """lumps of gold (or rock) grown into the fur"""
        g = np.random.default_rng(7); C, C2 = rgb(col), rgb(col2)
        def lump(p, d, r, w): u, v, d = basis(d); M = np.stack([u, v, d], 1) @ np.array([[math.cos(r * 9), -math.sin(r * 9), 0], [math.sin(r * 9), math.cos(r * 9), 0], [0, 0, 1]]); V, f = sph(p, (r, r * .86, r * .72), 6, 4, M); V = p + (V - p) * (1 + .16 * g.uniform(-1, 1, (len(V), 1))); t = np.clip((V - p) @ d / r * .5 + .5, 0, 1)[:, None]; s.buf(mat).add(V, f, np.clip(C * .8 * (1 - t) + C2 * t, 0, 1), w, True, out=("from", p))
        if back:
            for i in range(n): h = s.spine(.04 + .92 * i / (n - 1)); r = z * (.62 + .25 * math.sin(i * 2.3)); lump(h[0] + h[1] * r * .10, h[1], r, "body1"); i % 2 or lump(h[0] + A(.7, -.10, .25) * z, h[1] + A(.6, 0, 0), r * .6, "body1")
            if moss: [s.leaf("Acc", s.spine(u)[0] + A(0, .4 * z, 0), A(x, .5, .6), A(0, 1, 0), 1.4 * z, .40 * z, rgb(moss), "body1", .15, np.clip(rgb(moss) * 1.35, 0, 1)) for u in (.10, .36, .62, .88) for x in (-.9, .1, .9)]
        if flank:
            for sx in (1, -1):
                for i, (u, y) in enumerate(((.10, .80), (.24, .62), (.02, .52))): h = s.flank(u, y, sx); r = z * (.95 - .22 * i); lump(h[0], h[1], r, "body1")
    add("a_nuggets", a_nuggets)
    def a_goggles(s, col="7a5a3a", glass="8fe8ff", ring="d8b060"):
        c = s.c; h = c.hs; P = []
        for i in range(9): a = -.95 + 1.9 * i / 8; q = s.on("head", c.H + A(2.3 * math.sin(a), 12, -1.45 * math.cos(a)) * h, (0, -1, 0)); P.append(q[0] + q[1] * .08)
        s.pipe("Acc", P, [.26 * h] * 9, [rgb(col)] * 9, HD, 5)
        for sx in (1, -1): q = s.on("head", c.H + A(sx * 1.05, 12, -1.45) * h, (0, -1, 0)); d = unit(q[1] * .7 + A(0, .1, -1)); s.pipe("Metal", [q[0] - d * .1, q[0] + d * .55 * h], [1.05 * h, .98 * h], [rgb(ring)] * 2, HD, 9); s.ball("Glow", q[0] + d * .52 * h, (.80 * h, .80 * h, .30 * h), rgb(glass), HD, 9, 5)
    add("a_goggles", a_goggles)
    def a_stonehalo(s, col="8a7a6a", col2="c8b498", paint="ff9a2a", n=9, z=1.0):
        """a ring of painted standing stones floating behind the ears"""
        c = s.c; q = c.H + A(0, 1.9, 3.4) * c.hs; R = 5.5 * c.hs * z
        for i in range(n):
            a = -2.0 + 4.0 * i / (n - 1); e = A(math.sin(a), math.cos(a), 0); u = A(math.cos(a), -math.sin(a), 0); p = q + e * R; k = (1.45 if i == n // 2 else 1.2 if i % 2 else .95) * c.hs * z; s.crystal("Acc", p - e * 1.5 * k, e, 3.1 * k, .80 * k, rgb(col if i % 2 else col2), HD, 6, .20, np.clip(rgb(col if i % 2 else col2) * 1.12, 0, 1))
            g = p + A(0, 0, -.70 * k); s.disc("Glow", g, A(0, 0, -1), .20 * k, .40 * k, (paint, paint), HD, 9, .08); s.bead("Glow", g + e * .85 * k, .17 * k, rgb(paint), HD); s.bead("Glow", g - e * .75 * k, .17 * k, rgb(paint), HD)
    add("a_stonehalo", a_stonehalo)
    # ------------------------------------------------------------------------------------------------ space
    def a_planetring(s, cols=("fff0c0", "e8a860", "ffe0a8", "b87ad8"), r0=1.24, r1=1.68, tilt=(.30, .92, -.42)): c = s.c; s.disc("Acc", c.H + A(0, -.5, .2) * c.hs, unit(A(*tilt)), 4.35 * c.hs * r0, 4.35 * c.hs * r1, cols, HD, 22, .16)
    add("a_planetring", a_planetring)
    def a_blackhole(s, cols=("ffe08a", "ffa42a", "f0521c", "7a1f5a"), z=1.0, tail=True, halo=True):
        c = s.c
        if tail: P = s.c.tailpts; d = unit(np.array(P[-1]) - np.array(P[-3])); q = np.array(P[-1]) + d * 1.0 * z; s.ball("Acc", q, (1.0 * z,) * 3, rgb("08060c"), T5, 10, 7); s.disc("Glow", q, unit(A(.35, 1, -.45)), 1.25 * z, 2.5 * z, cols, T5, 16, .07)
        if halo: s.disc("Glow", c.H + A(0, .9, 2.6) * c.hs, A(0, .10, -1), 4.3 * c.hs, 6.1 * c.hs, cols, HD, 22, .14)
    add("a_blackhole", a_blackhole)
    def a_ufo(s, hull="c8d0e4", glow="7affc0", z=1.0):
        """a tiny flying saucer hovering over the tip of the tail, its beam holding on"""
        P = s.c.tailpts; b = np.array(P[-1]); q = b + A(0, 2.7, .4) * z; n = 12; C = rgb(hull); V, cc = [], []
        for r, y, k in ((.5, -.42, .75), (1.7, -.05, .95), (1.7, .10, 1.05), (.8, .50, 1.1)): V += [q + A(math.cos(TAU * i / n) * r, y, math.sin(TAU * i / n) * r) * z for i in range(n)]; cc += [np.clip(C * k, 0, 1)] * n
        s.buf("Metal").add(np.array(V + [q + A(0, -.42, 0) * z]), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)] + [(i, (i + 1) % n, 4 * n) for i in range(n)], np.array(cc + [C * .7]), T5, out=("from", q)); s.ball("Glow", q + A(0, .48, 0) * z, (.80 * z, .72 * z, .80 * z), rgb("bff4ff"), T5, 9, 6)
        [s.bead("Glow", q + A(math.cos(TAU * i / 6) * 1.55, .10, math.sin(TAU * i / 6) * 1.55) * z, .20 * z, rgb(("ffd24a", glow)[i % 2]), T5) for i in range(6)]
        for i in range(3): s.disc("Glow", b + A(0, .55 + .55 * i, .1 + .12 * i) * z, A(0, 1, .15), (.80 - .16 * i) * z, (.98 - .16 * i) * z, (glow, glow), T5, 10, .06)
    add("a_ufo", a_ufo)
    def a_aliens(s, col="6fd86a", tip="fff06a", z=1.0):
        h = s.c.hs
        for sx in (1, -1): b = s.on("head", s.c.H + A(sx * .8, 12, -1.2) * h, (0, -1, 0))[0]; P = [b - A(0, .2, 0), b + A(sx * .15, 1.4, -.25) * h * z, b + A(sx * .75, 2.6, -.5) * h * z]; s.ray("Acc", P, [.24 * h, .18 * h, .13 * h], [rgb(col)] * 3, HD); s.ball("Glow", P[-1], (.52 * h * z,) * 3, rgb(tip), HD, 8, 6)
    add("a_aliens", a_aliens)
    def a_backpack(s, col="eef2fa", col2="ff8a3a", light="7fe8ff"):
        h = s.spine(.42); w = s.rigid(h[0]); q = h[0] + A(0, .85, 0); C = rgb(col); s.box("Acc", q, A(1.25, 0, 0), A(0, 1.0, .1), A(0, -.1, 1.45), C, w)
        for sx in (1, -1): s.pipe("Metal", [q + A(sx * .72, 1.0, -1.1), q + A(sx * .72, 1.0, 1.3)], [.55, .55], [rgb(col2)] * 2, w, 8); s.ball("Metal", q + A(sx * .72, 1.0, 1.3), (.55, .55, .35), rgb(col2) * .9, w, 8, 5); s.ball("Metal", q + A(sx * .72, 1.0, -1.1), (.55, .55, .35), rgb(col2) * .9, w, 8, 5)
        [s.bead("Glow", q + A((i - 1) * .6, -.1, 1.55), .20, rgb((light, "ffd24a", "ff6a8a")[i]), w) for i in range(3)]
    add("a_backpack", a_backpack)
    def a_headset(s, col="eef2fa", col2="ff8a3a"):
        c = s.c; h = c.hs; rx = abs(s.on("head", c.H + A(12, -.5, .1) * h, (-1, 0, 0))[0][0]) + .1 * h; ry = s.top(0, -.9 * h)[0][1] - c.H[1] + .12 * h; s.pipe("Acc", [c.H + A(math.sin(a) * rx, math.cos(a) * ry, (.1 - 1.3 * math.cos(a)) * h) for a in (-1.6 + 3.2 * i / 10 for i in range(11))], [.26 * h] * 11, [rgb(col)] * 11, HD, 5)
        for sx in (1, -1): p = s.on("head", c.H + A(sx * 12, -.5, .1) * h, (-sx, 0, 0))[0]; s.ball("Acc", p, (.52 * h, 1.05 * h, 1.05 * h), rgb(col2), HD, 9, 6)
        p = s.on("head", c.H + A(12, -.5, .1) * h, (-1, 0, 0))[0]; e = s.on("head", c.H + A(1.5, -1.25, -12) * h, (0, 0, 1))[0] + A(.5, -.1, -.35) * h; s.ray("Acc", [p + A(.3, -.4, -.2) * h, (p + e) / 2 + A(.9, -.5, -.4) * h, e], [.12 * h, .11 * h, .10 * h], [rgb(col)] * 3, HD); s.bead("Acc", e, .26 * h, rgb("3a3f58"), HD)
    add("a_headset", a_headset)
    def a_solar(s, col="2f5fd0", frame="e4e8f4", z=1.0, dish=True):
        """a little rover's gear: two solar panels and a dish"""
        h = s.spine(.60); w = s.rigid(h[0]); q = h[0] + A(0, .45, 0); s.box("Acc", q, A(1.1, 0, 0), A(0, .45, 0), A(0, 0, 1.7), rgb(frame), w)
        for sx in (1, -1):
            X = unit(A(sx, .42, .12)); Y = A(0, 0, 1); N_ = unit(np.cross(Y, X)) * sx; N_ = N_ if N_[1] > 0 else -N_; o = q + A(sx * 1.0, .2, 0); s.box("Metal", o + X * 1.95 * z, X * 1.75 * z, N_ * .10, Y * 1.75 * z, rgb(frame), w)
            for a in (0, 1):
                for b in (0, 1): s.box("Glow", o + X * (1.12 + 1.66 * a) * z + Y * (-.83 + 1.66 * b) * z + N_ * .07, X * .72 * z, N_ * .08, Y * .72 * z, rgb(col) * (1.12 if (a + b) % 2 else .92), w)
        if dish: p = q + A(0, .4, -.9); s.ray("Metal", [p, p + A(0, 1.2, 0)], [.14, .12], [rgb(frame) * .8] * 2, w); e = p + A(0, 1.7, .1); d = unit(A(.25, .75, -.6)); u, v, d = basis(d); n = 10; s.buf("Acc").add(np.array([e - d * .25] + [e + d * .30 + (u * math.cos(TAU * i / n) + v * math.sin(TAU * i / n)) * 1.05 for i in range(n)]), [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], np.array([rgb("ff9a4a")] + [rgb(frame)] * n), w, out=("dir", d)); s.buf("Acc").add(np.array([e - d * .33] + [e + d * .24 + (u * math.cos(TAU * i / n) + v * math.sin(TAU * i / n)) * 1.07 for i in range(n)]), [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], rgb(frame) * .85, w, out=("dir", -d)); s.ray("Metal", [e - d * .2, e + d * .8], [.07, .05], [rgb(frame) * .7] * 2, w); s.bead("Glow", e + d * .85, .20, rgb("ff5a5a"), w)
    add("a_solar", a_solar)
    def a_kraken(s, col="3a5ab0", col2="ff9ad0", n=9, L=5.0, z=1.45, face=True):
        """a mane of curling tentacles with little suckers"""
        _, ax, P, Dn, R = s.ring_at(.25, n); c = s.c
        for i in range(n):
            x = TAU * i / n; k = L * (1.05 if math.cos(x) > -.2 else .6) * (1 if i % 2 else .82); sd = 1 if i % 2 else -1; e = Dn[i]; t_ = np.cross(ax, e) * sd; b = P[i] - e * .2; Q = []
            for j in range(9): t = j / 8; cu = t * 3.6; Q.append(b + e * k * (.42 * t + .14 * math.sin(PI * t)) - ax * k * (.80 * math.sin(min(cu, PI) * .5) - .28 * max(0, t - .6)) + t_ * k * .30 * max(0, t - .35) * (1.6 - t))
            s.pipe("Acc", Q, [.50 * z * (1 - .86 * j / 8) for j in range(9)], [rgb(col) * (1 - j / 8) + rgb(col2) * (j / 8) for j in range(9)], {"Neck": .6, "Chest": .4}, 6); [s.bead("Glow", Q[j] + e * .40 * z * (1 - .8 * j / 8), .17 * z * (1.2 - j / 8), rgb(col2), {"Neck": .6, "Chest": .4}) for j in (2, 4, 6)]
    add("a_kraken", a_kraken)
    # ------------------------------------------------------------------------------------------------ jungle, volcano and sky
    def a_headdress(s, cols=("ff6a3a", "ffd24a", "2fb8a0"), tip="fff4d0", band="f2c14e", gem="2fb87a", n=11, L=4.6, z=1.0, base=.45):      # (base: how far from its middle the feathers start; they stand in a gold band that sits on the head)
        c = s.c; h = c.hs; q = c.H + A(0, 1.7, .5) * h
        for r in (1, 0):
            for i in range(n - r):
                a = (-1.35 + 2.7 * (i + .5 * r) / (n - 1)); e = A(math.sin(a), math.cos(a), .18 + .12 * r); b = q + unit(e) * base * h + A(0, 0, (0 if r else -.42) + .16 * (i % 2)) * h; s.leaf("Acc", b, e, A(0, 0, -1), L * h * z * (1 if r else .68) * (1 - .14 * abs(a)), .62 * h * z, rgb(cols[(i + r) % len(cols)]), HD, .06, np.clip(rgb(cols[(i + r + (0 if r else 1)) % len(cols)]) * (1.12 if r else .9), 0, 1))
                if r: s.bead("Glow", b + unit(e) * L * h * z * .90 + A(0, 0, -.12), .24 * h, rgb(gem), HD)
        P = [s.on("head", c.H + A(math.sin(a) * 9, math.cos(a) * 9, .42) * h, -A(math.sin(a), math.cos(a), 0)) for a in (-.95 + 1.9 * i / 12 for i in range(13))]; s.pipe("Metal", [p[0] + A(0, 0, -.1) * h + unit(p[0] - c.H) * .10 * h for p in P], [.34 * h] * 13, [rgb(band)] * 13, HD, 6)
        for i in (2, 4, 6, 8, 10): p = P[i]; s.bead("Glow" if i % 4 == 2 else "Metal", p[0] + unit(p[0] - c.H) * .22 * h + A(0, 0, -.38) * h, .26 * h, rgb(gem if i % 4 == 2 else band), HD)
        g = s.on("head", c.H + A(0, 9, -.75) * h, (0, -1, 0)); s.gem("Gem", g[0] + g[1] * .30, g[1], .52 * h, .62 * h, rgb(gem), HD)
    add("a_headdress", a_headdress)
    def a_casque(s, col="4fc06a", col2="ffd24a", z=1.0):
        """a chameleon's crest: a tall fin over the back of the head"""
        c = s.c; h = c.hs; rays = []
        for i, (zz, L, up) in enumerate(((-1.9, 1.0, .9), (-1.0, 2.0, 1.0), (.0, 2.7, .95), (.9, 2.6, .75), (1.7, 1.9, .45))): q = s.on("head", c.H + A(0, 12, zz) * h, (0, -1, 0))[0]; d = unit(A(0, up, .55)); rays.append([q - d * .4 * h + d * L * h * z * t for t in (0, .35, .7, 1)])
        s.webbed("Acc", rays, rgb(col), rgb(col2), [HD] * 5, .16 * h, .14, .95)
    add("a_casque", a_casque)
    def a_macawwings(s, z=1.0):
        s.a_wings("feather", "e83a3a", "ffcf3a", .92 * z)
        for sx in (1, -1):                                       # the yellow and blue rows of a macaw's wing
            bone = "WingL" if sx > 0 else "WingR"; h = s.flank(.18, .90, sx); b = h[0] - h[1] * .15 + A(sx * .35, .6, .5)
            for r, (n, L, C, C2) in enumerate(((6, 4.4, "2f6ae8", "1f3fa8"), (5, 3.0, "ffcf3a", "4fc05a"))):
                for i in range(n): t = i / (n - 1); s.leaf("Acc", b + A(sx * (.25 + .22 * r) * (1 - t), .5 * (1 - t), .15), unit(A(sx * (.75 - .35 * t), .75 - 1.0 * t, .75)), A(sx * .5, .4, -.5), L * z, .60 * z, rgb(C), {bone: 1}, .08, rgb(C2))
    add("a_macawwings", a_macawwings)
    def a_towel(s, col="ffffff", stripe="ff8a9a"):
        c = s.c; h = c.hs; q = s.on("head", c.H + A(0, 12, -.2) * h, (0, -1, 0))[0]
        P = [q + A(x, .62, 0) * h for x in (-1.9, -1.45, -1.2, 1.2, 1.45, 1.9)]; K = [rgb(col), rgb(stripe), rgb(col), rgb(col), rgb(stripe), rgb(col)]; s.pipe("Acc", P, [.86 * h] * 6, K, HD, 10)
        for sx in (1, -1): s.pipe("Acc", [q + A(sx * 1.93, .62, 0) * h + A(0, math.sin(t * 11) * (.66 - .55 * t), math.cos(t * 11) * (.66 - .55 * t)) * h for t in (i / 11 for i in range(12))], [.07 * h] * 12, [rgb(stripe)] * 12, HD, 4)
    add("a_towel", a_towel)
    def a_steam(s, col="f4fbff", n=5, z=1.0):
        for i in range(n):
            h = s.spine(.06 + .86 * i / (n - 1)); x = .55 * (1 if i % 2 else -1)
            for k, (y, r) in enumerate(((.35, .50), (1.35, .40), (2.2, .28))): s.ball("Acc", h[0] + A(x * (1 - .7 * (k % 2)), y, .35 * k) * z, (r * z,) * 3, rgb(col), "body1", 7, 5)
    add("a_steam", a_steam)
    def a_rainbow(s, cols=("ff7a8a", "ffb45a", "ffe86a", "7ae08a", "6ab8ff", "b48aff"), z=.86):
        c = s.c; q = c.H + A(0, -.6, 3.2) * c.hs; R = 6.9 * c.hs * z; n = 13; W_ = .50 * c.hs * z
        for i, k in enumerate(cols): s.pipe("Acc", [q + A(math.sin(a), math.cos(a), 0) * (R - W_ * 1.55 * i) for a in (-1.62 + 3.24 * j / (n - 1) for j in range(n))], [W_] * n, [rgb(k)] * n, HD, 4)
        for sx in (1, -1):
            for x, y, r in ((0, 0, 1.45), (1.1, -.5, 1.05), (-1.2, -.45, 1.1), (.1, -.9, 1.1)): s.ball("Acc", q + A(sx * (R - W_ * 3.6) + x * c.hs, (y - .4) * c.hs, 0), (r * c.hs,) * 3, rgb("ffffff"), HD, 8, 6)
    add("a_rainbow", a_rainbow)
    def bolt(s, b, d, nrm, L, W, col, col2, w):
        """a flat zigzag of lightning, with a bright edge"""
        d = unit(d); nrm = unit(np.array(nrm, float) - d * (d @ np.array(nrm, float)) + 1e-6); u = np.cross(d, nrm); O = [(-.45, 0), (.55, 0), (.25, .40), (.80, .40), (-.35, 1.0), (-.05, .56), (-.75, .56)]; V = np.array([b + u * x * W + d * y * L for x, y in O]); F = [(0, 1, 2), (0, 2, 6), (6, 2, 5), (5, 2, 3), (5, 3, 4)]; t = np.array([y for _, y in O])[:, None]; cc = np.clip(col * (1 - t) + col2 * t, 0, 1)
        for q in (1, -1): s.buf("Glow").add(V + nrm * q * W * .14, F, cc, w, True, out=("dir", nrm * q))
        n = len(O); s.buf("Glow").add(np.concatenate([V + nrm * W * .14, V - nrm * W * .14]), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], np.concatenate([cc, cc]) * .82, w, True, out=("from", V.mean(0)))
    add("bolt", bolt)
    def a_bolts(s, col="ffb81c", col2="ffe45a", crown=True, shoulders=3, tail=True, z=1.0):
        c = s.c; h = c.hs; C, C2 = rgb(col), rgb(col2)
        if crown:
            for i in range(5): a = -.95 + 1.9 * i / 4; q = s.on("head", c.H + A(math.sin(a) * 2.6, 12, .1) * h, (0, -1, 0))[0]; s.bolt(q - A(0, .3, 0), A(math.sin(a) * .8, 1, .1), A(0, 0, -1), (3.6 if i == 2 else 2.8 if i % 2 else 2.2) * h * z, .95 * h * z, C, C2, HD)
        for sx in (1, -1):
            for i in range(shoulders): f = s.flank(.06 + .14 * i, .84 - .10 * i, sx); s.bolt(f[0] - f[1] * .15, f[1] + A(0, .7, .7), A(0, .6, -1), (2.8 - .5 * i) * z, .72 * z, C, C2, "body1")
        if tail: P = c.tailpts; d = unit(np.array(P[-1]) - np.array(P[-3])); s.bolt(np.array(P[-1]) - d * .3, d, A(1, 0, 0), 3.2 * z, 1.0 * z, C, C2, T5)
    add("a_bolts", a_bolts)
    # ------------------------------------------------------------------------------------------------ coat patterns
    old = coatm.shape2d
    def shape2d(kind, u, v):
        r = np.hypot(u, v); a = np.arctan2(u, v); e = lambda d: nss(.06, -.06, d)
        if kind == "print": return np.maximum.reduce([e(np.hypot(u / .52, (v + .32) / .42) - 1) * 1.0] + [e(np.hypot(u - x, v - y) - .19) for x, y in ((-.58, .12), (-.22, .52), (.22, .52), (.58, .12))])
        if kind == "web": b = coatm.tri(a / TAU * 8); return np.maximum(e(b * r * .9 - .055) * e(r - .98), np.maximum.reduce([e(np.abs(r * (1 + .16 * b) - q) - .035) for q in (.35, .65, .95)]))
        if kind == "eyes": return np.maximum.reduce([e(np.hypot(u - x, v - y) - q) for x, y, q in ((-.30, -.15, .26), (.30, -.15, .26), (-.62, .35, .18), (.62, .35, .18), (0, .45, .16))])
        if kind == "crater": return np.maximum(e(np.abs(r - .72) - .16), .45 * e(r - .60))
        if kind == "deer":                                       # a running stag, the way cave painters drew them
            sg = lambda x0, y0, x1, y1, w: e(np.hypot(u - x0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (x1 - x0), v - y0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (y1 - y0)) - w)
            return np.maximum.reduce([sg(-.45, 0, .35, .05, .19), sg(.35, .10, .62, .45, .10), sg(.62, .45, .85, .38, .08), sg(-.5, -.1, -.85, -.65, .055), sg(-.35, -.1, -.3, -.7, .055), sg(.25, -.1, .15, -.7, .055), sg(.4, -.05, .8, -.5, .055), sg(.58, .5, .45, .95, .045), sg(.52, .70, .72, .92, .04), sg(.62, .5, .30, .75, .04)])
        return old(kind, u, v)
    coatm.shape2d = shape2d
    def m_suit(s, o, k): return 0 * o["p"][:, 0] if o["head"] else 1 - o["tail"]
    C_.m_suit = m_suit
    def m_seams(s, o, k, w=.05):
        """the seams and rings of a space suit"""
        p = o["p"]
        if o["head"]: return 0 * p[:, 0]
        c = s.cat; y = p[:, 1] / c.hy; z_ = (p[:, 2] - c.zf) / (c.zb - c.zf); m = np.maximum.reduce([nss(.02, -.02, np.abs(z_ - q) - .022) for q in (.28, .72)]) * (1 - o["leg"] * (y < .6)); return np.maximum(m, np.maximum(nss(.03, -.03, np.abs(y - .55) - .03), nss(.03, -.03, np.abs(y - .28) - .03)) * o["leg"]) * (1 - o["tail"])
    C_.m_seams = m_seams
    def m_bands(s, o, k, n=6, w=.5, seed=0):
        """the soft bands of a big planet, along the body and round the face"""
        p = o["p"]; y = (p[:, 1] - s.cat.hy) / (2.2 * s.cat.a["girth"]) if not o["head"] else o["q"][:, 1] * .32; y = y + .05 * np.sin(p[:, 2] * 1.3 + p[:, 0]); m = nss(-.06, .06, w - coatm.tri(y * n * .5 + seed * .37)); return m if o["head"] else m * (1 - o["tail"])
    C_.m_bands = m_bands
