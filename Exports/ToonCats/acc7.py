# What the seven-day gift cat wears (owner request 2026-12-23): a twisted golden pole with a turning, striped carousel top that carries seven
# coloured lights (one for each day), a saddle cloth and a pony's plume. Installed after acc6.py by toon.py.
import math, numpy as np
from anatomy import A, unit
from coat import rgb
from acc3 import HD, PI, TAU
from acc5 import mix, rgb_hex
GOLD = "f2c14e"; WEEK = ("ff6b7d", "ff9f45", "ffd93d", "6bdc7a", "4fc3f7", "7d8bff", "d07bff")
def install(D, C_, coatm):
    add = lambda n, f: setattr(D, n, f)
    def a_carousel(s, c1="ff8fb8", c2="fff8ee", week=WEEK, R=4.1, lift=.5, z=0.0, low=2.2):
        """pole and top hang on the bone "Orbit", which the game turns: the pole stays upright in every pose, like a real carousel's"""
        c = s.c; w = {"Orbit": 1}; x = A(0, 0, (c.zf + c.zb) / 2 + z); ear = max(e[0][1] + e[1][1] * c.EL for e in c.EARS.values()); y0 = ear + lift; q = x + A(0, y0, 0); s.extra["Orbit"] = (x + A(0, c.hy, 0), x + A(0, c.hy + 1, 0), "Root")
        n = 14; H = 2.5; P = lambda a, r, y: q + A(math.sin(a) * r, y, math.cos(a) * r); G = rgb(GOLD)
        # the pole: gold with a pale stripe winding up it
        b, t = x[1] + c.hy - low, y0 + H; m = 15; pole = [x + A(0, b + (t - b) * i / (m - 1), 0) for i in range(m)]; s.pipe("Metal", pole, [.30] * m, [G] * m, w, 8)
        k = 30; s.pipe("Acc", [x + A(math.sin(i * .86) * .27, b + (y0 - b) * i / (k - 1), math.cos(i * .86) * .27) for i in range(k)], [.12] * k, [rgb("fffaf0")] * k, w, 4)
        # the top: a tent of fourteen stripes, a straight band under it and seven scallops
        prof = ((0, 1.0), (.62, .66), (1.45, .32), (H, .05))
        for i in range(n):
            a0, a1 = TAU * i / n, TAU * (i + 1) / n; C = rgb(c1 if i % 2 else c2)
            for (ya, ra), (yb, rb) in zip(prof, prof[1:]): s.buf("Acc").add(np.array([P(a0, ra * R, ya), P(a1, ra * R, ya), P(a1, rb * R, yb), P(a0, rb * R, yb)]), [(0, 1, 2, 3)], np.clip(np.array([C * (.94 + .05 * ya / H)] * 2 + [C] * 2), 0, 1), w, out=("from", q))
            for sg in (1, -1): s.buf("Acc").add(np.array([P(a0, R + .02 * sg, .02), P(a1, R + .02 * sg, .02), P(a1, R + .10 + .02 * sg, -.62), P(a0, R + .10 + .02 * sg, -.62)]), [(0, 1, 2, 3)], rgb(c2 if i % 2 else c1) * (1 if sg > 0 else .82), w, out=("dir", A(math.sin((a0 + a1) / 2), 0, math.cos((a0 + a1) / 2)) * sg))
        s.buf("Acc").add(np.array([P(TAU * i / n, R * .99, -.04) for i in range(n)] + [q + A(0, .35, 0)]), [(i, (i + 1) % n, n) for i in range(n)], rgb("f6c9dc") * .9, w, out=("dir", A(0, -1, 0)))
        for y, r, g in ((.02, R + .04, .13), (-.62, R + .12, .10)): s.pipe("Metal", [P(TAU * i / 21, r, y) for i in range(22)], [g] * 22, [G] * 22, w, 5)
        for i in range(7):                                       # a scallop, a golden cap and the light of its day
            a = TAU * (i + .5) / 7; e = A(math.sin(a), 0, math.cos(a)); T = A(math.cos(a), 0, -math.sin(a)); C = rgb(week[i]); o = P(a, R + .10, -.62); fan = [o + T * math.cos(v) * 1.55 - A(0, math.sin(v) * .80, 0) - e * (1.55 ** 2 * math.cos(v) ** 2 / (2 * R)) for v in (PI * j / 8 for j in range(9))]
            for sg in (1, -1): s.buf("Acc").add(np.array([o + e * .03 * sg] + [f + e * .03 * sg for f in fan]), [(0, 1 + j, 2 + j) for j in range(8)], np.clip(C * (.92 if sg > 0 else .75) + .05, 0, 1), w, out=("dir", e * sg))
            s.pipe("Metal", [f + e * .04 for f in fan], [.075] * 9, [G] * 9, w, 4)
            p = P(a, R + .08, -1.50); s.pipe("Metal", [p + A(0, .18, 0), p - A(0, .12, 0)], [.10, .24], [G] * 2, w, 6); s.ball("Glow", p - A(0, .52, 0), (.44, .50, .44), np.clip(C * .8 + .28, 0, 1), w, 8, 6)
            s.gem("Glow", P(a, R * .985, .10) + e * .10, e, .20, .20, np.clip(C * .6 + .4, 0, 1), w, .3, 6)
        # a star on the tip
        f = q + A(0, H + .15, 0); s.ball("Metal", f, (.30,) * 3, G, w, 7, 5); o = f + A(0, 1.0, 0); O = [o + A(math.sin(TAU * j / 10), math.cos(TAU * j / 10), 0) * (.95 if j % 2 == 0 else .42) for j in range(10)]
        for sg in (1, -1): s.buf("Glow").add(np.array([o + A(0, 0, .30 * sg)] + O), [(0, 1 + j, 1 + (j + 1) % 10) for j in range(10)], np.array([rgb("fff6c0")] + [rgb("ffd23f")] * 10), w, out=("dir", A(0, 0, sg)))
    add("a_carousel", a_carousel)
    def a_ponyplume(s, cols=("ff8fb8", "b79bff", "7fdcf0"), z=1.0, gem="ff5f9e"):
        """a gold band over the brow with a gem, and a fan of soft plumes standing between the ears"""
        c = s.c; h = c.hs; P = [s.on("head", c.H + A(0, 1.7, 0) * h + A(math.sin(a), .42, -math.cos(a)) * 9, -A(math.sin(a), .42, -math.cos(a))) for a in (-1.0 + 2.0 * i / 10 for i in range(11))]
        s.pipe("Metal", [p[0] + p[1] * .05 for p in P], [.15 * h] * 11, [rgb(GOLD)] * 11, HD, 5); g = P[5]
        for i in (1, 3, 7, 9): s.bead("Glow", P[i][0] + P[i][1] * .20 * h, .15 * h, rgb("fff3b0"), HD)
        s.gem("Metal", g[0] + g[1] * .14, g[1], .46 * h, .54 * h, rgb(GOLD), HD, .22, 8); s.gem("Gem", g[0] + g[1] * .28, g[1], .32 * h, .40 * h, rgb(gem), HD, .40, 6)
        t = s.on("head", c.H + A(0, 12, -.55) * h, (0, -1, 0))[0]
        for j, (x, L, i) in enumerate(((-.42, 1.75, 1), (.42, 1.75, 2), (0, 2.35, 0))):
            C = rgb(cols[i]); Q = [t + A(x * v * 1.5 + x * .5 * v * v, L * (v - .28 * v * v * v), .15 + .95 * v * v) * h * z for v in (0, .2, .42, .64, .84, 1)]; s.pipe("Acc", Q, [r * h * z for r in (.12, .30, .42, .42, .28, .03)], [np.clip(C * (1 - .55 * v) + np.array([1, 1, 1]) * .55 * v, 0, 1) for v in (0, .2, .4, .6, .8, 1)], HD, 7)
    add("a_ponyplume", a_ponyplume)
