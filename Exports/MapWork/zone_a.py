# Sunny Desert and Snowy Peaks: cacti, palm, sandstone landmarks; snowy pines, ice, igloo, snow cat. Run: see STYLE.md (names after -- do only some).
# Extra looks: VIEWS="((-28,22),(150,18))" COLS=4 PX=420 in the environment; CHECK=1 reports faces seen from their back (invisible in Roblox).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import *
from props import PI, FRONT, WOOD, IRON, moved, arcpts, block, strip, pawp, ear, lantern, post, cull
sin, cos, TAU = math.sin, math.cos, 2 * math.pi
for k_, v_ in dict(sand="E88E58", sand_hi="FFC58A", sand_lo="BC654C", clay="F2AC70", clay_hi="FFDEAC", clay_lo="CE7D58", dune="F6C98C", dune_hi="FFE6B8", dune_lo="D9955F", door="5A2F3E", door_hi="8A4A48",
    cactus="55AE5C", cactus_hi="A6DF78", cactus_lo="2B7660", paddle="6DBB62", paddle_hi="B9E67F", paddle_lo="35806A", palm="5DBB4C", palm_hi="BCE86A", palm_lo="2A8258", dry="E8B85A", dry_hi="FFE59A", dry_lo="B5783F", sage="9CD086", sage_hi="ECF29A", sage_lo="4B8A74", spine="FFF3D6",
    turq="38BDB8", turq_hi="A0F0DE", turq_lo="22838F", snow="E9F0FF", snow_hi="FFFFFF", snow_lo="AEBBEC", frost="93A2CF", frost_hi="D3DFF7", frost_lo="5F69A0", ice="9FD8F6", ice_hi="F2FDFF", ice_lo="6A9FE6", needle="2E8C86", needle_hi="7ACDB9", needle_lo="1F5C70", coal="3A3656").items(): P[k_] = hx(v_)
def K3(n, **k): return dict(col=n, hi=n + "_hi", lo=n + "_lo", **k)
BARK, SAND, CLAY, DUNE, TURQ, GOLD, SNOW, FROST, PINK = (K3(n) for n in ("bark", "sand", "clay", "dune", "turq", "gold", "snow", "frost", "pink"))
def tint(D, t): return {k: np.clip(c(v) * (1 + t), 0, 1) for k, v in D.items()}
def ramp3(lo, col, hi, t): t = min(max(t, 0), 1); return mix(c(lo), c(col), t * 2) if t < .5 else mix(c(col), c(hi), t * 2 - 1)
def ramp(n, t): return ramp3(n + "_lo", n, n + "_hi", t)
# ---------------------------------------------------------------- hanging models (as in nature.py)
DROP = 6.0
class Hang(Model):
    """hangs below z = 0: baked and pictured DROP higher, so the ground does not shade or hide it"""
    def objects(s, **k):
        for L in s.L.values(): L["v"] = [(x, y, z + DROP) for x, y, z in L["v"]]
        out = super().objects(**k); s.move(out, -DROP)
        for i in s.info.values(): i["mid"][1] = round(i["mid"][1] - DROP, 4)
        return out
    def move(s, obs, d):
        for o in obs: o.data.transform(Matrix.Translation((0, 0, d))); o.data.update()
def _sheet(f, ms, _old=kit.sheet, **k): [m.move(o, DROP) for m, o in ms if isinstance(m, Hang)]; _old(f, ms, **k)
kit.sheet = _sheet
# ---------------------------------------------------------------- builders
def raw(m, vs, fs, cs, two=True, smooth=False):
    """vertices, faces and one colour per vertex, as they are, to the current layer"""
    L = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"] += [tuple(float(x) for x in v) for v in vs]
    for f in fs: f = list(dict.fromkeys(f)); L["f"].append([b + i for i in f]); L["c"].append([np.asarray(cs[i], float) for i in f]); L["s"].append(smooth)
    if two: m.flags.setdefault(m.layer, {})["two"] = True
def frame(n, d):
    n = V(n).normalized(); d = V(d); d = d - n * d.dot(n)
    if d.length < 1e-4: d = V((1, 0, 0)) - n * n.x
    d.normalize(); return n, d, n.cross(d)
def leaf(m, p, n, d, k, t=.5, shape=.7, lift=.3, col="needle"):
    n, d, s = frame(n, d); p = V(p); q = (d + n * lift).normalized(); a = ramp(col, t); h = mix(a, c(col + "_hi"), .28)
    raw(m, [p - q * k * .4, p + s * k * shape * .5 + n * k * .1, p + q * k * .6, p - s * k * shape * .5 + n * k * .1], [[0, 1, 2], [0, 2, 3]], [a * .86, a, h, a * .94])
def head(m, at, n, r, col, petals=5, mid="petal_yellow", cup=.18, point=.7):
    """an open flower with solid look from both sides: creased petals, little domed middle"""
    n, x, y = frame(n, (1, .13, .2)); at = V(at); C = c(col); C = mix(C, P['red'], .2); I = mix(C, P['pink_lo'], .5); T = mix(C, [1, 1, 1], .55); yaw = m.rng.random() * TAU
    for i in range(petals):
        a = yaw + TAU * i / petals; d = x * cos(a) + y * sin(a); s = n.cross(d); k = r; q = k * 3.1 / petals; P_ = lambda f, g, z: at + d * k * f + s * q * g + n * k * z
        raw(m, [P_(.05, 0, 0), P_(.55, .55, cup), P_(.98, point * .5, cup * 1.2), P_(.98, -point * .5, cup * 1.2), P_(.55, -.55, cup)], [[0, 1, 2], [0, 2, 3], [0, 3, 4]], [I, mix(C, T, .4), T, T, C])
    M = c(mid); vs = [at + (x * cos(j * TAU / 5) + y * sin(j * TAU / 5)) * r * .28 + n * r * .05 for j in range(5)] + [at + n * r * .34]; raw(m, vs, [[j, (j + 1) % 5, 5] for j in range(5)], [M * .88] * 5 + [mix(M, [1, 1, 1], .3)])
def fpaw(m, r, at, rot=FRONT, h=.14, D=None):
    """a light paw print for small or far places"""
    M = mat(at, rot); C = c(D["col"]); H = c(D["hi"]); S = [[(.58 * cos(t) * (1 - .22 * sin(t)), -.24 + .42 * sin(t)) for t in (TAU * (j + .5) / 8 for j in range(8))]] + [[(x + a * cos(t) * cos(q) - b * sin(t) * sin(q), y + a * cos(t) * sin(q) + b * sin(t) * cos(q)) for t in (TAU * j / 5 + .3 for j in range(5))] for x, y, a, b, q in ((-.70, .18, .19, .26, .45), (-.25, .58, .19, .28, .14), (.25, .58, .19, .28, -.14), (.70, .18, .19, .26, -.45))]
    for o in S: n = len(o); g = V((sum(p[0] for p in o) / n, sum(p[1] for p in o) / n, 0)); raw(m, [M @ (V((x, y, 0)) * r) for x, y in o] + [M @ ((g + (V((x, y, 0)) - g) * .86) * r + V((0, 0, h))) for x, y in o], [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)] + [[n + j for j in range(n)]], [C * .9] * n + [mix(C, H, .3)] * n, two=False)
def ear2(m, at, w, h, d, rot=(0, 0, 0), inner="turq", D=None):
    """a light cat ear for small or far cats"""
    M = mat(at, rot); C = [c(D[k]) for k in ("lo", "col", "hi")]; n = 6; vs, cs = [], []
    for t, s, k in ((0, 1, .25), (.45, .74, .6), (.85, .28, .9)): vs += [M @ V((w / 2 * s * cos(TAU * j / n), d / 2 * s * sin(TAU * j / n) * (1 if j in (1, 2) else .55), h * t)) for j in range(n)]; cs += [ramp3(*C, k)] * n
    vs.append(M @ V((0, 0, h))); cs.append(C[2]); raw(m, vs, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in (0, 1) for j in range(n)] + [[2 * n + j, 2 * n + (j + 1) % n, 3 * n] for j in range(n)], cs, two=False, smooth=True)
    y = lambda t: -d / 2 * .48 * (1 - t * .98) - .05 * h ** .5; raw(m, [M @ V(p) for p in ((-w * .27, y(.1), h * .1), (w * .27, y(.1), h * .1), (w * .16, y(.5), h * .5), (0, y(.8), h * .8), (-w * .16, y(.5), h * .5))], [[0, 1, 2, 3, 4]], [c(inner) * .9] * 2 + [c(inner)] * 3, two=False)
def path_frames(pts):
    pts = [V(p) for p in pts]; up = None; out = []
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); up = (V((1, 0, 0)) if abs(d.x) < .8 else V((0, 1, 0))) if up is None else up; x = (up - d * up.dot(d)).normalized(); up = x; out.append((p, x, d.cross(x), d))
    return out
def ribbed(m, pts, rad, ribs=8, deep=.17, col="cactus", dome=True, spines=0, sp=1, z0=None, z1=None):
    """a cactus limb: ribs with light crests and dark grooves, round top; returns (tip, direction)"""
    F = path_frames(pts); R = list(rad); n = ribs * 2; rows = [(p, x, y, r) for (p, x, y, d), r in zip(F, R)]; p, x, y, d = F[-1]; r = R[-1]
    if dome: rows += [(p + d * r * .45, x, y, r * .90), (p + d * r * .80, x, y, r * .60)]
    tip = p + d * r * (.98 if dome else .12); lo, hi = (z0 if z0 is not None else min(q[0].z for q in rows)), (z1 if z1 is not None else tip.z); vs, cs, fs = [], [], []
    for p, x, y, r in rows:
        for j in range(n): a = TAU * j / n; k = r * (1 if j % 2 == 0 else 1 - deep); q = p + (x * cos(a) + y * sin(a)) * k; t = (q.z - lo) / max(hi - lo, .1); vs.append(q); cs.append(ramp(col, .22 + .62 * t + (.16 if j % 2 == 0 else -.24)))
    b = len(rows) - 1; vs.append(tip); cs.append(ramp(col, .95))
    for i in range(b): fs += [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for j in range(n)]
    fs += [[b * n + j, b * n + (j + 1) % n, len(vs) - 1] for j in range(n)]; raw(m, vs, fs, cs, two=False)
    for i in range(spines):      # short cream thorns on the crests
        k = m.rng.uniform(.6, len(pts) - 1.05); q = int(k); f = k - q; A, B = rows[q], rows[q + 1]; a = TAU * ((i * 3 + m.rng.randrange(2)) % ribs) / ribs; o = A[1] * cos(a) + A[2] * sin(a); w = A[1] * -sin(a) + A[2] * cos(a); r = A[3] * (1 - f) + B[3] * f; u = o.cross(w)
        g = A[0].lerp(B[0], f) + o * (r - .05); s = min(.17, max(.11, r * .13)) * sp; g += o * .05; raw(m, [g + w * s, g - w * s * .6 + u * s, g - w * s * .6 - u * s, g + o * s * 2.6 + u * s], [[0, 1, 3], [1, 2, 3], [2, 0, 3]], [c("spine")] * 3 + [c("white")], two=False)
    return tip, d
