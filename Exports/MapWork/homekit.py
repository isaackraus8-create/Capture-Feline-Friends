# Shared shapes for the houses and their furniture (owner request 2026-12-24: the look of the pet store, chunky and varied).
# Front = -Y, stands on z = 0. Four looks: 0 Basic (cottage wood), 1 Cozy (plush cat), 2 Fancy (shells and gold), 3 Royal (velvet and
# crowns). homemain() also writes out/<file>_meta.json: Top = flat place for small things { height, half width, half depth, x, y }.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from props import *
import props, kit
Model.__bool__ = lambda s: False      # so that "a or b" in a list draws both
W1 = np.array([1, 1, 1.])
def K(col, up=.32, dn=.30):
    a = c(col); return dict(col=a, hi=mix(a, W1, up), lo=mix(a, a * np.array([.66, .60, .82]), dn / .5 if dn < .5 else 1))
GOLD = dict(col="gold", hi="gold_hi", lo="gold_lo"); CREAM = K("FFF4E8"); WHITE = K("FBF7FF"); PINK = dict(col="pink", hi="pink_hi", lo=mix(P["pink"], P["pink_lo"], .6)); ROSE = K("E8709F"); BLUE = K("8FC0F2"); SKYB = K("BFE0FA"); MINTK = K("9ADFC0"); LILA = K("C3AEEF"); VIOL = K("6A48B8"); DEEP = K("4B348E"); INK = K("3D3560"); BUT = K("FFDD8A"); OAK = dict(col="wood", hi="wood_hi", lo="wood_lo"); OAKL = K("DDB07C"); NUT = K("8A5E48"); GREEN = dict(col="leaf", hi="leaf_hi", lo="leaf_lo"); TERRA = K("E08A63"); REDK = K("F0637A"); GREY = K("C9C6DA"); CORAL = K("FF9C8A"); AQUA = K("7FDCE0"); BLUSH = K("FFD3E2")
S = [dict(body=OAK, light=OAKL, cloth=BLUE, two=CREAM, acc=ROSE, met=K("E8E2EE"), knob=CREAM), dict(body=CREAM, light=WHITE, cloth=PINK, two=BLUSH, acc=ROSE, met=ROSE, knob=PINK), dict(body=WHITE, light=K("E9E0FC"), cloth=LILA, two=K("F2EBFF"), acc=GOLD, met=GOLD, knob=GOLD), dict(body=DEEP, light=VIOL, cloth=K("8A4FC8"), two=K("F6E7FF"), acc=GOLD, met=GOLD, knob=GOLD)]
rad = math.radians
sg = lambda v, e: math.copysign(abs(v) ** e, v)
def soft(m, size, at=(0, 0, 0), rot=(0, 0, 0), e=.45, nu=16, nv=8, **k):
    """a cushion: a rounded, smooth block; at = middle of its underside"""
    bm = bmesh.new(); R = []; a, b, h = size[0] / 2, size[1] / 2, size[2] / 2
    for i in range(nv + 1):
        p = -PI / 2 + PI * i / nv; z = h + h * sg(math.sin(p), e)
        R.append([bm.verts.new((0, 0, z))] if i in (0, nv) else [bm.verts.new((a * abs(math.cos(p)) ** e * sg(math.cos(6.28318 * (j + .5) / nu), e), b * abs(math.cos(p)) ** e * sg(math.sin(6.28318 * (j + .5) / nu), e), z)) for j in range(nu)])
    for A, B in zip(R, R[1:]):
        for j in range(nu): q = list(dict.fromkeys([A[j % len(A)], A[(j + 1) % len(A)], B[(j + 1) % len(B)], B[j % len(B)]])); len(q) > 2 and bm.faces.new(q)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k.setdefault("smooth", True); return m.add(bm, M=mat(at, rot), **k)
