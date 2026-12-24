# The 28 fish (Config.Fish), low-poly with crisp painted panels (owner's reference 2026-12-22, style only). Head toward +Y (Roblox -Z).
# Built 10 above the ground so nothing gets the ground's shade. Layers: Main (body), Tail (wags, script), Glow (Neon).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from contextlib import contextmanager
PI = math.pi; BL = 2.4; UP = 10.0
R = lambda r, g, b: np.array([r, g, b]) / 255
DARK, WHITE = R(48, 40, 66), R(252, 250, 252)
@contextmanager
def moved(m, M):
    n = {k: len(L["v"]) for k, L in m.L.items()}; yield
    for k, L in m.L.items(): b = n.get(k, 0); L["v"][b:] = [tuple(M @ V(p)) for p in L["v"][b:]]
T0 = [0, .06, .14, .26, .40, .56, .72, .86, 1]
# outlines: (top, bottom, half width) at T0, in units of the half height / half width
ARCH = dict(
    carp=([.10, .34, .58, .86, 1, .94, .66, .36, .22], [.10, .28, .46, .72, .94, 1, .70, .32, .20], [.16, .46, .70, .93, 1, .92, .62, .30, .14]),
    cod=([.02, .26, .52, .86, 1, .92, .68, .44, .26], [.30, .56, .70, .74, .72, .66, .50, .30, .18], [.24, .60, .84, 1, 1, .88, .62, .34, .14]),
    slim=([.08, .38, .60, .82, .94, .94, .74, .46, .26], [.14, .38, .56, .78, .92, .90, .66, .36, .20], [.18, .50, .74, .95, 1, .92, .66, .34, .14]),
    round=([.20, .58, .82, .98, 1, .94, .66, .30, .18], [.24, .62, .84, .98, 1, .94, .66, .28, .16], [.24, .62, .84, .98, 1, .94, .64, .28, .14]),
    disc=([.06, .28, .54, .88, 1, .95, .66, .26, .15], [.06, .24, .50, .86, 1, .95, .66, .26, .15], [.18, .48, .72, .95, 1, .90, .60, .28, .14]))