def gblade(m, at, h, w, lean=(0, 0), yaw=0, col="dry"):
    x, y, z = at; lx, ly = lean; vs, cs = [], []; sx, sy = cos(yaw) * w / 2, sin(yaw) * w / 2; dr = .16 * math.hypot(lx, ly)
    for t, ww, k in ((0, .6, 0), (.34, 1, .42), (.70, .74, .78)): px, py, pz = x + lx * t * t, y + ly * t * t, z + h * t - dr * t * t; vs += [(px - sx * ww, py - sy * ww, pz), (px + sx * ww, py + sy * ww, pz)]; cs += [ramp(col, k)] * 2
    vs.append((x + lx * 1.05, y + ly * 1.05, z + h - dr)); cs.append(c(col + "_hi")); raw(m, vs, [[0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 6]], cs)
def snowcap(m, at, r, h, drop=(.15, .6), n=12, wob=.06, rot=(0, 0, 0), rf=None, col="snow", under=.8, lite=False):
    """a soft lump of snow lying on something round, with a thick lip and uneven tongues. at = middle where its edge lies"""
    rx, ry = (r, r) if np.isscalar(r) else r; M = mat(at, rot); rg = m.rng; vs, cs, fs = [M @ V((0, 0, h))], [ramp(col, 1)], []; W = [1 + rg.uniform(-wob, wob) for _ in range(n)]; D = [rg.uniform(*drop) * (1 if j % 2 else .45) for j in range(n)]
    RW = ((.72, .76, 0, .92), (1, .16, 0, .6), (.96, 0, 1, .15)) if lite else ((.5, .88, 0, .97), (.84, .56, 0, .84), (1, .12, 0, .6), (.98, 0, 1, .22), (under, 0, .5, 0))
    for k, z, dz, t in RW:
        for j in range(n): a = TAU * j / n; q = W[j] * (rf(a) if rf else 1) * k; vs.append(M @ V((rx * q * cos(a), ry * q * sin(a), h * z - D[j] * dz))); cs.append(ramp(col, t))
    fs += [[0, 1 + j, 1 + (j + 1) % n] for j in range(n)]
    for i in range(len(RW) - 1): fs += [[1 + i * n + j, 1 + (i + 1) * n + j, 1 + (i + 1) * n + (j + 1) % n, 1 + i * n + (j + 1) % n] for j in range(n)]
    raw(m, vs, fs, cs, two=False, smooth=True)
def snowbar(m, pts, w, h, drop=(.1, .4), ends=.35, lite=False):
    """a rounded ridge of snow along pts (its foot line); w = half width"""
    pts = [V(p) for p in pts]; a, b = (pts[0] - pts[1]).normalized(), (pts[-1] - pts[-2]).normalized(); S = [(pts[0] + a * ends, .55)] + [(p, 1) for p in pts] + [(pts[-1] + b * ends, .55)]; rg = m.rng; vs, cs = [], []; n = 5 if lite else 7
    for i, (p, k) in enumerate(S):
        d = S[min(i + 1, len(S) - 1)][0] - S[max(i - 1, 0)][0]; s = V((d.y, -d.x, 0)).normalized(); d1, d2 = (rg.uniform(*drop) * (1 if (i + e) % 2 else .35) for e in (0, 1)); hh = h * k * rg.uniform(.9, 1.1)
        for x, z, t in ((-1.04, -d1, .2), (-.8, .72 * hh, .85), (0, hh, 1), (.8, .72 * hh, .85), (1.04, -d2, .2)) if lite else ((-.96, -d1, .15), (-1.04, .25 * hh, .55), (-.62, .84 * hh, .9), (0, hh, 1), (.62, .84 * hh, .9), (1.04, .25 * hh, .55), (.96, -d2, .15)): vs.append(p + s * w * x * (.8 + .2 * k) + V((0, 0, z))); cs.append(ramp("snow", t))
    fs = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(S) - 1) for j in range(n)]; e = (len(S) - 1) * n; fs += [list(range(n))[::-1], [e + j for j in range(n)]]; raw(m, vs, fs, cs, two=False, smooth=True)
def icicle(m, at, l, r, n=5):
    x, y, z = at; rg = m.rng; m.lathe([(0, -l), (r * .5, -l * .5), (r, 0), (r * .9, .3)], at, (rg.uniform(-.04, .04), rg.uniform(-.04, .04), rg.random() * 6), n, "ice", smooth=False, hi="ice_hi", lo="ice")
def sblk(m, size, at, rot=(0, 0, 0), D=SAND, wob=.12, bevel=.28, **k): return m.box(size, at, rot, bevel=bevel, wob=wob, **{**tint(D, m.rng.uniform(-.05, .05)), **k})
def srock(m, size, at, yaw=0, D=SAND, **k): k = {**dict(cuts=4, bevel=.08), **k}; return m.rock(size, at, (0, 0, yaw), **tint(D, m.rng.uniform(-.04, .04)), **k)
def sitcat(m, S, inner, band="gold", gem="turq", lite=False, eye="door"):
    """a calm sitting cat, about 5.4 wide and 9 high, facing the front, its feet on z = 0"""
    m.lathe([(1.95, 0), (2.25, .45), (2.2, 1.5), (1.78, 2.8), (1.38, 3.9), (1.15, 4.7)], n=10 if lite else 14, sy=.95, **S)
    for x in (-1, 1): m.ball((.58, .78, .44), (x * .66, -2.0, .4), **S); m.tube([(x * .56, -.85, 3.6), (x * .62, -1.45, 2.4), (x * .66, -1.75, .3)], [.34, .52, .5], 6 if lite else 8, **S); m.ball((.88, 1.3, 1.0), (x * 1.72, -.3, .9), **S)
    m.tube([(.5, 1.9, .5), (2.1, 1.9, .45), (2.95, .5, .42), (2.7, -1.0, .45), (2.0, -1.9, .5)], [.5, .52, .5, .46, .28], 6 if lite else 8, **S)
    m.ball((2.45, 2.0, 1.95), (0, -.25, 5.75), sub=2 if lite else 3, **S); y = lambda px, pz: -.25 - 2.0 * math.sqrt(max(0, 1 - (px / 2.45) ** 2 - ((pz - 5.75) / 1.95) ** 2)) + (.10 if lite else 0)
    for x in (-1, 1):
        (ear2(m, (x * 1.35, -.1, 6.7), 1.95, 2.45, 1.3, (0, x * .24, 0), inner, S) if lite else ear(m, (x * 1.35, -.1, 6.75), 1.9, 2.4, 1.3, (0, x * .24, 0), inner=inner, **S))
        pt = [(x * 1.0 + .5 * cos(a), 5.72 + .30 * sin(a)) for a in np.linspace(.1, PI - .1, 5)]; m.tube([(a, y(a, b) - .02, b) for a, b in pt], [.07, .13, .14, .13, .07], 4, col=eye, hi=eye, lo=eye)
        if not lite: pt = [(x * .02, 5.2), (x * .16, 5.04), (x * .36, 5.06)]; m.tube([(a, y(a, b) - .02, b) for a, b in pt], [.07, .08, .05], 4, col=eye, hi=eye, lo=eye)
    m.ball((.2, .14, .14), (0, y(0, 5.34) - .03, 5.34), sub=1, col=eye, hi=eye, lo=eye)
    m.lathe([(1.45, 3.55), (1.86, 3.62), (1.92, 3.9), (1.72, 4.2), (1.25, 4.3)], n=12 if lite else 16, sy=.98, **K3(band)); m.ball((.42, .3, .46), (0, -1.86, 3.6), sub=1 if lite else 2, **K3(gem))
# ================================================================ DESERT
def cactus(name, seed, H, r, arms, ribs=8, spines=16, flowers=()):
    m = Model(name, seed); T = [ribbed(m, [(0, 0, -.6), (.04 * r, 0, H * .3), (-.06 * r, 0, H * .65), (0, 0, H - r * 1.0)], [r * .92, r * 1.04, r, r * .9], ribs, spines=spines, z0=-1, z1=H)]
    for a, z, out, top, q in arms:
        d = V((cos(a), sin(a), 0)); e = min(out * .5, 1.1); T.append(ribbed(m, [d * r * .5 + V((0, 0, z)), d * (out - e) + V((0, 0, z + .1)), d * (out - e * .25) + V((0, 0, z + e * .35)), d * out + V((0, 0, z + e * 1.3)), d * (out + .05) + V((0, 0, top - q))], [q * .82, q * .95, q, q, q * .92], 5, spines=2, z0=-1, z1=H))
    for i, k, n in flowers:      # blossoms sit on the tips: (limb, size, how many)
        p, d = T[i]
        for j in range(n): a = j * TAU / 3 + 1.0; o = V((cos(a), sin(a), 0)) * (.55 * k if n > 1 else 0); head(m, p + o - V((0, 0, .02 if n == 1 else k * .28)), d + o * (1.3 / k), k * .72, "blossom" if j % 2 == 0 else "pink", 5, cup=.5)
    m.flags["Main"]["two"] = True; return m
