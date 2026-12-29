# What the Sleepyhead Kitten of the Sleepy Box wears (owner request 2026-12-29): a floppy nightcap, a pillow on its back, a moon night-light on
# the tail, and dreams (Zs, stars, a moon) that drift round it. Installed after acc9.py by toon.py. The blanket is a_cape of acc.py.
import math, numpy as np
from anatomy import A, unit
from coat import rgb
from parts import basis
from acc3 import HD, T5, PI, TAU
from acc5 import mix
STAR = "ffd04a"; CREAM = "fff3dc"
def install(D, C_, coatm):
    add = lambda n, f: setattr(D, n, f)
    def moon3(s, c, d, r, col, w, up=(0, 1, 0), th=.24, m="Glow"):
        """a thick crescent moon that looks along d, the same from both sides"""
        u, v, d = basis(d, up); c = np.array(c, float); n = 13; E = lambda x, y, z=0: c + (u * x + v * y) * r + d * z * r; O, I = [], []
        for i in range(n): t = 2.25 * (i / (n - 1) * 2 - 1); O.append((-math.cos(t), math.sin(t))); k = 1.0 - .0 * t; I.append((-math.cos(t) * .60 + .42 - .42 * (abs(t) / 2.25) ** 3 * .2, math.sin(t) * .80))
        I[0], I[-1] = O[0], O[-1]; M = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(O, I)]; C = rgb(col); hi = np.clip(C * .7 + .32, 0, 1)
        for g in (1, -1):
            V = np.array([E(*p) for p in O] + [E(*p, g * th * math.sin(PI * i / (n - 1)) ** .6) for i, p in enumerate(M)] + [E(*p) for p in I]); K = np.array([C] * n + [hi] * n + [C] * n)
            s.buf(m).add(V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(n + i, n + i + 1, 2 * n + i + 1, 2 * n + i) for i in range(n - 1)], K, w, out=("dir", d * g))
    add("moon3", moon3)
    def zed(s, c, d, r, col, w, m="Glow"):
        """a plump letter Z, readable from the outside"""
        u, v, d = basis(d); c = np.array(c, float); h = .22 * r; C = rgb(col); u = -u if np.dot(np.cross(u, v), d) < 0 else u
        for y in (.78, -.78): s.box(m, c + v * y * r, u * .72 * r, v * h, d * h, C, w)
        e = unit(u * 1.0 + v * 1.45); f = np.cross(d, e); s.box(m, c, e * .86 * r, f * h * .95, d * h * .96, C, w)
    add("zed", zed)
    def a_nightcap(s, col="4c6be6", col2="6f8cff", brim=CREAM, z=1.0, stars=STAR):
        """a soft cap with a rolled brim; its tip flops down beside one ear and ends in a pompom"""
        h = s.c.hs * z; q = s.headtop(0, -.10)[0] - A(0, .34, 0) * h; P = [q + A(*p) * h for p in ((0, 0, 0), (.02, .5, .02), (.10, 1.0, .06), (.36, 1.48, .08), (.80, 1.78, .02), (1.32, 1.72, -.10), (1.72, 1.34, -.22), (1.92, .82, -.30))]; W = [1.24, 1.22, 1.08, .90, .72, .54, .38, .24]
        def soft(L, k=3):
            L = [np.array(x, float) for x in L]; o = []
            for i in range(len(L) - 1):
                a, b, c, d = L[max(i - 1, 0)], L[i], L[i + 1], L[min(i + 2, len(L) - 1)]
                for e in range(k): t = e / k; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
            return o + [L[-1]]
        Q = soft(P); s.pipe("Acc", Q, [float(w) * h for w in soft(W)], [mix(col, col2, i / (len(Q) - 1)) for i in range(len(Q))], HD, 16); N = 24
        s.pipe("Acc", [q + A(math.sin(TAU * i / N) * 1.28, .20, math.cos(TAU * i / N) * 1.24) * h for i in range(N + 3)], [.36 * h] * (N + 3), [rgb(brim)] * (N + 3), HD, 10)
        s.lump("Acc", P[-1] + A(.06, -.34, -.03) * h, .46 * h, rgb(brim), HD, None, 10, 7)
        for i, a, r in ((1.55, PI + .62, .26), (1.35, PI - .50, .22), (2.7, PI + .05, .21), (4.0, PI - .1, .19), (1.4, .4, .26), (2.3, -.7, .22), (5.1, PI + .1, .14)):      # stars sewn on
            j = int(i); f = i - j; p = P[j] + (P[j + 1] - P[j]) * f; d = unit(P[j + 1] - P[j]); w = (W[j] + (W[j + 1] - W[j]) * f) * h; n = A(math.sin(a), 0, math.cos(a)); n = unit(n - d * (n @ d)); s.star3(p + n * w * .97, n, r * h, rgb(stars), HD)
    add("a_nightcap", a_nightcap)
    def a_pillow(s, u=.52, z=1.0, col="fffaf0", pipe_="8fa6ff"):
        """a plump little pillow riding on the blanket"""
        q = s.spine(u); up = unit(q[1] + A(0, .35, 0)); w = s.rigid(q[0]); c = q[0] + up * .42 * z; X, Z = A(1, 0, 0), unit(np.cross(A(1, 0, 0), up)); a, b = 1.75 * z, 1.35 * z; n = 28; R = []
        for i in range(n): t = TAU * i / n; k = 1 / max(abs(math.cos(t)), abs(math.sin(t))) ** .72 * (1 - .05 * math.cos(4 * t) * -1); R.append((math.cos(t) * k, math.sin(t) * k))
        at = lambda x, y, g: c + X * a * x + Z * b * y + up * g * z
        for g in (1, -1):
            rows = [[at(x * r, y * r, g * .78 * (1 - r ** 2.6) ** .62) for x, y in R] for r in (1, .90, .72, .48, .22)]; V = np.array([p for r in rows for p in r] + [at(0, 0, g * .775)]); m = len(rows)
            F = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(m - 1) for i in range(n)] + [((m - 1) * n + i, (m - 1) * n + (i + 1) % n, m * n) for i in range(n)]; s.buf("Acc").add(V, F, rgb(col) * (1 if g > 0 else .9), w, out=("from", c))
        s.pipe("Acc", [at(x, y, 0) for x, y in R + R[:1]], [.13 * z] * (n + 1), [rgb(pipe_)] * (n + 1), w, 6); s.moon3(at(0, 0, .77) + up * .05, up, .62 * z, STAR, w, up=-Z, th=.12, m="Acc")
        for i in range(n):
            if abs(abs(math.cos(TAU * i / n)) - math.sqrt(.5)) < .12 and i % 7 in (3, 4) and i % 2: s.bead("Acc", at(*R[i], 0), .22 * z, rgb(STAR), w)
    add("a_pillow", a_pillow)
    def a_moontail(s, z=1.0, col="ffe07a"):
        """a glowing moon at the end of the tail: its night-light"""
        P = s.c.tailpts; d = unit(P[-1] - P[-3]); s.pipe("Metal", [P[-1] - d * .25, P[-1] + d * .35 * z], [.30 * z, .20 * z], [rgb("f2c14e")] * 2, T5, 7); s.moon3(P[-1] + d * 1.40 * z, A(1, 0, 0), 1.25 * z, col, T5, up=d)
    add("a_moontail", a_moontail)
    def a_dreams(s, n=6, r=5.8, z=.80, y=3.2):
        """Zs, stars and a moon that drift round the cat"""
        c = s.c; q = A(0, c.hy + y, .2); s.extra["Orbit"] = (q, q + A(0, 1, 0), "Root"); w = {"Orbit": 1}
        for i in range(n):
            a = TAU * i / n + .4; p = q + A(math.cos(a) * r * .86, .8 * math.sin(a * 2), math.sin(a) * r * 1.08); o = A(math.cos(a), 0, math.sin(a)); k = i % 3
            if k == 0: s.zed(p, o, z * (1.25 if i else .95), "dfe6ff", w)
            elif k == 1: s.star3(p, o, z * 1.05, rgb("ffe48a"), w, True)
            else: s.moon3(p, o, z * 1.05, "ffd86a", w) if i == 2 else s.zed(p, o, z * .8, "a9bcff", w)
    add("a_dreams", a_dreams)