class Fish:
    def __init__(s, name, L, H, W, arch, col, fin, belly=None, by=-.12, head=None, stripes=(), saddles=(), lines=(), eye=1.0, eyecol=None, tilt=0):
        s.m = Model(name, sum(map(ord, name))); s.L, s.h, s.w = BL * L, BL * H / 2, BL * W / 2; s.A = ARCH[arch]; s.fin = fin; s.col = col
        cuts = [(a + 1) / 2 for q in list(stripes) + list(saddles) for a in q[:2]]; ts = [t for t in T0 if all(abs(t - k) > .035 for k in cuts) or t in (0, 1)] + cuts; ts = sorted(set(round(min(max(t, 0), 1), 4) for t in ts)); s.ts = [t for i, t in enumerate(ts) if i == 0 or t - ts[i - 1] > .012]
        n = 12; rings = [[s.at(t, 2 * PI * i / n) for i in range(n)] for t in s.ts]
        def paint(t, u):
            k, g = col, False
            if belly is not None and u < by: k = belly
            if head is not None and t < .27 and u > -.55: k = head
            for a, b, kk in lines:
                if a <= u <= b and t > .2: k = kk
            for q in saddles:
                if q[0] <= 2 * t - 1 <= q[1] and u > q[2]: k = q[3]; g = len(q) > 4
            for q in stripes:
                if q[0] <= 2 * t - 1 <= q[1]: k = q[2]; g = len(q) > 3
            return k, g
        for i in range(len(rings) - 1):
            for j in range(n):
                q = [rings[i][j], rings[i][(j + 1) % n], rings[i + 1][(j + 1) % n], rings[i + 1][j]]; t = (s.ts[i] + s.ts[i + 1]) / 2; a = 2 * PI * (j + .5) / n; s.face(q, *paint(t, math.cos(a)))
        s.face(rings[0][::-1], *paint(0, .1)); s.face(rings[-1], *paint(1, .1))
        # gill cover: a raised plate edge behind the head
        g = .275
        for x in (-1, 1):
            arc = [V(s.at(g + .035 * math.sin(PI * k / 6), x * (.22 + .56 * k / 6) * PI)) for k in range(7)]; arc = [p + V((x * .015, 0, 0)) for p in arc]; s.m.tube(arc, BL * .012, 4, col=mix(head if head is not None else col, DARK, .32), smooth=False)
        # eyes: a dark faceted button in a light rim, with a glint
        e = min(s.h * .30, BL * .075) * eye; t = .155
        for x in (-1, 1):
            a = x * .36 * PI; p = V(s.at(t, a)); nr = V((x, .30, .16)).normalized(); M = Matrix.Translation(p - nr * e * .15) @ V((0, 0, 1)).rotation_difference(nr).to_matrix().to_4x4()
            with moved(s.m, M):
                s.m.lathe([(e * 1.28, 0), (e * 1.2, e * .30), (0, e * .36)], n=8, col=mix(col, WHITE, .72), smooth=False); s.m.lathe([(e, e * .2), (e * .9, e * .55), (e * .5, e * .75), (0, e * .8)], n=8, col=eyecol if eyecol is not None else R(40, 34, 58), smooth=False)
            up = V((0, 0, 1)); s.m.ball(e * .26, tuple(p + nr * e * .52 + up * e * .36 + V((0, e * .25, 0))), sub=1, col=WHITE, lo=WHITE, hi=WHITE)
        # mouth: a short dark smile
        mt, ma = (.045, .56) if arch == "round" else (.05, .66); q = [V(s.at(mt, x * ma * PI)) + V((x * .012, .012, 0)) for x in (-1, 1)]; mid = V((0, s.y(0) + .014, (s.at(.012, PI / 2)[2] - s.h * .10) if arch != "round" else q[0].z - .01))
        s.m.tube([q[0], mid, q[1]], BL * .011, 4, col=mix(col, DARK, .6), smooth=False)
    def y(s, t): return s.L * (.5 - t)
    def prof(s, k, t): return float(np.interp(t, T0, s.A[k]))
    def at(s, t, a):
        ca, sa = math.cos(a), math.sin(a); return (s.w * s.prof(2, t) * math.copysign(abs(sa) ** .85, sa), s.y(t), s.h * (s.prof(0, t) if ca > 0 else s.prof(1, t)) * ca)
    def face(s, q, col, glow=False):
        s.m.on("Glow", material="Neon") if glow else s.m.on("Main"); L = s.m.L.setdefault(s.m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"] += [tuple(p) for p in q]
        nr = (V(q[1]) - V(q[0])).cross(V(q[2]) - V(q[0])); out = V([sum(p[i] for p in q) / len(q) for i in range(3)]); d = V((out.x, 0, out.z)) if abs(nr.normalized().y) < .9 else V((0, out.y, 0)); ix = list(range(b, b + len(q))); cs = []
        if nr.dot(d) < 0: ix = ix[::-1]; q = q[::-1]
        j = 1 + s.m.rng.uniform(-.035, .035)
        for p in q: t = np.clip(.5 + p[2] / s.h * .5, 0, 1); lo = col * np.array([.76, .74, .88]); hi = mix(col, WHITE, .24); cs.append(np.clip((mix(lo, col, t * 2) if t < .5 else mix(col, hi, t * 2 - 1)) * j, 0, 1) if not glow else col)
        L["f"].append(ix); L["c"].append(cs); L["s"].append(False); s.m.on("Main")
    def flat(s, pts, th, col=None, layer="Main", x=0, **k):
        """a fin: outline in (y, z), th thick, middle at x"""
        col = s.fin if col is None else col; glow = k.pop("glow", False); s.m.on("Glow", material="Neon") if glow else s.m.on(layer)
        a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])); pts = pts if a > 0 else pts[::-1]; s.m.slab(pts, th, (x - th / 2, 0, 0), (PI / 2, 0, PI / 2), col=col, bevel=th * .4, lo=col * np.array([.78, .76, .9]), hi=mix(col, WHITE, .22), **k); s.m.on("Main")
    def dorsal(s, t0=.30, t1=.80, h=.55, kind="sail", col=None, below=False, th=None, **k):
        sh = dict(sail=[(0, .05), (.06, .72), (.14, 1), (.20, 1), (.24, .80), (.5, .60), (.82, .42), (.98, .26), (1, .04)], long=[(0, .05), (.10, .62), (.25, .86), (.6, .92), (.9, 1), (1.03, .8), (1, .05)], fan=[(0, .05), (.25, .55), (.62, .95), (.95, 1), (1.12, .72), (1, .05)],
                  shark=[(0, .02), (.35, .45), (.62, .85), (.86, 1), (.94, .92), (.88, .5), (1, .04)], tri=[(0, .02), (.5, .7), (1.05, 1), (1.15, .8), (1, .04)], spiny=[(0, .05), (.06, .85), (.16, .55), (.24, 1), (.35, .58), (.44, .95), (.55, .5), (.64, .8), (.75, .4), (.85, .55), (1, .04)],
                  flame=[(0, .05), (.10, .9), (.22, .55), (.36, 1.25), (.52, .6), (.72, 1.05), (.80, .5), (1.12, .8), (1, .04)])[kind]; sg = -1 if below else 1; i = 1 if below else 0
        f = lambda q: s.h * s.prof(i, min(max(t0 + (t1 - t0) * q, 0), 1)); up = [(s.y(t0 + (t1 - t0) * q), sg * (f(q) * .96 + s.h * h * z)) for q, z in sh]; base = [(s.y(t0 + (t1 - t0) * q), sg * f(q) * .80) for q in (1, .75, .5, .25, 0)]; s.flat(up + base, th or BL * .045, col, **k)
    def tail(s, kind="fork", l=.32, h=1.0, col=None, glow=False):
        sh = dict(fork=[(-.12, .20), (.12, .22), (.45, .55), (.80, .94), (.98, 1), (1.02, .88), (.86, .45), (.66, .10)], fan=[(-.12, .20), (.12, .22), (.45, .58), (.78, .82), (.94, .74), (1.04, .40), (1.06, .12)], flow=[(-.10, .18), (.12, .22), (.35, .62), (.68, .98), (1.0, 1.08), (1.10, .96), (.98, .70), (1.06, .46), (.90, .22), (.80, .06)],
                  moon=[(-.10, .20), (.10, .22), (.30, .60), (.62, 1.0), (.92, 1.22), (.98, 1.12), (.72, .62), (.52, .14)], flame=[(-.10, .18), (.12, .24), (.40, .78), (.92, 1.15), (.74, .72), (1.18, .62), (.86, .32), (1.32, .05)])[kind]
        a = [(s.y(1) - BL * l * b, s.h * h * z) for b, z in sh]; s.flat(a + [(y, -z) for y, z in a[::-1]], BL * .045, col, layer="Tail", glow=glow); s.tl = BL * l
    def side(s, t=.36, a=.60, l=.26, w=.13, out=.75, down=.30, col=None, both=True):
        """the pair of side fins, leaf shaped, standing off the body"""
        col = mix(s.fin if col is None else col, WHITE, .14); o = [(0, -.28), (.35, -.5), (.80, -.52), (1.0, -.25), (.96, .18), (.55, .5), (.12, .32)]; th = BL * .04
        for x in (-1, 1):
            p = V(s.at(t, x * a * PI)); d = V((x * out, -1, -down)).normalized(); n = V((x, out, 0)).normalized(); w_ = d.cross(n).normalized(); n = w_.cross(d); M = Matrix((( d.x, w_.x, n.x), (d.y, w_.y, n.y), (d.z, w_.z, n.z))).to_4x4()
            with moved(s.m, Matrix.Translation(p - d * BL * .03) @ M): s.m.slab([(BL * l * u, BL * w * v) for u, v in o], th, (0, 0, -th / 2), col=col, bevel=th * .4, lo=col * np.array([.92, .90, .97]), hi=mix(col, WHITE, .30))
    def pelvic(s, t=.44, l=.15, w=.09, col=None): s.side(t, .84, l, w, .28, 1.1, col)
    def stick(s, a, b, r, col, r2=None, glow=False, n=5):
        s.m.on("Glow", material="Neon") if glow else 0; s.m.tube([a, b], [r, r if r2 is None else r2], n, col=col, smooth=False); s.m.on("Main")
    def whisk(s, l, col=None, n=2):
        for x in (-1, 1):
            for k in range(n): p = V(s.at(.05, x * (.58 + k * .13) * PI)); s.m.tube([p, p + V((x * l * .55, -l * .1, l * (.10 - .10 * k))) * BL, p + V((x * l * .95, -l * .40, l * (.12 - .22 * k))) * BL], [BL * .014, BL * .011, BL * .006], 4, col=mix(s.col, DARK, .45) if col is None else col, smooth=False)
    def gemst(s, n, col, r=.034, seed=3):
        rg = random.Random(seed); s.m.on("Glow", material="Neon")
        for i in range(n): x = 1 if i % 2 else -1; t = rg.uniform(.32, .88); a = x * rg.uniform(.14, .72) * PI; p = V(s.at(t, a)); q = BL * r * rg.uniform(.6, 1.25); s.m.ball((q * .55, q, q), tuple(p), sub=1, col=col, lo=col, hi=col, smooth=False)
        s.m.on("Main")
    def done(s):
        for L in s.m.L.values(): L["v"] = [(p[0], p[1], p[2] + UP) for p in L["v"]]
        s.m.flags.setdefault("Main", {})["hinge"] = round(-s.y(1), 4); s.m.flags["Main"]["length"] = round(s.L + s.tl, 3); return s.m