def cactus_big(): return cactus("CactusBig", 3, 14.6, 1.55, ((PI + .15, 4.6, 3.35, 10.6, 1.02), (-.2, 6.4, 3.3, 11.9, .98), (1.75, 3.6, 2.7, 7.0, .82)), 8, 10, ((0, 1.35, 3), (1, 1.15, 1), (2, 1.15, 1), (3, 1.0, 1)))
def cactus_mid(): return cactus("CactusMid", 5, 7.7, 1.05, ((.1, 2.6, 1.95, 5.5, .66), (PI - .3, 3.6, 1.85, 6.1, .6)), 7, 6, ((0, 1.1, 3), (1, .85, 1)))
def cactus_round():
    m = Model("CactusRound", 8)
    for x, y, r, h, k in ((-.25, .35, 1.5, 2.9, 1.0), (1.45, -.5, 1.05, 1.9, .8), (-1.6, -.55, .88, 1.5, .7)):
        q = [(0, 0), (.18, .30), (.46, .5), (.74, .42), (.93, .22)]; ribbed(m, [(x, y, -.35 + (h + .35) * t) for t in (0, .22, .5, .76, .95)], [r * .80, r * .98, r * 1.04, r * .86, r * .42], 8 if r > 1.2 else 7, .16, dome=False, sp=.62, spines=7 if r > 1.2 else 3, z0=-.6, z1=h)
        if r > 1.2: head(m, (x + .1, y - .1, h - .02), (.1, -.25, 1), k * .8, "blossom", 6, cup=.5); head(m, (x - .72, y - .62, h - .42), (-.55, -.5, 1), k * .55, "pink", 5, cup=.5); head(m, (x + .2, y + .85, h - .36), (.1, .7, 1), k * .5, "pink", 5, cup=.5)
        else: head(m, (x, y, h - .02), (.12 * x, -.25, 1), k * .8, "pink" if x > 0 else "blossom", 5, cup=.5)
    m.flags["Main"]["two"] = True; return m
def cactus_paddle():
    m = Model("CactusPaddle", 9); tops = []
    def pad(at, w, h, yaw, roll, thick=.36):
        """a fat oval pad growing up from at; roll leans it sideways"""
        M = mat(at, (0, roll, yaw)); n = 11; vs, cs, fs = [], [], []; ol = [(w / 2 * cos(a) * (1 + .14 * sin(a)), h * (.5 + .5 * sin(a))) for a in (TAU * j / n for j in range(n))]
        for y, s, t in ((-1, .66, .16), (-.45, .97, .04), (.45, .97, .04), (1, .66, .16)):
            for px, pz in ol: q = M @ V((px * s, y * thick * w * .42, h / 2 + (pz - h / 2) * s)); vs.append(q); cs.append(ramp("paddle", .18 + .62 * q.z / 5 + t))
        for i in range(3): fs += [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for j in range(n)]
        fs += [list(range(n))[::-1], [3 * n + j for j in range(n)]]; raw(m, vs, [f[::-1] for f in fs], cs, two=False)
        for sy in (-1, 1):
            for px, pz in ((-.2, .36), (.18, .52), (-.12, .72)): g = M @ V((px * w, sy * thick * w * .42, pz * h)); o = (M.to_3x3() @ V((0, sy, 0))); u = M.to_3x3() @ V((1, 0, 0)); v = o.cross(u); raw(m, [g + o * .03 + u * .1, g + o * .03 + v * .1 - u * .06, g + o * .03 - v * .1 - u * .06, g + o * .24 + V((0, 0, .05))], [[0, 1, 3], [1, 2, 3], [2, 0, 3]], [c("spine")] * 3 + [c("white")])
        return lambda a: (M @ V((w / 2 * cos(a) * (1 + .14 * sin(a)) * .97, 0, h * (.5 + .5 * sin(a)) - .03)), M.to_3x3() @ V((cos(a), 0, sin(a))))
    A = pad((0, 0, -.35), 2.1, 2.7, .15, 0); f = lambda F, a: tuple(F(a)[0])
    B = pad(V(f(A, 2.2)) - V((-.05, 0, .25)), 1.65, 2.15, -.35, -.55); C = pad(V(f(A, 1.0)) - V((.1, 0, .25)), 1.75, 2.3, .5, .42); E = pad(V(f(A, .25)) - V((.3, 0, .1)), 1.25, 1.55, -.6, 1.0); G = pad((-1.35, .35, -.3), 1.35, 1.75, .35, -.3); Q = pad(V(f(B, 1.5)) - V((0, 0, .22)), 1.1, 1.4, .4, .12)
    for F, a, k, col in ((B, 2.5, .5, "blossom"), (Q, 1.55, .56, "blossom"), (C, 1.75, .56, "pink"), (C, 1.0, .5, "blossom"), (E, 1.5, .48, "pink"), (G, 1.6, .48, "pink")): p, d = F(a); head(m, p, d, k, col, 5, cup=.5)
    m.flags["Main"]["two"] = True; return m
def palm():
    m = Model("PalmTree", 4); pts = [V((-2.3 + 2.6 * (t ** .62), 0, -.6 + 17.4 * t)) for t in np.linspace(0, 1, 11)]; m.lathe([(2.2, -.5), (1.95, .25), (1.3, .8)], (-2.15, 0, 0), n=9, **BARK)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):      # flared rings stacked into each other
        r = 1.3 - .055 * i; q = V((0, 0, 1)).rotation_difference(b - a).to_euler(); l = (b - a).length; m.lathe([(r * .80, -.1), (r * 1.10, l * .86), (r * 1.02, l * 1.0), (r * .7, l * 1.04)], tuple(a), tuple(q), 8, "bark" if i % 2 else mix(P["bark"], P["bark_hi"], .3), hi="bark_hi", lo="bark_lo", smooth=False)
    top = pts[-1] + V((0, 0, .1)); m.ball((1.05, 1.05, .8), tuple(top), sub=1, col="palm", hi="palm_hi", lo="palm_lo")
    for a in (-1.7, .4, 2.6): m.ball((.78, .78, .84), tuple(top + V((cos(a) * 1.3, sin(a) * 1.3, -1.75))), sub=2, col="bark_hi", hi="wood_hi", lo="bark_lo")
    m.on("Leaves"); K = 6
    for i in range(12):
        up = i >= 9; a = i * TAU / 9 + m.rng.uniform(-.1, .1) + (.35 if up else 0) if not up else i * TAU / 3 + .3; R = 4.9 if up else (7.6 if i % 2 else 7.0); rise, fall = (6.0, 5.2) if up else ((4.0, 7.6) if i % 2 else (2.6, 7.2)); d = V((cos(a), sin(a), 0)); s = V((-sin(a), cos(a), 0)); at = lambda t: top + d * (.3 + R * t ** .92 * (1 - .10 * t)) + V((0, 0, .35 + rise * t - fall * t * t))
        for j in range(K):
            t0, t1 = j / K, (j + 1) / K; p, q = at(t0), at(t1); e = q - p; w = (.9, 1.6, 1.9, 1.75, 1.35, .75)[j] * (.8 if up else 1); A, B, H = (ramp("palm", x) for x in (.08 + .35 * t0 + .1 * up, .3 + .4 * t0 + .1 * up, .58 + .42 * t0)); o = V((0, 0, w * .42))
            raw(m, [p, q, p + s * w + e * .55 - o, p + s * w * .82 + e * 1.45 - o * 1.1, p - s * w + e * .55 - o, p - s * w * .82 + e * 1.45 - o * 1.1], [[0, 1, 3, 2], [0, 4, 5, 1]], [B, mix(B, H, .5), A, H, A, H])
        p, q = at(1), at(1.12); raw(m, [p + s * .3 - V((0, 0, .1)), p - s * .3 - V((0, 0, .1)), q, p + V((0, 0, .06))], [[0, 2, 3], [1, 3, 2]], [c("palm"), c("palm"), c("palm_hi"), c("palm_hi")])
    return m
def desert_tuft():
    m = Model("DesertTuft", 6).on("Leaves")
    for i in range(15): a = i * 2.39996 + m.rng.uniform(-.15, .15); q = math.sqrt((i + .4) / 15); gblade(m, (cos(a) * q * .5, sin(a) * q * .5, -.12), 2.05 * m.rng.uniform(.8, 1.05) * (1.1 - .3 * q), .42, (cos(a) * q * .95, sin(a) * q * .95), a + 1.57 + m.rng.uniform(-.25, .25))
    return m
def desert_bush():
    m = Model("DesertBush", 7).on("Leaves")
    for n, R, H, w, a0, t0 in ((8, 1.85, .95, .82, 0, 0), (7, 1.45, 1.9, .78, .4, .15), (5, .75, 2.65, .66, .1, .3)):
        for i in range(n):      # fat creased agave leaves with light rims
            a = a0 + TAU * i / n + m.rng.uniform(-.1, .1); k = m.rng.uniform(.92, 1.08); d = V((cos(a), sin(a), 0)); s = V((-sin(a), cos(a), 0)); nrm = (V((0, 0, R)) - d * H).normalized(); at = lambda t: d * (.12 + R * k * t) + V((0, 0, -.15 + (H * k + .15) * t ** .85)); vs, cs = [], []
            for t, ww, tt in ((0, .55, 0), (.5, 1, .4), (.8, .66, .62)): p = at(t); f = nrm * w * ww * .24; vs += [p, p + s * w * ww * .5 + f, p - s * w * ww * .5 + f]; cs += [ramp("sage", t0 + tt * .8), ramp("sage", t0 + tt + .22), ramp("sage", t0 + tt + .22)]
            vs.append(at(1.04)); cs.append(c("dry_hi")); raw(m, vs, [[0, 1, 4, 3], [0, 3, 5, 2], [3, 4, 7, 6], [3, 6, 8, 5], [6, 7, 9], [6, 9, 8]], cs)
    return m
