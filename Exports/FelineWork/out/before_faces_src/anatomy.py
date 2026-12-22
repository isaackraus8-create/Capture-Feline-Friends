# The feline builder, part 1: anatomy. Turns a species description into clay shapes (sdf.py) and a skeleton.
# Studs; x side (+x = the "L" side), y up, z back; the cat faces -z.
import math, random
import numpy as np
from sdf import Ell, Cone, Sculpt, frame, smin

A = lambda *v: np.array(v, float)
def unit(v): v = np.array(v, float); return v / np.linalg.norm(v)
def nss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def field(shapes, p):
    out = np.full(len(p), 1e3)
    for s, k in shapes: out = smin(out, s.d(p), k)
    return out
def lock(a, d, L, r=0.45, tip=0.05):
    a = np.array(a, float); return Cone(tuple(a), tuple(a + unit(d) * L), r, tip)
def catmull(pts, rad, per=8):
    p = [np.array(q, float) for q in pts]; p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]; out, rr = [], []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for j in range(per):
            t = j / per
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
            rr.append(rad[i - 1] + (rad[i] - rad[i - 1]) * t)
    return out + [p[-2]], rr + [rad[-1]]

BASE = dict(
    leg=1.0,          # leg length
    length=1.0,       # body length
    girth=1.0,        # body width and depth
    chest=1.0, waist=1.0, hips=1.0,   # each part's own girth
    shoulder=0.0,     # shoulder-blade hump over the back (big cats)
    limb=1.0,         # leg thickness
    thigh=1.0, paw=1.0,
    neck=1.0, neckw=1.0, carry=0.0,   # neck length, thickness, and how low/forward the head is carried
    head=1.0, headw=1.0, skull=1.0,   # head size, width, skull height
    cheek=1.0, brow=1.0, jaw=1.0,
    muzzle=1.0, muzzlew=1.0, nose=1.0,        # muzzle length, width; nose size
    ear=1.0, earw=1.0, earround=0.0, earout=0.0, earside=0.0, tuft=0.0,
    fluff=0.35,       # chest, belly and leg feathering
    cheekfur=0.4,     # cheek points
    mane=0.0, manelen=1.0, manetop=1.0,
    shag=0.0,         # long coat over the back and flanks
    tail="curl", taill=1.0, tailw=1.0, tailend="taper",
    eye=1.0, eyeh=1.0, eyetilt=0.24, eyex=1.0, eyey=0.0,
    eround=0.2, lid=0.0, wing=1.0,    # eye outline almond 0 .. round 1, how far the lid hangs, lash flick
    cheeky=0.0, bridgew=1.0, nosew=1.0, smile=0.0, fl="m",   # cheekbone height, nose bridge width, nose width, mouth corners, face markings (coat.facelines)
)
TAILS = {   # path offsets from the tail root (y, z), in studs
    "curl": [(0, 0), (-.9, 2.1), (-.9, 4.1), (.5, 5.7), (2.7, 6.2), (4.4, 5.5)],
    "up":   [(0, 0), (.1, 2.0), (1.7, 3.5), (3.9, 4.0), (6.0, 3.6), (7.6, 2.9)],
    "low":  [(0, 0), (-1.6, 1.8), (-3.3, 3.2), (-4.3, 5.0), (-4.0, 6.9), (-2.7, 8.1)],
    "scorpion": [(0, 0), (.6, 2.2), (2.8, 3.6), (5.4, 3.4), (7.2, 1.6), (7.7, -.8)],
    "bob":  [(0, 0), (.05, .55), (.2, 1.1), (.45, 1.6), (.75, 2.05), (1.1, 2.4)],
    "level": [(0, 0), (-.3, 2.0), (-.3, 4.0), (.3, 5.9), (1.4, 7.4), (2.9, 8.3)],
}