F = {}
def fish(fn): F[fn.__name__] = lambda: fn(fn.__name__).done(); return fn
def basic(s, d=dict(), t=dict(), a=dict(), sd=dict(), pel=True):
    s.dorsal(**d); s.tail(**t); a is not None and s.dorsal(**{**dict(t0=.64, t1=.86, h=.34, kind="fan", below=True), **a}); s.side(**sd); pel and s.pelvic(); return s
# ---------------------------------------------------------------- common
@fish
def Minnow(n): return basic(Fish(n, .8, .30, .20, "slim", R(150, 178, 208), R(118, 150, 190), R(240, 246, 252), -.05, eye=1.15, lines=[(-.15, .3, R(92, 132, 180))]), dict(t0=.40, t1=.66, h=.6, kind="tri"), dict(kind="fork", h=1.0, l=.24))
@fish
def Sardine(n): return basic(Fish(n, .9, .30, .22, "slim", R(58, 108, 184), R(108, 150, 206), R(228, 238, 250), .10, stripes=(), saddles=[(-.44, -.28, .55, R(36, 70, 140)), (-.06, .10, .55, R(36, 70, 140)), (.32, .46, .55, R(36, 70, 140))]), dict(t0=.38, t1=.66, h=.6, kind="tri"), dict(kind="fork", h=1.15, l=.27))
@fish
def PondPerch(n): return basic(Fish(n, 1, .44, .28, "carp", R(150, 188, 70), R(240, 138, 62), R(250, 232, 164), -.35, stripes=[(-.32, -.18, R(84, 124, 48)), (.02, .16, R(84, 124, 48)), (.36, .50, R(84, 124, 48))]), dict(t0=.28, t1=.78, h=.55, kind="spiny"), dict(kind="fork", h=.95))
@fish
def Bluegill(n): return basic(Fish(n, .9, .58, .25, "carp", R(72, 138, 180), R(52, 98, 150), R(255, 172, 76), -.10, head=R(46, 96, 150)), dict(t0=.28, t1=.84, h=.42), dict(kind="fan", h=.72))
@fish
def Mudfish(n): s = Fish(n, 1.1, .42, .34, "cod", R(142, 104, 70), R(112, 82, 58), R(226, 204, 160), -.15, saddles=[(-.30, -.10, .5, R(108, 76, 52)), (.18, .38, .5, R(108, 76, 52))]); s.whisk(.24); return basic(s, dict(t0=.30, t1=.56, h=.55, kind="fan"), dict(kind="fan", h=.95))
# ---------------------------------------------------------------- uncommon
@fish
def Clownfish(n): return basic(Fish(n, .85, .50, .30, "carp", R(255, 128, 36), R(255, 146, 50), eye=1.12, stripes=[(-.50, -.30, WHITE), (-.04, .18, WHITE), (.56, .72, WHITE)]), dict(t0=.30, t1=.82, h=.40, kind="long"), dict(kind="fan", h=.85, l=.30), dict(h=.4))
@fish
def RainbowTrout(n): return basic(Fish(n, 1.25, .40, .27, "slim", R(122, 164, 122), R(236, 150, 120), R(250, 246, 240), -.40, lines=[(-.30, .30, R(255, 122, 160))]), dict(t0=.34, t1=.56, h=.6, kind="fan"), dict(kind="fork", h=1.0))
@fish
def Pufferfish(n):
    s = Fish(n, .8, .72, .70, "round", R(255, 210, 70), R(246, 172, 52), WHITE, -.12, eye=1.25)
    for t in (.24, .40, .57, .72):
        for k in range(9): a = (k + (.5 if t in (.40, .72) else 0)) * 2 * PI / 9 + .2; p = V(s.at(t, a)); d = V((p.x, (.40 - t) * .6, p.z)).normalized(); s.stick(p - d * .03, p + d * BL * .085, BL * .034, R(232, 150, 44), .004)
    s.dorsal(.60, .82, .22, "fan"); s.tail("fan", .24, .42); s.dorsal(.66, .84, .16, "fan", below=True); s.side(.42, .5, .20, .13, 1.4, 0); return s