def desert_arch():
    m = Model("DesertArch", 11); ix = lambda z: 12.0 if z <= 8 else 12.0 * math.sqrt(max(0, 1 - ((z - 8) / 9.9) ** 2)); B = [SAND, CLAY, SAND, SAND, CLAY]
    def fb(o, d, D, y=0, bevel=.5, wob=.16): block(m, o, d, (0, d / 2 + y, 0), FRONT, bevel=bevel, wob=wob, **tint(D, m.rng.uniform(-.045, .045)))
    for s, outs, dep in ((-1, (19.2, 18.2, 18.9, 17.5, 18.4), (10, 8.9, 9.7, 8.8, 9.6)), (1, (18.8, 17.6, 18.3, 18.9, 17.8), (9.6, 8.8, 9.9, 9.2, 9.8))):
        for i, (z0, z1) in enumerate(((-.9, 3.6), (3.5, 6.3), (6.2, 10.4), (10.3, 13.0), (12.9, 16.8))):
            zs = [z0, z1] if z1 <= 8 else [z0, (z0 + z1) / 2, z1]; inn = [(ix(z) + (.45 if i in (1, 3) and z1 <= 8 else 0) - (.5 if i == 0 else 0), z) for z in zs]; o = inn + [(outs[i] - .5, z1), (outs[i] + .1, (z0 + z1) / 2), (outs[i] - .2, z0)]; o = [(s * x, z) for x, z in o]; fb(o if s < 0 else o[::-1], dep[i], B[i], m.rng.uniform(-.2, .2))
    fb([(-5.8, 16.7), (-3, 17.55), (0, 17.9), (3.2, 17.5), (6.2, 16.7), (6.6, 21.6), (-6.1, 21.6)], 9.0, SAND); fb([(-18.6, 16.7), (-5.3, 16.7), (-5.8, 21.4), (-17.6, 21.4), (-18.9, 19)], 9.9, SAND); fb([(5.9, 16.7), (17.6, 16.7), (17.9, 19), (17.2, 21.2), (6.3, 21.2)], 9.6, SAND)
    fb([(-16.6, 21.3), (-1.2, 21.5), (-1.5, 24.1), (-15.7, 24.1)], 8.4, CLAY); fb([(-1.5, 21.5), (13.6, 21.1), (12.8, 23.7), (-1.2, 24.0)], 8.0, CLAY); fb([(-13.6, 24.0), (-3.2, 24.0), (-4.0, 27.0), (-12.8, 27.2)], 7.0, SAND)
    srock(m, (5.6, 5.0, 2.5), (6.4, .3, 23.6), .3); srock(m, (3.4, 3.2, 2.0), (15.4, -.5, 20.9), .8)
    for size, at, yaw in (((5.2, 4.2, 6.2), (-15.8, -5.2, -.6), .2), ((3.2, 3.0, 2.8), (-11.9, -5.7, -.5), .7), ((5.6, 4.4, 5.0), (15.2, 5.3, -.6), .3), ((3.8, 3.4, 3.2), (14.2, -5.5, -.5), 1.0), ((2.4, 2.2, 1.8), (17.6, -5.0, -.4), .2), ((4.0, 3.6, 3.8), (-16.6, 5.0, -.5), .9)): srock(m, size, at, yaw)
    return m
def brick(m, x, y, z, w, h, D, t=.26):
    """one stone of a wall standing a little proud, facing the front (10 triangles)"""
    A = [(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h), (x - w / 2, z + h)]; k = .2; B = [(x - w / 2 + k, z + k), (x + w / 2 - k, z + k), (x + w / 2 - k, z + h - k), (x - w / 2 + k, z + h - k)]
    raw(m, [(p, y + .1, q) for p, q in A] + [(p, y - t, q) for p, q in B], [[j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j] for j in range(4)] + [[4, 5, 6, 7]], [c(D["lo"])] * 2 + [c(D["hi"])] * 2 + [c(D["col"])] * 2 + [mix(c(D["col"]), c(D["hi"]), .6)] * 2, two=False)
def cat_pyramid():
    m = Model("CatPyramid", 12); z = -.8; T = ((31, 5.2, SAND), (25.4, 4.2, SAND), (19.8, 4.0, SAND), (14.4, 3.7, SAND))
    for i, (w, h, D) in enumerate(T):
        u = w / 2; g = u - 4.9 + .5 * i; e_ = [(-u, -u), (-g, -u), (0, -u), (g, -u)]; m.slab([(x * cos(k) - y * sin(k), x * sin(k) + y * cos(k)) for k in (0, PI / 2, PI, PI * 1.5) for x, y in e_], h, (0, 0, z), bevel=.4, **D); hh = h - (.8 if i == 0 else 0); z2 = z + h
        for sx in (-1, 1):
            for sy in (-1, 1): q = 4.4 - .5 * i + m.rng.uniform(-.4, .4); e = w / 2 + .28 - q / 2; sblk(m, (q, q, h * .5 if (sx * sy > 0) == (i % 2 == 0) else h + .22), (sx * e, sy * e, z if (sx * sy > 0) != (i % 2 == 0) else z + h * .5 + .2), D=CLAY, bevel=.3, wob=.06)
        for sd in range(4):      # a few single bricks stand a little proud of each side
            if i == 0 and sd == 0: continue
            for x, f in (((-.20, .08), (.14, .46)) if i < 2 else ((-.02 + .1 * (sd % 2), .12 + .1 * i),)):
                with moved(m, Matrix.Rotation(sd * PI / 2, 4, "Z")): brick(m, x * w, -w / 2, z + h * f, 4.3 - .5 * i, h * .42, tint(CLAY, m.rng.uniform(-.06, .02)))
        z = z2 - .05
    # the top block is a cat's head
    m.box((10.2, 9.0, 5.6), (0, 0, z), bevel=.9, taper=.93, wob=.05, **CLAY); yf = -4.42
    for s in (-1, 1):
        ear(m, (s * 3.1, .2, z + 5.0), 4.0, 4.5, 3.4, (0, s * .16, 0), inner="turq", **CLAY); m.tube([(s * 2.4 + 1.05 * cos(a), yf + .02 + .05 * sin(a), z + 2.7 + .62 * sin(a)) for a in np.linspace(.1, PI - .1, 6)], [.14, .25, .28, .28, .25, .14], 3, col="door", hi="door", lo="door")
        for k in (-1, 1): m.box((1.5, .3, .26), (s * 4.0, yf + .02, z + 1.45 + k * .34), (0, -s * k * .14, 0), bevel=0, col="door", hi="door", lo="door")
    m.ball((.5, .32, .36), (0, yf - .02, z + 1.95), sub=2, **PINK)
    # the way in
    for s in (-1, 1): sblk(m, (2.2, 5.4, 6.9), (s * 3.45, -15.2, -.7), D=CLAY, wob=.05); sblk(m, (2.5, 1.2, 1.0), (s * 3.45, -17.5, -.45), D=SAND, wob=.03, bevel=.18)
    sblk(m, (10.0, 5.8, 2.0), (0, -15.2, 6.1), D=CLAY, wob=.05); sblk(m, (7.0, 4.6, 1.0), (0, -14.8, 8.0), D=SAND, wob=.05); m.box((4.8, .3, 6.6), (0, -15.66, -.4), bevel=0, col="door", hi="door", lo="door_hi"); strip(m, [(-2.38, -.3), (-2.38, 6.0)], [(-2.0, -.3), (-2.0, 6.0)], .3, (0, -15.8, 0), bevel=.08, **GOLD); strip(m, [(2.0, -.3), (2.0, 6.0)], [(2.38, -.3), (2.38, 6.0)], .3, (0, -15.8, 0), bevel=.08, **GOLD)
    fpaw(m, .86, (0, -18.05, 7.12), FRONT, .24, TURQ); m.box((6.6, 2.6, .8), (0, -17.6, -.45), bevel=.2, **SAND)
    with moved(m, Matrix.Rotation(PI, 4, "Z")): fpaw(m, 1.75, (0, -12.62, 6.3), FRONT, .3, TURQ)
    return m
def obelisk():
    m = Model("CatObelisk", 13); sblk(m, (6, 6, 1.7), (0, 0, -.7), wob=.05); sblk(m, (4.9, 4.9, 1.1), (0, 0, .95), D=CLAY, wob=.04); m.box((3.7, 3.7, 8.2), (0, 0, 1.95), taper=.74, bevel=.28, wob=.03, **SAND)
    w = lambda z: 3.7 * (1 - .26 * (z - 1.95) / 8.2)
    for z, h in ((2.55, .5), (8.75, .5)): m.box((w(z) + .34,) * 2 + (h,), (0, 0, z), bevel=.12, **GOLD)
    sl = math.atan(3.7 * .13 / 8.2)
    for s in range(4):
        with moved(m, Matrix.Rotation(s * PI / 2, 4, "Z")):
            y = lambda z: -w(z) / 2 + .04; F = (PI / 2 - sl, 0, 0); fpaw(m, .82, (0, y(7.3), 7.3), F, .18, TURQ)
            m.lathe([(.52, 0), (.38, .18), (0, .18)], (0, y(5.4), 5.4), F, 8, smooth=False, **GOLD); block(m, [(-.8, -.3), (0, -.62), (.8, -.3), (.8, .02), (0, -.28), (-.8, .02)], .2, (0, y(4.3), 4.3), F, bevel=0, **TURQ)
    m.box((3.5, 3.5, .8), (0, 0, 10.05), bevel=.2, **CLAY); m.box((4.3, 4.3, .75), (0, 0, 10.75), bevel=.2, **SAND)
    with moved(m, mat((0, .12, 11.42), sc=.72)): sitcat(m, CLAY, "turq", lite=True)
    return m
def urn():
    m = Model("SandUrn", 14); pr = [(.7, 0), (.86, .12), (.8, .4), (1.12, .95), (1.44, 1.75), (1.46, 2.4), (1.2, 3.1), (.82, 3.55), (.8, 3.85), (1.12, 4.1), (1.16, 4.35), (.98, 4.42), (.72, 4.2), (.6, 3.7), (0, 3.5)]; cl = [("clay_lo",) * 2, ("clay_lo", "clay"), ("sand_lo", "sand"), ("sand", "sand"), None, ("clay", "clay_hi"), ("clay", "clay_hi"), ("turq", "turq"), ("sand", "clay"), ("clay", "clay_hi"), ("clay_hi", "clay_hi"), ("clay", "clay_lo"), ("door_hi", "door"), ("door", "door")]
    n = 12; pt = lambda r, z, j: (r * cos(TAU * j / n), r * sin(TAU * j / n), z - .12)
    for (a, b), k in zip(zip(pr, pr[1:]), cl):
        k = k or ("cream", "cream"); raw(m, [pt(*a, j) for j in range(n)] + [pt(*b, j) for j in range(n)], [[j, (j + 1) % n, n + (j + 1) % n, n + j] if b[0] else [j, (j + 1) % n, n] for j in range(n)], [c(k[0])] * n + [c(k[1])] * n, two=False, smooth=True)
    m.lathe([(1.40, 0), (1.52, .06), (1.52, .2), (1.42, .26)], (0, 0, 1.42), n=n, **TURQ); m.lathe([(1.40, 0), (1.53, .06), (1.53, .18), (1.40, .24)], (0, 0, 2.3), n=n, **TURQ)
    for i in range(4): a = TAU * i / 4 - PI / 2 + TAU / 24; u = V((cos(a), sin(a), 0)); fpaw(m, .40, tuple(u * 1.39 + V((0, 0, 1.94))), (PI / 2, 0, a + PI / 2), .1, PINK)
    for s in (-1, 1): m.tube([(s * .74, 0, 3.6), (s * 1.42, 0, 3.72), (s * 1.62, 0, 3.2), (s * 1.24, 0, 2.72)], [.16, .18, .18, .16], 6, **CLAY)
    return m
