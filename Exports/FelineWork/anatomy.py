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
    slope=0.0,        # how far the back falls from the shoulders to the rump
    skulld=0.0,       # how much shorter the back of the skull is (head units)
    earz=0.0, earlean=0.0,   # ears set further forward, and tipped forward
    hindz=0.0, stance=1.0,   # hind feet set further back (studs), and wider apart
    earthick=.5,      # how deep the back of the ear is
    earturn=.80,      # which way the ears face: 0 straight ahead, 1 half sideways
    tail="curl", taill=1.0, tailw=1.0, tailend="taper",
    eye=1.0, eyeh=1.0, eyetilt=0.24, eyex=1.0, eyey=0.0,
    plush=0.0, tufts=0.0,                                                   # leaf-shaped tufts laid over the skin (tufts.py) instead of sculpted ones
    soft=0.0,                                                    # soft layered fur, and a neck that grows out of the skull as one surface
    eround=0.2, lid=0.0, wing=1.0,    # eye outline almond 0 .. round 1, how far the lid hangs, lash flick
    cheeky=0.0, bridgew=1.0, nosew=1.0, smile=0.0, fl="m",   # cheekbone height, nose bridge width, nose width, mouth corners, face markings (coat.facelines)
)
TAILS = {   # path offsets from the tail root (y, z), in studs
    "upright": [(0, 0), (-.30, 1.35), (.45, 2.55), (1.95, 3.05), (3.45, 2.85), (4.65, 2.30)],
    "perky": [(0, 0), (-.75, 1.30), (-.45, 2.60), (.85, 3.35), (2.25, 3.25), (3.40, 2.75)],
    "curl": [(0, 0), (-.9, 2.1), (-.9, 4.1), (.5, 5.7), (2.7, 6.2), (4.4, 5.5)],
    "plume": [(0, 0), (.30, 1.15), (1.05, 2.15), (2.45, 2.75), (4.05, 2.85), (5.35, 3.25)],      # held high like a feather (Screenshots/clover_long_haired_sheet.webp)
    "up":   [(0, 0), (.1, 2.0), (1.7, 3.5), (3.9, 4.0), (6.0, 3.6), (7.6, 2.9)],
    "low":  [(0, 0), (-1.6, 1.8), (-3.3, 3.2), (-4.3, 5.0), (-4.0, 6.9), (-2.7, 8.1)],
    "scorpion": [(0, 0), (.6, 2.2), (2.8, 3.6), (5.4, 3.4), (7.2, 1.6), (7.7, -.8)],
    "bob":  [(0, 0), (.05, .55), (.2, 1.1), (.45, 1.6), (.75, 2.05), (1.1, 2.4)],
    "level": [(0, 0), (-.3, 2.0), (-.3, 4.0), (.3, 5.9), (1.4, 7.4), (2.9, 8.3)],
}

class SEll:
    """Superellipsoid: round seen from above, but fuller than an egg from the front and side (a flat, upright face and soft full cheeks)."""
    def __init__(s, c, size, q): s.c, s.r, s.q = np.array(c, float), np.array(size, float) / 2, q
    def bbox(s): return s.c - s.r, s.c + s.r
    def d(s, P):
        u = (P - s.c) / s.r; q = s.q; e = np.sqrt(u[:, 0] ** 2 + u[:, 2] ** 2) + 1e-6; y = np.abs(u[:, 1]) + 1e-6; R = (e ** q + y ** q) ** (1 / q)
        ge, gy = (e / R) ** (q - 1), (y / R) ** (q - 1); g = np.sqrt((ge * u[:, 0] / e / s.r[0]) ** 2 + (gy / s.r[1]) ** 2 + (ge * u[:, 2] / e / s.r[2]) ** 2); return (R - 1) / g
class Dome(SEll):
    """The skull: widest low down at the cheeks, narrowing steadily up into a rounded crown between the ears."""
    def __init__(s, c, size, h): super().__init__(c, size, 2.0); s.h = h
    def bbox(s): m = A(.12 * s.h, 0, 0); return s.c - s.r - m, s.c + s.r + m
    def d(s, P):
        y = (P[:, 1] - s.c[1]) / s.r[1]; f = 1.04 - .25 * nss(-.45, 1.05, y); Q = np.array(P, float); Q[:, 0] = s.c[0] + (P[:, 0] - s.c[0]) / f; return SEll.d(s, Q) * .92
class Join:
    def __init__(s, *sh): s.sh = sh
    def bbox(s): b = [x.bbox() for x in s.sh]; return np.min([q[0] for q in b], 0), np.max([q[1] for q in b], 0)
    def d(s, P): return np.min([x.d(P) for x in s.sh], 0)
class Above:
    """Everything above a height, to trim away what is hidden inside the head."""
    def __init__(s, y, c, r, z0=1e9, slope=0): s.y, s.c, s.R, s.z0, s.slope = y, np.array(c, float), r, z0, slope
    def bbox(s): return A(s.c[0] - s.R, s.y - s.slope, s.c[2] - s.R), A(s.c[0] + s.R, s.y + 9, s.c[2] + s.R)
    def d(s, P): return (s.y - np.minimum(np.maximum(P[:, 2] - s.z0, 0) * .9, s.slope) + 2.5 * np.maximum(P[:, 2] - s.z0 - s.slope / .9 - .55 * s.slope, 0) - P[:, 1]) / (1.35 if s.slope else 1)      # slope: how much lower it gets under the back of the skull
class Flow:
    """Long fur as one soft mass (the owner's note of 2026-12-22, from photos of lions and Maine Coons): smooth-joined shapes with shallow grooves that fan out
    from the crown c along the surface, the way the hair falls. ax: the way the skin faces at the crown; n grooves all round, amp deep."""
    def __init__(s, shapes, c, ax, n, amp, seed=0):
        s.sh, s.c, s.n, s.amp = shapes, np.array(c, float), n, amp; s.ax = unit(ax); s.u = unit(np.cross(s.ax, (0, 0, 1.0) if abs(s.ax[2]) < .9 else (0, 1.0, 0))); s.v = np.cross(s.ax, s.u); s.seed = seed
    def bbox(s): b = [x.bbox() for x, k in s.sh]; return np.min([q[0] for q in b], 0) - .3, np.max([q[1] for q in b], 0) + .3
    def smooth(s, P):
        o = None
        for x, k in s.sh:
            d = x.d(P)
            if o is None: o = d
            else: h = np.maximum(k - np.abs(o - d), 0) / k; o = np.minimum(o, d) - h * h * k * .25
        return o
    def d(s, P):
        q = P - s.c; a = np.arctan2(q @ s.v, q @ s.u); far = np.linalg.norm(q - np.outer(q @ s.ax, s.ax), axis=1); t = np.linalg.norm(q, axis=1)
        def g(n, w, sd): x = a * n / (2 * math.pi) + w * np.sin(t * .9 + 3 * a + sd); return 1 - np.abs(2 * (x - np.floor(x)) - 1) ** 2.4      # rounded locks with a narrow parting between them
        return s.smooth(P) - s.amp * nss(.5, 2.4, far) * (.68 * g(s.n, .22, s.seed) + .32 * g(2 * s.n + 1, .30, s.seed + 2) - .5)