@fish
def Koi(n): s = Fish(n, 1.2, .42, .32, "slim", R(254, 248, 244), R(255, 226, 214), saddles=[(-.74, -.36, .1, R(255, 104, 36)), (-.04, .34, .25, R(255, 104, 36)), (.56, .72, .4, R(52, 44, 66))]); s.whisk(.10, n=1); return basic(s, dict(t0=.32, t1=.66, h=.55), dict(kind="flow", h=1.15, l=.40))
@fish
def YellowTang(n): return basic(Fish(n, .8, .78, .20, "disc", R(255, 220, 30), R(255, 196, 22), eye=.9), dict(t0=.24, t1=.90, h=.34, kind="long"), dict(kind="fan", h=.44, l=.24), dict(t0=.42, t1=.90, h=.30, kind="long"), dict(col=R(255, 236, 110)), pel=False)
# ---------------------------------------------------------------- rare
@fish
def Salmon(n): return basic(Fish(n, 1.4, .42, .30, "cod", R(240, 120, 104), R(150, 128, 150), R(255, 206, 186), -.15, head=R(122, 148, 128), saddles=[(-.40, .92, .75, R(178, 84, 92))]), dict(t0=.36, t1=.56, h=.6, kind="fan"), dict(kind="fork", h=1.0))
@fish
def Angelfish(n):
    s = Fish(n, .72, .78, .17, "disc", R(248, 242, 226), R(255, 214, 120), eye=.85, stripes=[(-.42, -.26, DARK), (.04, .22, DARK), (.60, .74, DARK)]); s.tail("fan", .26, .50); s.side(l=.22)
    for sg in (1, -1): s.flat([(s.y(.34), sg * s.h * .80), (s.y(.46), sg * s.h * 1.5), (s.y(.98), sg * s.h * 2.45), (s.y(1.04), sg * s.h * 2.35), (s.y(.80), sg * s.h * 1.35), (s.y(.84), sg * s.h * .42), (s.y(.6), sg * s.h * .7)], BL * .045)
    for x in (-1, 1): s.stick((x * .05, s.y(.38), -s.h * .85), (x * .16, s.y(.95), -s.h * 1.75), BL * .015, R(255, 214, 120), .008)
    return s