def desert_ruin():
    m = Model("DesertRuin", 15)
    for z, h, row in ((-.6, 2.5, ((-.9, 3.4), (2.3, 3.0), (5.3, 3.0))), (1.85, 2.2, ((-1.7, 2.2), (.9, 3.0), (3.9, 2.9))), (4.0, 2.1, ((-1.2, 3.0), (1.6, 2.6)))):
        for i, (x, w) in enumerate(row): sblk(m, (w + .04, 2.7 + m.rng.uniform(-.2, .2), h + .05), (x, .3, z), wob=.07, bevel=.24, D=CLAY if (i + int(z)) % 3 == 1 else SAND)
    srock(m, (1.9, 2.1, 1.3), (4.4, .3, 3.95), .2, D=CLAY); srock(m, (1.8, 2.0, 1.0), (-.6, .3, 6.0), .4)
    sblk(m, (4.6, 4.6, 1.4), (-4.7, .2, -.6), wob=.06); sblk(m, (3.8, 3.8, .7), (-4.7, .2, .75), D=CLAY, wob=.05, bevel=.2); z = 1.4
    for i, h in enumerate((2.4, 2.2, 1.9)): m.lathe([(0, 0), (1.32, 0), (1.5, .18), (1.46, h - .18), (1.28, h), (0, h)], (-4.7 + m.rng.uniform(-.07, .07), .2, z), (0, 0, i * .4), 9, smooth=False, **tint(CLAY if i == 1 else SAND, m.rng.uniform(-.03, .03))); z += h - .03
    m.rock((2.7, 2.6, 1.3), (-4.7, .2, z - .05), (0, 0, .4), cuts=3, bevel=.09, taper=.92, seed=.52, **SAND); m.lathe([(1.42, 0), (1.6, .08), (1.6, .32), (1.42, .4)], (-4.7, .2, 1.75), n=12, smooth=False, **TURQ)
    m.cyl(1.3, 2.2, (1.2, -2.5, 1.0), (PI / 2, 0, 1.15), n=9, bevel=.2, smooth=False, **CLAY); srock(m, (1.6, 1.5, 1.2), (4.9, -1.9, -.3), .5); srock(m, (1.2, 1.1, .8), (-2.0, -2.2, -.2), 1.1, D=CLAY); srock(m, (2.0, 1.6, 1.4), (3.4, 2.3, -.35), .3)
    fpaw(m, .62, (.86, -1.08, 3.0), FRONT, .24, TURQ); fpaw(m, .62, (3.9, 1.66, 3.0), (PI / 2, 0, PI), .24, TURQ); return m
def shrine():
    m = Model("DesertShrine", 16)
    for r, z, h, D, n in ((12, -.7, 1.7, SAND, 20), (10.4, .9, .95, CLAY, 20), (8.0, 1.8, .55, SAND, 16)): m.lathe([(r, 0), (r, h - .28), (r - .3, h), (0, h)], (0, 0, z), n=n, smooth=False, **D)
    m.lathe([(7.0, 0), (6.9, .12), (6.4, .12), (6.3, 0)], (0, 0, 2.33), n=20, **TURQ)
    for i in range(4):      # four short columns, each carrying a golden ball with cat ears
        a = PI / 4 + i * PI / 2; x, y = 8.7 * cos(a), 8.7 * sin(a); q = (0, 0, a); m.box((3.4, 3.4, .8), (x, y, 1.6), q, bevel=.2, **SAND); m.lathe([(1.4, 0), (1.46, .3), (1.2, .55), (1.12, 4.9), (1.5, 5.4), (2.0, 5.95), (2.0, 6.3), (1.7, 6.5), (0, 6.5)], (x, y, 2.35), q, 8, smooth=False, **CLAY)
        m.lathe([(1.16, 0), (1.38, .08), (1.38, .48), (1.12, .56)], (x, y, 3.4), q, 8, **TURQ); m.lathe([(1.12, 0), (1.34, .08), (1.34, .36), (1.1, .44)], (x, y, 6.6), q, 8, **GOLD); s_ = 1 if x > 0 else -1; yaw = s_ * .35 if y < 0 else PI - s_ * .35
        m.lathe([(1.15, 0), (.75, .4)], (x, y, 8.78), q, 8, **TURQ); m.ball((1.4, 1.3, 1.25), (x, y, 10.1), (0, 0, yaw), **GOLD)
        with moved(m, mat((x, y, 10.75), (0, 0, yaw))): [ear2(m, (e * .78, 0, -.08), 1.3, 1.9, 1.05, (0, e * .24, 0), "turq", GOLD) for e in (-1, 1)]
    m.lathe([(4.5, 0), (4.5, .8), (4.2, 1.05), (3.9, 1.05), (3.8, 2.0), (4.1, 2.25), (4.1, 2.6), (3.85, 2.8), (0, 2.8)], (0, 0, 2.2), n=12, smooth=False, **SAND); m.lathe([(3.8, 0), (4.0, .06), (4.0, .46), (3.8, .52)], (0, 0, 3.46), n=12, **TURQ)
    with moved(m, mat((0, .3, 4.9), sc=1.3)): sitcat(m, tint(CLAY, .03), "gold")
    return m
# ================================================================ SNOW
def pine_snow(m, tiers, r0, k0, n0=13, sn=14, th=.55):
    """teal needle tiers, each with a thick scalloped blanket of snow; tiers: (z0, z1, radius)"""
    for i, (z0, z1, R) in enumerate(tiers):
        co = lambda f, up=0: (R * .84 * f, z0 + .5 + (z1 - z0 - .7) * (1 - f) + up); g = i / max(len(tiers) - 1, 1); u = 1 - .25 * g; m.on("Leaves")
        m.lathe([(0, z0 + .9), (R * .84, z0 + .45), (R * .46, z0 + (z1 - z0) * .5)], n=9, col=mix(P["needle_lo"], P["needle"], .4), lo=P["needle_lo"] * .85, hi="needle", rot=(0, 0, i)); n = max(8, round(n0 - 1.5 * i))
        for row, f in enumerate((1.0, .84)):
            for j in range(n): a = TAU * (j + .5 * row) / n + i * 1.3 + m.rng.uniform(-.06, .06); x, y = cos(a), sin(a); q, z = co(f); k = k0 * u * (1 - .1 * row) * m.rng.uniform(.92, 1.1); leaf(m, (x * q, y * q, z + .22), (x * .7, y * .7, .75), (x * .75, y * .75, -.75), k, .30 + .2 * row + .12 * g + m.rng.uniform(-.1, .1), .82, .16)
        m.on("Main"); lb = max(4, round(sn / 3) - i); s = lb * 3; last = i == len(tiers) - 1; E = [(.76, .93, .93)[j % 3] * m.rng.uniform(.96, 1.05) for j in range(s)]; t_ = th * u; vs, cs, fs = [], [], []
        for f, up, tt in ((.13, .75, 1), (.55, 1.35, .96), (.86, 1.5, .84), (1, .75, .5), (.96, -.05, .12), (.84, -.35, 0)):
            for j in range(s): a = TAU * (j + (.18 if j % 3 == 1 else -.18 if j % 3 == 2 else 0)) / s + i * .7; q, z = co(f * (E[j] if f > .3 else 1), up * t_); vs.append((cos(a) * q, sin(a) * q, z)); cs.append(ramp("snow", tt))
        for b in range(5): fs += [[b * s + j, (b + 1) * s + j, (b + 1) * s + (j + 1) % s, b * s + (j + 1) % s] for j in range(s)]
        if last: vs.append((0, 0, z1 + .35)); cs.append(ramp("snow", 1)); fs += [[len(vs) - 1, j, (j + 1) % s] for j in range(s)]
        raw(m, vs, fs, cs, two=False, smooth=True)
def trunk(m, r, h, roots=5):
    m.tube([(0, 0, -.6), (0, 0, h * .4), (0, 0, h)], [r * 1.3, r * .95, r * .8], 8, **BARK); q = m.rng.random() * 6
    for i in range(roots): a = q + TAU * i / roots + m.rng.uniform(-.2, .2); x, y = cos(a), sin(a); m.tube([(x * r * .3, y * r * .3, r), (x * r * 1.2, y * r * 1.2, r * .45), (x * r * 2.0, y * r * 2.0, -.35)], [r * .5, r * .4, r * .15], 5, **BARK)
def pine_big(): m = Model("PineSnowBig", 21); trunk(m, 1.35, 5); pine_snow(m, ((3.0, 10.4, 7.4), (8.2, 15.2, 6.0), (13, 19.4, 4.5), (17.4, 23.7, 3.0)), 0, 3.1, 14, 16, .85); return m
def pine_mid(): m = Model("PineSnowMid", 22); trunk(m, 1.0, 3.6); pine_snow(m, ((2.2, 8.0, 5.3), (6.3, 11.8, 4.0), (10.2, 15.8, 2.6)), 0, 2.4, 12, 14, .7); return m
def pine_small(): m = Model("PineSnowSmall", 23); trunk(m, .62, 2, 4); pine_snow(m, ((1.1, 5.0, 3.2), (3.5, 7.0, 2.45), (5.6, 8.8, 1.6)), 0, 1.6, 10, 12, .5); return m
def lump(m, at, r, n=14, wob=.05, col="snow", lite=False):
    """a soft pile sinking into the ground, no edge to be seen"""
    x, y, z = at; W = [1 + m.rng.uniform(-wob, wob) for _ in range(n)]; vs, cs, fs = [(x, y, z + r[2])], [ramp(col, 1)], []
    RW = ((.62, .74, .85), (1.0, .0, .35), (1.02, -.4 / max(r[2], .3), .2)) if lite else ((.34, .93, .97), (.64, .70, .85), (.86, .38, .62), (1.0, .0, .35), (1.02, -.4 / max(r[2], .3), .2))
    for k, h, t in RW:
        for j in range(n): a = TAU * j / n; q = k * (1 + (W[j] - 1) * k); vs.append((x + r[0] * q * cos(a), y + r[1] * q * sin(a), z + r[2] * h)); cs.append(ramp(col, t))
    fs += [[0, 1 + j, 1 + (j + 1) % n] for j in range(n)]
    for i in range(len(RW) - 1): fs += [[1 + i * n + j, 1 + (i + 1) * n + j, 1 + (i + 1) * n + (j + 1) % n, 1 + i * n + (j + 1) % n] for j in range(n)]
    raw(m, vs, fs, cs, two=False, smooth=True)
