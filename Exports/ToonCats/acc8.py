# What the Glowworm Grotto Cat wears (owner request 2026-12-24, second Secret cat of the cavern): dripstone horns and a stone ridge with
# glowing glowworm threads hanging from them. Installed after acc7.py by toon.py.
import math, numpy as np
from anatomy import A, unit
from coat import rgb
from acc3 import HD, PI
from acc5 import mix
def install(D, C_, coatm):
    add = lambda n, f: setattr(D, n, f)
    def thread(s, p, L, k, w, col, tip, n=4, silk="b9a8dc"):
        """one glowworm thread: a pale silk line with beads of light that grow towards a drop at its end"""
        p = np.array(p, float); s.pipe("Acc", [p + A(0, .1, 0) * k, p - A(0, L, 0)], [.045 * k] * 2, [rgb(silk)] * 2, w, 3)
        for i in range(n): t = (i + 1) / (n + .35); s.bead("Glow", p - A(0, L * t, 0), (.10 + .07 * t) * k, mix(col, tip, .15 + .5 * (i % 2)), w)
        e = p - A(0, L, 0); s.pipe("Glow", [e + A(0, .30, 0) * k, e, e - A(0, .20, 0) * k], [.03 * k, .20 * k, .13 * k], [rgb(tip), rgb(col), rgb(tip)], w, 6)
    add("thread", thread)
    def a_grottohorns(s, col="6b6078", tip="d8cfe4", glow="b8ff3a", pale="f6ffc4", z=1.0, out=3.0, up=2.5, Ls=(1.5, 2.3, 1.8, 2.7)):
        """two boughs of dripstone that sweep up and out, with glowworm threads hanging from them beside the face"""
        k = s.c.hs * z
        for sx in (1, -1):
            b = s.headtop(sx * .72, -.25)[0] - A(0, .22, 0); f = lambda t: b + A(sx * out * (.62 * t + .38 * t * t), up * math.sin(PI * .58 * t), .55 * math.sin(PI * .7 * t)) * k
            T = [i / 8 for i in range(9)]; s.pipe("Acc", [f(t) for t in T], [(.58 - .36 * t) * (1.16 if i % 2 else .92) * k for i, t in enumerate(T)], [mix(col, tip, t * .8 + (.12 if i % 2 else 0)) for i, t in enumerate(T)], HD, 7)
            for t, h in ((.26, 1.75), (.50, 1.35), (.76, .95)): p = f(t); s.pipe("Acc", [p - A(0, .1, 0) * k, p + A(sx * .06, h * .5, 0) * k, p + A(sx * .12, h, .04) * k], [.34 * k * (1.15 - t * .5), .21 * k, .02], [mix(col, tip, t * .6), mix(col, tip, .6), rgb(tip)], HD, 6)
            for t, L in zip((.60, .74, .88, 1.0), Ls): s.thread(f(t) - A(0, .08, 0) * k, L * k, k, HD, glow, pale, 3 if L < 1.7 else 4)
    add("a_grottohorns", a_grottohorns)
    def a_grottoback(s, col="6b6078", tip="d8cfe4", glow="b8ff3a", pale="f6ffc4", n=6, z=1.0):
        """a ridge of small stalagmites along the back and glowworm threads lying down both flanks"""
        c = s.c
        for i in range(n):
            u = .22 + .72 * i / (n - 1); q = s.on("body", (0, c.hy + 9, c.zf + u * (c.zb - c.zf)), (0, -1, 0)); p = q[0]; w = s.rigid(p); H = (2.1 if i % 2 == 0 else 1.45) * z * (1.1 - .3 * u)
            for dx, h in ((0, 1.0), (.52, .55), (-.52, .60)): b = p + A(dx, -.16, .10 * (1 if dx else 0)); s.pipe("Acc", [b, b + A(dx * .2, H * h * .5, .10), b + A(dx * .35, H * h, .24)], [.50 * h ** .5 * z, .29 * h ** .5 * z, .02], [rgb(col), mix(col, tip, .5), rgb(tip)], w, 6)
        for sx in (1, -1):
            for j, (u, h0, m) in enumerate(((.10, .90, 4), (.30, .92, 3), (.50, .92, 5), (.70, .92, 3), (.88, .90, 4))):
                P = [s.flank(u + .012 * math.sin(i * 2.1), h0 - .105 * i, sx) for i in range(m)]
                for i, q in enumerate(P): s.bead("Glow", q[0] + q[1] * .07, (.16 + .04 * i) * z, mix(glow, pale, .5 * (i % 2)), s.rigid(q[0]))
    add("a_grottoback", a_grottoback)