@fish
def Lionfish(n):
    k = R(204, 62, 50); s = Fish(n, .9, .50, .30, "carp", R(255, 232, 214), k, stripes=[(-.74, -.56, k), (-.36, -.20, k), (.0, .16, k), (.36, .50, k), (.70, .82, k)])
    for i in range(7): t = .26 + i * .075; z = s.h * s.prof(0, t); p = (0, s.y(t), z * .9); s.stick(p, (0, s.y(t + .07), z + BL * (.30 - abs(i - 2.5) * .025)), BL * .020, k if i % 2 else R(255, 200, 176), .012)
    s.dorsal(.26, .74, .32, "long", R(255, 176, 150))
    for x in (-1, 1):
        for i in range(5): a = .25 + i * .34; p = V(s.at(.34, x * .58 * PI)); d = V((x * .95, -.55 - .12 * i, .62 - a)).normalized(); s.stick(p, p + d * BL * .36, BL * .020, k if i % 2 else R(255, 200, 176), .012)
        s.m.on("Main")
    s.side(.34, .56, .27, .20, 1.3, .05, R(236, 112, 90)); s.tail("fan", .30, .85); s.dorsal(.64, .84, .4, "fan", below=True); return s
@fish
def Swordfish(n):
    s = Fish(n, 1.6, .38, .28, "slim", R(52, 88, 170), R(38, 62, 130), R(226, 236, 250), -.05); s.m.tube([(0, s.y(.03), -.01), (0, s.y(0) + BL * .30, .03), (0, s.y(0) + BL * .62, .05)], [BL * .042, BL * .028, BL * .006], 6, col=R(38, 62, 130), hi=R(110, 144, 214), smooth=False)
    return basic(s, dict(t0=.28, t1=.60, h=1.25, kind="sail"), dict(kind="moon", h=1.15, l=.32), dict(t0=.68, t1=.84, h=.5, kind="tri"), dict(l=.30, w=.09), pel=False)