def snow_mound(): m = Model("SnowMound", 24); lump(m, (-.7, .3, 0), (3.4, 3.0, 2.9)); lump(m, (2.2, -.5, 0), (2.3, 2.2, 1.7), 12); lump(m, (-2.5, -1.7, 0), (1.8, 1.6, 1.0), 10); return m
SEED = float(os.environ.get('SEED', 4))
def snow_boulder():
    m = Model("SnowBoulder", 25); m.rock((7.8, 6.6, 5.2), (0, 0, -.6), (0, 0, .3), cuts=8, bevel=.08, taper=.80, seed=SEED, **FROST); m.rock((2.9, 2.6, 2.0), (3.3, -2.6, -.4), (0, 0, .8), cuts=5, bevel=.10, taper=.8, seed=5, **FROST)
    snowcap(m, (.05, .05, 4.3), (3.65, 3.15), 1.5, (.35, 1.3), 16, .05, (0, 0, .3), lambda a: (abs(cos(a)) ** 2.8 + abs(sin(a)) ** 2.8) ** (-1 / 2.8), under=.72); snowcap(m, (3.3, -2.6, 1.42), (1.2, 1.05), .45, (.1, .35), 10, .05, (0, 0, .8), under=.7); lump(m, (-3.0, -2.0, 0), (1.7, 1.3, .75), 10); return m
def crystal(m, at, r, h, lean=(0, 0), yaw=0, n=6):
    """a fat six-sided ice crystal with a slanting point"""
    M = mat(at, (lean[1], lean[0], yaw)); R = [(r * .78, -.6), (r, h * .30), (r * .92, h * .74)]; tip = M @ V((r * .22, 0, h)); vs, cs, fs = [], [], []
    for (q, z), t in zip(R, (.1, .5, .82)):
        for j in range(n): vs.append(M @ V((q * cos(TAU * j / n), q * sin(TAU * j / n), z + (.16 * r * cos(TAU * j / n) if z > h / 2 else 0)))); cs.append(ramp("ice", t + (.13 if j % 2 else -.08)))
    vs.append(tip); cs.append(ramp("ice", 1)); fs = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(2) for j in range(n)]; fs += [[2 * n + j, 2 * n + (j + 1) % n, 3 * n] for j in range(n)]
    bm = bmesh.new(); B = [bm.verts.new(v) for v in vs]; [bm.faces.new([B[i] for i in f]) for f in fs]; bm.normal_update(); T = bm.faces.layers.int.new("edge"); [f.__setitem__(T, 0) for f in bm.faces]
    es = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > .3]; g = bmesh.ops.bevel(bm, geom=es, offset=r * .09, segments=1, affect="EDGES", profile=.5, clamp_overlap=True); [f.__setitem__(T, 1) for f in g["faces"]]; bm.verts.index_update()
    L = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"] += [tuple(v.co) for v in bm.verts]; z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
    for f in bm.faces: nr = f.normal; L["f"].append([b + v.index for v in f.verts]); L["s"].append(False); L["c"].append([ramp("ice", min(1, .12 + .74 * (v.co.z - z0) / (z1 - z0) + .10 * nr.x + .12 * nr.z + (.32 if f[T] else 0))) for v in f.verts])
    bm.free()
def ice_cluster():
    m = Model("IceCluster", 26); crystal(m, (0, .2, 0), 1.25, 7.0, (.05, .03), .3); crystal(m, (1.35, -.35, 0), .95, 5.0, (.34, .10), .8); crystal(m, (-1.35, -.1, 0), .98, 4.6, (-.36, .08), .1); crystal(m, (.25, -1.25, 0), .78, 3.2, (.06, .42), .5); crystal(m, (.2, 1.35, 0), .8, 3.9, (.08, -.36), .9); crystal(m, (-1.4, -1.2, 0), .52, 2.0, (-.35, .42), .2)
    lump(m, (.1, -.1, 0), (2.75, 2.45, .8), 12, .08); return m
def icicles():
    m = Hang("Icicles", 27); xs = [(-4.05, 1.7, .36), (-3.3, 3.1, .5), (-2.45, 2.1, .4), (-1.65, 3.95, .58), (-.75, 2.5, .44), (.05, 1.5, .34), (.85, 3.4, .54), (1.75, 2.2, .42), (2.6, 3.0, .5), (3.4, 1.8, .4), (4.1, 1.2, .3)]
    for i, (x, l, r) in enumerate(xs): m.lathe([(0, -l), (r * .42, -l * .62), (r * .8, -l * .25), (r * 1.1, .0)], (x, .10 * (-1) ** i, -.12), (.03 * (-1) ** i, 0, i), 6, "ice", smooth=False, hi="ice_hi", lo=mix(P["ice"], P["ice_hi"], .55))
    n = 13; vs, cs = [], []; k = 6
    for i in range(n): x = -4.5 + 9 * i / (n - 1); d = m.rng.uniform(.38, .75) * (1 if i % 2 else .7); e = .62 if i in (0, n - 1) else 1; vs += [(x, .6 * e, 0), (x, .62 * e, -d * .55), (x, .3 * e, -d), (x, -.3 * e, -d), (x, -.62 * e, -d * .55), (x, -.6 * e, 0)]; cs += [ramp("snow", t) for t in (.9, .6, .3, .3, .6, .9)]
    fs = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(n - 1) for j in range(k)] + [list(range(k))[::-1], [(n - 1) * k + j for j in range(k)]]; raw(m, vs, [f[::-1] for f in fs], cs, two=False, smooth=True); return m
def snow_cat():
    m = Model("SnowCat", 28); S = SNOW; m.lathe([(1.9, -.4), (2.3, .2), (2.45, 1.0), (2.2, 2.0), (1.65, 2.9), (1.2, 3.5)], n=14, **S)
    for x in (-1, 1): m.ball((.72, .9, .6), (x * .85, -1.95, .42), **S); m.tube([(x * .7, -1.0, 2.6), (x * .82, -1.7, 1.6), (x * .85, -1.9, .5)], [.4, .6, .58], 7, **S)
    m.tube([(-.2, 1.9, .55), (1.6, 2.2, .5), (2.75, 1.1, .5), (2.85, -.2, .7), (2.6, -.9, 1.3)], [.55, .62, .6, .55, .34], 7, **S)
    m.ball((2.15, 1.85, 1.65), (0, -.1, 4.75), sub=3, **S); y = lambda px, pz: -.1 - 1.85 * math.sqrt(max(0, 1 - (px / 2.15) ** 2 - ((pz - 4.75) / 1.65) ** 2))
    for x in (-1, 1):
        ear(m, (x * 1.2, .0, 5.7), 1.6, 1.75, 1.15, (0, x * .26, 0), inner="blossom", **S); m.ball((.24, .16, .30), (x * .82, y(.82, 4.95) + .03, 4.95), (0, 0, x * .4), sub=2, col="coal", hi=mix(P["coal"], P["lilac"], .35), lo="coal"); m.ball((.3, .1, .17), (x * 1.3, y(1.3, 4.4) + .02, 4.4), (0, 0, x * .6), sub=1, col="blossom", hi="blossom_hi")
        for k in (-1, 1): m.tube([(x * 1.35, y(1.35, 4.62) + .25, 4.62 + k * .12), (x * 2.1, -1.35, 4.68 + k * .22), (x * 2.75, -1.45, 4.66 + k * .42)], [.09, .08, .05], 4, **BARK)
    m.ball((.26, .24, .2), (0, y(0, 4.55) - .04, 4.55), sub=1, col="F59A4E", hi="gold", lo="gold_lo")
    m.lathe([(1.2, 2.95), (1.72, 3.0), (1.86, 3.3), (1.7, 3.62), (1.25, 3.7)], n=14, col="red", hi=mix(P["red"], P["pink_hi"], .4), lo=mix(P["red"], P["iron"], .35)); R_ = dict(col="red", hi=mix(P["red"], P["pink_hi"], .3), lo=mix(P["red"], P["iron"], .3))
    m.box((.86, .34, 1.7), (1.12, -1.92, 1.62), (-.22, 0, .42), bevel=.12, **R_); m.box((.9, .4, .3), (1.16, -2.02, 1.86), (-.22, 0, .42), bevel=.08, col="cream", hi="white", lo="cream_lo"); m.ball((.42, .36, .4), (1.0, -1.62, 3.2), sub=2, **R_)
    for z in (2.35, 1.7): m.ball(.17, (0, -1.88 if z > 2 else -2.24, z), sub=1, col="coal", hi="iron_hi", lo="coal")
    lump(m, (.1, .1, 0), (3.1, 2.9, .45), 12, .06); return m