class Cat:
    def __init__(s, params):
        a = dict(BASE); a.update(params); s.a = a
        g = lambda k: a[k]
        s.rnd = random.Random(7)
        hy = 2.0 + 6.9 * g("leg"); s.hy = hy                       # middle of the chest
        s.zf, s.zb = -3.25 * g("length"), 3.45 * g("length")
        gi = g("girth")
        s.fx, s.bx = 1.40 * gi * g("chest") ** .5, 1.48 * gi * g("hips") ** .5
        l = hy / 8.9                                                # legs scale with the height
        s.F = dict(sh=(hy - .2, s.zf + .1), el=(hy * .56, s.zf + .22), wr=(1.3, s.zf - .18), pz=s.zf - .62)
        s.B = dict(hip=(hy + .1, s.zb), kn=(hy * .54, s.zb - 1.0), hk=(hy * .32, s.zb + 1.25), an=(1.1, s.zb + 1.0), pz=s.zb + .55)
        # neck and head
        s.NB = A(0, hy + 1.0, s.zf - .15)
        n = g("neck"); c = g("carry")
        s.NT = s.NB + A(0, 2.5 * n - 1.3 * c, -1.0 * n - 1.0 * c)
        hs = 1.05 * g("head"); s.hs = hs
        s.H = s.NT + A(0, 1.12 * hs, -.90 * hs)
        # tail
        s.troot = A(0, hy + .80, s.zb + 1.55 * gi ** .5)
        L = g("taill")
        s.T = [s.troot + A(0, y * L, z * L) for y, z in TAILS[g("tail")]]
        w = g("tailw"); e = g("tailend")
        r0 = .95 * w
        s.TR = {"taper": [r0, .82*w, .76*w, .72*w, .66*w, .5*w], "club": [r0, .85*w, .85*w, .9*w, .98*w, .95*w],
                "plume": [r0, 1.05*w, 1.35*w, 1.5*w, 1.2*w, .5*w], "tuft": [r0*.9, .62*w, .55*w, .5*w, .48*w, .5*w],
                "puff": [r0, w, 1.1*w, 1.2*w, 1.25*w, 1.1*w]}[e]
        # ears
        s.EARS = {}
        eh = 2.9 * g("ear"); s.EL = eh
        for sx in (1, -1):
            b = s.H + hs * A((1.42 + .25 * g("earside")) * sx * g("headw"), (1.2 - .45 * g("earside")) * g("skull"), .3)
            ax = unit((( .33 + .5 * g("earout")) * sx, 1, .06)); Fm = frame(ax, forward=(.62 * sx, 0, -1))
            if Fm[2, 2] > 0: Fm[:, 2] *= -1; Fm[:, 0] *= -1
            s.EARS[sx] = (b, ax, Fm)

    # ---------------------------------------------------------------- shapes: lists of (shape, blend radius)
    def torso(s):
        g = s.a.get; gi = g("girth"); hy, zf, zb = s.hy, s.zf, s.zb; c, w, h = gi * g("chest"), gi * g("waist"), gi * g("hips")
        ln = g("length")
        o = [(Ell((0, hy - .2, zf + .6), (4.4 * c, 5.3 * c, 4.9 * ln)), 0),
             (Ell((0, hy + .05, zf + 3.0 * ln), (4.05 * w, 4.35 * w, 5.6 * ln)), 1.6),
             (Ell((0, hy + .3, zb - 1.7 * ln), (3.7 * w, 3.6 * w, 4.0 * ln)), 1.6),
             (Ell((0, hy + .2, zb + .2), (4.2 * h, 4.1 * h, 4.3)), 1.6),
             (Cone(tuple(s.NB + A(0, -.3, .3)), tuple(s.NT), 2.0 * g("neckw") * c ** .5, 1.6 * g("neckw") * s.hs ** .5), 1.4),
             (Ell((0, hy + .15, zf - 1.25 * c), (3.2 * c, 4.9 * c, 2.9), (-10, 0, 0)), 1.0)]
        if g("shoulder") > 0:
            for sx in (1, -1): o.append((Ell((.95 * sx * c, hy + 1.9 * c, zf + .75), (1.5, 1.7 + g("shoulder"), 2.4), (12, 0, 0)), .9))
        return o
    def fur(s):
        g = s.a.get; r = random.Random(4); o = []; f = g("fluff"); c = g("girth") * g("chest"); hy, zf = s.hy, s.zf
        if f > .15:                                              # chest locks
            front = zf - 2.35 * c
            for y, xs, L in ((1.7, (-.9, -.3, .3, .9), 1.0), (.5, (-1.1, -.55, 0, .55, 1.1), 1.2), (-.7, (-.8, -.27, .27, .8), 1.3), (-1.5, (-.4, 0, .4), 1.2)):
                for x in xs:
                    z = front + .35 * abs(x) ** 1.5 + (.5 if y < -1 else 0) + (.25 if y < 0 else 0)
                    o.append((lock((x * c, hy + y * c, z + .3), (x * .15, -1, -.12 - .22 * f), L * (.75 + .7 * f) * r.uniform(.9, 1.1), .36 + .22 * f), .22))
        if f > .55:                                              # elbows, thighs, belly
            for sx in (1, -1):
                for dx in (-.4, .05, .5):
                    o.append((lock((s.fx * sx + dx, s.F["el"][0] + 1.0, zf + .5), (.1 * dx, -1, .55), .75 * (.5 + f), .5), .5))
                    if f > .95: o.append((lock((s.bx * sx + dx, s.B["kn"][0] + 1.2, s.zb + 1.2), (.1 * dx, -1, .35), .8 * (.5 + f), .55), .55))
        if f > .6:
            n = 6
            for i in range(n):
                for x in (-.5, .5):
                    z = zf + 2 + (s.zb - zf - 3) * i / (n - 1)
                    o.append((lock((x * c, hy - 1.55 * c, z), (x * .25, -.8, .8), .75 * f + .2, .6), .5))
        sh = g("shag")
        if sh > 0:                                               # a long coat: soft overlapping locks down the flanks
            for row, (ang, L) in enumerate(((25, .8), (52, .95), (80, 1.1), (105, 1.1))):
                for i in range(7):
                    z = zf + .2 + (s.zb + .9 - zf) * (i + .5 * (row % 2)) / 7
                    w = 2.0 * g("girth") * (g("chest") if z < 0 else g("hips"))
                    for sx in (1, -1):
                        a = math.radians(ang); p = (math.sin(a) * w * sx, hy + .2 + math.cos(a) * w, z)
                        o.append((lock(p, (sx * .28 * math.cos(a) + sx * .22, -.75, .8), L * (.55 + .8 * sh), .72), .75))
        # nape
        k = max(f, g("mane"))
        if k > .3:
            for t in (.25, .55, .85):
                q = s.NB + (s.NT - s.NB) * t + A(0, .3, 1.45 * g("neckw"))
                for x in (-.9, -.3, .3, .9):
                    o.append((lock(q + A(x, -.25 * abs(x), -.25 * abs(x)), (x * .25, -.55, 1), .55 + .5 * k, .42), .25))
        return o
    def maneshape(s):
        """Lion and lynx-like neck fur: rings of broad locks lying back from the face over the neck and chest."""
        g = s.a.get; m = g("mane")
        if m <= 0: return []
        r = random.Random(11); o = []; ax = unit(s.H - s.NB); up = unit(np.cross((1, 0, 0), ax)); up = up if up[1] > 0 else -up
        L = 2.3 * g("manelen") * (.5 + .6 * m); c = s.hs
        o.append((Ell(tuple(s.NB * .5 + s.NT * .5 + A(0, .15, .1)), (4.4 * c * (.75 + .3 * m), 4.4 * (.75 + .3 * m), 3.9)), .8))
        for ring, (t, R, n, ll) in enumerate(((1.0, 2.1, 11, .85), (.55, 2.3, 11, 1.05), (.1, 2.25, 11, 1.2), (-.35, 1.9, 9, 1.25))):
            q = s.NB + (s.H - s.NB) * t * .8 + A(0, 0, .5)
            for i in range(n):
                a = 2 * math.pi * (i + .5 * (ring % 2)) / n
                d = A(1, 0, 0) * math.sin(a) + up * math.cos(a)
                if ring == 3 and math.cos(a) > .2: continue
                k = 1 if math.cos(a) < .3 else g("manetop")
                p = q + d * R * c * (.62 + .3 * m)
                dirn = d * .75 + A(0, -.75, 0) - ax * .55 + (A(0, 0, .5) if math.cos(a) > 0 else A(0, 0, -.1))
                o.append((lock(p, dirn, L * ll * k * r.uniform(.88, 1.12), .86 * c, .05), .22))
        return o
    def paws(s, x, z):
        p = s.a["paw"]
        o = [(Ell((x, .68 * p, z), (1.92 * p, 1.5 * p, 2.15 * p)), .5)]
        for ox, oz in ((-.64, .2), (-.215, -.06), (.215, -.06), (.64, .2)):
            o.append((Ell((x + ox * p, .52 * p, z + (-.93 + oz) * p), (.64 * p, 1.08 * p, .98 * p)), .1))
        return o
    def front(s, sx):
        x = s.fx * sx; f = s.F; t = s.a["limb"]
        return [(Ell((x * .95, f["sh"][0] - .55, f["sh"][1] + .05), (2.3 * t, s.hy * .52, 3.5 * t), (6, 0, 0)), 1.0), (Cone((x, f["sh"][0], f["sh"][1]), (x, *f["el"]), 1.42 * t, 1.06 * t), .9),
                (Cone((x, *f["el"]), (x, *f["wr"]), 1.06 * t, .74 * t), .5)] + s.paws(x, f["pz"])
    def back(s, sx):
        x = s.bx * sx; b = s.B; t = s.a["limb"]; th = s.a["thigh"] * t
        return [(Ell((x, (b["hip"][0] * .6 + b["kn"][0] * .4), s.zb - .30), (2.6 * th, (b["hip"][0] - b["kn"][0]) * 1.22, 4.4 * th), (8, 0, 0)), 1.1),
                (Cone((x, b["kn"][0] + 1.6, s.zb - .45), (x, *b["kn"]), 1.38 * th, 1.05 * t), .9),
                (Cone((x, *b["kn"]), (x, *b["hk"]), 1.05 * t, .68 * t), .7),
                (Cone((x, *b["hk"]), (x, *b["an"]), .68 * t, .74 * t), .4)] + s.paws(x, b["pz"])
    def tail(s):
        pts, rad = catmull(s.T, s.TR)
        o = [(Cone(tuple(pts[i]), tuple(pts[i + 1]), rad[i], rad[i + 1]), .7 if i == 0 else .05) for i in range(len(pts) - 1)]
        s.tailpts, s.tailrad = pts, rad
        e = s.a["tailend"]; w = s.a["tailw"]; r = random.Random(3)
        if e == "plume":                                         # feathery locks sweeping toward the tip
            for i in range(6, len(pts) - 1, 2):
                d = unit(pts[i + 1] - pts[i])
                for k in range(5):
                    a = k / 5 * 2 * math.pi + i; u = unit(np.cross(d, (1, 0, 0))); q = A(1, 0, 0) * math.cos(a) + u * math.sin(a)
                    o.append((lock(pts[i] + q * rad[i] * .62, d + q * .22, 1.6 * w, .5 * w, .05), .4))
            d = unit(pts[-1] - pts[-2])
            for k in range(5):
                a = k / 5 * 2 * math.pi; u = unit(np.cross(d, (1, 0, 0))); q = A(1, 0, 0) * math.cos(a) + u * math.sin(a)
                o.append((lock(pts[-1] + q * .22 * w, d + q * .10, (1.5 + .35 * (k % 2)) * w, .42 * w, .05), .35))
        if e == "tuft":                                          # a lion's tail tuft
            d = unit(pts[-1] - pts[-3])
            o.append((Ell(tuple(pts[-1] + d * .35), (1.7 * w, 1.7 * w, 1.7 * w)), .4))
            for k in range(8):
                a = k / 8 * 2 * math.pi; u = unit(np.cross(d, (1, 0, 0))); q = A(1, 0, 0) * math.cos(a) + u * math.sin(a)
                o.append((lock(pts[-1] + q * .5 * w, d + q * .3, r.uniform(1.4, 1.9) * w, .5 * w, .05), .3))
        return o
    def bodyparts(s):
        return dict(torso=s.torso(), FL=s.front(1), FR=s.front(-1), BL=s.back(1), BR=s.back(-1), tail=s.tail())
    def skullshape(s):
        g = s.a.get; h, H = s.hs, s.H
        return Ell(tuple(H + A(0, .25, .15) * h), (4.7 * h * g("headw"), 4.0 * h * g("skull"), 4.3 * h))
    def ear_cut(s, sx):
        b, a, F = s.EARS[sx]; w = s.a["earw"] * s.a["ear"] ** .3; r = s.a["earround"]; L = s.EL
        return Cone(tuple(b + a * .35 + F[:, 2] * .42), tuple(b + a * (L * (1 - .3 * r) - .35) + F[:, 2] * .12), .98 * w, .03 + .55 * r * w, frame=F, squash=(1, 1, .36))
    def headish(s):
        g = s.a.get; h, H = s.hs, s.H; mz, mw = g("muzzle"), g("muzzlew")
        return [(Ell(tuple(H + A(0, .1, 0) * h), (4.7 * h * g("headw"), 4.3 * h, 4.6 * h)), 0), (Ell(tuple(H + A(0, -1.0, -2.0 * mz ** .5) * h), (1.9 * mw * h, 1.2 * h, 1.6 * h)), .6)]
    def head_sculpt(s, res=.045):
        g = s.a.get; h, H = s.hs, s.H; w = g("headw"); mz, mw = g("muzzle"), g("muzzlew"); fz = -2.38 - .85 * (mz - 1)
        ext = 3.6 * h * max(1, w) + 1.1 * g("cheekfur") + (1.6 if g("mane") >= .5 else 0); up = 3.0 * h + s.EL + 1.2 * g("tuft")
        sc = Sculpt(H + A(-ext - .9 * g("earout") * s.EL, -3.4 * h - g("cheekfur"), -4.2 * h * max(1, mz)), H + A(ext + .9 * g("earout") * s.EL, up, 3.6 * h), res, minpad=1.5)
        def E(c, sz, k, r=(0, 0, 0)): sc.add(Ell(tuple(H + A(*c) * h), tuple(A(*sz) * h), r), k * h)
        sc.add(s.skullshape(), 0)
        ck, bw = g("cheek"), g("brow")
        for sx in (1, -1):
            E((1.1 * sx * w, -.75 + g("cheeky"), -.5), (2.5 * ck, 2.1 * ck, 2.7), .9, (0, 12 * sx, 0))
            E((.92 * sx * w, .56, -1.42), (1.7, .60 * bw ** .4, .95), .7, (0, 0, 13 * sx)); E((1.52 * sx * w, -.62 + 1.5 * g("cheeky"), -1.05), (1.15 * ck, .72 * ck, 1.5), .55, (0, 32 * sx, 10 * sx)); E((.95 * sx * w, -1.38, -.75), (1.1 * g('jaw'), .8 * g('jaw'), 2.3), .6, (0, 18 * sx, 0))
        E((0, -.36, -1.85 - .5 * (mz - 1)), (.80 * g("bridgew") * mw ** .5, .95 * g("bridgew") ** .3, 1.9 * mz), .60, (-26, 0, 0))
        E((0, -1.06, fz + .06), (1.55 * mw, 1.05, 1.55 * mz), .6)
        for sx in (1, -1): E((.34 * sx * mw, -1.18, fz - .20), (.92 * mw, .80, .95), .25)
        E((0, -1.62, fz + .22), (1.0 * mw * g("jaw"), .66 * g("jaw"), 1.05), .35)
        f = g("cheekfur")
        if f > .05:
            for sx in (1, -1):
                for y, out, dy, L, z in ((.15, 1.72, 0, .95, .15), (-.35, 1.72, -.15, 1.15, 0), (-.85, 1.6, -.4, 1.25, -.1), (-1.3, 1.25, -.75, 1.15, -.2)):
                    sc.add(lock(H + A(out * sx * w, y, z) * h, (sx, dy, .85), L * h * (.30 + 1.1 * f), .66 * h, .05), .45)
                for y, out, z, dy in ((.3, 1.5, .95, -.15), (-.4, 1.5, .95, -.35), (-1.05, 1.2, .8, -.65)):
                    sc.add(lock(H + A(out * sx * w, y, z) * h, (.7 * sx, dy, .9), 1.15 * h * (.28 + 1.1 * f), .66 * h, .05), .45)
        mn = g("mane")
        if mn >= .5:                                             # a real mane also frames the face: two rings of locks standing out from the back of the head
            r = random.Random(5)
            for z, R, LL, n, off in ((.55, 1.75, 1.45, 15, 0), (1.15, 1.70, 1.75, 14, .5)):
                for i in range(n):
                    t = 2 * math.pi * (i + off) / n; sx_, cy = math.sin(t), math.cos(t)
                    q = H + A(R * w * sx_, .10 + 1.55 * g("skull") * cy, z) * h; L_ = LL * h * (.35 + .75 * mn) * g("manelen") ** .5 * r.uniform(.88, 1.12) * (1.15 if cy < 0 else .85)
                    sc.add(lock(q, (sx_, cy - .30, .55), L_, .78 * h, .05), .22)
        rd = g("earround"); ew = g("earw") * g("ear") ** .3
        for sx in (1, -1):
            b, a, F = s.EARS[sx]; L = s.EL
            sc.add(Cone(tuple(b), tuple(b + a * L * (1 - .25 * rd)), 1.34 * ew, .06 + .72 * rd * ew, frame=F, squash=(1, 1, .55)), .5)
            sc.cut(s.ear_cut(sx), .16)
            if g("tuft") > 0:
                tp = b + a * L * .9
                for q in (-.12, .06): sc.add(lock(tp + F[:, 0] * q, a + F[:, 0] * q * 1.5, 1.25 * g("tuft"), .17, .03), .12)
        sk = s.skullshape(); sk.r = sk.r + .01; sc.add(sk, .30)
        if getattr(s, 'EYES', None): import eyes; eyes.carve(sc, s)
        return sc
    def body_sculpt(s, res=.075):
        g = s.a.get; w = 3.2 * max(1, g("girth") * max(g("chest"), g("hips"))) + 1.0 + 2.6 * g("mane"); pts = np.array(s.T); m = 1.2 + 1.9 * g("tailw")
        lo = A(-w, -.35, min(s.zf - 4.6 - g("mane") * 2.5, s.NT[2] - 2.6)); hi = A(w, max(s.NT[1] + 2.6 + g("mane") * 2.2, pts[:, 1].max() + m), pts[:, 2].max() + m)
        sc = Sculpt(lo, hi, res, minpad=1.8)
        for grp in list(s.bodyparts().values()) + [s.fur(), s.maneshape()]:
            for sh, k in grp: sc.add(sh, k)
        return sc

    # ---------------------------------------------------------------- skeleton (same 29 bones for every cat)
    def bones(s):
        hy, zf, zb = s.hy, s.zf, s.zb; T = [tuple(map(float, q)) for q in s.T]; f, b = s.F, s.B; t = lambda v: tuple(float(q) for q in v)
        ln = s.a["length"]
        o = {"Root": ((0, 0, .6), (0, 2, .6), None), "Hips": ((0, hy + .3, zb + .3), (0, hy + .3, 1.4 * ln), "Root"),
             "Spine": ((0, hy + .3, 1.4 * ln), (0, hy + .2, -1.2 * ln), "Hips"), "Chest": ((0, hy + .2, -1.2 * ln), (0, hy + .5, zf - .2), "Spine"),
             "Neck": (t(s.NB), t(s.NT), "Chest"), "Head": (t(s.NT), t(s.H + A(0, 2.0, .3)), "Neck")}
        for S, sx in (("L", 1), ("R", -1)):
            e, a, _ = s.EARS[sx]; o["Ear" + S] = (t(e + a * .3), t(e + a * s.EL * .9), "Head")
            x = s.fx * sx
            o["Shoulder" + S] = ((1.0 * sx, hy + 1.3, zf + .7), (x, *f["sh"]), "Chest"); o["UpperArm" + S] = ((x, *f["sh"]), (x, *f["el"]), "Shoulder" + S)
            o["Forearm" + S] = ((x, *f["el"]), (x, *f["wr"]), "UpperArm" + S); o["PawF" + S] = ((x, *f["wr"]), (x, .4, f["pz"] - 1.0), "Forearm" + S)
            x = s.bx * sx
            o["Thigh" + S] = ((1.2 * sx, *b["hip"]), (x, *b["kn"]), "Hips"); o["Shin" + S] = ((x, *b["kn"]), (x, *b["hk"]), "Thigh" + S)
            o["Hock" + S] = ((x, *b["hk"]), (x, *b["an"]), "Shin" + S); o["PawB" + S] = ((x, *b["an"]), (x, .4, b["pz"] - .8), "Hock" + S)
        for i in range(5): o["Tail%d" % (i + 1)] = (T[i], T[i + 1], "Hips" if i == 0 else "Tail%d" % i)
        return o
    def weights(s, p):
        """Skin weights for body points, from how deep each point is in each limb (at most four bones each)."""
        bs = s.bones(); names = [k for k in bs if k != "Root"]; W = {k: np.zeros(len(p)) for k in names}
        def segd(a, b):
            a, b = np.array(a, float), np.array(b, float); ab = b - a
            t = np.clip((p - a) @ ab / (ab @ ab), 0, 1); return np.linalg.norm(p - a - t[:, None] * ab, axis=1)
        def share(group, amount, pw):
            w = np.stack([1 / (segd(bs[g][0], bs[g][1]) ** pw + 1e-6) for g in group]); w /= w.sum(0)
            for g, x in zip(group, w): W[g] += x * amount
        bp = s.bodyparts(); core = field(bp["torso"], p); rest = np.ones(len(p))
        limbs = [("FL", ["UpperArmL", "ForearmL", "PawFL"]), ("FR", ["UpperArmR", "ForearmR", "PawFR"]), ("BL", ["ThighL", "ShinL", "HockL", "PawBL"]),
                 ("BR", ["ThighR", "ShinR", "HockR", "PawBR"]), ("tail", ["Tail%d" % i for i in range(1, 6)])]
        fl = [field(bp[k], p) for k, _ in limbs]
        for i, (_, group) in enumerate(limbs):
            other = np.min([d for j, d in enumerate(fl) if j != i], axis=0)
            f = nss(-.1, 1.5, core - fl[i]) * nss(-.3, .3, other - fl[i]); rest = np.clip(rest - f, 0, 1); share(group, f, 6)
        up = (p - s.NB) @ (s.NT - s.NB) / ((s.NT - s.NB) @ (s.NT - s.NB))
        nk = nss(.55, 1.05, up) * (p[:, 2] < s.zf + 3) * rest; W["Head"] += nk; rest = rest - nk
        share(["Hips", "Spine", "Chest", "Neck"], rest, 4)
        M = np.stack([W[k] for k in names]); order = np.argsort(-M, axis=0)[4:]; np.put_along_axis(M, order, 0, axis=0); M[M < .01] = 0
        return names, M / np.maximum(M.sum(0), 1e-9)
    def head_weights(s, p):
        W = {"Head": np.ones(len(p))}
        for S, sx in (("L", 1), ("R", -1)):
            b, a, F = s.EARS[sx]; q = p - b
            e = nss(.35, 1.1, q @ a) * (np.abs(q @ F[:, 0]) < 1.9 * s.a["earw"] * s.a["ear"] ** .3) * (p[:, 0] * sx > .4); W["Ear" + S] = e; W["Head"] = W["Head"] - e
        return list(W), np.stack(list(W.values()))