@fish
def Catfish(n): s = Fish(n, 1.3, .40, .40, "cod", R(104, 112, 134), R(80, 86, 108), R(232, 222, 210), -.10); s.whisk(.46, n=3); return basic(s, dict(t0=.32, t1=.46, h=.7, kind="tri"), dict(kind="fan", h=.95), dict(t0=.54, t1=.88, h=.34, kind="long"))
# ---------------------------------------------------------------- epic
@fish
def GoldenKoi(n): s = Fish(n, 1.2, .42, .32, "slim", R(255, 196, 40), R(255, 222, 110), saddles=[(-.72, -.34, .25, R(255, 244, 190)), (.04, .40, .25, R(255, 244, 190))]); s.whisk(.10, R(224, 140, 30), 1); return basic(s, dict(t0=.32, t1=.66, h=.6), dict(kind="flow", h=1.25, l=.42))
@fish
def Moonfish(n):
    s = Fish(n, 1, .72, .22, "disc", R(176, 198, 250), R(140, 166, 240), R(236, 242, 255), -.45); g = R(200, 240, 255)
    for x in (-1, 1):       # a crescent moon on each flank
        c = V(s.at(.52, x * .46 * PI)); o = [(.17 * math.cos(a), .17 * math.sin(a)) for a in np.linspace(.6, 2 * PI - .6, 11)] + [(.06 + .125 * math.cos(a), .125 * math.sin(a)) for a in np.linspace(2 * PI - .9, .9, 9)]; s.flat([(c.y + BL * u, c.z + BL * v) for u, v in o], .07, g, x=c.x * .98, glow=True)
    return basic(s, dict(t0=.26, t1=.88, h=.38), dict(kind="moon", h=.62, l=.30), dict(t0=.44, t1=.88, h=.34, kind="sail"), pel=False)
@fish
def Anglerfish(n):
    s = Fish(n, 1, .66, .55, "round", R(96, 74, 140), R(70, 54, 112), R(138, 112, 176), -.30, eye=.85); g = R(226, 255, 130); a = V((0, s.y(.24), s.h * .92)); p = [a, a + V((0, BL * .06, BL * .24)), a + V((0, BL * .22, BL * .32)), a + V((0, BL * .36, BL * .22))]; s.m.tube(p, [BL * .024, BL * .018, BL * .014, BL * .012], 5, col=s.fin, smooth=False)
    s.m.on("Glow", material="Neon"); s.m.ball(BL * .062, tuple(p[3]), sub=1, col=g, lo=g, hi=g, smooth=False); s.m.on("Main")
    for i in range(-3, 4): q = V(s.at(.05, (1 - i * .10) * PI)); s.stick(q + V((0, .02, .0)), q + V((0, .05, BL * .055)), BL * .015, WHITE, .004, n=4)
    s.dorsal(.46, .80, .34, "spiny"); s.tail("fan", .28, .55); s.dorsal(.66, .84, .22, "fan", below=True); s.side(.42, .58, .22, .15, 1.2, .1); return s
@fish
def SakuraBetta(n):
    pk = R(255, 128, 180); s = Fish(n, .8, .42, .22, "carp", R(255, 164, 200), pk, R(255, 226, 238), -.30, eye=1.15)
    for k in range(5): a = k * 2 * PI / 5 + PI / 2; [s.m.ball((.03, BL * .034, BL * .026), tuple(V(s.at(.52, x * .40 * PI)) + V((x * .01, BL * .036 * math.cos(a), BL * .036 * math.sin(a)))), sub=1, col=WHITE, smooth=False) for x in (-1, 1)]
    s.dorsal(.30, .84, 1.0, "fan"); s.tail("flow", .58, 1.75, R(255, 146, 192)); s.dorsal(.40, .92, 1.0, "fan", below=True); s.side(col=R(255, 206, 226)); return s
# ---------------------------------------------------------------- legendary
@fish
def Sunfish(n):
    k = R(255, 184, 60); s = Fish(n, 1, .98, .30, "disc", R(255, 206, 96), k, R(255, 238, 190), -.40, eye=.8, saddles=[(.50, .72, -1, R(255, 160, 60))]); [s.flat([(s.y(.62), sg * s.h * .7), (s.y(.72), sg * s.h * 1.65), (s.y(.82), sg * s.h * 1.78), (s.y(.90), sg * s.h * 1.6), (s.y(.88), sg * s.h * .22)], BL * .06) for sg in (1, -1)]
    s.tail("fan", .13, .62); s.side(l=.20)
    for i in range(7):
        for x in (-1, 1): a = i * 2 * PI / 7; c = V(s.at(.44, x * .46 * PI)); s.m.on("Glow", material="Neon"); s.m.ball((.03, BL * .026, BL * .026), tuple(c + V((x * .0, BL * .12 * math.cos(a), BL * .12 * math.sin(a)))), sub=1, col=R(255, 244, 170), lo=R(255, 244, 170), hi=R(255, 244, 170)); s.m.on("Main")
    return s