def igloo():
    m = Model("Igloo", 29); R, cz = 6.9, .4; SN = dict(col=mix(P["snow"], P["ice"], .18), hi="snow_hi", lo=mix(P["snow_lo"], P["ice"], .3)); sq = 1.14; pt = lambda a, e, r: V((r * cos(e) * cos(a), r * cos(e) * sin(a) + .6, cz + r * sin(e) * sq))
    bm = bmesh.new(); n = 14; G = [[bm.verts.new(pt(TAU * j / n - PI / 2, e, R - .34)) for j in range(n)] for e in (-.14, .3, .65, 1.0, 1.3)]; [bm.faces.new([A[j], A[(j + 1) % n], B[(j + 1) % n], B[j]]) for q, (A, B) in enumerate(zip(G, G[1:])) for j in range(n) if q > 1 or j not in (0, n - 1)]; m.add(bm, mix(P["frost"], P["frost_hi"], .35), hi="frost_hi", lo="frost", smooth=True)
    E = (-.1, .27, .60, .92, 1.20)
    for i, k in enumerate((14, 12, 10, 7)):
        e0, e1 = E[i] + .018, E[i + 1] - .018
        for j in range(k):
            g = .05 / max(.35, cos((e0 + e1) / 2)) * .55; a0, a1 = TAU * (j + .5 * (i % 2)) / k + g, TAU * (j + 1 + .5 * (i % 2)) / k - g; r = R + m.rng.uniform(-.05, .09); ia, ie = .035, .035; am = (a0 + a1) / 2; vs = []; t = m.rng.uniform(-.04, .03)
            if i < 2:      # the blocks end at the tunnel
                b0 = (am + PI / 2 + PI) % TAU - PI; hw = (a1 - a0) / 2; u0, u1 = b0 - hw, b0 + hw
                if u0 < .46 and u1 > -.46:
                    if b0 > 0: u0 = max(u0, .46)
                    else: u1 = min(u1, -.46)
                    if u1 - u0 < .14 or abs(b0) < .1: continue
                    a0, a1 = u0 - PI / 2, u1 - PI / 2; am = (a0 + a1) / 2
            for ox, oe, rr in ((0, 0, R - .40), (ia, ie, r)): vs += [pt(x, y, rr) for x, y in ((a0 + ox, e0 + oe), (am, e0 + oe), (a1 - ox, e0 + oe), (a1 - ox, e1 - oe), (am, e1 - oe), (a0 + ox, e1 - oe))]
            fs = [[b * 6 + q, b * 6 + (q + 1) % 6, b * 6 + 6 + (q + 1) % 6, b * 6 + 6 + q] for b in (0,) for q in range(6)] + [[6, 7, 10, 11], [7, 8, 9, 10]]; tz = lambda v: (v.z / 8.4); cs = [np.clip((ramp3(SN["lo"], SN["col"], SN["hi"], .22 + .75 * tz(v)) + 0) * (1 + t) * (.86 if q < 6 else 1), 0, 1) for q, v in enumerate(vs)]; raw(m, vs, fs, cs, two=False)
    top = pt(0, 1.2, R).z; snowcap(m, (0, .6, top - .12), 2.95, 1.15, (.25, .9), 14, .05, under=.75)
    for s in (-1, 1): ear(m, (s * 3.35, .3, 6.55), 3.5, 4.3, 2.4, (0, s * .36, 0), inner="blossom", **SN)
    # the tunnel: ring stones around a warm dark way in
    yb, yf = -3.4, -8.6; zs = 1.9; bm = bmesh.new(); pr = [(2.55, -.4)] + arcpts(2.55, 0, PI, 7, 0, zs) + [(-2.55, -.4)]; A, B = ([bm.verts.new((x, y, z)) for x, z in pr] for y in (yf + .6, yb)); [bm.faces.new([A[i + 1], A[i], B[i], B[i + 1]][::-1]) for i in range(len(pr) - 1)]; bm.faces.new(B); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); f = bm.faces[-1] if len(B) else None; bm.normal_update()
    f = max(bm.faces, key=lambda f: len(f.verts)); (bmesh.ops.reverse_faces(bm, faces=bm.faces) if f.normal.y > 0 else 0); bmesh.ops.triangulate(bm, faces=[f]); m.add(bm, "8A4B4C", hi="5E3448", lo="E39A62", smooth=False)
    for y0, d, o, sd, D in ((yf, 1.6, 4.05, 7, SN),):
        for i in range(sd): a, b = PI * i / sd + .014, PI * (i + 1) / sd - .014; block(m, arcpts(o, a, b, 1, 0, zs) + arcpts(2.42, b, a, 1, 0, zs), d, (0, y0 + d, 0), FRONT, bevel=.18, wob=.03, **tint(D, m.rng.uniform(-.035, .02)))
        for s in (-1, 1): m.box((o - 2.42, d, zs + .55), (s * (o + 2.42) / 2, y0 + d / 2, -.6), bevel=.18, wob=.02, **tint(D, m.rng.uniform(-.03, .02)))
    A, B = [(3.6, -.5), (3.6, zs)] + arcpts(3.6, 0, PI, 8, 0, zs)[1:] + [(-3.6, -.5)], None; k = len(A); raw(m, [(x, yf + 1.4, z) for x, z in A] + [(x * 1.03, -3.4, z * 1.03) for x, z in A], [[i, i + 1, k + i + 1, k + i][::-1] for i in range(k - 1)], [ramp3(SN["lo"], SN["col"], SN["hi"], .2 + .75 * z / 5.6) for x, z in A] * 2, two=False)
    snowbar(m, [(0, -7.1, 5.36), (0, -6.2, 5.42), (0, -5.2, 5.5)], 1.9, .75, (.35, .95), .15)
    fpaw(m, .66, (0, yf + .02, 5.13), FRONT, .2, PINK)
    for a in (.35, PI - .35, PI / 2):      # round ice windows: left, right and in the back wall
        e = .47; p = pt(a, e, R); nr = V((cos(a) * cos(e), sin(a) * cos(e), sin(e))); rot = tuple(nr.to_track_quat("Z", "Y").to_euler()); m.lathe([(1.5, -.4), (1.5, .3), (1.32, .46), (1.1, .46), (.98, .2)], tuple(p), rot, 10, **SN); m.lathe([(1.08, .12), (.7, .26), (0, .34)], tuple(p), rot, 10, smooth=False, **K3("ice"))
    for x, y, r in ((-5.6, -3.2, (2.2, 1.9, .95)), (5.7, -2.9, (2.0, 1.8, .8)), (0, 7.0, (3.4, 1.4, .8)), (6.4, 3.6, (1.7, 2.1, .8)), (-6.3, 3.8, (1.7, 2.2, .9))): lump(m, (x, y, 0), r, 8)
    return m
def snow_lantern():
    m = Model("SnowLantern", 3); m.box((1.1, 1.1, 9.6), (0, 0, -.6), bevel=.16, taper=.86, wob=.04, **WOOD); m.box((1.5, 1.5, 1.3), (0, 0, -.3), bevel=.16, wob=.05, col="wood_lo", hi="wood", lo="bark_lo"); m.box((1.35, 1.35, .45), (0, 0, 8.95), bevel=.14, col="wood_hi", hi="wood_hi", lo="wood")
    m.box((4.3, .62, .62), (1.45, 0, 7.9), bevel=.12, wob=.03, **WOOD); m.tube([(.35, 0, 6.2), (1.9, 0, 8.0)], .24, 5, smooth=False, **WOOD); m.tube([(3.0, 0, 8.0), (3.0, 0, 7.0)], .11, 5, **IRON); lantern(m, (3.0, 0, 4.0), .92, plain=True)
    snowcap(m, (0, 0, 9.4), .86, .62, (.08, .42), 10, .05, under=.75); snowbar(m, [(.85, 0, 8.52), (1.6, 0, 8.5), (2.5, 0, 8.53), (3.35, 0, 8.5)], .38, .34, (.05, .25), .2); snowcap(m, (3.0, 0, 6.32), 1.12, .72, (.08, .34), 10, .04, (0, 0, PI / 10), under=.7); lump(m, (0, 0, 0), (1.35, 1.25, .42), 10, .08); return m
def snow_fence():
    m = Model("SnowFence", 6); [post(m, x, 0, 3.6) for x in (-2, 2)]
    for z in (.95, 2.25): m.box((8, .42, .62), (0, 0, z), bevel=.11, **WOOD)
    for x in (-2, 2):
        snowcap(m, (x, 0, 3.54), .74, .52, (.06, .34), 9, .05, lite=True); lump(m, (x, 0, 0), (1.0, .85, .32), 8, .08, lite=True)
        for z in (1.27, 2.57): m.box((.2, .16, .2), (x, -.47, z - .1), (0, PI / 4, 0), bevel=0, **IRON)
    for z, hh, L in ((1.53, .22, ((-1.4, 0, 1.4),)), (2.83, .32, ((-3.88, -3.2, -2.55), (-1.4, 0, 1.4), (2.55, 3.2, 3.88)))):
        for q in L: snowbar(m, [(x, 0, z) for x in q], .27, hh, (.06, .26), .12, lite=True)
    return m