def tuft(sc, o, d, flow, L, r, lift=.2, tip=.12, k=.16, flat=.5):
    """One soft, flat, rounded lock lying on whatever has been sculpted so far: found from o in direction d, combed along flow."""
    if getattr(sc, "plain", False): return
    d = unit(d); n = sc.n - 1; at = lambda q: sc.D[tuple(np.clip(np.round((q - sc.lo) / sc.h).astype(int), 0, n))]; t = 0.0; last = None
    for i in range(int(8 / sc.h)):
        t = i * sc.h; v = at(o + d * t)
        if v > 0 and last is not None: break
        if v <= 0: last = t
    if last is None: return
    p = o + d * last; e = 2 * sc.h; N = unit(A(*[at(p + e * u) - at(p - e * u) for u in np.eye(3)]) + 1e-6 * d); f = np.array(flow, float); f = unit(f - N * (f @ N)); ax = unit(f + N * lift); F = frame(ax, forward=N)
    sc.add(Cone(tuple(p - N * r * flat * .62), tuple(p - N * r * flat * .62 + ax * L), r, tip, frame=F, squash=(1, 1, flat)), k)
class Taper:
    """Narrows the lower face towards a small chin (the owner's sheets: wide at the eyes, a soft wedge below them)."""
    def __init__(s, sh, cat): s.sh, s.H, s.h, s.j = sh, cat.H, cat.hs, cat.a["jaw"]
    def bbox(s): return s.sh.bbox()
    def d(s, P):
        f = 1 - .30 / s.j * nss(-.45, -1.95, (P[:, 1] - s.H[1]) / s.h); Q = P.copy(); Q[:, 0] = Q[:, 0] / f; return s.sh.d(Q) * f
