# Accessories for the richer Mother Cats (owner request 2026-12-23): a jungle garland and flower crown, a parrot-feather tail, basalt plates over
# glowing seams, rock anklets, and pastel rainbow wings (EverprismCat's colours). Installed after acc3.py by toon.py.
import math, numpy as np
from anatomy import A, unit
from coat import rgb
from acc3 import Rigid, HD, PI, TAU
PRISM = ("ff9ab8", "ffd48a", "c0ff9a", "8ff0f0", "9ab0ff", "e09aff")
def ramp(cols, t):
    K = [rgb(c) for c in cols]; x = min(max(t, 0), .9999) * (len(K) - 1); i = int(x); return K[i] + (K[i + 1] - K[i]) * (x - i)
def install(D, C_, coatm):
    add = lambda n, f: setattr(D, n, f)
    def a_garland(s, greens=("2f7a40", "4f9e44", "3f8a56"), tips=("9fe06a", "d0f080", "7fd89a"), flowers=("ff7fb8", "ffd23f", "ff8a4a"), gem="1fd070", n=16):
        """a collar of big tropical leaves in two layers with flowers on it, and a jade pendant in gold on the chest"""
        for r, (t, L, W) in enumerate(((.10, 1.9, .55), (.30, 1.45, .46))):
            _, ax, P, Dn, R = s.ring_at(t, n, .04)
            for i in range(n):
                w = s.rigid(P[i]); q = (i + r) % 3; s.leaf("Acc", P[i] - Dn[i] * .06, Dn[i] * (.62 + .2 * r) - ax * .95 + A(0, -.25, 0), Dn[i], L * (1.12 if i % 2 else .88), W, rgb(greens[q]), w, .16, rgb(tips[q]))
        _, ax, P, Dn, R = s.ring_at(.40, 48, .07); s.tube("Acc", P, .15, rgb("6a4a2c"), "neck", 5, closed=True)
        for i in range(8): k = i * 6 + 3; f = i % 3; s.flower("Acc", P[k] + Dn[k] * .16, unit(Dn[k] + ax * .25), .56 if i % 2 else .46, rgb(flowers[f]) if False else flowers[f], s.rigid(P[k]))
        k = 0; b = P[k] + Dn[k] * .22 - ax * .55; w = s.rigid(P[k]); s.gem("Metal", b - Dn[k] * .10, Dn[k], .66, .80, rgb("f2c14e"), w, .30, 8); s.gem("Gem", b + Dn[k] * .10, Dn[k], .44, .56, rgb(gem), w, .40, 6)
    add("a_garland", a_garland)
    def a_junglecrown(s, flowers=("ff5fa2", "ffd23f", "ff8a4a"), feathers=("e8453a", "ffc83a", "2f8ae0", "3fbf6a"), z=1.0):
        """a crown between the ears: gold band, jade, big flowers and a fan of parrot feathers and fern leaves behind them"""
        c = s.c; h = c.hs; q = c.H + A(0, 1.3, .3) * h
        for i in range(7): a = -.78 + 1.56 * i / 6; e = unit(A(math.sin(a), math.cos(a), .32)); b = q + e * 1.15 * h; s.leaf("Acc", b, e, A(0, 0, -1), (3.1 - .6 * abs(a)) * h * z, .44 * h, rgb(feathers[i % 4]), HD, .07, np.clip(rgb(feathers[i % 4]) * 1.1 + .16, 0, 1)); s.bead("Glow", b + e * (2.7 - .55 * abs(a)) * h * z + A(0, 0, -.10), .15 * h, rgb("fff2a8"), HD)
        for i in range(8): a = -.95 + 1.9 * i / 7; e = unit(A(math.sin(a), math.cos(a), .12)); s.leaf("Acc", q + e * 1.1 * h, e, A(0, 0, -1), 1.55 * h * z, .36 * h, rgb("2f7a40"), HD, .10, rgb("9fe06a"))
        P = [s.on("head", c.H + A(0, 1.7, 0) * h + A(math.sin(a), .42, -math.cos(a)) * 9, -A(math.sin(a), .42, -math.cos(a))) for a in (-.95 + 1.9 * i / 8 for i in range(9))]
        s.pipe("Metal", [p[0] + p[1] * .06 for p in P], [.20 * h] * 9, [rgb("f2c14e")] * 9, HD, 5)
        for i, r in ((1, .50), (2, .62), (6, .62), (7, .50)): p, nn = P[i][:2]; s.flower("Acc", p + nn * .26 + A(0, .22, 0), unit(nn + A(0, .25, -.3)), r * h, flowers[i % 3], HD)
        g = P[4]; s.gem("Metal", g[0] + g[1] * .20, g[1], .58 * h, .70 * h, rgb("f2c14e"), HD, .24, 8); s.gem("Gem", g[0] + g[1] * .36, g[1], .40 * h, .50 * h, rgb("1fd070"), HD, .40, 6)
    add("a_junglecrown", a_junglecrown)
    def a_leafanklets(s, col="f2c14e", leaf="4f9e44", tip="c8f07a", gem="1fd070"):
        s.a_anklets(col=col, gem=gem, h=.34, y=1.75)
    add("a_leafanklets", a_leafanklets)
    def a_basalt(s, col="3a3038", seam="ff7a1c", n=8, z=1.0, flank=True):
        """six-sided plates of cooled lava along the back and on the shoulders, each over its own glowing rim"""
        C = rgb(col); S_ = rgb(seam)
        def plate(p, d, r, tall, i, w):
            d = unit(d); k = 1 + .16 * math.sin(i * 2.7); s.gem("Glow", p - d * .06, d, r * 1.26, r * 1.26, S_, w, .16, 6); s.gem("Acc", p + d * .05, d, r, r, np.clip(C * k, 0, 1), w, tall, 6)
        for i in range(n):
            u = .02 + .94 * i / (n - 1); h = s.spine(u); r = z * (.62 + .34 * math.sin(PI * (i + 1) / (n + 1))); plate(h[0], h[1], r, .62 + .5 * (i % 2 == 0), i, s.rigid(h[0]))
            if i and i < n - 1:
                for sx in (1, -1): f = s.on("body", h[0] + A(sx * 1.35 * z, 12, .45), (0, -1, 0)); plate(f[0], f[1], r * .66, .40, i + 3 * sx, s.rigid(f[0]))
        if flank:
            for sx in (1, -1):
                for i, (u, y, r) in enumerate(((.08, .74, .92), (.20, .60, .72), (.03, .54, .66), (.86, .74, .90), (.96, .58, .68))): h = s.flank(u, y, sx); plate(h[0], h[1], r * z, .5, i + 2, s.rigid(h[0]))
    add("a_basalt", a_basalt)
    def a_lavahorns(s, col="2e262e", col2="6a4a48", hot="ff8a1c", z=1.0):
        """a pair of curved horns of obsidian with glowing rings and tips"""
        c = s.c; k = c.hs * z
        for sx in (1, -1):
            h = s.on("head", c.H + A(sx * .82 * c.hs, 12, -.75 * c.hs), (0, -1, 0)); b = h[0] - A(0, .30, 0); f = lambda t: b + A(sx * (.55 * t + .35 * math.sin(PI * t)), 2.3 * t - .15 * t * t, 1.25 * math.sin(PI * .5 * t) * t) * k; T = [i / 7 for i in range(8)]
            s.pipe("Acc", [f(t) for t in T[:6]], [(.46 - .34 * t) * k for t in T[:6]], [rgb(col) * (1 - t) + rgb(col2) * t for t in T[:6]], HD, 7); s.pipe("Glow", [f(t) for t in T[5:]], [.215 * k, .13 * k, .01], [rgb(hot), rgb("ffb83a"), rgb("fff0a0")], HD, 7)
            for t in (.18, .40): d = unit(f(t + .03) - f(t - .03)); s.pipe("Glow", [f(t) - d * .06 * k, f(t) + d * .06 * k], [(.50 - .34 * t) * k] * 2, [rgb(hot)] * 2, HD, 7)
        for i, (x, L) in enumerate(((0, 1.15), (.42, .8), (-.42, .8))): h = s.on("head", c.H + A(x * c.hs, 12, -1.15 * c.hs), (0, -1, 0)); s.piece("flame", h[0] - h[1] * .1, A(x * .5, 1, .25), A(0, 0, 1), L * k, .30 * k, rgb("ff5a1a"), rgb("ffe06a"), HD, i, True)
    add("a_lavahorns", a_lavahorns)
    def a_lavacollar(s, col="3a3038", hot="ff7a1c", n=11):
        """a collar of basalt blocks on a glowing band, with a drop of lava at the front"""
        _, ax, P, Dn, R = s.ring_at(.34, 44, .05); s.tube("Glow", P, .20, rgb(hot), "neck", 5, closed=True)
        for i in range(n): k = i * 4; w = s.rigid(P[k]); g = 1.25 if i == 0 else .85 + .15 * (i % 2); s.gem("Acc", P[k] + Dn[k] * .10, Dn[k], .52 * g, .62 * g, rgb(col) * (1 + .15 * (i % 3)), w, .42, 6)
        b = P[0] + Dn[0] * .46; w = s.rigid(P[0]); s.gem("Glow", b, Dn[0], .40, .50, rgb("ffb02a"), w, .30, 6)
    add("a_lavacollar", a_lavacollar)
    def a_prismwings(s, cols=PRISM, z=1.0, u=.18):
        """feather wings on the wing bones: white at the shoulder, every row running through the pastel rainbow"""
        W_ = rgb("ffffff"); z = z * 1.22
        for sx in (1, -1):
            h = s.flank(u, .90, sx); b = h[0] - h[1] * .15; bone = "WingL" if sx > 0 else "WingR"; w = {bone: 1}; s.extra[bone] = (b, b + A(sx * 1.2, 1.5, 1.2), "Chest")
            arm = [b, b + A(sx * 1.0, 1.5, .5) * z, b + A(sx * 1.7, 2.6, 1.5) * z, b + A(sx * 2.0, 2.9, 2.8) * z]; s.tube("Acc", arm, [.30 * z, .32 * z, .26 * z, .12 * z], W_, w, 7)
            for layer, (n, L0, W0) in enumerate(((10, 3.2, .40), (8, 2.1, .40), (6, 1.15, .38))):
                for i in range(n):
                    t = i / (n - 1); k = t * 3; j = min(2, int(k)); p = arm[j] + (arm[j + 1] - arm[j]) * (k - j); d = unit(A(sx * (.10 + .55 * t), -.62 + 1.15 * t, 1.0)); off = unit(np.cross(d, A(0, 1, 0)) * sx) * (.10 * layer); C = ramp(cols, t); m = (.10, .42, .80)[layer]
                    s.leaf("Acc", p - off + A(sx * .04 * i, 0, 0), d, A(sx, .5, -.1), L0 * z * (.72 + .4 * t), W0 * z, C * (1 - m) + W_ * m, w, .06, np.clip(C * (1 - m * .5) + W_ * m * .5, 0, 1))
    add("a_prismwings", a_prismwings)
    def a_cloudruff(s, cols=PRISM, n=17):
        """a soft collar of heaped little clouds, white with a breath of rainbow, and drops in all its colours under it"""
        for r, (t, R0) in enumerate(((.12, .66), (.34, .60))):
            _, ax, P, Dn, R = s.ring_at(t, n, .0)
            for i in range(n): x = abs(((i + .5 * r) / n * 2 + 1) % 2 - 1); q = R0 * (1.16 if (i + r) % 2 else .90); s.ball("Acc", P[i] + Dn[i] * q * .18, (q,) * 3, ramp(cols, x) * .20 + rgb("ffffff") * .80, s.rigid(P[i]), 8, 6)
        _, ax, P, Dn, R = s.ring_at(.0, 20, .10)
        for j, k in enumerate((16, 17, 18, 19, 0, 1, 2, 3, 4)[1:-1]): w = s.rigid(P[k]); L = 1.15 - .14 * abs(j - 3); b = P[k] + Dn[k] * .22; s.ray("Acc", [b, b - ax * .55 * L + A(0, -.15, 0), b - ax * .9 * L + A(0, -.40 * L, 0)], [.05, .20 * L, .02], [ramp(cols, j / 6)] * 3, w)
    add("a_cloudruff", a_cloudruff)
    def a_cloudtiara(s, cols=PRISM):
        """a small rainbow lying on the brow between two puffs of cloud"""
        c = s.c; h = c.hs
        on = lambda x, y: s.on("head", c.H + A(x, y, 0) * h + A(0, 3, -9), A(0, -3, 9) / 9.4868)
        for k, col in enumerate(cols):
            R = 1.02 - .125 * k; P = [on(math.cos(a) * R, 1.02 + math.sin(a) * R * .92) for a in (PI * i / 10 for i in range(11))]; s.pipe("Acc", [p[0] + p[1] * .04 for p in P], [.088 * h] * 11, [rgb(col) * .96] * 11, HD, 5)
        for sx in (1, -1):
            for x, y, r in ((.72, 1.00, .30), (1.02, 1.08, .22), (.48, .98, .19)): p = on(sx * x, y); s.ball("Acc", p[0] + p[1] * .05, (r * h,) * 3, rgb("ffffff"), HD, 7, 5)
    add("a_cloudtiara", a_cloudtiara)