def winter_tree():
    m = Model("WinterTree", 31); trunk(m, 2.1, 7, 6); T = ((4.4, 13.4, 10.6), (11, 19.2, 8.7), (16.8, 24.4, 6.8), (22, 28.6, 4.9), (26.4, 32.0, 3.1)); pine_snow(m, T, 0, 4.1, 16, 18, 1.05)
    cols = (("pink", "pink_hi", "pink_lo"), ("gold", "gold_hi", "gold_lo"), ("blue", "blue_hi", "blue_lo"), ("red", mix(P["red"], [1, 1, 1], .5), mix(P["red"], P["iron"], .3)), ("lilac", "lilac_hi", "lilac_lo"))
    for i, (z0, z1, R) in enumerate(T):
        s = lambda f, a, o=0: V((cos(a) * (R * .84 * f + o), sin(a) * (R * .84 * f + o), z0 + .5 + (z1 - z0 - .7) * (1 - f)))
        nb = (9, 7, 6, 5, 4)[i]; pts = []; 
        for j in range(nb):      # the light chain hangs in bows over the snow edge
            a = TAU * j / nb + i; pts += [s(.80, a, .45) + V((0, 0, 1.0)), s(.97, a + PI / nb, .55) + V((0, 0, .75))]
        m.on("Main"); m.tube(pts + [pts[0]], .10, 3, col="iron", hi="iron", lo="iron_lo"); m.on("Glow", material="Neon", ao=False)
        for j, p in enumerate(pts): m.lathe([(0, -.55), (.5, 0), (0, .55)], tuple(p + V((0, 0, -.12))), (0, 0, j), 4, smooth=True, col=("glow", "FFD98A", "FFC7E0", "C8F0FF")[(j + i) % 4], hi="FFFFFF", lo=("FFE08A", "FFC45E", "FF9CC8", "8FD4FF")[(j + i) % 4])
        m.on("Main"); no = (6, 5, 3, 2, 0)[i]
        for j in range(no):      # ornaments sit half in the needles, just under the snow
            a = TAU * (j + .25) / no + i * .9; C = cols[(j + i * 2) % 5]; p = s(1.02, a, .35) + V((0, 0, .15)); C_ = dict(col=C[0], hi=C[1], lo=C[2])
            m.lathe([(0, -1), (.74, -.70), (1.02, 0), (.74, .70), (0, 1)], tuple(p), (0, 0, a), 7, **C_)
            m.cyl(.3, .34, tuple(p + V((0, 0, .82))), n=5, bevel=0, **GOLD)
            if j % 2 == 0 and i < 2 and j < 5 - i: fpaw(m, .5, tuple(p + V((cos(a), sin(a), 0)) * .74), (PI / 2, 0, a + PI / 2), .24, dict(col="cream", hi="white"))
    bm = bmesh.new(); o = [V((sin(TAU * k / 10) * (1.9 if k % 2 == 0 else .88), 0, cos(TAU * k / 10) * (1.9 if k % 2 == 0 else .88))) for k in range(10)]; O = [bm.verts.new(p) for p in o]; F, B = bm.verts.new((0, -.62, 0)), bm.verts.new((0, .62, 0)); [(bm.faces.new([O[k], O[(k + 1) % 10], F]), bm.faces.new([O[(k + 1) % 10], O[k], B])) for k in range(10)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, M=mat((0, 0, 33.0)), **GOLD)
    for x, y, w, h, yaw, C, r in ((-4.9, -6.9, 3.2, 2.7, .3, "pink", "cream"), (-1.6, -8.3, 2.3, 1.9, -.2, "blue", "gold"), (4.6, -7.4, 2.9, 3.1, -.35, "lilac", "gold"), (3.6, 7.6, 3.1, 2.5, .5, "blue", "pink"), (-4.6, 7.2, 2.7, 2.9, .2, "pink", "gold")):
        B_ = K3(r) if r != "cream" else dict(col="cream", hi="white", lo="cream_lo"); m.box((w, w, h), (x, y, -.3), (0, 0, yaw), bevel=.13, **K3(C)); m.box((w * 1.09, w * 1.09, .6), (x, y, h - .72), (0, 0, yaw), bevel=0, **K3(C)); z = h - .12
        with moved(m, mat((x, y, 0), (0, 0, yaw))):
            m.box((w * 1.13, .5, h + .02), (0, 0, -.25), bevel=0, **B_); m.box((.5, w * 1.13, h + .07), (0, 0, -.25), bevel=0, **B_)
            for s in (-1, 1): m.lathe([(0, 0), (.36, .55), (0, .95)], (0, 0, z - .02), (0, s * .95, 0), 4, sy=.7, smooth=False, **B_)
    lump(m, (0, 0, 0), (4.6, 4.4, .7), 12, .08, lite=True); return m
def frozen_arch():
    m = Model("FrozenArch", 32); D = 5.4; F = lambda size, at, rot=(0, 0, 0), **k: sblk(m, size, at, rot, D=FROST, **{**dict(wob=.1, bevel=.26), **k})
    top = {}
    for s in (-1, 1):
        F((5.6, 6.6, 2.0), (s * 9.95, 0, -.6), bevel=.32); z = 1.35
        for i, h in enumerate((2.6, 2.3, 2.5) if s < 0 else (2.3, 2.6, 2.5)):
            if i % 2 == (s > 0): F((4.6, D, h + .06), (s * 9.5, 0, z))
            else: F((2.6, D - .1, h + .04), (s * 8.5, 0, z)); F((2.1, D + .12, h + .06), (s * 10.8, 0, z))
            z += h
        F((5.2, 6.2, 1.1), (s * 9.8, 0, z - .02)); z += 1.05
    cz = 6.6; r0, r1, n = 7.1, 10.0, 9; zz = 0
    zz = 0
    for i in range(n):
        g = .012; a, b = PI * i / n + g, PI * (i + 1) / n - g; key = i == n // 2; dd = D - .4 + (.8 if key else 0); block(m, arcpts(r1 + (.8 if key else .1), a, b, 1, 0, cz) + arcpts(r0 - (.2 if key else -.05), b, a, 1, 0, cz), dd, (0, dd / 2, 0), FRONT, bevel=.24, wob=.05, **tint(FROST, m.rng.uniform(-.05, .04)))
    F((3.6, 5.0, 2.8), (-10.1, 0, 9.7)); F((4.0, 4.8, 2.7), (-9.2, .1, 12.4)); F((3.0, 4.9, 2.5), (-8.5, 0, 15.0)); F((3.2, 4.7, 2.6), (10.3, 0, 9.7)); F((2.8, 4.5, 2.2), (9.5, 0, 12.25))
    # snow lies on every ledge
    ar = lambda a, r=r1: (r * cos(a), 0, cz + r * sin(a)); snowbar(m, [ar(a, r1 - .1) for a in (.86, 1.1, 1.32)] + [(1.75, 0, 17.35), (0, 0, 17.42), (-1.75, 0, 17.35)] + [ar(a, r1 - .1) for a in (1.83, 2.0)], 2.75, .95, (.25, 1.0), .4)
    snowbar(m, [(-9.8, 0, 17.42), (-8.5, 0, 17.45), (-7.2, 0, 17.42)], 2.6, 1.0, (.25, .9)); snowbar(m, [(-11.0, 0, 15.02), (-10.5, 0, 15.05), (-9.9, 0, 15.02)], 2.55, .8, (.2, .8), .3); snowbar(m, [(8.2, 0, 14.4), (9.5, 0, 14.42), (10.8, 0, 14.38)], 2.45, .95, (.25, .9), .3); snowbar(m, [(11.0, 0, 12.25), (11.6, 0, 12.25)], 2.4, .5, (.2, .6), .3)
    for s in (-1, 1): snowbar(m, [(s * 7.5, -2.95, 1.36), (s * 9.9, -2.98, 1.38), (s * 12.4, -2.95, 1.36)], .42, .42, (.1, .5), .15, True); snowbar(m, [(s * 7.5, 2.95, 1.36), (s * 9.9, 2.98, 1.38), (s * 12.4, 2.95, 1.36)], .42, .42, (.1, .5), .15, True); lump(m, (s * 10.2, -3.5, 0), (3.0, 1.5, .8), 10, lite=True); lump(m, (s * 10.4, 3.4, 0), (2.7, 1.5, .7), 10, lite=True)
    for a, l, r, y in ((.92, 1.7, .42, -1.5), (1.1, 2.5, .55, .7), (1.27, 1.5, .4, -.8), (1.88, 1.7, .42, 1.4), (2.05, 2.7, .58, -1.2), (2.22, 1.7, .42, .8)): x, _, z = ar(a, r0); icicle(m, (x, y, z + .1), l, r)
    m.rock((2.6, 2.3, 1.9), (12.3, -3.7, -.4), (0, 0, .4), cuts=3, bevel=.09, **FROST); snowcap(m, (12.3, -3.7, 1.3), (1.1, 1.0), .42, (.08, .3), 9, .05, under=.7); m.rock((1.6, 1.5, 1.1), (-12.4, 3.3, -.3), (0, 0, 1.1), cuts=3, bevel=.09, **FROST); return m
MAKERS = dict(CactusBig=cactus_big, CactusMid=cactus_mid, CactusRound=cactus_round, CactusPaddle=cactus_paddle, PalmTree=palm, DesertTuft=desert_tuft, DesertBush=desert_bush, DesertArch=desert_arch, CatPyramid=cat_pyramid, CatObelisk=obelisk, SandUrn=urn, DesertRuin=desert_ruin, DesertShrine=shrine,
    PineSnowBig=pine_big, PineSnowMid=pine_mid, PineSnowSmall=pine_small, SnowMound=snow_mound, SnowBoulder=snow_boulder, IceCluster=ice_cluster, Icicles=icicles, SnowCat=snow_cat, Igloo=igloo, SnowLantern=snow_lantern, SnowFence=snow_fence, WinterTree=winter_tree, FrozenArch=frozen_arch)
def check(m):
    """looks at the model from 40 sides: how often is the first face hit seen from its back (a hole in Roblox)?"""
    vs, fs, two = [], [], []
    for k, L in m.L.items(): b = len(vs); vs += [V(v) for v in L["v"]]; fs += [[b + i for i in f] for f in L["f"]]; two += [bool(m.flags.get(k, {}).get("two"))] * len(L["f"])
    tr = BVHTree.FromPolygons(vs, fs); A = np.array(vs); lo, hi = A.min(0), A.max(0); mid = V((lo + hi) / 2); R = float(np.linalg.norm(hi - lo)) / 2; bad = []; tot = 0; rg = random.Random(1)
    for i in range(40):
        z = 1 - i * .97 / 40; a = i * 2.39996; q = math.sqrt(max(0, 1 - z * z)); d = V((q * cos(a), q * sin(a), z)); n, x, y = frame(d, (.3, .5, .2))
        for j in range(500):
            o = mid + x * rg.uniform(-R, R) + y * rg.uniform(-R, R) + d * R * 2; h = tr.ray_cast(o, -d)
            if h[0] is None or h[0].z < 0 and not isinstance(m, Hang): continue
            tot += 1
            if h[1].dot(d) < -.02 and not two[h[2]]: bad.append([round(t, 1) for t in h[0]])
    print("CHECK", m.name, "%.2f%%" % (100 * len(bad) / max(tot, 1)), bad[:5], "box", np.round(lo, 1), np.round(hi, 1), flush=True)
def make(f):
    m = f()
    for L in m.L.values():      # faces of no size would only cost memory
        keep = [i for i, q in enumerate(L["f"]) if len({tuple(np.round(L["v"][j], 4)) for j in q}) > 2]
        for q in ("f", "c", "s"): L[q] = [L[q][i] for i in keep]
    if not isinstance(m, Hang) and "Main" in m.L: cull(m)
    if os.environ.get("CHECK"): check(m)
    return m
if __name__ == "__main__": main("zone_a", {k: (lambda f=f: make(f)) for k, f in MAKERS.items()}, cols=int(os.environ.get("COLS", 6)), px=int(os.environ.get("PX", 330)), views=eval(os.environ.get("VIEWS", "((-28, 22), (150, 18))")))
