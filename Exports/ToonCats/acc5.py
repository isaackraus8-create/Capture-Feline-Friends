# Richer details for the plainer Legendary-and-up cats (owner request 2026-12-23), and shapes the Tokyo cats use too. Installed after acc4.py.
# Every cat gets something of its own theme; which cat wears what is in details.py. All sizes on the head are in head units (h = c.hs).
import math, numpy as np
from anatomy import A, unit
from coat import rgb
from parts import basis
from acc3 import Rigid, HD, T5, PI, TAU
def mix(a, b, t): return rgb(a) * (1 - t) + rgb(b) * t
def install(D, C_, coatm):
    add = lambda n, f: setattr(D, n, f)
    def headtop(s, x=0, z=0): return s.on("head", s.c.H + A(x, 12, z) * s.c.hs, (0, -1, 0))
    add("headtop", headtop)
    def plate(s, m, c, nrm, r, col, w, thick=.2, rim=None, n=14):
        """a flat round plate with a rounded edge, whole from both sides"""
        s.disc(m, c, nrm, .02, r, (col, col), w, n, thick); u, v, d = basis(nrm); s.pipe(m, [c + (u * math.cos(TAU * i / n) + v * math.sin(TAU * i / n)) * r for i in range(n + 1)], [thick * .62] * (n + 1), [rgb(rim or col)] * (n + 1), w, 6)
    add("plate", plate)
    def ribbon(s, m, P, N, W, cols, w):
        """a flat band along P, W wide (a number or one per point) across N, seen from both sides; cols run across it"""
        P = [np.array(p, float) for p in P]; K = len(P); W = list(np.ones(K) * np.array(W, float)); L = len(cols) - 1
        for q in (1, -1):
            for i in range(K - 1):
                V, cc, nn = [], [], None
                for j in (i, i + 1):
                    d = unit(P[min(j + 1, K - 1)] - P[max(j - 1, 0)]); n = np.array(N[j] if isinstance(N, list) else N, float); n = unit(n - d * (n @ d)); f = np.cross(d, n); nn = f if nn is None else nn
                    for k in range(L + 1): V.append(P[j] + n * W[j] * (k / L * 2 - 1) + f * q * .03); cc.append(rgb(cols[k]) * (1 if q > 0 else .88))
                s.buf(m).add(np.array(V), [(k, k + 1, L + 2 + k, L + 1 + k) for k in range(L)], np.clip(np.array(cc), 0, 1), w, out=("dir", nn * q))
    add("ribbon", ribbon)
    def lump(s, m, c, r, col, w, M=None, su=8, sv=6): s.ball(m, c, r if np.ndim(r) else (r,) * 3, col if not isinstance(col, str) else rgb(col), w, su, sv, M)
    add("lump", lump)
    # ---------------------------------------------------------------------------------------------- jewels and finery
    def a_sundisc(s, col="f2c14e", gem="ff9a2a", horn="fff0d0", z=1.0):
        """the sun of the desert kings: a golden disc held between two slender horns"""
        h = s.c.hs * z; q = headtop(s, 0, -.5)[0]; b = q + A(0, 1.25, 0) * h
        s.plate("Metal", b, A(0, 0, -1), 1.0 * h, col, HD, .22 * h)
        for g in (1, -1): s.disc("Glow", b + A(0, 0, g * .15) * h, A(0, 0, g), .02, .70 * h, (gem, gem), HD, 12, .04)
        for sx in (1, -1): T = [i / 7 for i in range(8)]; s.pipe("Acc", [q + A(sx * (.25 + 1.45 * math.sin(2.1 * t)), -.05 + 2.5 * t, 0) * h for t in T], [(.24 - .19 * t) * h for t in T], [mix(col, horn, min(1, t * 1.8)) for t in T], HD, 6)
        s.bead("Metal", q + A(0, .10, -.1) * h, .34 * h, rgb(col), HD)
    add("a_sundisc", a_sundisc)
    def a_sash(s, cols=("4ff0b0", "3fc0f0", "b46af4"), z=1.0, W=.52, mat="Glow", lift=1.0):
        """a weightless ribbon of light that floats behind the shoulders and trails along both flanks"""
        c = s.c; b = s.spine(.06)[0]; w = s.rigid(b); N = 23; P, Nn, Ws = [], [], []
        for i in range(N):
            t = i / (N - 1) * 2 - 1; a = abs(t); sx = 1 if t > 0 else -1; up = math.cos(min(1, a / .62) * PI / 2); tr = max(0, (a - .45) / .55)
            P.append(b + A(sx * (3.3 * math.sin(min(1, a / .62) * PI / 2) + .55 * math.sin(tr * 5.0)) , .1 + 3.6 * lift * up - 1.3 * min(1, a / .62) + .75 * math.sin(tr * 5.4) + tr * .5, 1.0 + 6.2 * tr + .5 * up) * z); Nn.append(unit(A(0, .25 + .75 * tr, 1 - .7 * tr))); Ws.append(W * z * (1 if a < .75 else 1 - .8 * ((a - .75) / .25) ** 1.5))
        s.ribbon(mat, P, Nn, Ws, cols, w)
    add("a_sash", a_sash)
    def a_snowhalo(s, col="dff4ff", col2="8fd8ff", z=1.0, y=1.5):
        """one great snowflake standing behind the head"""
        c = s.c; h = c.hs * z; q = c.H + A(0, y, 2.1) * c.hs
        for i in range(6):
            a = TAU * i / 6; e = A(math.sin(a), math.cos(a), 0); f = A(math.cos(a), -math.sin(a), 0); s.pipe("Acc", [q, q + e * 2.6 * h, q + e * 5.0 * h], [.19 * h, .16 * h, .06 * h], [rgb(col2), rgb(col), rgb("ffffff")], HD, 4)
            for r, L in ((2.5, 1.25), (3.55, .95)):
                for k in (1, -1): s.pipe("Glow" if r > 3 else "Acc", [q + e * r * h, q + (e * (r + L * .62) + f * k * L * .78) * h], [.13 * h, .05 * h], [rgb(col2), rgb("ffffff")], HD, 4)
            s.gem("Glow", q + e * 5.0 * h, A(0, 0, -1), .20 * h, .30 * h, rgb(col2), HD, .5, 4, up=e)
    add("a_snowhalo", a_snowhalo)
    def a_scallop(s, col="ffd0dc", col2="fffaf4", pearl="fff6fb", z=1.0):
        """a scallop shell opening behind the head, a pearl on every rib"""
        c = s.c; h = c.hs * z; b = c.H + A(0, -1.4, 1.9) * c.hs; n = 9; rays = []
        for i in range(n): a = -1.25 + 2.5 * i / (n - 1); e = A(math.sin(a), math.cos(a), .16); L = (5.3 - .75 * abs(a)) * h; rays.append([b + e * L * t + A(0, 0, .55 * math.sin(PI * t * .8)) * h for t in (.06, .4, .72, 1)])
        s.webbed("Acc", rays, rgb(col), rgb(col2), [HD] * n, .15 * h, .05, 1.0, ray=rgb(col) * .92, tip=rgb(col2), thick=.10)
        for i, r in enumerate(rays): s.bead("Acc", r[-1], (.34 if i % 2 == 0 else .25) * h, rgb(pearl), HD)
    add("a_scallop", a_scallop)
    def a_jellyhat(s, col="ff9ae8", col2="f4d8ff", z=1.0):
        """a small jellyfish that rides on the head"""
        h = s.c.hs * z; q, n = headtop(s, 0, -.1)[:2]; b = q + A(0, .30, 0) * h; s.cap("Glow", b, A(0, 1, -.06), 1.42 * h, 1.45 * h, col, HD, None, 12, col2)
        for i in range(10): a = TAU * i / 10; e = A(math.cos(a), 0, math.sin(a)); s.lump("Acc", b + e * 1.32 * h, .27 * h, rgb(col2), HD, None, 6, 4)
        for i in range(8):
            a = TAU * (i + .5) / 8; e = A(math.cos(a), 0, math.sin(a)); T = [k / 6 for k in range(7)]; L = 2.5 if i % 2 else 1.8
            P = [];
            for t in T: p = b + e * (1.10 + 1.5 * t) * h + A(0, -.1 - L * t * t + .12 * math.sin(t * 9 + i), 0) * h; P.append(p)
            s.pipe("Glow" if i % 2 else "Acc", P, [(.13 - .10 * t) * h for t in T], [mix(col, col2, t) for t in T], HD, 4)
        for sx in (1, -1): s.bead("Acc", b + A(sx * .42, .55, -1.12) * h, .13 * h, rgb("4a2a6a"), HD)
        for i, (x, y) in enumerate(((-.5, 1.1), (.1, 1.33), (.62, .95))): s.bead("Acc", b + A(x, y, -.55) * h, .14 * h, rgb("ffffff"), HD)
    add("a_jellyhat", a_jellyhat)
    def a_dorsalsail(s, col="16305e", col2="3fd8f0", z=1.0, n=8, us=(.02, .98), mat="Acc"):
        """one tall fin along the whole back, stretched between glowing rays"""
        rays, W = [], []
        for i in range(n): t = i / (n - 1); p = s.spine(us[0] + (us[1] - us[0]) * t)[0]; L = z * (1.2 + 2.6 * math.sin(PI * (t * .86 + .10)) ** 1.2); d = unit(A(0, 1, .42)); rays.append([p - d * .12 + d * L * k + A(0, 0, .5 * L * k * k * .5) for k in (0, .35, .7, 1)]); W.append(s.rigid(p))
        s.webbed(mat, rays, rgb(col), rgb(col2), W, .12 * z, .26, .90, tip=rgb(col2))
        for r, w in zip(rays, W): s.bead("Glow", r[-1], .17 * z, np.clip(rgb(col2) * 1.1 + .1, 0, 1), w)
    add("a_dorsalsail", a_dorsalsail)
    def a_coralcrown(s, cols=("ff8fa8", "ffb08a", "ff9ad0"), pearl="fff6fb", z=1.0):
        """living coral growing between the ears, with pearls and a shell"""
        h = s.c.hs * z
        for i, x in enumerate((-1.15, -.58, 0, .58, 1.15)):
            q = headtop(s, x, -.35)[0]; e = unit(A(x * .42, 1, .05)); L = (2.4 - .55 * abs(x)) * h; C = rgb(cols[i % 3]); f = unit(A(1, -x * .4, .2)); tip = np.clip(C * .5 + .5, 0, 1); s.pipe("Acc", [q - e * .1, q + e * L * .5 + f * .10 * h, q + e * L], [.24 * h, .19 * h, .12 * h], [C * .86, C, tip], HD, 6)
            for k, (t, sg) in enumerate(((.38, 1), (.58, -1), (.76, 1))): p = q + e * L * t; g = unit(e + f * sg * .95); l = L * (.36 - .07 * k); s.pipe("Acc", [p, p + g * l * .6, p + g * l * .8 + e * l * .35], [.14 * h, .12 * h, .09 * h], [C, C, tip], HD, 5); s.bead("Acc", p + g * l * .8 + e * l * .35, .13 * h, tip, HD)
            s.bead("Acc", q + A(.28 * h, .10 * h, -.32 * h), .22 * h, rgb(pearl), HD)
    add("a_coralcrown", a_coralcrown)
    def a_frill(s, cols=("ff9ad0", "7fe8e0", "a8a4ff"), z=1.0, n=13, L=1.5, t=.16):
        """a wide neck frill of rounded petals, two rows deep"""
        for r, k in ((0, 1.0), (1, .68)):
            _, ax, P, Dn, R = s.ring_at(t + .16 * r, n, .05)
            for i in range(n): s.leaf("Acc", P[i] - Dn[i] * .05, Dn[i] - ax * .55, ax * .6 + Dn[i] * .3, L * z * k, .52 * z * k, rgb(cols[(i + r) % len(cols)]), s.rigid(P[i]), .12, np.clip(rgb(cols[(i + r) % len(cols)]) * .45 + .55, 0, 1))
    add("a_frill", a_frill)
    # ---------------------------------------------------------------------------------------------- jungle and forest
    def a_leafcloak(s, cols=("1f5a38", "2f7a48", "3f9a56"), tip="8fe08a", flower="ff7fc8", z=1.0):
        """big overlapping leaves over the shoulders and back, like a cloak"""
        for i in range(6):
            u = .92 - .90 * i / 5; k = 1.25 - .45 * abs(u - .35)
            for j, x in enumerate((0, 1, -1)):
                if x == 0: h = s.spine(u); d = A(0, .22, 1)
                else: h = s.on("body", s.spine(u)[0] + A(x * 1.25, 12, .25), (0, -1, 0)); d = A(x * .85, -.30, .85)
                w = s.rigid(h[0]); s.leaf("Acc", h[0] + h[1] * (.10 + .05 * i), d, h[1], 2.3 * z * k, .72 * z * k, rgb(cols[(i + j) % 3]), w, .16, rgb(tip) if (i + j) % 2 else mix(cols[(i + j) % 3], tip, .5))
        for u, x in ((.02, .75), (.02, -.75), (.22, 0)): h = s.on("body", s.spine(u)[0] + A(x, 12, 0), (0, -1, 0)); s.flower("Acc", h[0] + h[1] * .34, h[1], .62 * z, flower, s.rigid(h[0]))
    add("a_leafcloak", a_leafcloak)
    def a_frog(s, col="5fd84a", eye="ff5a3a", belly="f4f8b8", z=1.0):
        """a tree frog that has made itself at home on the cat's head"""
        h = s.c.hs * z; q = headtop(s, .25, -.45)[0]; b = q + A(0, .42, 0) * h; C = rgb(col); s.lump("Acc", b, (.72 * h, .50 * h, .82 * h), C, HD, None, 9, 7); s.lump("Acc", b + A(0, -.10, -.30) * h, (.60 * h, .36 * h, .60 * h), rgb(belly), HD, None, 8, 5); s.lump("Acc", b + A(0, .22, -.42) * h, (.58 * h, .36 * h, .48 * h), C * 1.05, HD, None, 8, 6)
        for sx in (1, -1):
            e = b + A(sx * .40, .56, -.50) * h; s.lump("Acc", e, .25 * h, rgb(eye), HD, None, 7, 5); s.lump("Acc", e + A(sx * .05, .01, -.18) * h, (.06 * h, .17 * h, .10 * h), rgb("20161c"), HD, None, 6, 4)
            s.pipe("Acc", [b + A(sx * .55, -.05, .35) * h, b + A(sx * 1.05, .02, .15) * h, b + A(sx * .90, -.34, -.05) * h], [.20 * h, .17 * h, .11 * h], [C, C, C * .95], HD, 5); s.pipe("Acc", [b + A(sx * .45, -.1, -.45) * h, b + A(sx * .80, -.36, -.80) * h], [.13 * h, .10 * h], [C, C], HD, 5)
            for p in (A(sx * .92, -.36, -.12), A(sx * .84, -.38, -.88)): s.lump("Acc", b + p * h, (.24 * h, .09 * h, .24 * h), rgb("ffa23a"), HD, None, 6, 4)
    add("a_frog", a_frog)
    def wisp(s, m, p, r, col, core, w, lean=(0, 0, .3)):
        """a ghost flame: a round body with a curling tongue, and a pale heart"""
        L = np.array(lean, float); s.lump(m, p, r, rgb(col), w, None, 7, 5); s.pipe(m, [p + A(0, .35, 0) * r, p + (A(0, 1.25, 0) + L * .6) * r, p + (A(0, 2.0, 0) + L * 1.6) * r, p + (A(0, 2.5, 0) + L * 1.2) * r], [.88 * r, .58 * r, .26 * r, .02], [rgb(col), rgb(col), mix(col, core, .4), rgb(core)], w, 6); s.lump(m, p + A(0, .02, -.42) * r, r * .66, rgb(core), w, None, 6, 5)
    add("wisp", wisp)
    def a_wisps(s, cols=("3fe0a0",), core="f0fff0", n=5, r=5.0, z=.50, y=1.2):
        """ghost flames that circle the cat"""
        c = s.c; q = A(0, c.hy + y, .2); s.extra["Orbit"] = (q, q + A(0, 1, 0), "Root")
        for i in range(n): a = TAU * i / n + .5; p = q + A(math.cos(a) * r * .82, .9 * math.sin(a * 2), math.sin(a) * r * 1.15); s.wisp("Glow", p, z * (1 if i % 2 else .78), cols[i % len(cols)], core, {"Orbit": 1}, (-math.sin(a) * .5, 0, math.cos(a) * .5))
    add("a_wisps", a_wisps)
    def a_antlers(s, col="7a5232", tip="c89a62", leaf=None, flower=None, glow=None, z=1.0, n=3, mat="Acc", out=1.0):
        """branching antlers; leaves and blossoms can grow on them"""
        k = s.c.hs * z
        for sx in (1, -1):
            b = headtop(s, sx * .62, -.35)[0] - A(0, .12, 0); f = lambda t: b + A(sx * out * (1.55 * t + .35 * math.sin(PI * t)), 3.1 * t, .9 * math.sin(PI * .6 * t)) * k; T = [i / 6 for i in range(7)]; s.pipe(mat, [f(t) for t in T], [(.27 - .19 * t) * k for t in T], [mix(col, tip, t) for t in T], HD, 6)
            for i in range(n):
                t = .28 + .50 * i / max(1, n - 1); p = f(t); g = unit(A(sx * (-.55 if i % 2 else 1.0), 1.0, -.55 if i % 2 else .25)); L = (1.35 - .30 * i) * k; s.pipe(mat, [p, p + g * L * .55 + A(0, .06, 0) * k, p + g * L * .9 + A(0, .35, 0) * k], [.16 * k, .12 * k, .04 * k], [mix(col, tip, t), mix(col, tip, .7), rgb(tip)], HD, 5); e = p + g * L * .9 + A(0, .35, 0) * k
                if leaf: s.leaf("Acc", e - A(0, .1, 0), A(sx * .7, .9, .3), A(0, 0, -1), .95 * k, .30 * k, rgb(leaf), HD, .12, np.clip(rgb(leaf) * 1.25 + .1, 0, 1)); s.leaf("Acc", p + g * L * .4, A(sx * .5, .3, -.8), A(0, 1, 0), .75 * k, .25 * k, rgb(leaf) * .9, HD, .12, rgb(leaf))
                if flower and i != 1: s.flower("Acc", e + A(0, .1, -.12) * k, A(0, .3, -1), .40 * k, flower, HD)
                if glow: s.bead("Glow", e, .15 * k, rgb(glow), HD)
            e = f(1.0)
            if leaf: s.leaf("Acc", e - A(0, .1, 0), A(sx * .3, 1, 0), A(0, 0, -1), 1.05 * k, .34 * k, rgb(leaf), HD, .12, np.clip(rgb(leaf) * 1.25 + .1, 0, 1))
            if glow: s.bead("Glow", e, .18 * k, rgb(glow), HD)
    add("a_antlers", a_antlers)
    def a_minitree(s, bark="6a4a30", leaves=("3f9a4a", "5fc05a", "8fe070"), fruit="fff08a", z=1.0, u=.34):
        """the world tree itself: a little old tree with shining fruit, rooted in the fur of the back"""
        p0 = s.spine(u)[0]; w = s.rigid(p0); C = rgb(bark); f = lambda t: p0 + A(.35 * math.sin(t * 3.4), 3.4 * t, .55 * t) * z; T = [i / 5 for i in range(6)]; s.pipe("Acc", [f(t) - A(0, .25, 0) * (t == 0) for t in T], [z * (.62 - .34 * t) for t in T], [C * (.8 + .3 * t) for t in T], w, 7)
        for i in range(6): a = TAU * i / 6; e = A(math.cos(a), 0, math.sin(a)); h = s.on("body", p0 + e * .72 * z + A(0, 12, 0), (0, -1, 0)); h = h if h[0][1] < p0[1] + 1 else (p0 + e * .6 * z - A(0, .5, 0), 0); s.pipe("Acc", [f(.10), p0 + e * .45 * z + A(0, .30, 0) * z, h[0]], [.22 * z, .20 * z, .06 * z], [C * .85, C * .9, C], w, 5)
        top = f(1.0)
        for x, y, zz, r, k in ((0, .75, 0, 1.45, 1), (1.35, .25, .2, 1.05, 0), (-1.35, .35, -.1, 1.10, 0), (.25, .15, 1.3, 1.0, 0), (-.3, .05, -1.25, .98, 1), (.45, 1.7, .1, .95, 2), (-.75, 1.35, .45, .85, 2)): s.lump("Acc", top + A(x, y, zz) * z, (r * z, r * .82 * z, r * z), rgb(leaves[k]), w, None, 8, 6)
        for i in range(9): a = i * 2.4; y = -.1 + .19 * i; r = 1.95 * math.sqrt(max(.1, 1 - (y - .3) ** 2 / 3)); s.bead("Glow", top + A(math.cos(a) * r, y + .15, math.sin(a) * r) * z, .20 * z, rgb(fruit), w)
    add("a_minitree", a_minitree)
    def a_ammonites(s, col="c8b090", col2="8a7058", z=1.0):
        """ammonites half freed from the stone, on both flanks"""
        for sx in (1, -1):
            for u, y, r in ((.16, .74, 1.15), (.74, .70, .95), (.46, .86, .70)):
                h = s.flank(u, y, sx); n = unit(h[1]); U, V, n = basis(n); w = s.rigid(h[0]); N = 19; P, R, K = [], [], []
                for i in range(N): t = i / (N - 1); a = t * TAU * 2.1 + u * 5; q = r * z * (1 - t) ** .85 * .80; P.append(h[0] + (U * math.cos(a) + V * math.sin(a)) * q + n * (.10 + .30 * t) * z); R.append(max(.05, r * z * .30 * (1 - t) ** .8)); K.append(mix(col, col2, .0 if i % 2 else .55))
                s.pipe("Acc", P, R, K, w, 6)
    add("a_ammonites", a_ammonites)
    # ---------------------------------------------------------------------------------------------- fire and stone
    def a_volcano(s, rock="4a3a42", rock2="2e262e", lava="ff7a1c", hot="ffd24a", z=1.0, u=.42, smoke="8a7f8a"):
        """a real little volcano on the back: a rugged cone, a lake of lava in its crater, streams running down and smoke above it"""
        p0 = s.spine(u)[0]; w = s.rigid(p0); prof = ((-.7, 2.05), (.25, 1.75), (1.0, 1.25), (1.75, .92), (1.95, .80), (1.72, .62)); s.pipe("Acc", [p0 + A(0, y, 0) * z for y, _ in prof], [r * z for _, r in prof], [rgb(rock2), rgb(rock), rgb(rock) * 1.1, mix(rock, lava, .25), mix(rock, lava, .45), rgb(lava)], w, 10)
        s.lump("Glow", p0 + A(0, 1.72, 0) * z, (.64 * z, .16 * z, .64 * z), rgb(hot), w, None, 8, 4)
        for i, (a, L) in enumerate(((.3, 1.0), (2.2, .72), (3.6, 1.0), (5.1, .60))):
            e = A(math.cos(a), 0, math.sin(a)); T = [k / 5 for k in range(6)]; P = []
            for t in T: y = 1.95 - 2.0 * t * L; r = float(np.interp(-y, [-1.95, -1.75, -1.0, -.25, .7], [.80, .92, 1.25, 1.75, 2.05])); P.append(p0 + (e * (r + .02) + A(math.sin(t * 5 + a) * .10, y, 0)) * z)
            s.pipe("Glow", P, [.17 * z, .20 * z, .16 * z, .18 * z, .20 * z, .22 * z], [mix(hot, lava, t) for t in T], w, 5)
        for i in range(8): a = i * 2.4 + .4; r = 1.72 + .12 * (i % 3); s.gem("Acc", p0 + A(math.cos(a) * r, .10 + .28 * (i % 2), math.sin(a) * r) * z, A(math.cos(a), .7, math.sin(a)), .38 * z, .34 * z, rgb(rock) * (1.15 if i % 2 else .9), w, .8, 5)
        for i, (x, y, q, r) in enumerate(((.1, 2.7, .1, .52), (-.35, 3.35, .35, .42), (.25, 3.9, .6, .32), (.0, 4.35, .9, .20))): s.lump("Acc", p0 + A(x, y, q) * z, r * z, rgb(smoke) * (1 + .06 * i), w, None, 7, 5)
    add("a_volcano", a_volcano)
    def a_emberlantern(s, metal="3a3038", glow="ffb03a", z=1.0):
        """a little iron stove lamp hanging from the collar"""
        _, ax, P, Dn, R = s.ring_at(.34, 40, .06); s.tube("Acc", P, .17, rgb(metal), "neck", 5, closed=True); b = P[0] + Dn[0] * .34 - ax * .50; w = s.rigid(P[0]); up = unit(ax + A(0, .4, 0)); u, v, up = basis(up); k = .46 * z
        s.pipe("Glow", [b - up * .45 * z, b + up * .45 * z], [k * .86] * 2, [rgb(glow), rgb("fff0a0")], w, 6); s.pipe("Acc", [b - up * .62 * z, b - up * .42 * z], [k * 1.05, k * 1.1], [rgb(metal)] * 2, w, 6); s.pipe("Acc", [b + up * .42 * z, b + up * .62 * z, b + up * .86 * z], [k * 1.15, k * .9, k * .2], [rgb(metal)] * 3, w, 6)
        for i in range(4): a = TAU * i / 4 + .6; e = u * math.cos(a) + v * math.sin(a); s.pipe("Acc", [b + e * k - up * .45 * z, b + e * k + up * .45 * z], [.055 * z] * 2, [rgb(metal)] * 2, w, 4)
    add("a_emberlantern", a_emberlantern)
    def a_ashcloud(s, col="7a727c", col2="4a424c", bolt="ff8a2a", n=5, z=1.0):
        """a rolling cloud of ash over the back, with volcano lightning in it"""
        for i in range(n):
            h = s.spine(.04 + .92 * i / (n - 1)); w = s.rigid(h[0]); k = z * (1.0 + .25 * math.sin(i * 2.1))
            for x, y, q, r in ((0, .50, 0, .80), (.72, .30, .25, .58), (-.72, .34, -.2, .60), (.2, 1.05, .1, .52)): s.lump("Acc", h[0] + A(x, y, q) * k, r * k, mix(col, col2, .5 if (i + (x > 0)) % 2 else 0), w, None, 7, 5)
            if i % 2 == 0: s.bolt(h[0] + A(.3 * (1 if i else -1), 1.2, 0) * k, unit(A(.35 * (1 if i % 4 else -1), 1, .1)), A(0, 0, -1), 1.9 * k, .42 * k, rgb(bolt), rgb("ffe88a"), w)
    add("a_ashcloud", a_ashcloud)
    def a_flamecollar(s, cols=("ff5a1a", "ff8a2a"), tip="ffe06a", n=12, L=1.5, z=1.0, head=True):
        """flames licking up round the neck, and one tongue on the forehead"""
        _, ax, P, Dn, R = s.ring_at(.24, n, .03)
        for i in range(n): w = s.rigid(P[i]); s.piece("flame", P[i] - Dn[i] * .1, Dn[i] - ax * .7, ax, L * z * (1.15 if i % 2 else .8), .40 * z, rgb(cols[i % len(cols)]), rgb(tip), w, i, i % 2 == 0)
        if head:
            for x, l in ((0, 1.5), (.5, 1.0), (-.5, 1.0)): h = headtop(s, x, -.5); s.piece("flame", h[0] - A(0, .1, 0), A(x * .5, 1, .35), A(0, 0, 1), l * s.c.hs, .34 * s.c.hs, rgb(cols[0]), rgb(tip), HD, 1, True)
    add("a_flamecollar", a_flamecollar)
    # ---------------------------------------------------------------------------------------------- sky and space
    def a_raincloud(s, col="9aa4b8", col2="e8eef8", drop="6ab8ff", bolt="ffe45a", z=1.0):
        """its own small thundercloud, floating above the head"""
        h = s.c.hs * z; q = s.c.H + A(0, 5.3, .7) * s.c.hs
        for x, y, g, r in ((0, .1, 0, 1.05), (1.15, -.10, .1, .80), (-1.15, -.08, 0, .84), (.5, .62, .2, .78), (-.55, .55, -.1, .70), (1.9, -.28, 0, .48), (-1.9, -.26, .1, .50)): s.lump("Acc", q + A(x, y, g) * h, (r * h, r * .80 * h, r * h), mix(col, col2, min(1, max(0, .35 + .6 * y))), HD, None, 8, 6)
        for i, x in enumerate((-1.6, -.8, .85, 1.6)): p = q + A(x, -1.15 - .35 * (i % 2), .1) * h; s.lump("Glow", p, .15 * h, rgb(drop), HD, None, 6, 4); s.pipe("Glow", [p, p + A(0, .42, 0) * h], [.13 * h, .01], [rgb(drop), rgb("e0f4ff")], HD, 5)
        s.bolt(q + A(0, -.55, -.2) * h, A(.12, -1, 0), A(0, 0, -1), 1.35 * h, .34 * h, rgb("ffb81c"), rgb(bolt), HD)
    add("a_raincloud", a_raincloud)
    def shard(s, m, pts, nrm, thick, col, col2, w):
        """a flat piece with a ridge in its middle, closed on both sides; the last corner is the pale one"""
        P = [np.array(p, float) for p in pts]; n = unit(nrm); mid = sum(P) / len(P); cc = np.array([rgb(col)] * (len(P) - 1) + [rgb(col2)] + [np.clip(rgb(col) * 1.12, 0, 1)])
        for q in (1, -1): s.buf(m).add(np.array(P + [mid + n * q * thick]), [(i, (i + 1) % len(P), len(P)) for i in range(len(P))], np.clip(cc * (1 if q > 0 else .85), 0, 1), w, True, out=("dir", n * q))
    add("shard", shard)
    def a_brokenstar(s, col="8a7aff", col2="ffffff", core="fff0b0", r=5.4, z=1.0, y=1.4):
        """the star it fell from: a great five-pointed star behind the head, cracked into drifting pieces"""
        c = s.c; h = c.hs * z; q = c.H + A(0, y, 2.3) * c.hs
        for i in range(5):
            a = TAU * i / 5; e = A(math.sin(a), math.cos(a), 0); f = A(math.cos(a), -math.sin(a), 0); o = q + e * (.55 + .22 * (i % 3)) * h; I = r * .42 * h; tip = o + e * r * h * (1 if i != 1 else .72)
            for k in (1, -1): b = o + f * k * .10 * h; s.shard("Glow" if (i + (k > 0)) % 2 else "Acc", [b + e * .5 * h, b + (e * math.cos(TAU / 10) + f * k * math.sin(TAU / 10)) * I, tip + f * k * .08 * h], A(0, 0, -1), .32 * h, rgb_hex(mix(col, core, .0 if k > 0 else .25)), col2, HD)
        for i in range(6): a = i * 1.05 + .5; s.gem("Glow", q + A(math.sin(a) * 4.9, math.cos(a) * 4.6, .2) * h, A(0, 0, -1), .20 * h, .32 * h, rgb(core), HD, .7, 4)
    add("a_brokenstar", a_brokenstar)
    def a_starburst(s, cols=("ff7a2a", "ffd24a", "ff9ae0"), core="fffbe0", r=5.2, n=16, y=1.2):
        """an exploding star behind the head: three rounds of rays bursting out of a white heart"""
        c = s.c; h = c.hs; q = c.H + A(0, y, 2.2) * h; s.disc("Glow", q, A(0, 0, -1), .02, 2.75 * h, (core, core, cols[1]), HD, 16)
        for i in range(n): a = TAU * i / n; e = A(math.sin(a), math.cos(a), 0); L = (r if i % 4 == 0 else r * .74 if i % 2 == 0 else r * .58) * h; s.crystal("Glow" if i % 2 else "Acc", q + e * 2.3 * h, e, L - 2.0 * h, .34 * h, rgb(cols[i % 4 // 2 if i % 2 == 0 else 2]), HD, 4, .85, rgb("fff8d8"))
        for i in range(8): a = TAU * (i + .5) / 8; s.bead("Glow", q + A(math.sin(a), math.cos(a), 0) * (r * (.92 if i % 2 else .82)) * h, .17 * h, rgb(cols[i % 3]), HD)
    add("a_starburst", a_starburst)
    def a_cloudcrown(s, cols=("ffd8f0", "d8e8ff", "fff0c8"), sun="ffd24a", z=1.0):
        """a heaped crown of clouds with the morning sun coming up behind it"""
        h = s.c.hs * z; q = s.c.H + A(0, 1.75, .1) * s.c.hs
        s.plate("Glow", q + A(0, 1.35, .35) * h, A(0, 0, -1), 1.12 * h, sun, HD, .24 * h)
        for i in range(11): a = -1.35 + 2.7 * i / 10; e = A(math.sin(a), math.cos(a), 0); s.crystal("Glow" if i % 2 else "Metal", q + A(0, 1.35, .35) * h + e * 1.25 * h, e, (.95 if i % 2 == 0 else .62) * h, .15 * h, rgb(sun), HD, 4, .8, rgb("fff8d0"))
        for i, (x, y, g, r) in enumerate(((0, .28, -.35, .78), (.80, .18, -.25, .66), (-.80, .18, -.25, .66), (1.45, -.08, 0, .50), (-1.45, -.08, 0, .50), (.42, .62, 0, .56), (-.42, .60, 0, .56), (0, .2, .7, .8), (.9, .1, .6, .6), (-.9, .1, .6, .6))): s.lump("Acc", q + A(x, y, g) * h, (r * h, r * .82 * h, r * h), rgb("ffffff") * .72 + rgb(cols[i % 3]) * .28, HD, None, 8, 6)
    add("a_cloudcrown", a_cloudcrown)
    def a_cloudlets(s, cols=("ffd8f0", "d8e8ff", "fff0c8"), n=5, r=5.6, z=1.0, y=-.6, star="ffd86a"):
        """small clouds drifting round the cat, each with a golden star on it"""
        c = s.c; q = A(0, c.hy + y, .2); s.extra["Orbit"] = (q, q + A(0, 1, 0), "Root"); W = {"Orbit": 1}
        for i in range(n):
            a = TAU * i / n + .3; p = q + A(math.cos(a) * r * .82, .8 * math.sin(a * 2), math.sin(a) * r * 1.12); t = A(-math.sin(a), 0, math.cos(a))
            for k, (x, y_, g) in enumerate(((0, 0, .62), (.62, -.10, .44), (-.62, -.12, .46), (.1, .34, .42))): s.lump("Acc", p + (t * x + A(0, y_, 0)) * z, (g * z,) * 3, rgb("ffffff") * .70 + rgb(cols[i % 3]) * .30, W, None, 7, 5)
            if star: s.star3(p + A(0, .95, 0) * z, A(math.cos(a), 0, math.sin(a)), .42 * z, rgb(star), W, True)
    add("a_cloudlets", a_cloudlets)
    def a_comet(s, col="8fe4ff", col2="ffffff", n=3, r=5.0, z=1.0, y=1.0):
        """little comets with long tails, racing round the cat"""
        c = s.c; q = A(0, c.hy + y, .2); s.extra["Orbit"] = (q, q + A(0, 1, 0), "Root"); W = {"Orbit": 1}; f = lambda a, k: q + A(math.cos(a) * r * .84, .8 * math.sin(a + k * 2.1), math.sin(a) * r * 1.12)
        for i in range(n):
            a0 = TAU * i / n; T = [k / 8 for k in range(9)]; s.pipe("Glow", [f(a0 - 1.15 * t, i) for t in T], [z * .34 * (1 - t) ** 1.1 + .01 for t in T], [mix(col2, col, min(1, t * 1.6)) for t in T], W, 5); s.lump("Glow", f(a0, i), .44 * z, rgb(col2), W, None, 8, 6)
    add("a_comet", a_comet)
    # ---------------------------------------------------------------------------------------------- masks (also worn at the Tokyo festival)
    def a_mask(s, kind="fox", side=1, col="fdf8f0", mark="d8342a", trim="f2c14e", z=1.0):
        """a festival mask pushed up on the side of the head"""
        h = s.c.hs * z; p = s.on("head", s.c.H + A(side * 9, 5.6, -3.4) * h, -A(side * 9, 5.6, -3.4)); n = unit(p[1] + A(0, .1, -.25)); up = unit(A(-side * .15, 1, .1) - n * (n @ A(-side * .15, 1, .1))); r = np.cross(up, n); o = p[0] + n * .20 * h; M = np.stack([r, up, n], 1); at = lambda x, y, d=0: o + (r * x + up * y + n * d) * h
        C = rgb(col); K = rgb(mark); s.lump("Acc", o, (1.02 * h, .98 * h, .40 * h), C, HD, M, 10, 6); s.lump("Acc", at(0, -.42, .26), (.46 * h, .36 * h, .42 * h), C, HD, M, 8, 5); s.lump("Acc", at(0, -.30, .66), (.13 * h, .10 * h, .08 * h), rgb("2a1a20"), HD, M, 6, 4)
        for q in (1, -1):
            s.leaf("Acc", at(q * .58, .62, .02), up + r * q * .22, n, (1.05 if kind == "fox" else .62) * h, .36 * h, C, HD, .08, K); a, b = at(q * .22, .16, .37), at(q * .68, .38, .22); s.pipe("Acc", [a, (a + b) / 2 + up * .10 * h, b], [.03 * h, .075 * h, .03 * h], [rgb("2a1a20")] * 3, HD, 4)
            for y in (-.22, -.42): s.pipe("Acc", [at(q * .42, y, .30), at(q * .86, y + .10, .12)], [.055 * h, .02 * h], [K, K], HD, 4)
        s.gem("Acc", at(0, .56, .30), n, .15 * h, .24 * h, K, HD, .3, 6, up=up)
        if trim: s.tube("Metal", [at(math.cos(a) * 1.0, math.sin(a) * .96, .02) for a in (TAU * i / 14 for i in range(14))], .06 * h, rgb(trim), HD, 4, closed=True)
        for q in (1, -1): s.pipe("Acc", [at(-side * .8, .2 * q, -.02), at(-side * 1.1, -.5 * q - .4, .02), at(-side * 1.0, -1.3 - .4 * q, .12)], [.07 * h, .08 * h, .05 * h], [K, K, K * .85], HD, 4)
    add("a_mask", a_mask)
def rgb_hex(c): return "%02x%02x%02x" % tuple(int(round(min(1, max(0, x)) * 255)) for x in c)