@fish
def UnicornFish(n):
    s = Fish(n, 1, .54, .28, "carp", R(214, 192, 255), R(255, 178, 228), R(255, 244, 252), -.40, eye=1.2, stripes=[(-.16, .02, R(255, 160, 208)), (.02, .20, R(255, 226, 140)), (.20, .38, R(150, 232, 206)), (.38, .56, R(150, 200, 255))]); a = V((0, s.y(.20), s.h * .66)); d = V((0, .55, 1)).normalized()
    for i in range(4): s.m.lathe([(BL * (.052 - .011 * i), 0), (BL * (.044 - .011 * i), BL * .075)], tuple(a + d * BL * .07 * i), (-math.atan2(.55, 1), 0, i * .5), 6, col=R(255, 208, 84), hi=R(255, 240, 180), smooth=False)
    return basic(s, dict(t0=.32, t1=.80, h=.5), dict(kind="flow", h=1.05, l=.42))
@fish
def SeaDragon(n):
    k = R(150, 226, 96); s = Fish(n, 1.7, .32, .26, "slim", R(74, 176, 116), k, R(232, 246, 168), -.25, saddles=[(-.52, -.38, .3, R(255, 200, 80)), (-.10, .04, .3, R(255, 200, 80)), (.32, .46, .3, R(255, 200, 80))])
    for i, t in enumerate((.20, .34, .48, .62, .76, .90)): z = s.h * s.prof(0, t); y = s.y(t); l = 1.25 - .3 * (i % 2); s.flat([(y + .10, z * .75), (y + .02, z + .24 * l), (y - .22, z + .50 * l), (y - .34, z + .46 * l), (y - .26, z + .18 * l), (y - .16, z * .75)], BL * .045)
    for t in (.40, .66):
        for x in (-1, 1): s.side(t, .62, .20, .10, .9, .7)
    for x in (-1, 1): p = V(s.at(.12, x * .18 * PI)); s.stick(p, p + V((x * .10, -.34, .34)), BL * .022, R(255, 200, 80), .012)
    s.whisk(.22, R(255, 200, 80), 1); s.tail("flame", .30, 1.4); return s
# ---------------------------------------------------------------- mythic
@fish
def PhoenixFish(n):
    y_ = R(255, 224, 90); s = Fish(n, 1.1, .50, .30, "carp", R(255, 98, 44), R(255, 72, 52), R(255, 206, 78), -.25, head=R(226, 48, 48), stripes=[(-.06, .08, y_, 1), (.36, .50, y_, 1)]); s.dorsal(.22, .86, .85, "flame", R(255, 84, 44)); s.dorsal(.34, .74, .42, "flame", y_, th=BL * .06, glow=True); s.tail("flame", .55, 1.45); s.dorsal(.52, .88, .6, "flame", R(255, 150, 50), below=True); s.side(.34, .56, .40, .18, 1.0, -.15, R(255, 150, 50)); return s
@fish
def CrystalCarp(n):
    a, b = R(190, 236, 255), R(214, 170, 255); s = Fish(n, 1.2, .44, .32, "carp", R(134, 212, 250), a, R(226, 246, 255), -.30, saddles=[(-.44, -.16, .2, b), (.18, .44, .2, b)])
    for i, (t, l, q) in enumerate(((.28, .22, .10), (.38, .34, .02), (.49, .28, -.10), (.60, .20, -.25), (.70, .13, -.3))): z = s.h * s.prof(0, t) * .82; s.m.on("Glow", material="Neon") if i % 2 else 0; s.m.lathe([(BL * .040, 0), (BL * .052, BL * l * .55), (0, BL * l)], (0, s.y(t), z), (-q + .25, 0, 0), 5, col=b if i % 2 else a, lo=b if i % 2 else None, hi=R(240, 226, 255), smooth=False); s.m.on("Main")
    s.tail("fork", .42, 1.25); s.dorsal(.62, .86, .5, "tri", below=True); s.side(l=.30, w=.12, col=b); s.pelvic(); return s
# ---------------------------------------------------------------- cosmic
@fish
def GalaxyGuppy(n):
    s = Fish(n, .8, .46, .25, "carp", R(84, 50, 170), R(224, 116, 255), R(150, 96, 230), -.30, eye=1.35); s.dorsal(.34, .78, .85, "fan"); s.tail("flow", .60, 1.7, R(150, 84, 240)); s.dorsal(.60, .84, .5, "fan", below=True); s.side(); s.gemst(12, R(255, 246, 214)); s.m.on("Glow", material="Neon")
    for i in range(9): rg = s.m.rng; s.m.ball((.09, .055, .055), (0, s.y(1) - rg.uniform(.35, 1.2), rg.uniform(-.75, .75)), sub=1, col=R(255, 240, 200), lo=R(255, 240, 200), hi=R(255, 240, 200))
    s.m.on("Main"); return s