def rr(w, h, r, n=3, y0=0): r = min(r, w / 2 - .01, h / 2 - .01); return arcpts(r, -PI / 2, 0, n, w / 2 - r, y0 + r) + arcpts(r, 0, PI / 2, n, w / 2 - r, y0 + h - r) + arcpts(r, PI / 2, PI, n, r - w / 2, y0 + h - r) + arcpts(r, PI, 1.5 * PI, n, r - w / 2, y0 + r)
def oval(a, b, n=20, y=0): return [(a * math.cos(6.28318 * i / n), y + b * math.sin(6.28318 * i / n)) for i in range(n)]
def shellout(w, h, n=6, base=.35): return [(w * .38, 0)] + [(w / 2 * q * math.cos(t), h * base + h * (1 - base) * q * math.sin(t)) for t in np.linspace(0, PI, n * 4 + 1) for q in (.90 + .10 * abs(math.sin(n * t)) ** .6,)] + [(-w * .38, 0)]
def archout(w, h, n=10, sh=.62): return [(w / 2, 0), (w / 2, h * sh)] + [(x, h * sh + .03 * h + h * (.97 - sh) * max(0, math.cos(PI * x / w * 1.08)) ** .8) for x in np.linspace(w * .43, -w * .43, n)] + [(-w / 2, h * sh), (-w / 2, 0)]
def heart(r, n=16): return [(r * 16 * math.sin(t) ** 3 / 16, r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 15) for t in np.linspace(2 * PI, 0, n + 1)[:-1]]
def star5(r, k=.52, n=5): return [(r * (1 if i % 2 == 0 else k) * -math.sin(PI * i / n), r * (1 if i % 2 == 0 else k) * math.cos(PI * i / n)) for i in range(2 * n)]
def flowerout(r, n=6, d=.16, seg=5): return [(r * (1 - d + d * abs(math.sin(n * t / 2)) ** .7 * 1.0) * math.cos(t), r * (1 - d + d * abs(math.sin(n * t / 2)) ** .7) * math.sin(t)) for t in np.linspace(0, 2 * PI, n * seg + 1)[:-1]]
def ins(o, s):
    x = [p[0] for p in o]; y = [p[1] for p in o]; cx, cy = (min(x) + max(x)) / 2, (min(y) + max(y)) / 2; w, h = (max(x) - min(x)) / 2, (max(y) - min(y)) / 2; return [(cx + (a - cx) * (1 - s / w), cy + (b - cy) * (1 - s / h)) for a, b in o]
def up(m, o, h, at, bevel=.12, **k): return block(m, o, h, at, FRONT, bevel=bevel, **k)      # a flat shape standing up; at = its back plane, it comes h forward
def lay(m, o, h, at, bevel=.12, **k): return m.slab(o, h, at, bevel=bevel, **k)
def rim(m, o, w, h, at, rot=FRONT, bevel=.08, **k): return strip(m, o, ins(o, w), h, at, rot, bevel=bevel, closed=True, **k)
def cone(m, r, h, at, n=8, **k): return m.lathe([(r, 0), (r * .55, h * .5), (0, h)], at, n=n, **k)
def crown(m, at, r=.7, k=GOLD, gem=REDK):
    x, y, z = at; m.lathe([(r * .82, 0), (r * .9, r * .08), (r * .92, r * .34), (r * .8, r * .4), (0, r * .4)], at, n=12, smooth=False, **k)
    for i in range(5): a = -PI / 2 + i * PI * 2 / 5; p = (x + math.cos(a) * r * .74, y + math.sin(a) * r * .74, z + r * .32); cone(m, r * .3, r * .72, p, 6, **k); m.ball(r * .15, (p[0], p[1], p[2] + r * .74), sub=1, **k)
    m.ball(r * .17, (x, y - r * .9, z + r * .2), sub=1, **gem)
def ears2(m, w, z, y, s, k, inner="blossom", spread=.36, tilt=.2, d=None):
    for q in (-1, 1): ear(m, (q * w * spread, y, z), s, s * 1.15, d or s * .42, (0, q * tilt, 0), inner=inner, **k)
