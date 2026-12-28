# What the six Christmas cats of the Santa Crate wear (owner request 2026-12-25). Installed after acc8.py by toon.py.
# Head sizes are in head units (h = c.hs), body sizes in body units (a cat's back is about 3.5 wide).
import math, numpy as np
from anatomy import A, unit, nss
from coat import rgb
from parts import basis
from acc3 import Rigid, HD, T5, PI, TAU
from acc5 import mix, rgb_hex
GOLD = "f2c14e"; RED = "e0303c"; GREEN = "2f8a4a"; WHITE = "fffdf8"; LIGHTS = ("ff4a5a", "ffc83a", "4fd86a", "4fb8ff", "ff8ad0")
def install(D, C_, coatm):
    add = lambda n, f: setattr(D, n, f)
    # ---------------------------------------------------------------------------------------------- coat: icing and candy
    def m_icing(s, o, k, w=.13):
        """piped icing: a wavy line round every leg, round the tail, along both flanks and over the brow"""
        p = o["p"]; e = lambda d: nss(.05, -.05, d)
        if o["head"]: q = o["q"]; return e(np.abs(q[:, 1] - 1.02 - .16 * np.cos(q[:, 0] * 5.2)) - w * .85) * (q[:, 2] < -.2) * (np.abs(q[:, 0]) < 1.5)
        c = s.cat; a = np.arctan2(p[:, 0] - np.sign(p[:, 0]) * c.fx, p[:, 2] - np.where(p[:, 2] < (c.zf + c.zb) / 2, c.zf, c.zb)); y = p[:, 1]
        m = e(np.abs(y - 2.15 - .28 * np.sin(a * 5)) - w) * (o["leg"] > .4); m = np.maximum(m, e(np.abs(y - 1.45) - w * .8) * (o["leg"] > .4))
        m = np.maximum(m, e(np.abs(o["h"] - .60 - .055 * np.sin(p[:, 2] * 2.6)) * 4.4 - w * 1.1) * (1 - o["leg"]) * (1 - o["tail"]) * (p[:, 2] > c.zf - .3)); t = o["tt"] * 9
        return np.maximum(m, e(np.abs(np.mod(t, 1.5) - .75) * .55 - w * .8) * o["tail"] * (o["tt"] > .2))
    C_.m_icing = m_icing
    def m_candy(s, o, k, n=1.0, w=.5, face=True):
        """slanting candy-cane stripes that wind round legs, body and tail; on the face only the forehead and cheeks"""
        p = o["p"]
        if o["head"]:
            if not face: return 0 * p[:, 0]
            q = o["q"]; x = np.abs(q[:, 0]); return nss(-.08, .08, w - coatm.tri((q[:, 1] * .55 + x * .75) * n + .15)) * np.maximum(nss(1.05, 1.25, q[:, 1]), nss(1.75, 1.95, x)) * (q[:, 2] < 2.4)
        v = np.where(o["tail"] > .5, o["tt"] * 6.5, p[:, 1] * .36 + p[:, 2] * .26 + np.abs(p[:, 0]) * .10); return nss(-.08, .08, w - coatm.tri(v * n))
    C_.m_candy = m_candy
    # ---------------------------------------------------------------------------------------------- small pieces
    def bulb(s, p, d, r, col, w):
        """a fairy light: a little cap and a glowing drop"""
        d = unit(d); p = np.array(p, float); s.pipe("Metal", [p, p + d * r * .7], [r * .5] * 2, [rgb("3a5a44")] * 2, w, 5); C = rgb(col); s.pipe("Glow", [p + d * r * .6, p + d * r * 1.5, p + d * r * 2.9], [r * .55, r * .95, .02], [C, np.clip(C * .75 + .25, 0, 1), C], w, 6)
    add("bulb", bulb)
    def bauble(s, p, r, col, w, up=(0, 1, 0), band=None, mat="Metal"):
        """a Christmas ball with a golden cap, hanging from p"""
        u = unit(A(*up)); p = np.array(p, float); s.pipe("Metal", [p + u * r * .25, p - u * r * .12], [r * .20, r * .30], [rgb(GOLD)] * 2, w, 6); c = p - u * r * 1.05; s.ball(mat, c, (r,) * 3, rgb(col), w, 9, 6)
        if band: a, b, d = basis(u); s.pipe("Acc", [c + (a * math.cos(TAU * i / 12) + b * math.sin(TAU * i / 12)) * r * .99 for i in range(13)], [r * .16] * 13, [rgb(band)] * 13, w, 4)
    add("bauble", bauble)
    def pepper(s, p, d, r, w, c1=RED, c2=WHITE, n=12, thick=.34):
        """a peppermint sweet: a round disc of red and white swirls"""
        u, v, d = basis(d); p = np.array(p, float); e = lambda a, q: (u * math.cos(a) + v * math.sin(a)) * q * r
        for i in range(n):
            C = rgb(c1 if i % 2 else c2); a0, a1 = TAU * i / n, TAU * (i + 1) / n
            for g in (1, -1): h = d * g * thick * r; s.buf("Acc").add(np.array([p + h * 1.25, p + e(a0 + .5, .55) + h * 1.1, p + e(a1 + .5, .55) + h * 1.1, p + e(a0 + .85, 1) + h * .5, p + e(a1 + .85, 1) + h * .5]), [(0, 1, 2), (1, 3, 4, 2)], C * (1 if g > 0 else .92), w, out=("dir", d * g))
            s.buf("Acc").add(np.array([p + e(a0 + .85, 1) + d * thick * r * .5, p + e(a1 + .85, 1) + d * thick * r * .5, p + e(a1 + .85, 1) - d * thick * r * .5, p + e(a0 + .85, 1) - d * thick * r * .5]), [(0, 1, 2, 3)], C * .95, w, out=("from", p))
    add("pepper", pepper)
    def cane(s, P, r, w, c1=RED, c2=WHITE, n=7, turns=2):
        """a candy cane along the points P: rings of red and white"""
        K = len(P)
        for i in range(K - 1): s.pipe("Acc", [P[i], P[i + 1]], [r[i], r[i + 1]] if np.ndim(r) else [r, r], [rgb(c1 if (i // turns) % 2 else c2)] * 2, w[i] if isinstance(w, list) else w, n)
    add("cane", cane)
    def gift(s, c, X, Y, Z, col, rib, w, glow=False):
        """a wrapped present with a ribbon and a bow"""
        c, X, Y, Z = (np.array(q, float) for q in (c, X, Y, Z)); s.box("Acc", c, X, Y, Z, rgb(col), w); m = "Glow" if glow else "Metal"; s.box(m, c, X * .22, Y * 1.05, Z * 1.05, rgb(rib), w); s.box(m, c, X * 1.05, Y * 1.05, Z * .22, rgb(rib), w); t = c + Y * 1.05; L = np.linalg.norm(X); y = unit(Y)
        for d in (unit(X), -unit(X)): s.leaf(m, t, d + y * .75, y, L * .95, L * .30, rgb(rib), w, .25)
        s.bead(m, t + y * L * .12, L * .20, rgb(rib), w)
    add("gift", gift)
    def flake(s, c, nrm, r, col, tip, w, m="Glow", up=(0, 1, 0), th=.085):
        """a snowflake with six feathered arms, cut from flat sheets (seen from both sides)"""
        u, v, d = basis(nrm, up); c = np.array(c, float)
        def bar(a, b, t0, t1):
            f = unit(np.cross(b - a, d)); V = np.array([a - f * t0, a + f * t0, b + f * t1, b - f * t1])
            for g in (1, -1): s.buf(m).add(V + d * g * .03, [(0, 1, 2, 3)], np.array([rgb(col)] * 2 + [rgb(tip)] * 2), w, out=("dir", d * g))
        for i in range(6):
            a = TAU * i / 6; e = u * math.sin(a) + v * math.cos(a); f = u * math.cos(a) - v * math.sin(a); bar(c, c + e * r, th * r, th * r * .7)
            for t, L in ((.45, .30), (.72, .24)):
                for g in (1, -1): bar(c + e * r * t, c + (e * (t + L * .65) + f * g * L * .8) * r, th * r * .85, th * r * .5)
    add("flake", flake)
    def furband(s, m, P, W, col, r, n=5, closed=True):
        """a thick, softly bumpy band of white fur along P"""
        K = len(P); s.pipe(m, P, [r * (1.10 if i % 2 else .90) for i in range(K)] if not closed else [r * (1.10 if i % 2 else .90) for i in range(K - 1)] + [r * .90], [rgb(col) * (1 if i % 2 else .96) for i in range(K)], W, n)
    add("furband", furband)
    def ringband(s, t, r, col, grow=.05, n=24, mat="Acc", bumpy=False):
        _, ax, P, Dn, R = s.ring_at(t, n, grow); Q = [P[i % n] for i in range(n + 1)]; W = [s.rigid(P[i]) for i in range(n)]
        (s.furband(mat, Q, W, col, r) if bumpy else s.pipe(mat, Q, [r] * (n + 1), [rgb(col)] * (n + 1), W, 6)); return ax, P, Dn
    add("ringband", ringband)
    # ---------------------------------------------------------------------------------------------- shared festive pieces
    def a_holly(s, side=1, z=1.0, leaf="2f9a4a", berry="ff3a48", x=1.35):
        """a sprig of holly by the ear: two leaves and three berries"""
        h = s.c.hs * z; q = s.headtop(side * x, -.65); b = q[0] + q[1] * .06
        for a, L in ((1.15, 1.25), (-.75, 1.10), (.2, .95)): s.leaf("Acc", b, A(side * math.sin(a), math.cos(a) * .8, -.45), A(0, .3, -1), L * h, .40 * h, rgb(leaf), HD, .12, rgb("7fd87a"))
        for x_, y in ((0, 0), (.30, .10), (.10, .32)): s.bead("Metal", b + A(side * x_, y, -.36) * h, .21 * h, rgb(berry), HD)
    add("a_holly", a_holly)
    def a_bigbow(s, col=RED, edge="ff7a7a", z=1.0, t=.30, bell=True):
        """a ribbon round the neck with a big bow and a round bell"""
        ax, P, Dn = s.ringband(t, .22 * z, col, .06); w = s.rigid(P[0]); d = unit(Dn[0]); b = P[0] + d * .34; r = unit(np.cross(ax, d))
        for g in (1, -1): s.leaf("Acc", b, r * g + ax * .22, d, 1.75 * z, .62 * z, rgb(col), w, .22, rgb(edge)); s.leaf("Acc", b - ax * .1, r * g * .55 - ax, d, 1.65 * z, .36 * z, rgb(col) * .86, w, .10, rgb(edge))
        s.lump("Acc", b + d * .10, .34 * z, rgb(col) * .95, w, None, 8, 6)
        if bell: s.lump("Metal", b - ax * .62 * z + d * .18, .42 * z, rgb("ffd24a"), w, None, 10, 7); s.lump("Acc", b - ax * .86 * z + d * .46 * z, .10 * z, rgb("5a3418"), w, None, 6, 4)
    add("a_bigbow", a_bigbow)
    def a_ornorbit(s, cols=("ff3a4a", "ffd24a", "3fb8ff", "4fd06a"), n=5, r=5.8, z=.62, y=1.0, kind="bauble"):
        """Christmas balls, snowflakes, presents or stars that circle the cat"""
        c = s.c; q = A(0, c.hy + y, .2); s.extra["Orbit"] = (q, q + A(0, 1, 0), "Root"); w = {"Orbit": 1}
        for i in range(n):
            a = TAU * i / n + .4; p = q + A(math.cos(a) * r * .84, .85 * math.sin(a * 2), math.sin(a) * r * 1.12); C = cols[i % len(cols)]; o = A(math.cos(a), 0, math.sin(a)); t = A(-math.sin(a), 0, math.cos(a)); k = kind if isinstance(kind, str) else kind[i % len(kind)]
            if k == "bauble": s.bauble(p + A(0, z, 0), z, C, w, band=WHITE)
            elif k == "flake": s.flake(p, o, z * 1.5, C, "ffffff", w)
            elif k == "gift": s.gift(p, o * z * .8, A(0, z * .8, 0), t * z * .8, C, GOLD if i % 2 else "ffffff", w)
            else: s.star3(p, o, z * 1.25, rgb(C), w, True)
    add("a_ornorbit", a_ornorbit)
    # ---------------------------------------------------------------------------------------------- Legendary: gingerbread
    def a_gumdrops(s, cols=("ff4a5a", "ffc83a", "5fd06a", "4fb8ff", "c07aff"), z=1.0):
        """sugar gumdrops: three buttons down the chest and a row along the back"""
        def drop(p, d, r, col, w): C = rgb(col); L = np.clip(C * .7 + .3, 0, 1); s.dish("Acc", p, d, [(-.12 * r, .85 * r), (.12 * r, 1.0 * r), (.62 * r, .82 * r), (1.02 * r, .45 * r), (1.14 * r, .05 * r)], [rgb_hex(C), rgb_hex(C), rgb_hex(C), rgb_hex(L), rgb_hex(L)], w, 9)
        c = s.c
        for i, y in enumerate((-.10, -1.20, -2.25)): q = s.on("body", (0, c.hy + y, -30), (0, 0, 1)); drop(q[0] - A(0, 0, -.06), unit(q[1] * .8 + A(0, 0, -.6)), .40 * z, cols[i], s.rigid(q[0]))
        for i in range(5): q = s.spine(.16 + .19 * i); drop(q[0] - A(0, .06, 0), unit(q[1] + A(0, .6, 0)), (.60 - .04 * i) * z, cols[(i + 2) % 5], s.rigid(q[0]))
    add("a_gumdrops", a_gumdrops)
    def a_gingerman(s, side=-1, z=1.0, dough="c8803c"):
        """a little gingerbread man peeking out beside the ear"""
        h = s.c.hs * z; q = s.headtop(side * .25, -.35); b = q[0] + A(0, .72, 0) * h; f = A(0, .05, -1); C = rgb(dough); L = lambda x, y, rx, ry: s.lump("Acc", b + A(x, y, 0) * h, (rx * h, ry * h, .20 * h), C, HD, None, 9, 6)
        L(0, .72, .50, .46); L(0, 0, .44, .55); [L(x * .52, .18, .32, .19) for x in (1, -1)]; [L(x * .26, -.55, .21, .30) for x in (1, -1)]
        for x in (1, -1): s.bead("Acc", b + A(x * .17, .80, -.21) * h, .065 * h, rgb("3a2018"), HD); s.pipe("Acc", [b + A(x * .70, .06, -.17) * h, b + A(x * .70, .30, -.17) * h], [.045 * h] * 2, [rgb(WHITE)] * 2, HD, 4); s.pipe("Acc", [b + A(x * .14, -.60, -.19) * h, b + A(x * .40, -.60, -.19) * h], [.045 * h] * 2, [rgb(WHITE)] * 2, HD, 4)
        s.pipe("Acc", [b + A(.18 * math.sin(t), .66 - .10 * math.cos(t), -.21) * h for t in (-1.2, -.6, 0, .6, 1.2)], [.035 * h] * 5, [rgb(WHITE)] * 5, HD, 4); [s.bead("Acc", b + A(0, y, -.22) * h, .075 * h, rgb(k), HD) for y, k in ((.18, RED), (-.12, "5fd06a"))]
    add("a_gingerman", a_gingerman)
    # ---------------------------------------------------------------------------------------------- Mythic: peppermint
    def a_canehorns(s, z=1.0):
        """two candy canes standing on the head, their hooks bending outward, with a green bow at the foot"""
        h = s.c.hs * z
        for sx in (1, -1):
            b = s.headtop(sx * .62, -.30)[0] - A(0, .2, 0); P = [b + A(sx * .10 * i / 6, 1.75 * i / 6, 0) * h for i in range(7)]; o = P[-1] + A(sx * .62, 0, 0) * h; P += [o + A(-sx * math.cos(a), math.sin(a), 0) * .62 * h for a in (PI * j / 7 for j in range(1, 9))]; s.cane(P, .25 * h, HD, turns=1)
            for g in (1, -1): s.leaf("Acc", b + A(0, .55, -.22) * h, A(g, .25, -.2), A(0, 0, -1), .72 * h, .25 * h, rgb("3fae5a"), HD, .2, rgb("a8f0a0"))
            s.bead("Acc", b + A(0, .55, -.30) * h, .15 * h, rgb("3fae5a"), HD)
    add("a_canehorns", a_canehorns)
    def a_pepperruff(s, z=1.0, n=9, alt="3fae5a"):
        """a collar of peppermint sweets"""
        _, ax, P, Dn, R = s.ring_at(.12, n, .22)
        for i in range(n): d = unit(Dn[i] + ax * .12); s.pepper(P[i] - ax * .1, d, (.82 if i % 2 == 0 else .66) * z, s.rigid(P[i]), RED if i % 2 == 0 else alt)
    add("a_pepperruff", a_pepperruff)
    def a_lollitail(s, z=1.0):
        """a big swirled lollipop at the end of the tail, with a bow"""
        P = s.c.tailpts; d = unit(P[-1] - P[-3]); e = P[-1]; s.pipe("Acc", [e - d * .3, e + d * .8 * z], [.20 * z] * 2, [rgb(WHITE)] * 2, T5, 6); s.pepper(e + d * 2.0 * z, A(1, 0, 0), 1.5 * z, T5, n=16, thick=.24)
        for g in (1, -1): s.leaf("Acc", e + d * .55 * z, A(g, 0, 0) + d * .3, d, 1.05 * z, .36 * z, rgb("3fae5a"), T5, .2, rgb("a8f0a0"))
    add("a_lollitail", a_lollitail)
    # ---------------------------------------------------------------------------------------------- Cosmic: the Christmas tree
    def a_firboughs(s, cols=("1f6a3c", "2f8a4a", "3fa35a"), tip="d8ffe0", snow="ffffff", z=1.0, rows=6, lights=LIGHTS):
        """fir boughs lying in tiers over neck, back and flanks, hung with baubles and fairy lights"""
        c = s.c; k = 0
        for r in range(rows):
            u = .98 - 1.02 * r / (rows - 1); n = 9 if r % 2 else 10; arc = 1.62; q0 = A(0, c.hy - .15, c.zf + u * (c.zb - c.zf))
            for i in range(n):
                a = arc * (2 * i / (n - 1) - 1); e = A(math.sin(a), math.cos(a), 0); hh = s.cast("body", q0 + e * 10, -e)
                if not hh: continue
                R = min(np.linalg.norm(hh[0] - q0), 3.3 * c.a["girth"]); p = q0 + e * (R - .10); w = s.torso(s.rigid(p)); d = unit(e * .42 + A(0, -.30 * abs(math.sin(a)), 1.0)); L = (2.5 if i % 2 else 2.1) * z; s.leaf("Acc", p, d, e, L, .62 * z, rgb(cols[(i + r) % 3]), w, .10, mix(cols[(i + r) % 3], tip, .55)); k += 1
                if (i + r) % 3 == 0 and r < rows: s.bulb(p + d * L * .86 + e * .22, e * .8 + A(0, .1, .5), .22 * z, lights[k % len(lights)], w)
                elif (i * 2 + r) % 5 == 1: s.bauble(p + d * L * .80 + e * .70 * z, .38 * z, ("ff3a4a", "ffd24a", "4fb8ff")[k % 3], w, up=unit(e + A(0, .4, 0)))
        _, ax, P, Dn, R = s.ring_at(.10, 13, .05)
        for i in range(13): s.leaf("Acc", P[i], Dn[i] - ax * .75, ax * .5 + Dn[i] * .4, (1.9 if i % 2 else 1.55) * z, .52 * z, rgb(cols[i % 3]), s.rigid(P[i]), .12, mix(cols[i % 3], tip, .55))
    add("a_firboughs", a_firboughs)
    def a_treehat(s, cols=("1f6a3c", "2f8a4a", "3fa35a"), snow="ffffff", z=1.0, lights=LIGHTS):
        """a little snowy fir tree on the head with lights and a shining star"""
        h = s.c.hs * z; b = s.headtop(0, -.1)[0] - A(0, .15, 0) * h; s.pipe("Acc", [b, b + A(0, .5, 0) * h], [.30 * h] * 2, [rgb("7a4a2a")] * 2, HD, 7)
        for j, (y, r, H) in enumerate(((.30, 1.42, 1.15), (1.05, 1.10, 1.05), (1.75, .78, 1.05))):
            o = b + A(0, y, 0) * h; n = 8; E = [o + A(math.sin(TAU * i / 16) * r * (1.12 if i % 2 == 0 else .84), -.12 * (i % 2 == 0), math.cos(TAU * i / 16) * r * (1.12 if i % 2 == 0 else .84)) * h for i in range(16)]; M = [o + A(math.sin(TAU * i / 16) * r * .52, H * .52, math.cos(TAU * i / 16) * r * .52) * h for i in range(16)]; t = o + A(0, H, 0) * h; C = rgb(cols[j])
            s.buf("Acc").add(np.array(E + M), [(i, (i + 1) % 16, 16 + (i + 1) % 16, 16 + i) for i in range(16)], np.clip(np.array([rgb(snow) if i % 2 == 0 else C for i in range(16)] + [np.clip(C * 1.1, 0, 1)] * 16), 0, 1), HD, out=("from", o + A(0, .1, 0))); s.buf("Acc").add(np.array(M + [t]), [(i, (i + 1) % 16, 16) for i in range(16)], C, HD, out=("from", o)); s.buf("Acc").add(np.array(E + [o + A(0, .06, 0) * h]), [(i, (i + 1) % 16, 16) for i in range(16)], C * .7, HD, out=("dir", A(0, -1, 0)))
            for i in range(5 - j): a = TAU * (i + .3 * j) / (5 - j) + PI; s.bead("Glow", o + A(math.sin(a) * r * .80, H * .24, math.cos(a) * r * .80) * h, .15 * h, rgb(lights[(i + j) % 5]), HD)
        t = b + A(0, 3.25, 0) * h; s.star3(t, A(0, 0, -1), .82 * h, rgb("ffd83a"), HD, True)
    add("a_treehat", a_treehat)
    def a_lighttail(s, z=1.0, col="1f5a38", lights=LIGHTS):
        """a string of fairy lights wound round the tail"""
        T, R = np.array(s.c.tailpts), np.array(s.c.tailrad); K = 30; P = []; W = []
        for i in range(K):
            t = .22 + .74 * i / (K - 1); x = t * (len(T) - 1); j = min(len(T) - 2, int(x)); p = T[j] + (T[j + 1] - T[j]) * (x - j); r = R[j] + (R[min(j + 1, len(R) - 1)] - R[j]) * (x - j); u, v, d = basis(T[j + 1] - T[j]); a = i * .95; e = u * math.cos(a) + v * math.sin(a); P.append(p + e * (r + .05)); W.append(s.rigid(p))
            if i % 3 == 1: s.bulb(P[-1], e, .20 * z, lights[i // 3 % 5], W[-1])
        s.pipe("Acc", P, [.075 * z] * K, [rgb(col)] * K, W[:-1], 4)
    add("a_lighttail", a_lighttail)
    # ---------------------------------------------------------------------------------------------- Secret: the midnight reindeer
    def a_lightantlers(s, col="f2c14e", tip="fff0b8", z=1.35, out=1.5, lights=LIGHTS, cord="2a3a6a"):
        """great golden antlers with a glowing tip on every point and a string of fairy lights hung between them"""
        k = s.c.hs * z; ends = []; F = {}
        for sx in (1, -1):
            b = s.headtop(sx * .62, -.30)[0] - A(0, .16, 0); f = F[sx] = lambda t, b=b, sx=sx: b + A(sx * out * (1.25 * t + .45 * math.sin(PI * t * .9)), 3.5 * t, 1.1 * math.sin(PI * .55 * t)) * k; T = [i / 8 for i in range(9)]; s.pipe("Metal", [f(t) for t in T], [(.30 - .20 * t) * k for t in T], [mix(col, tip, t) for t in T], HD, 7); ends.append(f(1))
            for t, g, L in ((.22, (.2, .9, -1.0), 1.25), (.42, (1.0, .9, -.1), 1.45), (.62, (-.6, 1.0, -.2), 1.20), (.80, (.95, .85, .3), 1.05)): p = f(t); g = unit(A(g[0] * sx, *g[1:])); e = p + (g * L + A(0, .32, 0)) * k; s.pipe("Metal", [p, p + g * L * .55 * k, e], [.18 * k, .14 * k, .05 * k], [mix(col, tip, t), mix(col, tip, .6), rgb(tip)], HD, 6); ends.append(e)
        for e in ends: s.star3(e + A(0, .16, 0) * k, A(0, 0, -1), .30 * k, rgb("fff0a0"), HD, True)
        for t, sag in ((.46, .95), (.84, 1.05)):
            a, b = F[1](t), F[-1](t); P = [a + (b - a) * i / 10 - A(0, sag * 4 * (i / 10) * (1 - i / 10), 0) * k for i in range(11)]; s.pipe("Acc", P, [.05 * k] * 11, [rgb(cord)] * 11, HD, 4); [s.bulb(P[i], A(0, -1, 0), .17 * k, lights[i // 2 % 5], HD) for i in range(1, 11, 2)]
    add("a_lightantlers", a_lightantlers)
    def a_rednose(s, col="ff2a3a", r=.40):
        """a round, glowing nose"""
        k = s.c.hs; p = s.lay(0, s.ny + .04, .10); s.ball("Glow", p, (r * k, r * k * .92, r * k * .85), rgb(col), HD, 7, 5); s.bead("Glow", p + A(-.13, .15, -.27) * k, .09 * k, rgb("ffd0d4"), HD)
    add("a_rednose", a_rednose)
    def a_sleighharness(s, col="b01e34", trim=GOLD, z=1.0):
        """a royal sleigh harness: a broad collar of golden bells, a saddle cloth with golden trim, straps with more bells"""
        c = s.c; s.a_cape(col=col, trim=trim, us=(-.02, 1.0), drop=1.18, stars="ffe48a"); ax, P, Dn = s.ringband(.20, .34 * z, col, .12, 28); s.ringband(.36, .11 * z, trim, .22, 28, "Metal"); s.ringband(.06, .11 * z, trim, .22, 28, "Metal")
        for i in range(0, 28, 2):
            if math.cos(TAU * i / 28) < -.55: continue
            r = (.50 if i == 0 else .32) * z; p = P[i] + Dn[i] * (.26 + r * .6) - ax * (.35 if i == 0 else .05); w = s.rigid(P[i]); s.lump("Metal", p, r, rgb("ffd24a"), w, None, 7, 5); i == 0 and s.lump("Acc", p + unit(Dn[i] - ax * .8) * r * .82, r * .26, rgb("5a3418"), w, None, 5, 4)
        for sx in (1, -1):
            for u in (.24, .50, .76): q = s.flank(u, .34, sx); s.lump("Metal", q[0] + q[1] * .28, .30 * z, rgb("ffd24a"), s.rigid(q[0]), None, 6, 5)
    add("a_sleighharness", a_sleighharness)
    # ---------------------------------------------------------------------------------------------- Eternal: Santa Claws
    def a_santahat(s, col="d8202e", col2="ff4a50", fur=WHITE, z=1.0, gem="4fe08a"):
        """a tall Santa hat whose tip falls to the side, with a thick fur brim, a golden crown on it and a pompom that shines"""
        h = s.c.hs * z; q = s.headtop(0, -.10)[0] - A(0, .30, 0) * h; T = [i / 9 for i in range(10)]; f = lambda t: q + A(2.35 * t ** 2.3, 3.0 * math.sin(PI * .60 * t) * 1.0, .55 * t) * h
        s.pipe("Acc", [f(t) for t in T], [(1.40 * (1 - t) ** .75 + .22) * h for t in T], [mix(col, col2, t * .8) for t in T], HD, 12)
        N = 20; s.furband("Acc", [q + A(math.sin(TAU * i / N) * 1.46, .18, math.cos(TAU * i / N) * 1.40) * h for i in range(N + 1)], HD, fur, .40 * h); e = f(1) + A(.18, -.34, 0) * h; s.lump("Glow", e, .52 * h, rgb("fff8e4"), HD, None, 9, 6)
        for i in range(-3, 4):                                   # the crown's points, in front of the hat
            a = i * .40; p = q + A(math.sin(a) * 1.42, .52, -math.cos(a) * 1.36) * h; H = (1.05 if i == 0 else .72 if i % 2 == 0 else .52) * h; o = A(math.sin(a), 0, -math.cos(a)); s.leaf("Metal", p, A(0, 1, 0) + o * .22, o, H * 1.25, .30 * h, rgb(GOLD), HD, .05, rgb("fff0a8")); s.bead("Gem", p + o * .20 * h + A(0, .24, 0) * h, .15 * h, rgb(gem if i % 2 == 0 else "ff4a5a"), HD)
        s.pipe("Metal", [q + A(math.sin(a) * 1.50, .55, -math.cos(a) * 1.44) * h for a in (-1.45 + 2.9 * i / 12 for i in range(13))], [.13 * h] * 13, [rgb(GOLD)] * 13, HD, 6)
    add("a_santahat", a_santahat)
    def a_beard(s, col="ffffff", shade="dfe8f6", z=1.0):
        """a full white beard that hangs from the cheeks and chin in soft curls"""
        c = s.c; h = c.hs * z
        for r, (y, n, L) in enumerate(((-1.10, 7, 1.7), (-1.45, 5, 2.3))):
            for i in range(n):
                a = (i / (n - 1) * 2 - 1); x = a * (1.65 if r == 0 else 1.0); hh = s.on("head", c.H + A(x, y - .32 * (1 - a * a), -9) * c.hs, (0, 0, 1)); p = hh[0] + A(0, 0, .18); k = L * (1.12 - .42 * a * a) * h; d = unit(A(a * .42, -1, -.34)); C = mix(col, shade, .55 if (i + r) % 2 else 0)
                s.pipe("Acc", [p, p + d * k * .38, p + d * k * .75 + A(a * .12, 0, -.05) * h, p + d * k + A(a * .30, .10, -.18) * h], [.34 * h, .46 * h, .32 * h, .03], [C, C, C, rgb(col)], HD, 6)
        for sx in (1, -1): p = s.lay(sx * .26, s.ny - .26, .10); s.pipe("Acc", [p, p + A(sx * .55, -.02, -.10) * h, p + A(sx * 1.15, .08, .12) * h, p + A(sx * 1.55, .42, .40) * h], [.15 * h, .24 * h, .17 * h, .02], [rgb(col)] * 4, HD, 6)
    add("a_beard", a_beard)
    def a_santacoat(s, col="d8202e", col2="a81424", fur=WHITE, belt="2a2028", z=1.0):
        """Santa's red coat with thick fur edges, a black belt and a golden buckle; fur cuffs and black boots with golden bells"""
        c = s.c; R_ = lambda p: s.torso(s.rigid(p)); us = (.00, .18, .36, .54, .72, .90, 1.02); G = [.24, .30, .28, .26, .34, .48, .60]; ARC = (1.45, 1.55, 1.78, 1.92, 1.70, 1.45, 1.30); g = s.shell(us, ARC, G); NV = g.shape[1]
        s.cloth(g, lambda i, j: rgb_hex(mix(col, col2, abs(j - 8) / 8)), legs=False); rim = [g[i, 0] for i in range(len(us))] + [g[-1, j] for j in range(1, NV)] + [g[i, -1] for i in range(len(us) - 2, -1, -1)]; s.furband("Acc", rim, [R_(p) for p in rim[:-1]], fur, .30 * z, closed=False)
        s.ringband(.16, .50 * z, fur, .10, 24, bumpy=True)
        o = s.shell((.44, .50, .56), PI, [.42, .46, .42], n=25); s.cloth(o, lambda i, j: belt, legs=False); [s.pipe("Metal", [o[e, j] for j in range(25)], [.09 * z] * 25, [rgb(GOLD)] * 25, [R_(o[e, j]) for j in range(24)], 5) for e in (0, 2)]
        for sx in (1, -1): q = s.flank(.50, .62, sx); w = R_(q[0]); b = q[0] + q[1] * .62; d = unit(A(sx, .15, 0)); s.gem("Metal", b, d, .78 * z, .74 * z, rgb(GOLD), w, .16, 8); s.gem("Gem", b + d * .14, d, .42 * z, .40 * z, rgb("4fe08a"), w, .5, 6)
        s.a_anklets(col=fur, h=.62 * z, y=2.25, mat="Acc"); s.a_anklets(col=GOLD, h=.20 * z, y=1.72)
    add("a_santacoat", a_santacoat)
    def a_giftsack(s, col="8a5a34", z=1.0, u=.62):
        """the magic sack on the back, so full that glowing presents, a candy cane and a star spill out"""
        q = s.spine(u); w = s.rigid(q[0]); b = q[0] + A(0, .20, 0); k = z; C = rgb(col)
        s.dish("Acc", b, A(0, 1, .05), [(-.2 * k, .9 * k), (.25 * k, 1.75 * k), (1.1 * k, 1.95 * k), (1.95 * k, 1.55 * k), (2.35 * k, 1.12 * k), (2.75 * k, 1.42 * k), (2.55 * k, 1.05 * k)], [rgb_hex(C * .8), rgb_hex(C), rgb_hex(np.clip(C * 1.12, 0, 1)), rgb_hex(C), rgb_hex(C * .8), rgb_hex(np.clip(C * 1.25, 0, 1)), rgb_hex(C * .5)], w, 14)
        t = b + A(0, 2.35, .12) * k; s.pipe("Metal", [t + A(math.sin(TAU * i / 14) * 1.16, 0, math.cos(TAU * i / 14) * 1.16) * k for i in range(15)], [.15 * k] * 15, [rgb(GOLD)] * 15, w, 6); s.star3(b + A(0, 1.15, -1.95) * k, A(0, .1, -1), .55 * k, rgb("ffd83a"), w, True); [s.star3(b + A(sx * 1.95, 1.15, 0) * k, A(sx, .1, 0), .70 * k, rgb("ffd83a"), w, True) for sx in (1, -1)]
        for x, y, z_, r, a, cc, rr in ((-.55, 3.10, -.35, .62, .3, "e8303c", "fff0a0"), (.60, 3.05, .30, .58, -.4, "3fae5a", "ff5a68"), (.05, 3.75, .15, .56, .1, "4f8aff", "ffffff"), (-.62, 2.95, .70, .46, .7, "b06aff", "ffe06a")): X = A(math.cos(a), .18, math.sin(a)) * r * k; s.gift(b + A(x, y, z_) * k, X, A(-.18, 1, 0) * r * k, A(-math.sin(a), 0, math.cos(a)) * r * k, cc, rr, w, True)
        p = b + A(.95, 2.6, -.55) * k; P = [p + A(.10 * i, .36 * i, 0) * k for i in range(6)]; o = P[-1] + A(.42, .05, 0) * k; P += [o + A(-math.cos(a), math.sin(a), 0) * .42 * k for a in (PI * j / 5 for j in range(1, 6))]; s.cane(P, .17 * k, w, turns=1, n=6)
    add("a_giftsack", a_giftsack)
    # ---------------------------------------------------------------------------------------------- Divine: the star over the North Pole
    def a_starhalo(s, col="ffc928", core="fff6c0", ice="7fd4ff", z=1.0, y=1.7, ring=4.3, lights=("ff5a6a", "ffe06a", "ff8ad0", "6ac8ff", "ffffff")):
        """a glowing Christmas wreath behind the head with the star of the North Pole shining through it: eight long beams, and snowflakes between them"""
        c = s.c; h = c.hs * z; q = c.H + A(0, y, 2.35) * c.hs; D_ = lambda a: A(math.sin(a), math.cos(a), 0)
        for i in range(8):
            a = TAU * i / 8; L = (9.0 if i == 0 else 7.6 if i % 4 != 0 and i % 2 == 0 else 6.2) * h; W = (.95 if i % 2 == 0 else .62) * h; e = D_(a); f = D_(a + PI / 2)
            if i == 4: continue
            m = q + e * L * .30; V = np.array([q, m - f * W, m + f * W, q + e * L, m + A(0, 0, -.42) * h, m + A(0, 0, .42) * h]); cc = np.array([rgb(core), rgb(col), rgb(col), rgb(core), rgb("ffe67a"), rgb("ffe67a")])
            s.buf("Glow").add(V, [(0, 1, 4), (1, 3, 4), (3, 2, 4), (2, 0, 4), (0, 1, 5), (1, 3, 5), (3, 2, 5), (2, 0, 5)], cc, HD, out=("from", m))
            if i in (0, 1, 2, 5, 6, 7): b = a + (TAU / 16 if i < 4 else -TAU / 16) if i else None; (b is not None) and s.flake(q + D_(b if i not in (1, 7) else (TAU / 16 if i == 1 else -TAU / 16)) * 6.0 * h, A(0, 0, -1), 1.05 * h, ice, "ffffff", HD, up=D_(a))
        N = 22; s.pipe("Metal", [q + D_(TAU * i / 22) * ring * h for i in range(23)], [.24 * h] * 23, [rgb(GOLD)] * 23, HD, 5)
        for i in range(N):
            a = TAU * i / N; e = D_(a); t = D_(a + PI / 2); o = q + e * ring * h
            for g in (1, -1): s.leaf("Acc", o, t * .8 + e * g * .75, A(0, 0, -1), 1.35 * h, .40 * h, rgb(("1f7a44", "2f9a58")[(i + (g > 0)) % 2]), HD, .10, rgb("6fd88a"))
            if i % 2 == 0:
                for g in (1, -1): s.bead("Glow", o + A(0, 0, -.40 * g) * h, .27 * h, rgb(lights[i // 2 % 5]), HD)
    add("a_starhalo", a_starhalo)
    def a_icewings(s, z=1.0, cols=("ffffff", "a8defc", "4fb0f4"), gold="ffd86a", u=.18):
        """wings of frost: long clear feathers from white to blue, each ending in gold, with a snowflake on the shoulder"""
        z *= 1.62
        for sx in (1, -1):
            h = s.flank(u, .90, sx); b = h[0] - h[1] * .15; bone = "WingL" if sx > 0 else "WingR"; w = {bone: 1}; s.extra[bone] = (b, b + A(sx * 1.2, 1.5, 1.2), "Chest"); arm = [b, b + A(sx * 1.0, 1.6, .5) * z, b + A(sx * 1.8, 2.8, 1.4) * z, b + A(sx * 2.2, 3.3, 2.7) * z]; s.pipe("Metal", arm, [.30 * z, .32 * z, .26 * z, .10 * z], [rgb(GOLD), rgb(gold), rgb("ffe89a"), rgb("fff6d0")], w, 7)
            for layer, (n, L0, W0) in enumerate(((9, 3.5, .40), (7, 2.2, .40), (5, 1.15, .36))):
                for i in range(n): t = i / (n - 1); k = t * 3; j = min(2, int(k)); p = arm[j] + (arm[j + 1] - arm[j]) * (k - j); d = unit(A(sx * (.12 + .58 * t), -.60 + 1.25 * t, 1.0)); off = unit(np.cross(d, A(0, 1, 0)) * sx) * (.11 * layer); s.leaf("Acc", p - off + A(sx * .04 * i, 0, 0), d, A(sx, .5, -.1), L0 * z * (.72 + .45 * t), W0 * z, mix(cols[2 - layer], cols[max(0, 1 - layer)], t * .5), w, .06, rgb(cols[0]))
            s.flake(arm[1] + A(sx * .34, 0, 0) * z, A(sx, .3, -.2), .85 * z, "8fe0ff", "ffffff", w)
    add("a_icewings", a_icewings)
    def a_comettail(s, col="ffd23a", z=1.0, trail=("fff0a0", "a8ecff", "ffffff")):
        """the tail ends in a shooting star that draws ribbons of light behind it"""
        P = s.c.tailpts; d = unit(P[-1] - P[-3]); e = P[-1] + d * 1.0 * z; s.star3(e, A(1, 0, 0), 1.55 * z, rgb(col), T5, True); s.star3(e, A(0, 0, 1), 1.15 * z, rgb("fff4b0"), T5, True)
        for i, (g, L) in enumerate(((-.55, 3.0), (0, 3.8), (.55, 3.0))): t = unit(np.cross(d, (1, 0, 0))); s.pipe("Glow", [e, e + (d * -.1 + t * -.8) * z + A(g, 0, 0) * z, e + (t * -L * .62 + d * .50) * z + A(g * 1.4, 0, 0) * z, e + (t * -L + d * 1.5) * z + A(g * 1.7, 0, 0) * z], [.30 * z, .26 * z, .16 * z, .02], [rgb(trail[0]), rgb(trail[0]), rgb(trail[1]), rgb(trail[2])], T5, 5)
    add("a_comettail", a_comettail)
    def a_crystalmane(s, cols=("8fd0fa", "c4e8ff", "5fb8f4"), tip="ffffff", z=1.0, n=12):
        """a deep ruff of frosted feathers with golden tips, and a great star jewel on the chest"""
        for r, k in ((0, 1.25), (1, .85)):
            _, ax, P, Dn, R = s.ring_at(.02 + .20 * r, n, .05)
            for i in range(n): j = (i + .5 * r); f = 1.35 if i == 0 else 1; s.leaf("Acc", P[i] - Dn[i] * .08, Dn[i] - ax * (.85 - .2 * r), ax * .5 + Dn[i] * .4, 1.9 * z * k * f, .60 * z * k, rgb(cols[(i + r) % 3]), s.rigid(P[i]), .14, rgb(tip))
        ax, P, Dn = s.ringband(.40, .20 * z, GOLD, .10, 24, "Metal"); w = s.rigid(P[0]); b = P[0] + Dn[0] * .85 - ax * .75; s.star3(b, unit(Dn[0]), 1.05 * z, rgb("ffd23a"), w); s.gem("Gem", b + unit(Dn[0]) * .30 * z, Dn[0], .40 * z, .40 * z, rgb("6fd8ff"), w, .6, 8)
    add("a_crystalmane", a_crystalmane)
