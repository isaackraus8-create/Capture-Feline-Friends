# What the Tokyo cats wear (owner request 2026-12-23): festival, street-food, neon and folklore pieces. Installed after acc5.py by toon.py.
# Head sizes are in head units (h = c.hs), body sizes in body units (a cat's back is about 3.5 wide).
import math, numpy as np
from anatomy import A, unit
from coat import rgb
from parts import basis
from acc3 import Rigid, HD, T5, PI, TAU
from acc5 import mix, rgb_hex
GOLD = "f2c14e"
def install(D, C_, coatm):
    add = lambda n, f: setattr(D, n, f)
    def dish(s, m, c, up, prof, cols, w, n=12):
        """a turned shape: prof = (height, radius) from bottom to top, one colour a ring. Drawn ring by ring, so it may turn back inside (bowls)"""
        u, v, d = basis(up); c = np.array(c, float); R = [[c + d * y + (u * math.cos(TAU * k / n) + v * math.sin(TAU * k / n)) * max(r, .01) for k in range(n)] for y, r in prof]
        for i in range(len(prof) - 1):
            (y0, r0), (y1, r1) = prof[i], prof[i + 1]; g = (np.cross(v, u) @ d); f = [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)]; f = f if g < 0 else [q[::-1] for q in f]
            s.buf(m if not isinstance(m, (list, tuple)) else m[i]).add(np.array(R[i] + R[i + 1]), f, np.clip(np.array([rgb(cols[i])] * n + [rgb(cols[i + 1])] * n), 0, 1), w)
        for i, q in ((0, -1), (-1, 1)):
            if prof[i][1] > .02: s.buf(m if not isinstance(m, (list, tuple)) else m[min(i, len(m) - 1)]).add(np.array(R[i] + [c + d * prof[i][0]]), [(k, (k + 1) % n, n) for k in range(n)], rgb(cols[i]), w, out=("dir", d * q))
    add("dish", dish)
    # ---------------------------------------------------------------------------------------------- luck, tea and food
    def a_koban(s, col="ffd24a", z=1.0):
        """the oval gold coin a lucky cat holds, hung at the chest"""
        _, ax, P, Dn, R = s.ring_at(.36, 40, .05); w = s.rigid(P[0]); d = unit(Dn[0] + A(0, .12, 0)); b = P[0] + Dn[0] * .42 - ax * 1.05 * z; up = unit(ax - d * (ax @ d)); r = np.cross(up, d)
        s.gem("Metal", b, d, .72 * z, 1.12 * z, rgb(col) * .86, w, .14, 14, up=up); s.gem("Metal", b + d * .06, d, .60 * z, .98 * z, np.clip(rgb(col) * 1.05, 0, 1), w, .16, 14, up=up)
        for y, L in ((.42, .26), (.16, .34), (-.36, .30)): s.pipe("Acc", [b + d * .19 + (up * y - r * L) * z, b + d * .21 + up * y * z, b + d * .19 + (up * y + r * L) * z], [.05 * z] * 3, [rgb("a86a1c")] * 3, w, 4)
        s.pipe("Acc", [b + d * .20 + up * .5 * z, b + d * .20 - up * .5 * z], [.045 * z] * 2, [rgb("a86a1c")] * 2, w, 4)
    add("a_koban", a_koban)
    def a_bellcollar(s, col="d8342a", bell="ffd24a", z=1.0, bib=None):
        """a broad red collar with a big round bell (and a bib)"""
        _, ax, P, Dn, R = s.ring_at(.30, 40, .07); s.tube("Acc", P, .24, rgb(col), "neck", 6, closed=True)
        w = s.rigid(P[0]); b = P[0] + Dn[0] * .42 - ax * .42; s.lump("Metal", b, .46 * z, rgb(bell), w, None, 10, 7); s.tube("Metal", [b + A(math.cos(a), 0, math.sin(a)) * .47 * z for a in (TAU * i / 12 for i in range(12))], .05 * z, rgb(bell) * .8, w, 4, closed=True); s.lump("Acc", b + A(0, -.20, -.36) * z, .10 * z, rgb("5a3418"), w, None, 6, 4)
        if bib: s.a_bibcloth(bib)
    add("a_bellcollar", a_bellcollar)
    def a_teabowl(s, cup="6a4a3a", glaze="d8c8a8", tea="8fd05a", foam="d8f4a8", z=1.0):
        """a bowl of whisked matcha balanced on the head, the bamboo whisk standing in it"""
        h = s.c.hs * z; q = s.headtop(0, -.15)[0] + A(0, -.05, 0) * h
        s.dish("Acc", q, A(0, 1, 0), [(k * h, r * h) for k, r in ((0, .55), (.16, .62), (.40, 1.10), (.82, 1.36), (1.10, 1.40), (1.14, 1.30), (.92, 1.22))], [cup, cup, cup, glaze, glaze, glaze, cup], HD); s.dish("Glow", q + A(0, .92, 0) * h, A(0, 1, 0), [(0, 1.20 * h), (.03 * h, 1.10 * h)], [tea, tea], HD)
        for x, y, r in ((-.45, -.35, .30), (.1, -.62, .24), (-.25, .35, .22), (-.72, .1, .17), (.35, -.25, .16)): s.lump("Acc", q + A(x, .95, y) * h, (r * h, .06 * h, r * h), rgb(foam), HD, None, 8, 4)
        b = q + A(.45, .80, .25) * h; d = unit(A(.42, 1, .2)); s.pipe("Acc", [b, b + d * .7 * h, b + d * .86 * h], [.34 * h, .22 * h, .20 * h], [rgb("f0dca0"), rgb("d8b870"), rgb("7a4a3a")], HD, 8); s.pipe("Acc", [b + d * .86 * h, b + d * 1.7 * h], [.19 * h, .18 * h], [rgb("e0c070"), rgb("e8cc88")], HD, 7)
        for i, (x, y) in enumerate(((-.5, 1.7), (-.1, 2.2), (-.45, 2.7))): s.lump("Acc", q + A(x, y, 0) * h, (.20 - .04 * i) * h, rgb("ffffff"), HD, None, 6, 4)
    add("a_teabowl", a_teabowl)
    def a_leafpair(s, col="4f9a3a", tip="b8e06a", z=1.0, side=1):
        """two young tea leaves by the ear"""
        h = s.c.hs * z; q = s.headtop(side * 1.55, -.55)[0]
        for a, L in ((.2, 1.35), (1.1, 1.15), (-.5, .85)): s.leaf("Acc", q - A(0, .1, 0), A(side * math.sin(a), math.cos(a), -.15), A(0, 0, -1), L * h, .36 * h, rgb(col), HD, .14, rgb(tip))
    add("a_leafpair", a_leafpair)
    def a_mochihat(s, cols=("fffaf4", "ffd4e0"), fruit="ff9a2a", leaf="4f9a3a", z=1.0):
        """a new-year mochi: two soft rice cakes on each other with a little orange on top"""
        h = s.c.hs * z; q = s.headtop(0, -.15)[0]
        s.dish("Acc", q - A(0, .12, 0) * h, A(0, 1, 0), [(y * h, r * h) for y, r in ((-.1, 1.05), (.10, 1.40), (.45, 1.52), (.82, 1.36), (1.04, .90), (1.08, 0))], [cols[0]] * 6, HD, 14); s.dish("Acc", q + A(0, .90, 0) * h, A(0, 1, 0), [(y * h, r * h) for y, r in ((-.05, .75), (.12, 1.06), (.42, 1.16), (.72, 1.0), (.90, .60), (.93, 0))], [cols[1]] * 6, HD, 14)
        b = q + A(0, 2.10, 0) * h; s.lump("Acc", b, (.50 * h, .42 * h, .50 * h), rgb(fruit), HD, None, 10, 7); s.lump("Acc", b + A(0, .42, 0) * h, (.09 * h, .07 * h, .09 * h), rgb("5a7a2a"), HD, None, 6, 4)
        for x in (1, -1): s.leaf("Acc", b + A(0, .40, 0) * h, A(x, .35, -.2), A(0, 1, 0), .72 * h, .22 * h, rgb(leaf), HD, .1, rgb("8fd05a"))
    add("a_mochihat", a_mochihat)
    def a_dango(s, side=-1, z=1.0):
        """a skewer of three-coloured dumplings tucked behind the ear"""
        h = s.c.hs * z; q = s.on("head", s.c.H + A(side * 9, 6.0, -.5) * h, -A(side * 9, 6.0, -.5)); d = unit(A(side * .75, .75, -.35)); b = q[0] - d * .9 * h + q[1] * .28 * h; s.pipe("Acc", [b - d * .9 * h, b + d * 3.3 * h], [.07 * h] * 2, [rgb("d8b070")] * 2, HD, 5)
        for i, c in enumerate(("9ad06a", "fffaf0", "ff9ab8")): s.lump("Acc", b + d * (.75 + .86 * i) * h, .47 * h, rgb(c), HD, None, 9, 6)
    add("a_dango", a_dango)
    def a_ramenbowl(s, bowl="d8342a", rim="fff4e0", broth="e8a04a", z=1.0, u=.44):
        """a steaming bowl of ramen on the back: noodles, egg, fish cake with its pink swirl, seaweed, spring onion and chopsticks"""
        p = s.spine(u)[0]; w = s.rigid(p); q = p - A(0, .35, 0) * z; up = A(0, 1, 0)
        s.dish("Acc", q, up, [(y * z, r * z) for y, r in ((0, 1.0), (.20, 1.05), (.55, 1.72), (1.15, 2.20), (1.62, 2.36), (1.70, 2.26), (1.42, 2.10))], [bowl, bowl, bowl, bowl, rim, rim, rim], w, 14); s.dish("Acc", q + A(0, 1.42, 0) * z, up, [(0, 2.12 * z), (.02, 2.0 * z)], [broth, broth], w, 14)
        for i in range(12): a = TAU * i / 12; e = A(math.cos(a), 0, math.sin(a)); s.gem("Acc", q + (e * 1.98 + A(0, .86, 0)) * z, e + A(0, -.5, 0), .16 * z, .16 * z, rgb(GOLD), w, .25, 4)
        t = q + A(0, 1.50, 0) * z
        for k, (x, y, r, tw) in enumerate(((-.5, .3, .95, 0), (-.35, .15, .70, 1), (-.6, .45, .46, 2), (.55, .75, .60, .5), (.45, .7, .34, 1.5))): s.pipe("Acc", [t + A(x + math.cos(a) * r, .10 + .07 * math.sin(a * 3 + tw) + .05 * k, y + math.sin(a) * r * .8) * z for a in (TAU * i / 13 for i in range(14))], [.105 * z] * 14, [rgb("ffe08a" if k % 2 else "f8cc60")] * 14, w, 5)
        for x, y in ((.95, -.65), (.30, -1.15)): e = t + A(x, .16, y) * z; s.lump("Acc", e, (.50 * z, .26 * z, .40 * z), rgb("fffaf0"), w, None, 9, 5); s.lump("Glow", e + A(0, .17, 0) * z, (.27 * z, .14 * z, .24 * z), rgb("ff9a2a"), w, None, 8, 4)
        n = t + A(-.95, .22, -.75) * z; d = unit(A(-.25, 1, -.35)); s.gem("Acc", n, d, .52 * z, .52 * z, rgb("fffaf4"), w, .16, 12); U, V, d = basis(d); s.pipe("Acc", [n + d * .10 * z + (U * math.cos(a) + V * math.sin(a)) * (.05 + .045 * a) * z for a in (i * .75 for i in range(11))], [.05 * z] * 11, [rgb("ff6a9a")] * 11, w, 4)
        for x, tilt in ((1.35, .15), (1.62, .35)): s.box("Acc", t + A(x, .62, .55 + tilt) * z, A(.05, 0, .02) * z, A(.10, .72, 0) * z, A(0, 0, .46) * z, rgb("1f3a2c"), w)
        for i in range(7): a = i * 2.3; s.dish("Acc", t + A(.2 + math.cos(a) * .9, .24, .1 + math.sin(a) * .85) * z, up, [(0, .12 * z), (.07 * z, .12 * z), (.07 * z, .05 * z)], ["5fc04a", "8fe06a", "d8f8b0"], w, 6)
        for k in (0, .32): s.pipe("Acc", [t + A(-.6 + k, .15, .9) * z, t + A(-2.5 + k * .4, 2.3, 1.5) * z], [.075 * z, .11 * z], [rgb("b8342a"), rgb("8a2420")], w, 5)
        for i, (x, y, g, r) in enumerate(((-.2, 1.1, 0, .30), (.35, 1.65, .1, .26), (-.1, 2.2, .2, .20))): s.lump("Acc", t + A(x, y, g) * z, r * z, rgb("ffffff"), w, None, 6, 4)
    add("a_ramenbowl", a_ramenbowl)
    # ---------------------------------------------------------------------------------------------- lanterns
    def chochin(s, c, r, col, w, up=(0, 1, 0), cap="2a1c24", tassel=None, H=1.25, m="Glow", band=None, n=9):
        """a paper lantern: ribbed glowing paper between two black rings"""
        c = np.array(c, float); up = unit(up); C = rgb(col); prof, cc = [], []
        for i in range(9): t = i / 8 * 2 - 1; k = math.sqrt(max(0, 1 - (t * .86) ** 2)); prof.append((t * H * r, (k * (1.0 if i % 2 == 0 else .90)) * r)); cc.append(rgb_hex(np.clip(C * (1.12 if i % 2 == 0 else .82), 0, 1)))
        s.dish(m, c, up, prof, cc, w, n); s.dish("Acc", c + up * H * r, up, [(-.02 * r, .56 * r), (.16 * r, .56 * r), (.16 * r, .3 * r)], [cap] * 3, w, n); s.dish("Acc", c - up * (H + .14) * r, up, [(0, .3 * r), (0.01, .52 * r), (.16 * r, .52 * r)], [cap] * 3, w, n)
        if band: s.tube("Acc", [c + (u_ * math.cos(a) + v_ * math.sin(a)) * r * 1.03 for u_, v_, _ in (basis(up),) for a in (TAU * i / 12 for i in range(12))], .07 * r, rgb(band), w, 4, closed=True)
        if tassel: s.pipe("Acc", [c - up * (H + .12) * r, c - up * (H + .45) * r, c - up * (H + 1.05) * r], [.06 * r, .15 * r, .20 * r], [rgb(tassel)] * 3, w, 6)
    add("chochin", chochin)
    def a_lanterntail(s, col="ff4a3a", z=1.0):
        """a paper lantern swinging from the tip of the tail"""
        P = s.c.tailpts; d = unit(P[-1] - P[-3]); e = P[-1] + d * .1; k = e + unit(d + A(0, .4, .7)) * .6 * z; s.pipe("Acc", [e - d * .3, (e + k) / 2 + d * .15 * z, k], [.11 * z] * 3, [rgb("2a1c24")] * 3, T5, 5); s.chochin(k - A(0, 1.55, 0) * z, .95 * z, col, T5, tassel=GOLD)
    add("a_lanterntail", a_lanterntail)
    def a_lanternhat(s, cap="2a1c24", col="ffb04a", z=1.0):
        """the black lid and handle of a lantern for a hat, with a small flame above it"""
        h = s.c.hs * z; q = s.headtop(0, -.2)[0] - A(0, .15, 0) * h; s.dish("Acc", q, A(0, 1, 0), [(y * h, r * h) for y, r in ((0, 1.25), (.30, 1.25), (.36, 1.0), (.62, .92), (.66, .5))], [cap, cap, GOLD, cap, cap], HD, 12)
        for sx in (1, -1): s.pipe("Metal", [q + A(sx * 1.15, .3, 0) * h, q + A(sx * 1.05, 1.2, 0) * h, q + A(sx * .55, 1.95, 0) * h, q + A(0, 2.15, 0) * h], [.075 * h] * 4, [rgb(GOLD)] * 4, HD, 5)
        s.wisp("Glow", q + A(0, .98, 0) * h, .30 * h, col, "fff8d0", HD, (.1, 0, 0))
    add("a_lanternhat", a_lanternhat)
    def a_lanternorbit(s, cols=("ff5a4a", "ffb04a", "ff8ab8"), n=4, r=6.4, z=.62, y=1.0):
        """small lanterns drifting round the cat"""
        c = s.c; q = A(0, c.hy + y, .2); s.extra["Orbit"] = (q, q + A(0, 1, 0), "Root")
        for i in range(n): a = TAU * i / n + .5; s.chochin(q + A(math.cos(a) * r * .82, .8 * math.sin(a * 2), math.sin(a) * r * 1.12), z, cols[i % len(cols)], {"Orbit": 1}, tassel=GOLD, n=7)
    add("a_lanternorbit", a_lanternorbit)
    # ---------------------------------------------------------------------------------------------- koi
    def a_barbels(s, col="ffd86a", tip="fff4d0", z=1.0, L=2.2):
        """the two long whiskers of a carp or a dragon, waving beside the mouth"""
        h = s.c.hs
        for sx in (1, -1):
            b = s.on("head", s.c.H + A(sx * .95, -.95, -12) * h, (0, 0, 1))[0]; T = [i / 9 for i in range(10)]; s.pipe("Acc", [b + A(sx * (.2 + L * t), -.5 * t + .55 * math.sin(t * 6.5) * t, -.45 * math.sin(PI * t) + .5 * t) * h for t in T], [(.15 * (1 - t) + .02) * h * z for t in T], [mix(col, tip, t) for t in T], HD, 5)
    add("a_barbels", a_barbels)
    def a_koifins(s, col="ff6a2a", col2="fff4e8", z=1.0):
        """flowing fins: a sail on the back, a pair at the shoulders and hips, and a great veil of a tail"""
        s.a_dorsalsail(col, col2, z * 1.15, 7, (.10, .80)); C, C2 = rgb(col), rgb(col2)
        for sx in (1, -1):
            for u, y, L in ((.12, .52, 3.4), (.88, .50, 2.6)):
                h = s.flank(u, y, sx); w = s.rigid(h[0]); rays = []
                for i in range(5): t = i / 4; d = unit(A(sx * (.95 - .25 * t), .35 - .95 * t, .55 + .55 * t)); rays.append([h[0] - h[1] * .1 + d * L * z * k + A(0, -.35 * k * k, .5 * k * k) * z for k in (0, .4, .75, 1)])
                s.webbed("Acc", rays, C, C2, [w] * 5, .10 * z, .22, .94)
        P = s.c.tailpts; d = unit(P[-1] - P[-3]); b = P[-1] - d * .35; rays = []
        for i in range(9): a = -1.05 + 2.1 * i / 8; f = unit(d * math.cos(a) + np.cross(A(1, 0, 0), d) * math.sin(a)); L = (3.6 + 1.2 * abs(a)) * z; rays.append([b + f * L * k + A(.35 * math.sin(k * 4 + i), 0, 0) * k for k in (0, .4, .75, 1)])
        s.webbed("Acc", rays, C, C2, [T5] * 9, .11 * z, .20, .95)
    add("a_koifins", a_koifins)
    def a_lilypad(s, z=1.0, flower="ff9ac8"):
        """a water-lily pad for a hat, with a pink lotus"""
        h = s.c.hs * z; q = s.headtop(0, -.2)[0] + A(0, .02, 0) * h; n = 14; O = [q + A(math.sin(a) * 1.62, .10 * math.cos(3 * a) + .10, math.cos(a) * 1.62) * h for a in (.28 + (TAU - .56) * i / n for i in range(n + 1))]
        for k in (1, -1): s.buf("Acc").add(np.array([q + A(0, .02 + .03 * k, 0) * h] + [o + A(0, .03 * k, 0) * h for o in O]), [(0, i + 1, i + 2) for i in range(n)], np.array([rgb("2f8a4a")] + [rgb("6fc85a")] * (n + 1)) * (1 if k > 0 else .8), HD, out=("dir", A(0, k, 0)))
        s.a_lotus(q + A(.55, .10, -.55) * h, .62 * h, flower)
    def a_lotus(s, p, r, col="ff9ac8", w=HD, core="ffe06a", up=(0, 1, -.15)):
        u, v, d = basis(up)
        for k, (n, op, L) in enumerate(((7, 1.15, 1.5), (6, .72, 1.45), (4, .32, 1.2))):
            for i in range(n): a = TAU * (i + .5 * k) / n; e = u * math.cos(a) + v * math.sin(a); s.leaf("Acc", p, e * math.sin(op) + d * math.cos(op), d - e * .5, L * r, .36 * r, np.clip(rgb(col) * .45 + .55, 0, 1), w, .16, rgb(col))
        s.lump("Glow", p + d * .35 * r, .26 * r, rgb(core), w, None, 6, 4)
    add("a_lotus", a_lotus); add("a_lilypad", a_lilypad)
    # ---------------------------------------------------------------------------------------------- neon city
    def a_neonsign(s, c1="ff4ab8", c2="3fe8ff", c3="fff05a", z=1.0, u=.42):
        """a little neon sign carried on the back: a cat's face in a ring of light on a dark board"""
        p = s.spine(u)[0]; w = s.rigid(p); o = p + A(0, 3.0, 0) * z; R = 1.75 * z
        for sx in (1, -1): s.pipe("Acc", [p + A(sx * .75, -.2, 0) * z, p + A(sx * .75, 1.6, 0) * z], [.16 * z] * 2, [rgb("3a3448")] * 2, w, 6)
        s.plate("Acc", o, A(0, 0, -1), R * 1.04, "241c38", w, .30 * z, "3a2f58", 16)
        for f in (-1, 1):
            at = lambda x, y: o + A(x * f * -1, y, 0) * z + A(0, 0, f * .26 * z); ln = lambda P, c, r=.095: s.pipe("Glow", [at(*q) for q in P], [r * z] * len(P), [rgb(c)] * len(P), w, 5)
            ln([(math.cos(a) * 1.68, math.sin(a) * 1.68) for a in (TAU * i / 18 for i in range(19))], c1, .12)
            ln([(-1.0, .15), (-1.02, 1.05), (-.45, .62), (0, .68), (.45, .62), (1.02, 1.05), (1.0, .15), (.82, -.45), (.35, -.80), (-.35, -.80), (-.82, -.45), (-1.0, .15)], c2)
            for sx in (1, -1): ln([(sx * .62, .05), (sx * .42, .22), (sx * .22, .05)], c3, .085); ln([(sx * .02, -.28), (sx * .16, -.42), (sx * .34, -.30)], c1, .07); ln([(sx * .70, -.18), (sx * 1.36, -.06)], c2, .05)
    add("a_neonsign", a_neonsign)
    def a_neontubes(s, c1="ff4ab8", c2="3fe8ff", z=1.0):
        """tubes of light along the back, down the shoulders and round tail and paws"""
        for sx in (1, -1):
            P = [s.on("body", s.spine(u)[0] + A(sx * (.75 + .25 * math.sin(u * 9)), 12, 0), (0, -1, 0)) for u in (i / 8 for i in range(9))]
            for i in range(8): s.pipe("Glow", [P[i][0] + P[i][1] * .10, P[i + 1][0] + P[i + 1][1] * .10], [.13 * z] * 2, [rgb(c1 if sx > 0 else c2)] * 2, [s.rigid((P[i][0] + P[i + 1][0]) / 2)], 5)
        T, R = s.c.tailpts, s.c.tailrad; m = len(T)
        for j, t in enumerate((.30, .48, .66, .84)): i = int(m * t); d = unit(T[i + 1] - T[i - 1]); u, v, _ = basis(d); r = R[i] * 1.12 + .06; s.tube("Glow", [T[i] + (u * math.cos(a) + v * math.sin(a)) * r for a in (TAU * k / 12 for k in range(12))], .12 * z, rgb(c1 if j % 2 else c2), s.rigid(T[i] + u * r * .8), 5, closed=True)
        s.a_anklets(col=c2, mat="Glow", h=.24, y=1.5)
    add("a_neontubes", a_neontubes)
    def a_visor(s, c1="3fe8ff", c2="ff4ab8", z=1.0):
        """a glowing visor pushed up on the forehead"""
        h = s.c.hs; row = lambda y: [s.on("head", s.c.H + A(math.sin(a) * 9, y, -math.cos(a) * 9) * h, -A(math.sin(a), 0, -math.cos(a))) for a in (-1.15 + 2.3 * i / 8 for i in range(9))]; lo, hi = row(1.18), row(1.95)
        for i in range(8): V = np.array([lo[i][0] + lo[i][1] * .30 * h, lo[i + 1][0] + lo[i + 1][1] * .30 * h, hi[i + 1][0] + hi[i + 1][1] * .34 * h, hi[i][0] + hi[i][1] * .34 * h]); s.buf("Glow").add(V, [(0, 1, 2, 3)], np.array([rgb(c1), rgb(c1), rgb(c2), rgb(c2)]), HD, out=("dir", lo[i][1]))
        for r, g in ((lo, .30), (hi, .34)): s.pipe("Acc", [q[0] + q[1] * g * h for q in r], [.11 * h] * 9, [rgb("2a2440")] * 9, HD, 5)
        for q in (0, 8): s.pipe("Acc", [lo[q][0] + lo[q][1] * .28 * h, hi[q][0] + hi[q][1] * .32 * h], [.16 * h] * 2, [rgb("2a2440")] * 2, HD, 5)
    add("a_visor", a_visor)
    # ---------------------------------------------------------------------------------------------- anime
    def a_animehair(s, col="ff8ac8", col2="ffd0ec", tie="4fc8ff", z=1.0, tails=True, star="ffe45a"):
        """a big pointed fringe, a cowlick and two long side tails with ribbons"""
        h = s.c.hs; C, C2 = rgb(col), rgb(col2)
        def lock(b, P, r, K=None): n = len(P); s.pipe("Acc", [b + A(*p) * h for p in P], [r * h * (1 - (i / (n - 1)) ** 1.6 * .97) for i in range(n)], [C * (1 - i / (n - 1)) + (K if K is not None else C2) * (i / (n - 1)) for i in range(n)], HD, 6)
        top = s.headtop(0, .1)[0]; s.lump("Acc", top + A(0, -.42, .35) * h, (1.95 * h, .85 * h, 1.75 * h), C, HD, None, 12, 7)
        for x, L, dx in ((-1.45, 1.75, -.30), (-.90, 1.25, .12), (-.32, 1.42, -.12), (.28, 1.15, .20), (.88, 1.38, .05), (1.45, 1.80, .30)): q = s.headtop(x * .8, -.95)[0]; lock(q, [(0, .12, .35), (dx * .2, .10, -.40), (dx * .6, -.35 * L, -.86), (dx, -.72 * L, -.92)], .44)
        lock(top, [(0, .2, 0), (.25, .95, -.1), (.85, 1.25, -.15), (1.05, .9, -.2)], .24)
        for x, y, L in ((-1.3, .6, 1.5), (-.45, 0, 1.9), (.45, 0, 1.9), (1.3, .6, 1.5)): lock(s.on('head', s.c.H + A(x, 1.25 - y * .6, 12) * h, (0, 0, -1))[0], [(0, .5, -.35), (0, .1, .30), (x * .10, -.7 * L * .6, .45), (x * .15, -1.05 * L, .35)], .62)
        if tails:
            for sx in (1, -1):
                q = s.on("head", s.c.H + A(sx * 9, 3.2, 2.2) * h, -A(sx * 9, 3.2, 2.2))[0]; lock(q, [(0, 0, 0), (sx * .95, .55, .35), (sx * 1.75, -.35, .75), (sx * 1.85, -1.9, .95), (sx * 1.35, -3.3, 1.0)], 1.0 * z); b = q + A(sx * .35, .22, .1) * h; s.lump("Acc", b, .40 * h, rgb(tie), HD, None, 8, 5)
                for a in (.9, -.5): s.leaf("Acc", b, A(sx * math.cos(a), math.sin(a) + .3, -.5), A(0, 0, -1), 1.15 * h, .42 * h, rgb(tie), HD, .10, np.clip(rgb(tie) * 1.2 + .1, 0, 1))
        q = s.on("head", s.c.H + A(6, 5.4, -7) * h, -A(6, 5.4, -7)); s.star3(q[0] + q[1] * .55 * h, q[1], .62 * h, rgb(star), HD, True)
    add("a_animehair", a_animehair)
    def a_sailor(s, col="3a5ad8", line="ffffff", bow="ff4a6a", z=1.0):
        """a sailor collar with white lines and a big ribbon"""
        n = 20; _, ax, P, Dn, R = s.ring_at(.12, n, .10); C = rgb(col)
        for r, (g, y, c) in enumerate(((1.75, .95, C), (1.42, .70, rgb(line)), (1.24, .58, C))):
            for i in range(n):
                k = lambda i: g * (1.0 + .28 * abs(math.cos(TAU * i / n * 2)) ** 2) * z; j = (i + 1) % n; f = lambda q: P[q] + Dn[q] * k(q) * .72 - ax * y * k(q) * .75 + Dn[q] * (.02 * r + .03); V = np.array([P[i] + Dn[i] * (.04 + .02 * r), P[j] + Dn[j] * (.04 + .02 * r), f(j), f(i)]); w = s.rigid(P[i])
                s.buf("Acc").add(V, [(0, 1, 2, 3)], c, w, out=("dir", Dn[i] + ax * .6))
                if r == 0: s.buf("Acc").add(V - ax * .05, [(0, 1, 2, 3)], C * .7, w, out=("dir", -Dn[i] - ax * .6))
        w = s.rigid(P[0]); b = P[0] + Dn[0] * .75 - ax * .75
        for sx in (1, -1): s.leaf("Acc", b, A(sx, .28, -.25), Dn[0], 1.55 * z, .62 * z, rgb(bow), w, .14, np.clip(rgb(bow) * 1.2, 0, 1)); s.leaf("Acc", b, A(sx * .45, -1, -.15), Dn[0], 1.5 * z, .36 * z, rgb(bow) * .9, w, .08, rgb(bow))
        s.lump("Acc", b + Dn[0] * .16, .32 * z, rgb(bow) * 1.05, w, None, 8, 5)
    add("a_sailor", a_sailor)
    # ---------------------------------------------------------------------------------------------- folklore
    def a_onihorns(s, col="ffe9b8", ring="f2c14e", z=1.0, n=2):
        h = s.c.hs * z
        for x in ((-.78, .78) if n == 2 else (0,)):
            q = s.headtop(x, -.75)[0] - A(0, .15, 0) * h; f = lambda t: q + A(x * .55 * t, 2.1 * t, -.25 * math.sin(PI * t)) * h; s.pipe("Acc", [f(t) for t in (0, .25, .5, .75, 1)], [(.46 - .44 * t ** 1.1) * h for t in (0, .25, .5, .75, 1)], [mix("c89a5a", col, min(1, t * 2)) for t in (0, .25, .5, .75, 1)], HD, 8)
            for t in (.12, .34): s.pipe("Metal", [f(t - .04), f(t + .04)], [(.52 - .44 * t) * h] * 2, [rgb(ring)] * 2, HD, 8)
    add("a_onihorns", a_onihorns)
    def a_kanabo(s, col="4a4458", stud="f2c14e", z=1.0):
        """an ogre's iron club, carried across the back"""
        p = s.spine(.42)[0]; w = s.rigid(p); d = unit(A(.92, .42, .30)); b = p + A(0, 1.05, 0) * z - d * 2.6 * z; s.pipe("Acc", [b, b + d * 1.5 * z, b + d * 1.7 * z, b + d * 4.9 * z, b + d * 5.15 * z], [.22 * z, .24 * z, .46 * z, .80 * z, .55 * z], [rgb("8a3a2a"), rgb("8a3a2a"), rgb(col), rgb(col), rgb(col) * 1.1], w, 8); s.lump("Metal", b, .34 * z, rgb(stud), w, None, 7, 5); u, v, d = basis(d)
        for i in range(4):
            for k in range(5): a = TAU * (k + .5 * (i % 2)) / 5; r = .52 + .09 * i; e = u * math.cos(a) + v * math.sin(a); s.gem("Metal", b + (d * (2.2 + .80 * i) + e * r) * z, e, .17 * z, .17 * z, rgb(stud), w, 1.1, 4)
        s.a_strap(w, z)
    def a_strap(s, w, z=1.0, col="d8342a"):
        q, ax, P, Dn, R = s.ring_at(-.10, 24, .05); s.tube("Acc", P, .17 * z, rgb(col), "body", 5, closed=True)
    add("a_strap", a_strap); add("a_kanabo", a_kanabo)
    def a_tigerwrap(s, col="ffc42a", stripe="2a1c20", z=1.0):
        """an ogre's tiger-skin wrap round the hips"""
        c = s.c; n = 18; rows = []
        for u in (.62, .80, .96):
            z0 = c.zf + u * (c.zb - c.zf); q0 = A(0, c.hy - .1, z0); rows.append([(lambda h: h[0] + h[1] * .16)(s.on("body", q0 + A(math.sin(a), math.cos(a), 0) * 9, -A(math.sin(a), math.cos(a), 0))) for a in (-1.75 + 3.5 * i / (n - 1) for i in range(n))])
        for r in range(2):
            for i in range(n - 1):
                V = np.array([rows[r][i], rows[r][i + 1], rows[r + 1][i + 1], rows[r + 1][i]]); m = V.mean(0); w = s.rigid(m); k = rgb(stripe if (i + r * 2) % 4 == 0 else col); s.buf("Acc").add(V, [(0, 1, 2, 3)], k, w, out=("from", A(0, c.hy - .1, m[2])))
        for R_ in (rows[0], rows[2]): s.pipe("Acc", R_, [.15 * z] * n, [rgb("fff0d0")] * n, [s.rigid(p) for p in R_[:-1]], 5)
    add("a_tigerwrap", a_tigerwrap)
    def a_extratails(s, n=1, col="2a2434", tip="8a5aff", spread=1.0, z=1.0, glow=False, bands=None, L=1.0):
        """more tails fanned out beside the real one; each hangs on the same bones, so all of them swing together"""
        T = np.array(s.c.tailpts); R = np.array(s.c.tailrad); m = len(T); idx = [int(round(x)) for x in np.linspace(int(m * .10), m - 1, 9)]; root = T[idx[0]]; nm = ["Tail1", "Tail1", "Tail2", "Tail2", "Tail3", "Tail4", "Tail4", "Tail5"]
        for k in range(n):
            j = k // 2 + 1; sx = 1 if k % 2 == 0 else -1; yaw = sx * j * .40 * spread; pit = -.10 * j * spread; cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pit), math.sin(pit); P = []
            for i in idx: d = (T[i] - root) * L * (1 - .05 * j); d = A(d[0], d[1] * cp - d[2] * sp, d[1] * sp + d[2] * cp); P.append(root + A(d[0] * cy + d[2] * sy, d[1], -d[0] * sy + d[2] * cy) + A(sx * .10 * j, 0, 0))
            q = np.linspace(0, 1, 9); r = [max(.02, R[i] * z * (.95 if t < .8 else .95 * (1 - ((t - .8) / .2) ** 1.5 * .97))) for i, t in zip(idx, q)]; cc = [mix(col, tip, min(1, max(0, (t - .55) / .25))) if not bands or int(t * 8) % 2 == 0 or t > .8 else rgb(bands) for t in q]; s.pipe("Acc", P, r, cc, [Rigid({b: 1}) for b in nm], 7)
            if glow: s.wisp("Glow", P[-1] + unit(P[-1] - P[-2]) * .35, .40 * z, tip if glow is True else glow, "ffffff", T5)
    add("a_extratails", a_extratails)
    def a_kappadish(s, col="e8c86a", water="6ad8f0", hair="2f6a4a", z=1.0):
        """a kappa's dish of water on the head, with its fringe of hair round it"""
        h = s.c.hs * z; q = s.headtop(0, -.15)[0]; n = 13
        for i in range(n): a = TAU * i / n; e = A(math.sin(a), 0, math.cos(a)); s.leaf("Acc", q + e * .95 * h + A(0, .12, 0) * h, e - A(0, .62, 0), A(0, 1, 0) + e * .6, (1.35 if i % 2 else 1.05) * h, .36 * h, rgb(hair), HD, .16, mix(hair, "8fd89a", .45))
        s.dish("Acc", q, A(0, 1, 0), [(y * h, r * h) for y, r in ((0, .85), (.18, 1.12), (.36, 1.22), (.38, 1.10), (.26, 1.0))], [col, col, "fff0b0", col, col], HD, 14); s.dish("Glow", q + A(0, .28, 0) * h, A(0, 1, 0), [(0, 1.04 * h), (.02 * h, .9 * h)], [water, "c8f8ff"], HD, 14); s.lump("Glow", q + A(.3, .34, -.35) * h, (.22 * h, .06 * h, .22 * h), rgb("ffffff"), HD, None, 7, 4)
    add("a_kappadish", a_kappadish)
    def a_shimenawa(s, col="f0dca8", z=1.0, bell=True):
        """a sacred rope: two twisted strands of straw, white paper zigzags and a golden bell"""
        N = 40; _, ax, P, Dn, R = s.ring_at(.26, N, .12)
        for k in (0, PI): s.pipe("Acc", [P[i % N] + (Dn[i % N] * math.cos(i * .95 + k) + ax * math.sin(i * .95 + k)) * .20 * z for i in range(N + 1)], [.23 * z] * (N + 1), [rgb(col) * (1 if k else .86)] * (N + 1), [s.rigid(P[i]) for i in range(N)], 5)
        for i in (5, 11, N - 5, N - 11):
            w = s.rigid(P[i]); p = P[i] + Dn[i] * .42 - ax * .28; t = unit(np.cross(ax, Dn[i]))
            for j in range(3): o = p - ax * .50 * j * z + t * (.22 if j % 2 else -.10) * z; s.box("Acc", o - ax * .25 * z, t * .25 * z, ax * .30 * z, Dn[i] * .03, rgb("ffffff"), w)
        if bell: w = s.rigid(P[0]); b = P[0] + Dn[0] * .50 - ax * .55; s.lump("Metal", b, .55 * z, rgb(GOLD), w, None, 10, 7); s.lump("Acc", b + A(0, -.24, -.42) * z, .12 * z, rgb("5a3418"), w, None, 6, 4)
    add("a_shimenawa", a_shimenawa)
    def a_mane2(s, cols=("ffffff", "8fe8ff"), tip="3fb8ff", n=13, L=2.3, z=1.0, back=True):
        """a dragon's flowing mane: curling locks round the neck and down the back"""
        _, ax, P, Dn, R = s.ring_at(.14, n, .0)
        for i in range(n): w = s.rigid(P[i]); C = rgb(cols[i % len(cols)]); d = Dn[i]; k = L * (1.15 if i % 2 else .85) * z; s.pipe("Acc", [P[i], P[i] + d * .40 * k - ax * .10 * k, P[i] + d * .62 * k - ax * .55 * k, P[i] + d * .95 * k - ax * .80 * k], [.62 * z, .80 * z, .52 * z, .02], [C, C, C * .6 + rgb(tip) * .4, rgb(tip)], w, 6)
        if back:
            for i in range(7): h = s.spine(.10 + .84 * i / 6); w = s.rigid(h[0]); C = rgb(cols[i % len(cols)]); k = (2.3 - .14 * i) * z; s.pipe("Acc", [h[0] - A(0, .15, 0), h[0] + A(0, .55, .20) * k, h[0] + A(0, .85, .75) * k, h[0] + A(0, .70, 1.25) * k], [.80 * z, .86 * z, .54 * z, .02], [C, C, C * .6 + rgb(tip) * .4, rgb(tip)], w, 6)
    add("a_mane2", a_mane2)
    def a_dragonpearl(s, col="ffe08a", core="ffffff", cloud=None, z=1.0):
        """the glowing pearl every dragon guards, resting at the chest in a claw of gold"""
        _, ax, P, Dn, R = s.ring_at(.30, 40, .06); w = s.rigid(P[0]); s.tube("Metal", P, .15, rgb(GOLD), "neck", 5, closed=True); b = P[0] + Dn[0] * .62 - ax * .72; s.lump("Glow", b, .66 * z, rgb(col), w, None, 11, 8); s.lump("Glow", b + (Dn[0] * .42 + ax * .28) * z, .22 * z, rgb(core), w, None, 6, 4); u = unit(np.cross(ax, Dn[0]))
        for k in (-1, 0, 1): s.pipe("Metal", [P[0] + u * k * .25, b + (u * k * .55 + ax * .55 + Dn[0] * .1) * z, b + (u * k * .60 + Dn[0] * .42) * z], [.11 * z, .12 * z, .02], [rgb(GOLD)] * 3, w, 5)
    add("a_dragonpearl", a_dragonpearl)
    def a_pawclouds(s, cols=("ffffff", "c8f0ff"), z=1.0):
        """small swirls of cloud round every paw: a dragon walks on the sky"""
        c = s.c; V = s.BV if hasattr(s, "BV") else None
        for z0 in (.02, .92):
            for sx in (1, -1):
                f = s.on("body", (sx * 12, 1.35, c.zf + z0 * (c.zb - c.zf)), (-sx, 0, 0))[0]; f = A(sx * max(.8, abs(f[0]) - .85), 1.3, f[2]); w = s.rigid(f)
                for i in range(6): a = TAU * i / 6; r = .52 if i % 2 else .40; s.lump("Acc", f + A(math.cos(a) * 1.0, .12 * math.sin(a * 2), math.sin(a) * 1.05) * z, r * z, rgb(cols[i % 2]), w, None, 7, 5)
    add("a_pawclouds", a_pawclouds)
    def a_sakura(s, cols=("ff9ac8", "ffc4e0", "ffffff"), n=5, z=1.0, u0=.05, u1=.95):
        """cherry blossoms caught in the fur of back and brow"""
        for i in range(n * 2 + 1): u = u0 + (u1 - u0) * i / (n * 2); x = (0, .95, -.95)[i % 3]; h = s.on("body", s.spine(u)[0] + A(x, 12, 0), (0, -1, 0)); s.flower("Acc", h[0] + h[1] * .10, h[1], (.62 if i % 2 else .46) * z, cols[i % len(cols)], s.rigid(h[0]), 5, "ff5a8a")
    add("a_sakura", a_sakura)
    def a_petalorbit(s, cols=("ff9ac8", "ffc4e0"), n=6, r=6.2, z=.8, y=1.0):
        c = s.c; q = A(0, c.hy + y, .2); s.extra["Orbit"] = (q, q + A(0, 1, 0), "Root")
        for i in range(n): a = TAU * i / n; s.flower("Acc" if i % 2 else "Glow", q + A(math.cos(a) * r * .82, 1.1 * math.sin(a * 2), math.sin(a) * r * 1.12), A(math.cos(a), .5, math.sin(a)), z * (1 if i % 2 else .7), cols[i % len(cols)], {"Orbit": 1}, 5, "ffe06a")
    add("a_petalorbit", a_petalorbit)
    # ---------------------------------------------------------------------------------------------- the thunder beast
    def a_thunderdrums(s, col="fff0c0", rim="3a2c5a", mark="ff8a1c", hoop="ffc42a", n=7, r=5.5, y=1.7):
        """the ring of drums that makes the thunder, standing behind the head; lightning jumps between them"""
        c = s.c; h = c.hs; q = c.H + A(0, y, 2.2) * h; s.pipe("Metal", [q + A(math.sin(a), math.cos(a), 0) * r * h for a in (-1.95 + 3.9 * i / 12 for i in range(13))], [.17 * h] * 13, [rgb(hoop)] * 13, HD, 5)
        for i in range(n):
            a = -1.95 + 3.9 * i / (n - 1); o = q + A(math.sin(a), math.cos(a), 0) * r * h; k = (1.05 if i % 2 == 0 else .82) * h; s.dish("Acc", o, A(0, 0, 1), [(-.42 * k, .80 * k), (-.40 * k, .92 * k), (-.20 * k, 1.02 * k), (.20 * k, 1.02 * k), (.40 * k, .92 * k), (.42 * k, .80 * k)], [col, hoop, rim, rim, hoop, col], HD, 12)
            for g in (-1, 1):
                for j in range(3): b = TAU * j / 3 + i; s.gem("Glow", o + (A(math.cos(b), math.sin(b), 0) * .36 + A(0, 0, g * .44)) * k, A(0, 0, g), .20 * k, .20 * k, rgb(mark), HD, .4, 6)
            if i < n - 1: b = a + 3.9 / (n - 1) / 2; s.bolt(q + A(math.sin(b), math.cos(b), 0) * (r + .35) * h, A(math.sin(b), math.cos(b), 0), A(0, 0, -1), 1.6 * h, .42 * h, rgb("ffb81c"), rgb("fff08a"), HD)
    add("a_thunderdrums", a_thunderdrums)
    def a_bolttail(s, col="ffc21c", col2="fff08a", dark="5a3a2a", z=1.0):
        """the tail ends in a stack of flat lightning steps"""
        P = s.c.tailpts; d = unit(P[-1] - P[-3]); n = A(1, 0, 0); u = np.cross(d, n); o = P[-1] - d * .5; O = [(-.30, 0), (.30, 0), (.55, 1.0), (1.25, .92), (1.55, 2.2), (2.5, 2.05), (2.7, 3.9), (.15, 3.6), (.05, 2.35), (-.65, 2.42), (-.55, 1.15), (-.15, 1.12)]; V = np.array([o + (u * x + d * y) * z for x, y in O]); mid = V.mean(0); cc = np.array([mix(dark, col, min(1, y / 1.1)) if y < 1.1 else mix(col, col2, (y - 1.1) / 2.8) for x, y in O]); F = [(0, 1, 2, 11), (11, 2, 10), (2, 3, 4, 10), (10, 4, 8, 9), (4, 5, 6), (4, 6, 7), (4, 7, 8)]
        for g in (1, -1): s.buf("Glow").add(V + n * g * .20 * z, F, cc, T5, True, out=("dir", n * g))
        N = len(O); s.buf("Glow").add(np.concatenate([V + n * .20 * z, V - n * .20 * z]), [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)], np.concatenate([cc, cc]) * .85, T5, True)
        s.buf("Glow").add(np.concatenate([V + n * .20 * z, V - n * .20 * z]), [(i, (i + 1) % N, N + (i + 1) % N, N + i)[::-1] for i in range(N)], np.concatenate([cc, cc]) * .85, T5, True)
    add("a_bolttail", a_bolttail)
    def a_sparkcheeks(s, col="ff5a3a", core="ffb06a", z=1.0):
        """round glowing cheeks, full of electricity"""
        h = s.c.hs
        for sx in (1, -1): q = s.on("head", s.c.H + A(sx * 5.6, -1.75, -6) * h, -A(sx * 5.6, -1.75, -6)); s.gem("Glow", q[0] - q[1] * .02, q[1], .52 * h * z, .52 * h * z, rgb(col), HD, .12, 12); s.gem("Glow", q[0] + q[1] * .06, q[1], .26 * h * z, .26 * h * z, rgb(core), HD, .12, 8)
    add("a_sparkcheeks", a_sparkcheeks)
    # ---------------------------------------------------------------------------------------------- the kimono
    def shell(s, us, arc, grow, rows=None, n=17, a0=0.0):
        """points lying over the body like cloth: for each u along the back a row from one side over the back to the other"""
        c = s.c; g = []
        for k, u in enumerate(us):
            z0 = c.zf + u * (c.zb - c.zf); q0 = A(0, c.hy - .15, z0); r = []
            ar = arc[k] if np.ndim(arc) else arc
            for i in range(n): a = a0 + ar * (i / (n - 1) * 2 - 1); d = A(math.sin(a), math.cos(a), 0); h = s.cast("body", q0 + d * 10, -d); r.append(np.linalg.norm(h[0] - q0) if h else 2.4)
            r = np.array(r); r = np.minimum(r, np.median(r) * 1.35); r = np.convolve(np.pad(r, 1, "edge"), (.25, .5, .25), "valid"); g.append([q0 + A(math.sin(a), math.cos(a), 0) * (r[i] + (grow[k] if np.ndim(grow) else grow)) for i, a in enumerate(a0 + ar * (j / (n - 1) * 2 - 1) for j in range(n))])
        return np.array(g)
    add("shell", shell)
    def torso(s, w):
        """bone weights without the legs (2026-12-23: the kimono hung on the legs' bones and wrapped itself round her paws): their share goes to the chest or the hips"""
        o = {}
        for b, x in w.items(): b = "Chest" if b.startswith(("UpperArm", "Forearm", "PawF", "Shoulder", "Scap")) else "Hips" if b.startswith(("Thigh", "Shin", "Hock", "PawB")) else b; o[b] = o.get(b, 0) + x
        return Rigid(o)
    add("torso", torso)
    def cloth(s, g, colf, m="Acc", inner=.75, legs=True):
        """a grid of cloth seen from both sides, every patch on the bones below it"""
        c = s.c; NU, NV = g.shape[:2]
        for i in range(NU - 1):
            for j in range(NV - 1):
                V = np.array([g[i, j], g[i, j + 1], g[i + 1, j + 1], g[i + 1, j]]); mid = V.mean(0); o = A(0, c.hy - .15, mid[2]); C = rgb(colf(i, j)); nn, ww = c.weights(V); w = Rigid({a: b for a, b in zip(nn, np.asarray(ww)) if np.max(b) > .02}); w = w if legs else s.torso(w); s.buf(m).add(V, [(0, 1, 2, 3)], C, w, out=("from", o)); d = unit(mid - o); s.buf(m).add(V - d * .05, [(0, 1, 2, 3)], C * inner, w, out=("dir", -d))
    add("cloth", cloth)
    def a_kimono(s, col="3a2a8a", col2="7a3ab8", trim="ff7ab8", under="fff4f8", obi="d8283a", obi2="f2c14e", blossom=("ffb0d4", "ffffff", "ff8ac0"), z=1.0):
        """a kimono: robe over the back with long hanging sides, crossed collar (left over right), wide obi with a big bow, and blossoms on the silk"""
        c = s.c; R_ = lambda p: s.torso(s.rigid(p)); us = (.00, .16, .30, .44, .58, .74, .90, 1.05); ARC = (1.30, 1.36, 1.62, 2.05, 1.90, 1.42, 1.30, 1.22); g = s.shell(us, ARC, [.22, .30, .28, .22, .30, .46, .60, .74]); pal = lambda i, j: rgb_hex(mix(col, col2, min(1, max(0, i / 6 * .75 + .25 * abs(j - 8) / 8)))); NV = g.shape[1]
        s.cloth(g, lambda i, j: trim if j in (0, NV - 2) else pal(i, j), legs=False); rim = [g[i, 0] for i in range(len(us))] + [g[-1, j] for j in range(1, NV)] + [g[i, -1] for i in range(len(us) - 2, -1, -1)]; s.pipe("Acc", rim, [.15 * z] * len(rim), [rgb(under)] * len(rim), [R_(p) for p in rim[:-1]], 5)
        # the collar: three layers, crossing on the chest
        for k, (cc, t, th) in enumerate(((under, .02, .30), (trim, .14, .28), (col, .27, .30))):
            _, ax, P, Dn, R = s.ring_at(t, 32, .10 + .05 * k); s.pipe("Acc", [P[i % 32] for i in range(33)], [th * z] * 33, [rgb(cc)] * 33, [R_(P[i]) for i in range(32)], 6)
        _, ax, P, Dn, R = s.ring_at(.30, 32, .14)
        # the obi and its bow
        o = s.shell((.36, .44, .52, .60, .68), PI, [.34, .42, .44, .42, .34], n=25); s.cloth(o, lambda i, j: obi if i in (1, 2) else obi2 if (i + j) % 2 == 0 else obi, legs=False)
        ring = [o[2, j] + unit(o[2, j] - A(0, c.hy, o[2, j][2])) * .12 for j in range(25)]; s.pipe("Metal", ring, [.17 * z] * 25, [rgb(obi2)] * 25, [R_(p) for p in ring[:-1]], 5)
        top = o[2, 12]; w = R_(top); b = top + A(0, .45, .1) * z
        for sx in (1, -1):
            for y, L, W, cc in ((.55, 3.1, 1.25, obi), (.12, 2.7, 1.0, mix(obi, "ff6a7a", .5))): cc = cc if isinstance(cc, str) else rgb_hex(cc); s.leaf("Acc", b, A(sx, y, .22), A(0, .45, -1), L * z, W * z, rgb(cc) * .82, w, .22, rgb(cc))
            s.leaf("Acc", b + A(0, .1, .2), A(sx * .55, -.10, 1), A(0, 1, .2), 3.0 * z, .72 * z, rgb(obi) * .9, w, .20, rgb(obi2))
        s.lump("Acc", b + A(0, .25, 0) * z, (.72 * z, .62 * z, .62 * z), rgb(obi), w, None, 9, 6); s.lump("Metal", b + A(0, .30, -.50) * z, .30 * z, rgb(obi2), w, None, 7, 5)
        # blossoms painted on the silk, standing a little proud
        for i, (u, a, r) in enumerate(((.10, .75, .62), (.20, -1.05, .74), (.12, 1.45, .50), (.24, .35, .44), (.78, .70, .80), (.88, -.85, .92), (.80, 1.45, .66), (.92, 1.15, .52), (.76, -1.5, .60), (.92, -.20, .56), (.08, -.45, .48), (.97, .35, .66), (.95, -1.50, .54))):
            lim = np.interp(u, us, ARC) * .80; a = min(lim, max(-lim, a)); z0 = c.zf + u * (c.zb - c.zf); q0 = A(0, c.hy - .15, z0); d = A(math.sin(a), math.cos(a), 0); h = s.cast("body", q0 + d * 10, -d); G = np.interp(u, us, [.22, .30, .28, .22, .30, .46, .60, .74]); p = q0 + d * ((min(np.linalg.norm(h[0] - q0), 3.6) if h else 2.4) + G + .05); s.flower("Acc", p, d, r * z, blossom[i % 3], R_(p), 5, "ffd24a")
        # no sleeves (owner 2026-12-24: they sank into her legs): two golden bracelets on each front leg, the wide one with a red gem
        s.a_anklets(col="f2c14e", gem="e0263c", h=.62 * z, y=2.35, front=True, back=False); s.a_anklets(col="ffdf86", h=.24 * z, y=3.2, front=True, back=False)
    add("a_kimono", a_kimono)
    def a_kanzashi(s, cols=("ff6aa8", "ffffff", "ffb0d4"), gold="f2c14e", z=1.0, bun=None):
        """hair ornaments: a cluster of silk flowers by the ear with strings of petals, and two golden pins with beads"""
        h = s.c.hs * z; q = s.on("head", s.c.H + A(6.5, 7.2, -4.0) * s.c.hs, -A(6.5, 7.2, -4.0)); b, n = q[0], q[1]; U, V, n = basis(n)
        for i, (x, y, r) in enumerate(((0, 0, .95), (1.05, .35, .66), (-.70, .85, .62), (.25, -1.0, .58))): s.flower("Acc", b + n * (.28 + .06 * i) * h + (U * x + V * y) * h, n, r * h, cols[i % 3], HD, 6, "ffd24a", None)
        for k in range(3):
            p = b + n * .35 * h + A(.35 + .42 * k, -.75, -.1) * h
            for j in range(5): s.leaf("Acc", p - A(0, .52 * j, 0) * h, A(.12 * (-1) ** j, -1, 0), n, .56 * h, .20 * h, rgb(cols[(j + k) % 3]), HD, .1, np.clip(rgb(cols[(j + k) % 3]) * 1.1 + .05, 0, 1))
            s.lump("Metal", p - A(0, 2.75, 0) * h, .13 * h, rgb(gold), HD, None, 6, 4)
        t = s.headtop(-.5, .1)[0]
        for sx, dx in ((-1, .0), (-1, .55)): d = unit(A(sx * 1.0, .62 - dx * .5, -.12)); s.pipe("Metal", [t - d * .3 * h, t + d * 2.7 * h], [.09 * h, .11 * h], [rgb(gold)] * 2, HD, 5); e = t + d * 2.75 * h; s.lump("Acc", e, .33 * h, rgb("d8283a" if dx == 0 else "3fb8a0"), HD, None, 8, 6); s.pipe("Metal", [e - A(0, .3, 0) * h, e - A(0, 1.0, 0) * h], [.04 * h] * 2, [rgb(gold)] * 2, HD, 4); s.leaf("Metal", e - A(0, .95, 0) * h, A(0, -1, 0), A(0, 0, -1), .55 * h, .20 * h, rgb(gold), HD, .05)
    add("a_kanzashi", a_kanzashi)