def face(m, y, z, s=1., ink=INK, nose="pink", x=0):
    """a sleepy cat face on a wall at y (drawn towards -y)"""
    for q in (-1, 1): m.tube([(x + s * (q * .62 + .26 * math.cos(a)), y - .03, z + s * .2 * math.sin(a)) for a in np.linspace(PI + .25, 2 * PI - .25, 6)], .065 * s, 5, **ink); m.ball((.2 * s, .06 * s, .13 * s), (x + q * .98 * s, y, z - .28 * s), sub=1, col="blossom", hi="blossom", lo="blossom")
    m.ball((.13 * s, .1 * s, .1 * s), (x, y - .03, z - .2 * s), sub=1, col=nose); m.tube([(x + s * a, y - .03, z - s * b) for a, b in ((-.28, .36), (-.14, .46), (0, .33), (.14, .46), (.28, .36))], .05 * s, 5, **ink)
def legs(m, t, w, d, h, r=.3):
    for a in (-1, 1):
        for b in (-1, 1):
            x, y = a * w / 2, b * d / 2
            if t == 0: m.tube([(x * 1.0, y, h), (x * 1.05, y * 1.05, 0)], [r * 1.15, r * .8], 8, **OAK)
            elif t == 1: m.cyl(r * 1.1, h, (x, y, 0), r2=r * 1.0, n=10, bevel=.06, **CREAM); m.ball((r * 1.7, r * 1.9, r * 1.15), (x, y - r * .3, r * .95), sub=2, **PINK); [m.ball(r * .6, (x + q * r * .95, y - r * 1.75, r * .62), sub=1, **BLUSH) for q in (-1, 0, 1)]
            elif t == 2: m.lathe([(r * .55, 0), (r * .8, r * .3), (r * .5, r * .8), (r * .75, h * .6), (r * 1.15, h * .82), (r * .8, h)], (x, y, 0), n=10, **GOLD)
            else: m.ball(r * 1.35, (x, y, r * 1.25), sub=2, **GOLD); m.lathe([(r * .8, r * 1.6), (r * 1.3, h * .7), (r * 1.5, h)], (x, y, 0), n=8, smooth=False, **GOLD)
def knob(m, t, x, y, z, s=.24):
    if t == 1: pawp(m, s * 1.5, (x, y, z), h=.16, n=9, **PINK)
    elif t == 0: m.ball(s, (x, y - s * .5, z), sub=1, **CREAM)
    elif t == 2: m.ball((s * 1.2, s * .8, s * 1.2), (x, y - s * .4, z), sub=2, **GOLD)
    else: up(m, star5(s * 1.6, .55, 4), .18, (x, y, z), bevel=.05, **GOLD)
def fr(m, t, w, h, x, y, z, k, kn=None, r=.2, d=.2):
    """a drawer or door front: raised panel with a rim and knobs (list of x, z from its middle)"""
    o = [(a + x, b) for a, b in rr(w, h, r)]; up(m, o, d, (0, y, z), bevel=.07, **k)
    if t >= 2: rim(m, [(a + x, b) for a, b in ins(rr(w, h, r), .22)], .12, .1, (0, y - d + .02, z), bevel=.03, **GOLD)
    for a, b in kn or []: knob(m, t, x + a, y - d, z + h / 2 + b)