class Cat:
    def __init__(s, params):
        a = dict(BASE); a.update(params); s.a = a
        g = lambda k: a[k]
        s.rnd = random.Random(7)
        hy = 2.0 + 6.9 * g("leg"); s.hy = hy                       # middle of the chest
        s.zf, s.zb = -3.25 * g("length"), 3.45 * g("length")
        gi = g("girth")
        s.fx, s.bx = 1.40 * gi * g("chest") ** .5, 1.48 * gi * g("hips") ** .5 * g("stance")
        l = hy / 8.9                                                # legs scale with the height
        s.F = dict(sh=(hy - .2, s.zf + .1), el=(hy * .56, s.zf + .22), wr=(1.3, s.zf - .18), pz=s.zf - .62)
        s.B = dict(hip=(hy + .1, s.zb), kn=(hy * .54, s.zb - 1.0 + .5 * g("hindz")), hk=(hy * .32, s.zb + 1.25 + g("hindz")), an=(1.1, s.zb + 1.0 + g("hindz")), pz=s.zb + .55 + g("hindz"))
        # neck and head
        s.NB = A(0, hy + 1.0, s.zf - .15)
        n = g("neck"); c = g("carry")
        s.NT = s.NB + A(0, 2.5 * n - 1.3 * c, -1.0 * n - 1.0 * c)
        hs = 1.10 * g("head"); s.hs = hs
        s.H = s.NT + A(0, 1.16 * hs, -.72 * hs)
        # tail
        s.troot = A(0, hy + .80 - g("slope"), s.zb + 1.55 * gi ** .5)
        L = g("taill")
        s.T = [s.troot + A(0, y * L, z * L) for y, z in TAILS[g("tail")]]
        w = g("tailw"); e = g("tailend")
        r0 = .95 * w
        s.TR = {"taper": [r0, .82*w, .76*w, .72*w, .66*w, .5*w], "club": [r0, .85*w, .85*w, .9*w, .98*w, .95*w],
                "plume": [r0, 1.05*w, 1.35*w, 1.5*w, 1.2*w, .5*w], "tuft": [r0*.9, .62*w, .55*w, .5*w, .48*w, .5*w],
                "pom": [r0, .85*w, .78*w, .82*w, 1.75*w, 1.55*w],
                "puff": [r0, w, 1.1*w, 1.2*w, 1.25*w, 1.1*w]}[e]
        # ears
        s.EARS = {}
        eh = 2.86 * g("ear"); s.EL = eh
        for sx in (1, -1):
            b = s.H + hs * A((1.38 + .25 * g("earside")) * sx * g("headw"), (1.02 - .45 * g("earside")) * g("skull"), .52 - g("earz"))
            ax = unit((( .33 + .5 * g("earout")) * sx, 1, .06 - g("earlean"))); Fm = frame(ax, forward=(g("earturn") * sx, 0, -1))
            if Fm[2, 2] > 0: Fm[:, 2] *= -1; Fm[:, 0] *= -1
            s.EARS[sx] = (b, ax, Fm)

    # ---------------------------------------------------------------- shapes: lists of (shape, blend radius)
    def torso(s):
        g = s.a.get; gi = g("girth"); hy, zf, zb = s.hy, s.zf, s.zb; c, w, h = gi * g("chest"), gi * g("waist"), gi * g("hips")
        ln = g("length")
        o = [(Ell((0, hy - .2, zf + .6), (4.4 * c, 5.3 * c, 4.9 * ln)), 0),
             (Ell((0, hy + .05 - .45 * g("slope"), zf + 3.0 * ln), (4.05 * w, 4.35 * w, 5.6 * ln)), 1.6),
             (Ell((0, hy + .3 - .9 * g("slope"), zb - 1.7 * ln), (3.7 * w, 3.6 * w, 4.0 * ln)), 1.6),
             (Ell((0, hy + .2 - g("slope"), zb + .2), (4.2 * h, 4.1 * h, 4.3)), 1.6),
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
    def thatch(s, F, c, rows, L, rad, keep, lift=.10, seed=3):
        """Long locks lying along the surface of the soft mass F, each running the way the hair falls from its crown; only their tips come free.
        c: a point inside; rows: (angle from the crown axis, how many round, length share)."""
        r = random.Random(seed); o = []; c = np.array(c, float)
        def on(ph, a):
            d = F.ax * math.cos(ph) + (F.u * math.cos(a) + F.v * math.sin(a)) * math.sin(ph); t = np.linspace(0, 9, 181); v = F.smooth(c + d * t[:, None]); k = np.nonzero(v < 0)[0]; return c + d * (t[k[-1]] if len(k) else 0), d
        for q, (deg, n, ll) in enumerate(rows):
            for i in range(n):
                a = 2 * math.pi * (i + .5 * (q % 2)) / n + r.uniform(-.08, .08); ph = math.radians(deg + r.uniform(-4, 4)); p0, d0 = on(ph, a)
                if not keep(p0): continue
                ln = L * ll * r.uniform(.82, 1.20); R = max(np.linalg.norm(p0 - c), .5); sw = r.uniform(-.10, .10); w = rad * r.uniform(.90, 1.12)
                pts = [p0 - d0 * w * .75]
                for f, up in ((.38, -.42), (.72, -.22)): p, d = on(ph + f * ln / R, a + sw * f); pts.append(p + d * w * up)
                p, d = on(ph + ln / R, a + sw); tip = pts[-1] + unit(unit(p - pts[-1]) + A(0, -.35, 0) + d * .10) * .36 * ln; pts.append(tip)
                for (a_, ra), (b_, rb), k in zip(zip(pts, (.80, 1.0, .84)), zip(pts[1:], (1.0, .84, .20)), (.30, .26, .14)): o.append((Cone(tuple(a_), tuple(b_), ra * w, rb * w), k * min(1.2, w / .5)))
        return o
    def headmass(s):
        M, h, w, H = s.a["long"], s.hs, s.a["headw"], s.H; E = lambda c, q: Ell(tuple(H + A(*c) * h), tuple(2 * A(*q) * h))
        sh = [(E((0, .02 + .06 * M, 1.0), ((2.20 + .88 * M) * w, 2.05 + .78 * M, 1.28 + .46 * M)), 0), (E((0, -1.30 - .62 * M, 1.0), ((1.70 + .92 * M) * w, 1.20 + .92 * M, 1.05 + .55 * M)), 1.1 * h), (E((0, -.72 - .42 * M, 1.45 + .30 * M), ((1.62 + .60 * M) * w, 1.62 + .52 * M, 1.12 + .40 * M)), 1.0 * h)]
        return Flow(sh, H + A(0, 1.55, .95) * h, (0, .82, .57), 15, (.09 + .05 * M) * h)
    def longhead(s):
        """The long coat on the head: from the crown it runs down the back of the skull and the cheeks in one mass of long locks."""
        M, h, H = s.a["long"], s.hs, s.H; F = s.headmass(); z0 = H[2] + (.55 if M > .6 else .75) * h; big = M > .6
        keep = lambda p: p[2] > z0 or (big and p[1] < H[1] - 1.9 * h and p[2] > H[2] - .5 * h)
        rows = ((34, 9, .95), (62, 13, 1.0), (90, 15, 1.05), (116, 15, 1.0)) if big else ((78, 11, .95), (106, 13, 1.0))
        return [(F, .35 * h)]                                    # (mane.py lays the locks over it)
    def longbody(s):
        """The long coat on the body: the ruff runs from under the head down onto the shoulders and the chest; breeches behind the thighs."""
        M, h, H, hy, zf, zb = s.a["long"], s.hs, s.H, s.hy, s.zf, s.zb; Q = hy / 7.8; r = random.Random(4); E = lambda c, q: Ell(tuple(A(*c)), tuple(2 * A(*q)))
        sh = [(E((0, hy + .75 * Q, zf - .35 * Q), ((1.75 + .85 * M) * Q, (2.05 + .75 * M) * Q, (1.35 + .75 * M) * Q)), 0), (Cone((0, H[1] - 2.25 * h, H[2] + 1.1 * h), (0, hy + .62 * Q, zf + (1.2 + 1.6 * M) * Q), (1.15 + .50 * M) * h, 1.22 * Q), 1.2)] if M > .6 else [(E((0, hy + .75 * Q, zf - .35 * Q), ((1.75 + .85 * M) * Q, (2.05 + .75 * M) * Q, (1.35 + .75 * M) * Q)), 0), (Cone((0, H[1] - 1.35 * h, H[2] + 1.35 * h), (0, hy + .70 * Q, zf + 2.3 * Q), 1.25 * h, 1.05 * Q), 1.4)]
        if M > .6: sh += [(E((sx * 1.10 * Q, hy + .75 * Q, zf + .75 * Q), ((1.05 + .60 * M) * Q, (1.55 + .65 * M) * Q, (1.35 + .65 * M) * Q)), 1.1) for sx in (1, -1)]
        F = Flow(sh, H + A(0, -.6, .9) * h, (0, 1, .15), 15, (.08 + .05 * M) * Q, 1); big = M > .6; keep = (lambda p: p[1] < H[1] - 1.7 * h) if big else (lambda p: p[2] < zf - .1 * Q and p[1] < H[1] - 2.0 * h)
        o = [(F, .6)]
        if s.a["mane"] < .8:                                      # breeches (a lion has none)
            y1, y2 = s.B["hip"][0], s.B["kn"][0]
            for sx in (1, -1):
                c = A(s.bx * sx, (y1 * .55 + y2 * .45), zb + .35 * Q); o.append((Flow([(E(c, (.80 * Q, (y1 - y2) * .55, .95 * Q)), 0)], c + A(0, 2.2 * Q, .3), (0, 1, 0), 9, .10 * Q), .7))
                for x, L in ((-.32, .9), (.05, 1.2), (.42, .85)): b = c + A(x * Q, -(y1 - y2) * .30, .45 * Q); o.append((Cone(tuple(b), tuple(b + A(0, -L * .5, .10) * Q), .36 * Q, .28 * Q), .35)); o.append((Cone(tuple(b + A(0, -L * .5, .10) * Q), tuple(b + A(0, -L, .28) * Q), .28 * Q, .09), .16))
        return o
    def longtail(s):
        """A plume: one full soft brush along the tail with grooves running to its tip."""
        T, R = np.array(s.tailpts), np.array(s.tailrad); m = len(T); o = []; ks = [int(m * t) for t in (.22, .40, .56, .72, .86)] + [m - 1]; f = (1.0, 1.14, 1.24, 1.24, 1.08, .72)
        for (i, a), (j, b) in zip(zip(ks, f), zip(ks[1:], f[1:])): o.append((Cone(tuple(T[i]), tuple(T[j]), R[i] * a, R[j] * b), .5))
        d = unit(T[-1] - T[-4]); u = unit(np.cross(d, (1, 0, 0)))
        for q in range(5): a = q * 2 * math.pi / 5; e = A(1, 0, 0) * math.cos(a) + u * math.sin(a); b = T[-1] + e * .38 * R[-1]; o.append((Cone(tuple(b), tuple(b + (d + e * .12) * R[-1] * (1.05 + .25 * (q % 2))), .42 * R[-1], .10), .22))
        return o
    def maneshape(s):
        """Lion and lynx-like neck fur: rings of broad locks lying back from the face over the neck and chest."""
        g = s.a.get; m = g("mane")
        if g("long", 0) > 0: return s.longbody()
        if m <= 0: return []
        if g("plush") > 0:                                       # soft overlapping locks in rows, all starting under the head (its own mane hangs over them), combed down and back
            r = random.Random(11); o = []; ax = unit(s.NT - s.NB); bk = unit(np.cross((1, 0, 0), ax)); bk = bk if bk[2] > 0 else -bk; cy = s.H[1] - (.72 + .55) * s.hs; W = .72 + .28 * m; L = 1.75 * g("manelen") * (.55 + .55 * m)
            c_ = s.NB * .62 + s.NT * .38; c_[1] = min(c_[1], cy - 1.1); o.append((Ell(tuple(c_), (4.7 * W, 3.7 * W, 4.7 * W)), .9))
            for ring, (dy, R, n, ll) in enumerate(((.0, 1.75, 16, .9), (-.7, 2.15, 18, 1.0), (-1.45, 2.3, 18, 1.1), (-2.2, 2.1, 16, 1.1))):
                for i in range(n):
                    a = 2 * math.pi * (i + .5 * (ring % 2)) / n + r.uniform(-.07, .07); sn, cs = math.sin(a), math.cos(a)      # cs = 1 at the back
                    if ring >= 2 and cs > .35: continue
                    p = A(sn * R * W, min(cy + dy, cy), c_[2] + cs * R * W * 1.05 + (.35 if cs > 0 else 0)); d = unit(A(sn * .42, -1.0 if cs < .3 else -.62, cs * (.38 if cs < 0 else .95)))
                    q = p - A(sn, 0, cs) * .30; L_ = L * ll * r.uniform(.85, 1.15); e = q + d * L_ * .5; o.append((Cone(tuple(q), tuple(e), .52, .43), .26)); o.append((Cone(tuple(e), tuple(q + d * L_ + A(0, -.06, 0)), .43, .10), .14))
            return o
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
        if e == "plume" and not s.a.get("plush", 0):                                         # feathery locks sweeping toward the tip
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
            if s.a.get("long", 0) > 0:                           # a soft drop of fur, not a bud
                if s.a["long"] > .6: return o                  # (mane.py grows its tuft)
                u = unit(np.cross(d, (1, 0, 0))); p = pts[-1]; o += [(Cone(tuple(p - d * .5 * w), tuple(p + d * .75 * w), .42 * w, .80 * w), .35), (Cone(tuple(p + d * .75 * w), tuple(p + d * 2.0 * w), .80 * w, .22 * w), .30)]
                for k in range(5): a = k / 5 * 2 * math.pi; q = A(1, 0, 0) * math.cos(a) + u * math.sin(a); o.append((Cone(tuple(p + d * .9 * w + q * .46 * w), tuple(p + d * (2.05 + .3 * (k % 2)) * w + q * .30 * w), .36 * w, .08), .18))
                return o
            o.append((Ell(tuple(pts[-1] + d * .35), (1.7 * w, 1.7 * w, 1.7 * w)), .4))
            for k in range(8):
                a = k / 8 * 2 * math.pi; u = unit(np.cross(d, (1, 0, 0))); q = A(1, 0, 0) * math.cos(a) + u * math.sin(a)
                if s.a.get("plush", 0) > 0: b_ = pts[-1] + q * .42 * w - d * .3 * w; e_ = b_ + (d + q * .28) * .95 * w; o += [(Cone(tuple(b_), tuple(e_), .50 * w, .46 * w), .2), (Cone(tuple(e_), tuple(pts[-1] + d * 2.1 * w + q * .22 * w), .46 * w, .10), .12)]
                else: o.append((lock(pts[-1] + q * .5 * w, d + q * .3, r.uniform(1.4, 1.9) * w, .5 * w, .05), .3))
        return o
    def bodyparts(s):
        return dict(torso=s.torso(), FL=s.front(1), FR=s.front(-1), BL=s.back(1), BR=s.back(-1), tail=s.tail())
    def skullshape(s):
        g = s.a.get; h, H = s.hs, s.H
        return Dome(H + A(0, .10, .26 - g("skulld") / 2) * h, (4.62 * h * g("headw"), 4.3 * h * g("skull"), (4.62 - g("skulld")) * h), h)
    def earcone(s, sx, inset=0.0, lift=0.0):
        """A leaf-shaped ear: full at the base, its outer edge gently rounded, then in to the tip."""
        b, a, F = s.EARS[sx]; w = s.a["earw"] * s.a["ear"] ** .3 * (s.hs / 1.10); r = s.a["earround"]; L = s.EL; o = F[:, 0] * np.sign(F[0, 0]) * sx; z = F[:, 2] * lift
        kw = dict(frame=F, squash=(1, 1, s.a["earthick"] if not inset else .34)); T_ = L * (1 - .25 * r) - inset * .9; o = np.cross(F[:, 2], a); o = o if o[0] * sx > 0 else -o
        back = 0 if inset else s.a["earthick"] - .5                 # extra depth goes behind the ear, never in front of the pink
        K = [(b + a * T_ * t + o * bow * w + z * (1 - .65 * t) - F[:, 2] * back * q * w, max(.03, q * w * (1 + .8 * r * t) - inset * (1 - .55 * t))) for t, bow, q in ((0, 0, 1.18), (.24, .10, 1.06), (.48, .15, .84), (.72, .13, .54), (.90, .05, .27), (1, 0, .10))]
        return Join(*[Cone(tuple(K[i][0]), tuple(K[i + 1][0]), K[i][1], K[i + 1][1], **kw) for i in range(5)])
    def ear_cut(s, sx): return s.earcone(sx, .17, .40)
    def ear_cut_old(s, sx):
        b, a, F = s.EARS[sx]; w = s.a["earw"] * s.a["ear"] ** .3; r = s.a["earround"]; L = s.EL
        return Cone(tuple(b + a * .35 + F[:, 2] * .42), tuple(b + a * (L * (1 - .3 * r) - .35) + F[:, 2] * .12), .98 * w, .03 + .55 * r * w, frame=F, squash=(1, 1, .36))
    def headish(s):
        g = s.a.get; h, H = s.hs, s.H; mz, mw = g("muzzle"), g("muzzlew")
        return [(Ell(tuple(H + A(0, .1, 0) * h), (4.7 * h * g("headw"), 4.3 * h, 4.6 * h)), 0), (Ell(tuple(H + A(0, -1.0, -2.0 * mz ** .5) * h), (1.9 * mw * h, 1.2 * h, 1.6 * h)), .6)]
    def head_sculpt(s, res=.045):
        g = s.a.get; h, H = s.hs, s.H; w = g("headw"); mz, mw = g("muzzle"), g("muzzlew"); fz = -2.38 - .85 * (mz - 1)
        ext = 3.6 * h * max(1, w) + 1.1 * g("cheekfur") + (1.6 if g("mane") >= .5 else 0) + 1.2 * g("long", 0); up = 3.0 * h + s.EL + 1.2 * g("tuft")
        sc = Sculpt(H + A(-ext - .9 * g("earout") * s.EL, -(3.4 + 2.4 * g("long", 0)) * h - g("cheekfur"), -4.2 * h * max(1, mz)), H + A(ext + .9 * g("earout") * s.EL, up, (3.6 + 1.4 * g("long", 0)) * h), res, minpad=1.5); sc.plain = g("tufts") > 0
        # Measured from the owner's sheet (units of h): a head 4.5 wide and 4.2 tall, wide at the eyes, narrowing to a small rounded chin.
        # Nothing else may push the outline out: cheeks, brow and muzzle only shape the front.
        def E(c, sz, k, r=(0, 0, 0)): sc.add(Ell(tuple(H + A(*c) * h), tuple(A(*sz) * h), r), k * h)
        sc.add(s.skullshape(), 0); ck, bw = g("cheek"), g("brow"); mq = 1 + (mz - .73) * .9; mw2 = mw / .97
        # Traced from the sheet's side view: the face drops nearly straight from the forehead, and a small muzzle stands out LEVEL in front of it
        # (nose tip at -2.55, pads -2.42, lip -2.13, chin -2.07). Nothing hangs below the chin line and nothing points down.
        # From real cats (and the breed standards): one moderately curved line over forehead and skull with no tall dome between the ears, a soft dip at the
        # nose bridge, full cheeks that run straight into the whisker pads, and a full chin standing right below the upper lip.
        for sx in (1, -1):
            E((1.08 * sx * w, -.74 + g("cheeky"), -.95), (2.0 * ck, 1.55 * ck, 2.1), .65)                      # full round cheeks: the widest part of the head
            E((1.24 * sx * w, -.62 + g("cheeky"), -.05), (1.80 * ck, 1.55 * ck, 2.3), .60)                       # and on round to the back of the jaw
            E((.50 * sx * w, -1.42, -1.25), (1.35, 1.10 * g("jaw"), 2.1), .50)                                   # soft lower jaw
            E((.68 * sx * w, -1.10, -1.60), (1.25, 1.0, 1.60), .50)                                            # cheek flowing into the whisker pad
        E((0, 1.02 * g("skull"), -.12 if g("tufts") > 0 else .05), (2.55 * w, 2.34, 3.06 if g("tufts") > 0 else 3.4), .65)                                                # the crown, gently rounded between the ears
        E((0, .46, -1.18), (2.0 * w, 2.3, 2.0), .65)                                                           # rounded forehead
        E((0, -.70, -1.98), (.95 * g("bridgew"), .92, 1.12 * mq), .58); E((0, -1.42, -.75), (1.9 * w, 1.15, 2.1), .55)      # bridge; and the throat, so jaw and neck run together
        E((0, -1.20, -1.98 - .30 * (mq - 1)), (1.72 * mw2, 1.14, 1.84 * mq), .60)                               # muzzle, straight ahead and running into the cheeks
        E((0, -1.76, -2.00 - .30 * (mq - 1)), (1.36 * mw2 * g("jaw"), .82 * g("jaw"), 1.36), .42)               # full round chin, right under the lip
        for sx in (1, -1): E((.37 * sx * mw2, -1.28, -2.24 - .45 * (mq - 1)), (1.0 * mw2, .96, 1.62), .22, (0, -14 * sx, 0))     # two full whisker pads, melting into the muzzle
        E((0, -1.02, -2.70 - .45 * (mq - 1)), (.72, .46, .62), .16)                                             # the seat of the nose, at the front of the muzzle
        f = g("cheekfur")
        if f > .05:                                              # small neat points out to the sides, longer on ruffed cats
            for sx in (1, -1):
                for y, x0, dy, L, z in ((-.12, 1.80, -.20, 1.05, 0), (-.66, 1.74, -.34, 1.15, -.05), (-1.18, 1.42, -.52, 1.0, -.1)):
                    sc.add(lock(H + A(x0 * sx * w, y, z) * h, (sx, dy, .95), L * h * (.74 + .85 * f), .60 * h, .04), .34)
                for y, x0, z, dy in ((-.30, 1.62, .55, -.35), (-.95, 1.38, .45, -.6)):
                    sc.add(lock(H + A(x0 * sx * w, y, z) * h, (.5 * sx, dy, .85), 1.05 * h * (.35 + .85 * f), .50 * h, .03), .32)
        mn = g("mane")
        if g("long", 0) > 0:
            for x, k in s.longhead(): sc.add(x, k)
        elif mn > 0 and g("plush") > 0:                            # rows of soft locks fanning out behind the face, longest under the cheeks and down the nape
            r = random.Random(5); big = nss(.3, .7, mn)
            for z, R, LL, n, off, rr_ in ((.10, 1.66, 1.15, 22, 0, .30), (.50, 1.74, 1.50, 22, .5, .35), (1.05, 1.68, 1.75, 20, 0, .38), (1.65, 1.35, 1.7, 15, .5, .38)):
                for i in range(n):
                    t = 2 * math.pi * (i + off) / n + r.uniform(-.05, .05); sx_, cy = math.sin(t), math.cos(t)
                    if big < .5 and cy > -.1: continue                      # (a small mane only hangs under the cheeks)
                    q = H + A(R * w * sx_, .10 + 1.50 * g("skull") * cy, z) * h; L_ = LL * h * (.30 + .75 * mn) * g("manelen") ** .5 * r.uniform(.85, 1.15) * (1.20 if cy < 0 else .80); d = unit(A(sx_ * .95, cy * .85 - .34, .30 + .42 * z)); e = q + d * L_ * .52
                    sc.add(Cone(tuple(q - d * .3), tuple(e), rr_ * h, rr_ * .84 * h), .18); sc.add(Cone(tuple(e), tuple(q + d * L_ - A(0, .10 * L_, 0)), rr_ * .84 * h, .07), .10)
        elif mn >= .5:                                             # a real mane also frames the face: two rings of locks standing out from the back of the head
            r = random.Random(5)
            for z, R, LL, n, off in ((.55, 1.75, 1.45, 15, 0), (1.15, 1.70, 1.75, 14, .5)):
                for i in range(n):
                    t = 2 * math.pi * (i + off) / n; sx_, cy = math.sin(t), math.cos(t)
                    q = H + A(R * w * sx_, .10 + 1.55 * g("skull") * cy, z) * h; L_ = LL * h * (.35 + .75 * mn) * g("manelen") ** .5 * r.uniform(.88, 1.12) * (1.15 if cy < 0 else .85)
                    sc.add(lock(q, (sx_, cy - .30, .55), L_, .78 * h, .05), .22)
        sf = g("soft")
        if sf > 0 and not s.bare:                                # layered cheek fur, combed back and down; small tufts where the ears begin
            o = H + A(0, -.25, .10) * h; pol = lambda az, el, sx: A(math.sin(math.radians(az)) * math.cos(math.radians(el)) * sx, math.sin(math.radians(el)), -math.cos(math.radians(az)) * math.cos(math.radians(el)))
            for sx in (1, -1):
                for az, els, L, r in () if s.sleek else ((124, (6, -14), .60, .46), (108, (-6, -24), .65, .42)):
                    for el in els: tuft(sc, o, pol(az, el, sx), (.22 * sx, -.62, .80), L * h * sf, r * h * 1.12, .08, .26 * h, .42 * h, .42)
                for az, el, L, dn in ((84, 3, .62, -.20), (80, -12, .70, -.34), (74, -26, .66, -.46)): tuft(sc, o, pol(az, el, sx), (1.0 * sx, dn, .55), L * h * sf, .30 * h, .20, .07 * h, .22 * h, .50)      # three soft tufts that show at the side of the face
                for az, el, L in ((38, 58, .5), (64, 50, .5)): tuft(sc, o, pol(az, el, sx), (.35 * sx, .8, .5), L * h, .24 * h, .10, .08 * h, .16 * h)
        if g("tufts") > 0 and not s.bare: s.ruff(sc)
        rd = g("earround"); ew = g("earw") * g("ear") ** .3
        for sx in (1, -1):
            b, a, F = s.EARS[sx]; L = s.EL
            sc.add(Ell(tuple(b - a * .30 - A(.22 * sx * h, 0, 0)), (1.5 * ew * h, 1.2 * h, 1.7 * h)), .40)      # the root of the ear: skull and ear flow into each other
            sc.add(s.earcone(sx), .40)
            sc.cut(s.ear_cut(sx), .10)
            if g("tuft") > 0:
                tp = b + a * L * .9
                for q, l_, r_ in (((-.09, .72, .17), (.0, 1.0, .20), (.09, .60, .16)) if g("plush") > 0 and g("tuft") > 1 else ((-.12, 1, .17), (.06, 1, .17))): sc.add(lock(tp + F[:, 0] * q, a + F[:, 0] * q * 1.5 - F[:, 2] * (.25 if g("plush") > 0 else 0), 1.25 * g("tuft") * l_, r_, .03), .12)
        sk = s.skullshape(); sk.r = sk.r + .01; sc.add(sk, .28)
        if getattr(s, 'EYES', None): import eyes; eyes.carve(sc, s)
        return sc
    @property
    def bare(s): return 0 < s.a.get("plush", 0) < .3          # a hairless cat: smooth skin, no locks
    @property
    def sleek(s): return 0 < s.a.get("plush", 0) < .5 or s.a.get("long", 0) > 0         # a short-haired cat: smooth all over, only small points at the cheeks and a little bib
    def ruff(s, sc):
        """The big soft locks of the owner's Clover Kitten sheet, sculpted out of the head itself so they have no visible roots.
        Traced from the sheet: tips in pixels of the head views beside it (headcmp.py), then degrees below level, length and thickness in studs."""
        h, H = s.hs, s.H; U = .01533 * h / 1.287; g = s.a.get; w, ck = g("headw"), g("cheek"); K = .13
        Y = lambda py: H[1] + .239 * h / 1.287 - (py - 300) * U; Z = lambda px: H[2] - .39 * h / 1.287 + (px - 300) * U
        sh = [(s.skullshape(), 0)] + [(Ell(tuple(H + A(c, -.62 + g("cheeky"), -.05) * h), tuple(A(1.80 * ck, 1.55 * ck, 2.3) * h)), .60 * h) for c in (1.24 * w, -1.24 * w)]
        def side(y, z):                                          # how far out the bare head reaches at this height and depth
            x = np.linspace(0, 4.2, 85); d = field(sh, np.stack([x, 0 * x + y, 0 * x + z], 1)); k = np.nonzero(d < 0)[0]; return x[k[-1]] if len(k) else 0
        rnd = random.Random(4)
        def wedge(a, b, r, k=K):                                      # full almost to the end, then a short soft point
            m = a + (b - a) * .60; sc.add(Cone(tuple(a), tuple(m), r, r * .66), k); sc.add(Cone(tuple(m), tuple(b), r * .66, .04), .06)
        def put(tip, d, L, r, twin=True, wide=0):
            d = unit(d); wedge(tip - d * L, tip, r)
            if wide:                                             # broad and flat like a brush stroke, so it still reads as a tuft from straight behind
                o = unit(np.cross(d, (0, 1, 0))) * r * wide
                for q in (o, -o): m = tip - d * L * .34 + q; sc.add(Cone(tuple(tip - d * L + q), tuple(m), r * .80, r * .50), K); sc.add(Cone(tuple(m), tuple(tip - d * .10), r * .50, .04), .06)
            if twin:                                             # a smaller point beside it, so no two edges look alike
                q = unit(np.cross(d, (0, 1, 0))) * rnd.choice((-1, 1)) * r * .75 - A(0, r * .55, 0); e = unit(d + A(0, rnd.uniform(-.16, .06), 0)); t = tip - d * L * rnd.uniform(.16, .28) + q; wedge(t - e * L * .7, t, r * .62)
        # round the back of the head, from the crown to the nape; every other row sits in the gaps of the one before
        c0 = H[2] + .30 * h
        # their tips lie on a round curve seen from the side: full at the crown, furthest out in the middle, tucked in at the nape
        plush = s.a.get("plush", 0) > 0; pl = s.a["plush"] if plush else 1.0; pr = .93 + .07 * pl; XW = (w / 1.10) * (.5 + .5 * ck / .88) * (.95 + .05 * pl) if plush else 1.0      # (pl: how long this cat's coat is)
        if plush:
            for i, (px, py, dn, L, r, azs) in enumerate(() if s.sleek else ((487, 262, 56, 1.5, .33, (12, 36, 60)), (505, 300, 54, 1.8, .36, (0, 24, 48, 72)), (513, 338, 52, 1.9, .37, (12, 36, 60, 82)), (513, 376, 50, 1.9, .37, (0, 24, 48, 72)), (505, 412, 50, 1.9, .37, (12, 36, 60, 82)), (488, 446, 48, 1.8, .36, (0, 24, 48, 72)))):
                for az in azs:
                    for sx in ((1, -1) if az else (1,)):
                        t = math.radians(az + rnd.uniform(-4, 4)); e = math.radians(dn + rnd.uniform(-6, 6)); rr = (Z(px) - c0) * (1 - .10 * (az / 74) ** 2) * pr; tip = A(sx * rr * math.sin(t) * 1.12 * XW, Y(py + rnd.uniform(-9, 9)), c0 + rr * math.cos(t)); d = unit(A(sx * math.sin(t) * math.cos(e) + rnd.uniform(-.14, .14), -math.sin(e), math.cos(t) * math.cos(e))); L_ = L * rnd.uniform(.9, 1.12) * (.35 + .65 * pl)
                        a = tip - d * L_; m = a + d * L_ * .5; sc.add(Cone(tuple(a), tuple(m), r, r * .80), .20); sc.add(Cone(tuple(m), tuple(tip), r * .80, .05), .10)
        for i, (px, py, dn, L, r, azs) in enumerate(() if plush else ((500, 262, 44, 1.35, .44, (18, 54)), (519, 314, 36, 2.3, .62, (0, 38, 74)), (522, 358, 30, 2.2, .54, (19, 56)), (511, 397, 30, 2.1, .56, (0, 38, 74)), (507, 418, 34, 2.1, .72, (0, 26, 52, 78)), (468, 458, 22, 1.8, .46, (64,)))):
            for az in azs:
                for sx in ((1, -1) if az else (1,)):
                    t = math.radians(az); e = math.radians(dn); rr = (Z(px) - c0) * (1 - .10 * (az / 74) ** 2); tip = A(sx * rr * math.sin(t) * 1.12, Y(py), c0 + rr * math.cos(t)); t2 = t * .5; put(tip, (sx * math.sin(t2) * math.cos(e), -math.sin(e), math.cos(t2) * math.cos(e)), L, r, i < 4 and az < 50, .62)
        # the cheek's own layer in front of it, combed straight back
        for px, py, dn, L, r in () if s.sleek else ((366, 298, 16, 1.6, .50), (389, 358, 20, 1.8, .56), (399, 395, 13, 1.7, .48), (384, 432, 12, 1.5, .44), (362, 468, 14, 1.3, .36), (440, 330, 22, 1.6, .46), (452, 408, 20, 1.6, .46), (462, 462, 24, 1.5, .42)):
            y, z = Y(py), Z(px); e = math.radians(dn); ry, rz = y + L * math.sin(e), z - L * math.cos(e); xr = side(ry, rz) - .45 * r; xt = max(side(y, z) + .55 * pl, xr * .90)
            for sx in (1, -1): a = A(sx * xr, ry, rz); b = A(sx * min(xt, xr + .60 * pl), y, z); wedge(a, b, r)
        # and the points that show at the side of the face from the front
        for px, py, dn, L, r in ((60, 336, 26, 1.3, .27), (64, 382, 28, 1.3, .27), (86, 426, 34, 1.3, .25), (118, 460, 42, 1.2, .23)):
            for sx in (1, -1): e = math.radians(dn); b = A(sx * (300 - px) * U * XW, Y(py), Z(338)); wedge(b - unit(A(sx * .66 * math.cos(e), -math.sin(e), .75 * math.cos(e))) * L, b, r, .30)
    def body_sculpt(s, res=.075):
        g = s.a.get; w = 3.2 * max(1, g("girth") * max(g("chest"), g("hips"))) + 1.0 + 2.6 * max(g("mane"), g("long", 0)); pts = np.array(s.T); m = 1.2 + 1.9 * g("tailw")
        lo = A(-w, -.35, min(s.zf - 4.6 - g("mane") * 2.5, s.NT[2] - 2.6)); hi = A(w, max(s.NT[1] + 2.6 + g("mane") * 2.2, pts[:, 1].max() + m), pts[:, 2].max() + m)
        sc = Sculpt(lo, hi, res, minpad=1.8); sc.plain = g("tufts") > 0
        for grp in list(s.bodyparts().values()) + [s.fur(), s.maneshape()]:
            for sh, k in grp: sc.add(sh, k)
        sf = g("soft")
        if sf > 0:
            h, H = s.hs, s.H; hd = Sculpt(sc.lo, sc.lo + (sc.n - 1.5) * sc.h, sc.h, minpad=1.8)
            for sh, k in s.headblend(): hd.add(sh, k)
            Y = sc.lo[1] + sc.h * np.arange(sc.n[1]); Z = sc.lo[2] + sc.h * np.arange(sc.n[2]); y = H[1] - .72 * h
            top = H[1] - (.85 - .10 * np.clip((Z - H[2]) / h, -1, 2)) * h; K = 1.25 * h * nss(0, 1.15 * h, top[None, :] - Y[:, None])[None] + 1e-3      # the join is widest low on the neck and fades to nothing where the head's own skin takes over
            trim = np.where(Z < s.zf + 3, 0, -99); a_, b_ = np.maximum(sc.D, (Y[:, None] - top[None, :] + trim[None, :])[None] + .10), hd.D; q_ = np.maximum(K - np.abs(a_ - b_), 0) / K; sc.D = (np.minimum(a_, b_) - q_ * q_ * K * .25).astype(np.float32)
            ax = unit(s.NT - s.NB); bk = unit(np.cross((1, 0, 0), ax)); bk = bk if bk[2] > 0 else -bk
            def ring(t, n, L, r, off, lift=.24, front=0):
                q = s.NB + (s.NT - s.NB) * t
                for i in range(n):
                    a = 2 * math.pi * (i + off) / n; d = A(1, 0, 0) * math.sin(a) - bk * math.cos(a)
                    if front and math.cos(a) < front - 1: continue
                    tuft(sc, q, d, -ax + d * .1 + A(0, -.2, .15), L * sf, r * 1.1, lift * .6, .24, .36, .46)
            if not (s.bare or s.sleek): ring(-.05, 15, 1.0, .40, .5, .04, 1.45); ring(.22, 11, 1.0, .50, 0); ring(.60, 12, .80, .44, .5, .16)      # ruff, from the chest up to the jaw
            c = A(0, s.hy, 0); r_ = random.Random(9)
            for row, (z0, n) in enumerate(() if s.bare or s.sleek else ((.2, 5), (.7, 5))):       # underside and flanks
                for i in range(n):
                    z = s.zf + 2.1 + (s.zb - s.zf - 4.4) * (i + .5 * row) / (n - .5)
                    for sx in (1, -1): tuft(sc, A(0, s.hy, z), (sx * (.25 if row == 0 else 1.0), -1.0 if row == 0 else -.25, 0), (0, -.35, 1), .95 * sf, .52, .16, .22, .36)
            for sx in () if s.bare or s.sleek else (1, -1):                     # breeches behind the thighs, and behind the elbows
                for y_, L in ((s.B["hip"][0] - .6, .9), (s.B["hip"][0] - 1.6, .9), (s.B["kn"][0] + .5, .75)): tuft(sc, A(s.bx * sx, y_, s.zb - .3), (.25 * sx, 0, 1), (0, -1, .25), L * sf, .50, .14, .22, .36)
            T, R = s.tailpts, s.tailrad
            for j, i in enumerate(() if s.bare or s.sleek else range(6, len(T) - 9, 4)):          # soft locks all along the tail
                d = unit(T[i + 1] - T[i]); u = unit(np.cross(d, (1, 0, 0)))
                for m_ in range(4): a = (m_ + .5 * (j % 2)) * math.pi / 2; tuft(sc, np.array(T[i]), A(1, 0, 0) * math.cos(a) + u * math.sin(a), d, .9 * sf, .60 * R[i], .03, .20, .28)
            if s.bare or s.sleek: sc.cut(Above(y, H, 4.5 * h, H[2] + .75 * h, .62 * h), .30 * h)      # (nothing hides the join here: the nape slopes in under the skull)
            else: sc.cut(Above(y, H, 4.5 * h), .05)
        if g("plush") > 0:                                       # the nape runs down into the back in one line, with no step behind the shoulders
            ix = int(round(-sc.lo[0] / sc.h)); ln = s.a["length"]
            def top(z): c = np.nonzero(sc.D[ix, :, int(round((z - sc.lo[2]) / sc.h))] < 0)[0]; return sc.lo[1] + sc.h * c[-1]
            za, zb_ = s.zf + 1.5, s.zf + 4.6 * ln; ra, rb = 1.2, 1.5; sc.add(Cone((0, top(za) - ra - .35, za), (0, top(zb_) - rb - .15, zb_), ra, rb), 1.0)
        if g("tufts") > 0 and not s.bare: s.pelt(sc)
        return sc
    def pelt(s, sc):
        """Her body fur, sculpted like the tufts of the head: big soft locks where the owner's sheet has them, and smooth coat between."""
        plush = s.a.get("plush", 0) > 0; tipr = .13 if plush else .05; n = sc.n - 1; at = lambda q: sc.D[tuple(np.clip(np.round((q - sc.lo) / sc.h).astype(int), 0, n))]; new = []; r_ = random.Random(3); hy, zf, zb = s.hy, s.zf, s.zb; pl = s.a["plush"] if s.a.get("plush", 0) > 0 else 1.0; Q = s.hy / 6.554      # (sizes below are Clover Kitten's; bigger cats scale them)
        def lk(o, d, flow, L, r, lift=.22, k=.16, flat=.55):
            """found from o in direction d, combed along flow; all are placed on the bare skin first, then added together"""
            o = np.array(o, float); d = unit(d); last = None; L, r = L * Q * pl, r * Q * (.4 + .6 * pl)
            for i in range(int(7 / sc.h)):
                v = at(o + d * i * sc.h)
                if v > 0 and last is not None: break
                if v <= 0: last = i * sc.h
            if last is None: return
            p = o + d * last; e = 2 * sc.h; N = unit(A(*[at(p + e * u) - at(p - e * u) for u in np.eye(3)]) + 1e-6 * d); f = np.array(flow, float); f = unit(f - N * (f @ N)); f = unit(f + np.cross(N, f) * r_.uniform(-.10, .10)); ax = unit(f + N * lift); F = frame(ax, forward=N); L = L * r_.uniform(.90, 1.10)
            a = p - N * r * flat * .75; L *= 1.12; m = a + ax * L * .42; new.append((Cone(tuple(a), tuple(m), r, r * .82, frame=F, squash=(1, 1, flat)), k)); new.append((Cone(tuple(m), tuple(a + ax * L), r * .82, tipr, frame=F, squash=(1, 1, flat)), .12 if plush else .06))
        for y, xs, L in ((1.25, (1.25,), 1.35), (.70, (.95,), 1.45), (.0, (.42, .90 if plush else 1.25), 1.5), (-.50, (0, .72 if plush else .80), 1.5), (-1.05, (.36,), 1.35)) + (((1.75, (.40, 1.15), 1.4), (1.20, (0, .80), 1.5), (.55, (.45,), 1.5)) if not getattr(s, 'collared', True) else ()):       # the bib
            for x in xs:
                for sx in ((1, -1) if x else (1,)): lk((x * sx * Q, hy + y * Q, zf + .6), (.10 * sx * x, 0, -1), (.10 * sx * x, -1, 0), L * (.88 if plush else 1), .47, .22 if plush else .28)
        for sx in (1, -1):
            for y, z, L in () if s.sleek else ((1.45, -.55, 1.3), (1.30, .35, 1.35), (.75, -.95, 1.35), (.65, -.10, 1.4), (.60, .80, 1.3), (-.05, -.60, 1.3), (-.10, .35, 1.3)): lk((0, hy + y * Q, zf + z * Q), (sx, 0, 0), (.1 * sx, -1, .45), L * ((.60 if y < .3 else .66 if y < 1 else .72) if plush else 1), .46, (-.20 if y < .3 else -.12) if plush else .22)      # the ruff over the shoulders
            for y, L in ((-.9, .95), (-1.6, .9)): lk((s.fx * sx, hy + y * Q, zf + .3), (.2 * sx, 0, 1), (0, -1, .5), L, .36, .08 if plush else .24)               # behind the elbows
            for y, L in () if s.sleek else ((s.B["hip"][0] - .5, 1.15), (s.B["hip"][0] - 1.4, 1.1), (s.B["kn"][0] + .5, .95)): lk((s.bx * sx, y, zb - .3), (.35 * sx, 0, 1), (0, -1, .35), L * (.85 if plush else 1), .42, .03 if plush else .13)      # breeches
            if not plush or s.a.get("lion"): lk((s.bx * sx, s.B["hk"][0] + .35, s.B["hk"][1] - .3), (0, 0, 1), (0, -1, .55), .70, .26, .26)                                  # the point of the hock
            for z, y in () if plush else ((zf + 2.0, .1), (zf + 3.3, -.1), (zb - .9, .15)): lk((0, hy + y, z), (sx, 0, 0), (0, -.55, 1), 1.25, .46, .10)      # flanks
            for z in () if plush else (zf + 1.6, zf + 2.9, zb - .6, zb + .5): lk((.45 * sx, hy, z), (.28 * sx, 1, 0), (.12 * sx, -.1, 1), 1.2, .42, .13)      # along the back
            for z in () if plush else (zf + 2.0, zf + 3.1): lk((.5 * sx, hy, z), (.3 * sx, -1, 0), (0, -.5, 1), 1.0, .38, .20)                              # under the belly
        T, R = s.tailpts, s.tailrad; m = len(T); bush = s.a["tailend"] in ("plume", "puff")
        if bush and s.a.get("long", 0) > 0: new += s.longtail()
        elif bush and plush:                                       # a full brush: short soft locks lying along the tail, closing together at the tip
            P_ = np.array(T); end = P_[-1] + unit(P_[-1] - P_[-3]) * R[-1] * 1.5
            for j, t in enumerate((.26, .34, .42, .50, .58, .66, .74, .82, .90)):
                i = min(int(m * t), m - 2); d = unit(P_[i + 1] - P_[i]); u = unit(np.cross(d, (1, 0, 0))); n_ = 6
                for q in range(n_):
                    a = (q + .5 * (j % 2)) * 2 * math.pi / n_; o = A(1, 0, 0) * math.cos(a) + u * math.sin(a); p_ = P_[i] + o * R[i]; far = np.linalg.norm(end - p_); late = t > .7; fl = unit(end - p_) if late else d
                    lk(P_[i], o, fl, min(1.35 * R[i], .80 * far) / 1.12 / Q / pl, .46 * R[i] / Q / (.4 + .6 * pl), .0 if late else .06, .16)
        else:
            for j, i in enumerate(sorted({int(m * t) for t in (() if plush else (.42, .56, .69, .80))})):
                i = min(i, m - 2); d = unit(np.array(T[i + 1]) - np.array(T[i])); u = unit(np.cross(d, (1, 0, 0))); end = i > .78 * m
                for q in range(4): t = (q + .5 * (j % 2)) * 2 * math.pi / (4); lk(np.array(T[i]), A(1, 0, 0) * math.cos(t) + u * math.sin(t), d, .85 * R[i] / .60 / Q, .55 * R[i] / Q, -.10 if end else .06, .12)
        for c, k in new: sc.add(c, k)
    def headblend(s):
        """The underside of the head, a hair smaller than the real one, for the neck to grow out of."""
        g = s.a.get; h, H, w, ck = s.hs, s.H, s.a["headw"], s.a["cheek"]; sk = s.skullshape(); sk.r = sk.r - .07; o = [(sk, 0)]
        for sx in (1, -1): o += [(Ell(tuple(H + A(1.0 * sx * w, -.66, -.05) * h), (1.55 * ck * h, 1.40 * ck * h, 2.1 * h)), .60 * h)]
        return o + [(Ell(tuple(H + A(0, -1.42, -.75) * h), (1.8 * w * h, 1.05 * h, 2.0 * h)), .55 * h)]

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