@fish
def NebulaShark(n):
    g = R(110, 226, 255); s = Fish(n, 1.65, .44, .38, "cod", R(56, 62, 150), R(74, 80, 184), R(186, 196, 250), -.30, eye=.9, saddles=[(-.02, .06, .1, g, 1), (.22, .30, .1, g, 1), (.46, .53, .1, g, 1)])
    for x in (-1, 1):
        for i in range(3): t = .315 + i * .03; s.stick(V(s.at(t, x * .40 * PI)) + V((x * .02, 0, 0)), V(s.at(t + .015, x * .62 * PI)) + V((x * .02, 0, 0)), BL * .010, g, glow=True, n=4)
    for i in range(-4, 5): q = V(s.at(.05, (1 - i * .08) * PI)); s.stick(q, q + V((0, .02, BL * .04)), BL * .014, WHITE, .004, n=4)
    s.dorsal(.34, .56, 1.0, "shark"); s.tail("moon", .36, 1.5); s.dorsal(.70, .82, .45, "tri", below=True); s.side(.36, .64, .40, .15, 1.1, .35); s.gemst(12, R(236, 246, 255), .026); return s
# ---------------------------------------------------------------- secret, eternal
@fish
def VoidKoi(n):
    p = R(190, 84, 255); s = Fish(n, 1.25, .44, .33, "carp", R(46, 34, 76), R(98, 48, 160), R(74, 50, 122), -.45, eyecol=R(226, 150, 255), saddles=[(-.62, -.40, .2, p, 1), (.0, .20, .2, p, 1), (.48, .62, .2, p, 1)]); s.whisk(.16, p, 1); s.dorsal(.24, .80, .85, "flame"); s.tail("flow", .52, 1.55, R(82, 40, 140)); s.dorsal(.58, .88, .55, "flame", below=True); s.side(l=.34, w=.15); s.pelvic(l=.2)
    for i in range(5): t = .30 + i * .1; s.m.on("Glow", material="Neon"); s.m.lathe([(BL * .02, 0), (BL * .024, BL * .05), (0, BL * .12)], (0, s.y(t), s.h * s.prof(0, t) * .92), (.35, 0, 0), 4, col=p, lo=p, hi=p, smooth=False); s.m.on("Main")
    return s
@fish
def EternalPurrfish(n):
    g = R(214, 255, 246); au = R(255, 214, 96); s = Fish(n, 1.2, .56, .40, "carp", R(70, 218, 204), R(150, 250, 232), R(238, 255, 250), -.20, eye=1.35, stripes=[(-.10, .02, g, 1), (.26, .38, g, 1), (.60, .70, g, 1)])
    for x in (-1, 1):       # cat ears
        o = [(-.5, 0), (.5, 0), (.12, 1), (-.12, 1)]; e = BL * .17; at = V(s.at(.235, x * .17 * PI)); M = Matrix.Translation(at - V((0, 0, e * .25))) @ Matrix.Rotation(x * .30, 4, "Y") @ Matrix.Rotation(PI / 2, 4, "X")
        with moved(s.m, M): s.m.slab([(e * u, e * 1.15 * v) for u, v in o], e * .62, (0, 0, -e * .31), col=s.col, bevel=e * .16, hi=mix(s.col, WHITE, .3)); s.m.slab([(e * .60 * u, e * .72 * v + e * .16) for u, v in o], e * .10, (0, 0, -e * .36), col=R(255, 170, 205), bevel=0)
    s.whisk(.36, R(255, 255, 255), 3); s.m.on("Glow", material="Neon"); z = s.h + BL * .20; s.m.tube([(BL * .15 * math.cos(a), s.y(.235) + BL * .15 * math.sin(a), z) for a in np.linspace(0, 2 * PI, 15)], BL * .022, 5, col=au, lo=au, hi=au); s.m.on("Main")
    s.dorsal(.40, .84, .7, "fan"); s.tail("flow", .55, 1.45); s.dorsal(.58, .88, .5, "fan", below=True); s.side(l=.32, w=.15); s.pelvic()
    for x in (-1, 1):       # a golden paw on each flank
        q = V(s.at(.54, x * .47 * PI)); s.m.ball((.05, BL * .045, BL * .038), tuple(q), sub=1, col=au, smooth=False); [s.m.ball((.045, BL * .018, BL * .022), tuple(q + V((0, BL * u, BL * v))), sub=1, col=au, smooth=False) for u, v in ((-.05, .035), (-.018, .062), (.018, .062), (.05, .035))]
    return s
if __name__ == "__main__": main("fish", F, cols=6, px=330, views=((78, 10),))