def back(m, t, w, h, d, y, z, k, k2, tuft=True):
    """the back of a sofa, chair or bed, each look with its own outline; y = back plane"""
    if t == 0: soft(m, (w, d, h), (0, y - d / 2, z), e=.3, **k); m.box((w * .9, .3, h * .5), (0, y + .02, z), bevel=.1, **OAK)
    elif t == 1:
        up(m, rr(w, h * .86, min(w, h) * .34, 5), d, (0, y, z), bevel=min(.34, d * .4), smooth=False, **k); s = min(w * .30, h * .52); ears2(m, w, z + h * .78, y - d / 2, s, k, spread=.5 - s / w * .62, d=d * .9)
        if tuft: face(m, y - d - .02, z + h * .52, min(w * .16, h * .26, 1.1))
    elif t == 2:
        o = shellout(w, h, 7 if w > 7 else 5); up(m, o, d, (0, y, z), bevel=min(.26, d * .4), **k); n = 7 if w > 7 else 5
        for i in range(1, n): a = PI * i / n; m.tube([(math.cos(a) * w * .10, y - d - .03, z + h * .2), (math.cos(a) * w * .405, y - d - .03, z + h * (.35 + .55 * math.sin(a)))], [.07, .12], 5, **GOLD)
        m.ball((w * .07, .2, w * .07), (0, y - d, z + h * .2), sub=2, **k2)
    else:
        o = archout(w, h); up(m, o, d, (0, y, z), bevel=min(.2, d * .4), **k); rim(m, [(a * 1.03, b * 1.02) for a, b in o], .36, .34, (0, y - d + .12, z), **GOLD); crown(m, (0, y - d / 2, z + h * .99), min(.95, w * .13))
        if tuft: [m.ball((.17, .12, .17), (a * w, y - d - .02, z + h * b), sub=1, **GOLD) for a in (-.27, 0, .27) for b in (.36, .62)]
def seatcloth(m, w, d, h, x, y, z, k, n=1):
    for i in range(n): q = w / n; soft(m, (q * .99, d, h), (x - w / 2 + q * (i + .5), y, z), e=.34, **k)
def pillow(m, s, at, rot, k, kind=0, k2=None):
    if kind == 0: soft(m, (s, s * .4, s), at, rot, e=.5, nu=12, nv=6, **k)
    elif kind == 1: M = mat(at, rot); up_ = heart(s * .56); bm = None; with_ = moved(m, M)
    if kind == 1:
        with moved(m, mat(at, rot)): block(m, heart(s * .56), s * .34, (0, s * .17, s * .5), FRONT, bevel=s * .13, smooth=True, **k)
    elif kind == 2: m.tube([V(at) + Euler(rot).to_matrix() @ V((-s * .8, 0, s * .3)), V(at) + Euler(rot).to_matrix() @ V((s * .8, 0, s * .3))], s * .3, 12, **k)
def books(m, x0, x1, y, z, h=1.5, d=1.1, seed=3):
    r = random.Random(seed); x = x0; C = (PINK, BLUE, MINTK, LILA, BUT, CORAL, CREAM, ROSE, AQUA)
    while x < x1 - .25:
        w = min(r.uniform(.26, .46), x1 - x); k = r.choice(C); q = h * r.uniform(.74, 1); m.box((w * .94, d, q), (x + w / 2, y, z), bevel=.05, **k)
        if w > .33: m.box((w * .96, d + .04, .12), (x + w / 2, y, z + q * .72), bevel=0, **CREAM)
        x += w
def pot(m, r, h, at=(0, 0, 0), k=TERRA, n=14, lip=True):
    m.lathe([(r * .68, 0), (r * .74, .06), (r * .98, h * .8)] + ([(r * 1.1, h * .8), (r * 1.13, h), (r * .92, h)] if lip else [(r, h), (r * .88, h)]) + [(r * .86, h * .86), (0, h * .86)], at, n=n, **k); m.lathe([(r * .87, h * .87), (0, h * .94)], at, n=n, col="soil", hi="soil", lo="soil_lo")
def leafup(m, p, a, L, w, k=("leaf_lo", "leaf", "leaf_hi"), droop=.5, up_=1.2, heartl=False):
    """a big soft leaf on a stalk growing out of p towards the angle a"""
    x, y, z = p; q = []; dx, dy = math.cos(a), math.sin(a); n = 5; T = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(T["v"]); sx, sy = -dy, dx
    for i in range(n + 1):
        t = i / n; wd = w * math.sin(PI * min(1, t * .92 + .08)) ** .8 * (1.12 - .5 * t); f = L * t; hh = up_ * L * (t - droop * t * t); c0 = V((x + dx * f, y + dy * f, z + hh)); q.append((c0 + V((sx, sy, 0)) * wd / 2 + V((0, 0, .1 * w)), c0, c0 - V((sx, sy, 0)) * wd / 2 + V((0, 0, .1 * w))))
    T["v"] += [tuple(v) for r in q for v in r] * 2; A, B, C = [c(v) for v in k]
    for i in range(n):
        for j in (0, 1): f = [b + 3 * i + j, b + 3 * i + j + 1, b + 3 * i + j + 4, b + 3 * i + j + 3]; ks = [mix(A, C, min(1, (i + e) / n)) if s else mix(A, B, (i + e) / n) for e, s in ((0, j == 0), (0, j == 1), (1, j == 1), (1, j == 0))]; T["f"] += [f, [v + 3 * (n + 1) for v in f[::-1]]]; T["c"] += [ks, [v * .82 for v in ks[::-1]]]; T["s"] += [True, True]
def blossom(m, at, r, k=PINK, n=5, mid=BUT, tilt=(0, 0, 0)):
    M = mat(at, tilt)
    with moved(m, M):
        for i in range(n): a = 6.28318 * i / n; m.ball((r * .56, r * .56, r * .24), (math.cos(a) * r * .6, math.sin(a) * r * .6, 0), sub=1, **k)
        m.ball((r * .32, r * .32, r * .26), (0, 0, r * .1), sub=1, **mid)
def glow(m, **k): return m.on("Glow", material="Neon", ao=False)
def glo(m, fn, *a, **k): glow(m); fn(*a, **{**dict(col="FFE9AE", hi="FFF5CF", lo="FFD28C"), **k}); m.on("Main")
def fish(m, at, s, k=CORAL, yaw=0, k2=None):
    with moved(m, mat(at, (0, 0, yaw))): m.ball((s, s * .42, s * .62), (0, 0, 0), sub=2, **k); block(m, [(0, 0), (s * .8, s * .55), (s * .6, 0), (s * .8, -s * .55)][::-1], s * .22, (s * .75, s * .11, 0), FRONT, bevel=.03, **(k2 or k)); [m.ball(s * .13, (-s * .55, q * s * .34, s * .14), sub=1, **INK) for q in (-1, 1)]
def kitty(m, at, s, k=CREAM, yaw=0, k2=BLUSH, sleepy=True):
    """a sitting toy cat, about 2.6 s high"""
    with moved(m, mat(at, (0, 0, yaw))):
        m.lathe([(.55 * s, 0), (.82 * s, .12 * s), (.86 * s, .5 * s), (.6 * s, 1.1 * s), (.3 * s, 1.4 * s)], n=14, **k); m.ball((.92 * s, .78 * s, .74 * s), (0, -.05 * s, 1.72 * s), sub=2, **k)
        for q in (-1, 1): ear(m, (q * .52 * s, 0, 2.18 * s), .66 * s, .7 * s, .4 * s, (0, q * .25, 0), inner="blossom", **k); m.ball((.24 * s, .34 * s, .2 * s), (q * .34 * s, -.72 * s, .2 * s), sub=1, **k2)
        face(m, -.82 * s, 1.72 * s, .52 * s); m.tube([(.5 * s, .5 * s, .2 * s), (1.0 * s, .4 * s, .25 * s), (1.12 * s, -.1 * s, .5 * s)], [.2 * s, .18 * s, .15 * s], 7, **k2)
META = {}
def top(m, z, hw, hd, x=0, y=0): META.setdefault(m.name, {})["Top"] = [round(v, 3) for v in (z, hw, hd, x, y)]; return m
def note(m, **k): META.setdefault(m.name, {}).update(k); return m
def homemain(fname, makers, **kw):
    kit.main(fname, makers, **kw); f = os.path.join(HERE, "out", fname + "_meta.json"); old = json.load(open(f)) if os.path.exists(f) else {}; old.update(META); json.dump(old, open(f, "w"))
