# The tiny house in the look of the pet store, its yard, and the walls, windows, lamps and doorways of its rooms (HouseKit puts them together).
# Pieces painted with NT/NTD go to the layers TintMain/TintDark: nearly white, Studio gives them the plot's colour.
# Run: bash hm.sh home_out [Names]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from homekit import *
import store
from store import wall, scallops, tiles, flowerbox, awning, glass, shopwindow, side, WC, CR
NT = dict(col=hx("F3EFF6"), hi=hx("FFFFFF"), lo=hx("CBBFDB")); NTD = dict(col=hx("EFEAF4"), hi=hx("FFFEFF"), lo=hx("C2B4D6")); store.PK = NT; store.RT = dict(col=hx("E6DDEE"), hi=NT["hi"], lo=hx("B9A9D0"))
WC = dict(col=hx("E9E3F2"), hi=hx("FFFFFF"), lo=hx("C6BAD9"))      # the walls: layer TintWall, their colour is chosen at the mailbox
PICK = dict(col=hx("F6F2F8"), hi=hx("FFFFFF"), lo=hx("D8CEE4"))      # the pickets: TintLight
class HM(Model):
    def add(s, bm, col, hi=None, lo=None, **k):
        a = s.layer
        if hi is WC["hi"] or hi is PICK["hi"]: s.layer = "TintWall" if hi is WC["hi"] else "TintLight"
        elif a == "Main": s.layer = "TintMain" if hi is NT["hi"] else "TintDark" if hi is NTD["hi"] else "Main"
        elif a in ("Trim", "Face"): s.layer = "TintMain" if hi is NT["hi"] else "Main"
        Model.add(s, bm, col, hi, lo, **k); s.layer = a; return s
HW, DP, WH = 12.0, 18.0, 12.0
roofz = lambda x: 12.9 + 7.4 * max(0.0, math.cos(min(1, abs(x) / 11.6) * PI / 2)) ** 1.05
def eargable(m, x, z, s, q):
    O = [(-4.9, -1.5), (-4.0, 3.0), (-2.0, 7.0), (.7, 10.2), (1.9, 10.2), (3.4, 7.0), (4.6, 3.0), (5.2, -6.2)]; I = [(-3.4, -1.5), (-2.75, 2.5), (-1.1, 5.7), (1.02, 8.2), (1.45, 8.2), (2.35, 5.7), (3.2, 2.5), (3.7, -6.2)]; f = lambda L: [(x + s * a * q, z + b * q) for a, b in L]
    strip(m, f(O), f(I), 1.6, (0, 1.5, 0), bevel=.2, back=True, **NT); g = f(I); m.slab(g if s < 0 else g[::-1], 1.2, (0, 1.3, 0), FRONT, bevel=0, col="pink_hi", hi="blossom_hi", lo="blossom")
def house():
    m = HM("HouseTiny", 60); STN = dict(col=mix(P["cream"], P["cream_lo"], .5), hi="cream", lo="cream_lo")
    m.box((2 * HW + 1.4, DP + 1.4, 1.9), (0, DP / 2, -.6), bevel=.18, **STN); wall(m, 2 * HW, DP, .9, WH + 1, (0, DP / 2, 0), [4, 8, 11], WC)
    X = np.linspace(-HW + .2, HW - .2, 21); m.slab([(x, roofz(x)) for x in X[::-1]] + [(-HW + .2, 11), (HW - .2, 11)], 1.4, (0, 1.2, 0), FRONT, bevel=0, col=mix(WC["col"], WC["hi"], .4), hi=WC["hi"], lo=WC["col"]); m.slab([(x, roofz(x) - .2) for x in X] [::-1] + [(-HW + .2, 11), (HW - .2, 11)], .8, (0, DP + .1, 0), FRONT, bevel=0, **WC)
    for s in (-1, 1):
        for y in (.35, DP - .35): m.box((1.5, 1.5, WH - .3), (s * (HW - .3), y, .8), bevel=.2, **NT); m.box((1.95, 1.95, 1.5), (s * (HW - .3), y, .8), bevel=.18, **CR); m.box((1.95, 1.95, .6), (s * (HW - .3), y, 11.6), bevel=.16, **CR)
        # the roof's two sides of round tiles, a skin under them
        with moved(m, side(s * PI / 2, s * (HW + 1.3), DP / 2)): tiles(m, DP - .1, 12.3, 19.3, 10.6, 5, 2.7); m.slab([(-DP / 2 + .1, .1), (DP / 2 - .1, .1), (DP / 2 - .1, 12.6), (-DP / 2 + .1, 12.6)], .1, (0, 0, 12.2), (math.atan2(7.0, 10.6), 0, 0), bevel=0, col=store.RT["lo"], hi=NT["hi"], lo=store.RT["lo"]); m.box((DP + .8, 1.0, .5), (0, .3, 12.05), bevel=.14, **NT); scallops(m, -DP / 2 + 1.2, DP / 2 - 1.2, 11.9, r=.9, y=1.3)
        with moved(m, side(s * PI / 2, s * HW, DP / 2)): arch_window(m, 0, 0, 4.0, 5.0, 6.4, d=.6, t=.6, sill=None, n=7); flowerbox(m, 0, -.05, 3.0, 5.4); [pawp(m, .85, (x, 0, 7.0), h=.12, n=9, col="blue_hi", hi="white", lo="blue_hi") for x in (-5.2, 5.2)]
    m.box((6.2, DP + .1, .8), (0, DP / 2, 18.9), bevel=.3, **NT); [m.ball(.62, (q * 2.4, DP + .2, 19.8), sub=2, **NT) for q in (-1, 1)]
    X = np.linspace(-HW - .5, HW + .5, 19)
    for y, h in ((1.45, 2.1), (DP + .3, 1.2)): strip(m, [(x, roofz(x) + .65) for x in X], [(x, roofz(x) - .45) for x in X], h, (0, y, 0), bevel=.2, back=True, **NT)
    strip(m, [(x, roofz(x) - .4) for x in X[2:-2]], [(x, roofz(x) - .85) for x in X[2:-2]], .65, (0, .1, 0), bevel=.1, **CR); [eargable(m, s * 7.9, roofz(7.9) + .4, s, .62) for s in (-1, 1)]
    ez = 16.0; m.cyl(2.45, .5, (0, .0, ez), FRONT, n=20, bevel=0, **CR); A, B = [arcpts(r, 0, 2 * PI, 22)[:-1] for r in (2.75, 2.2)]; strip(m, A, B, .8, (0, .0, ez), bevel=.18, closed=True, **NT); pawp(m, 1.75, (0, -.45, ez - .2), h=.32, n=14, **NT)
    scallops(m, -HW + .7, HW - .7, 12.2, r=.95, y=0)
    for s in (-1, 1): shopwindow(m, s * 7.75, 0, 4.1, 5.0, 4.6); awning(m, s * 7.75, 0, 10.9, 6.1, out=2.1, h=1.5, n=5); flowerbox(m, s * 7.75, -.2, 2.9, 5.4)
    # the doorway: an arch of stones; the door itself is HouseDoor
    zf, W, zs = 1.0, 5.1, 5.55; n = 9
    for i in range(n): a, b = PI * i / n + .01, PI * (i + 1) / n - .01; k = i == n // 2; block(m, arcpts(3.45 + (.35 if k else 0), a, b, 2, 0, zs + zf) + arcpts(W / 2, b, a, 2, 0, zs + zf), 1.0 + (.25 if k else 0), (0, .15, 0), FRONT, bevel=.13, **(NT if k else CR))
    for s in (-1, 1): m.box((.92, 1.0, zs + .02), (s * 3.02, -.35, zf), bevel=.13, **CR); m.box((1.15, 1.3, 1.1), (s * 3.02, -.4, zf), bevel=.13, **NT)
    m.on("Glow", material="Neon", ao=False); m.slab(archline(W, 0, zs, 9), .1, (0, -.02, zf), FRONT, bevel=0, col="FFE9AE", hi="FFF5CF", lo="FFD28C"); m.on("Main")
    for r, z, h in ((5.0, .0, .45), (4.0, .4, .6)): m.slab([(r, -.2), (-r, -.2)] + arcpts(r, PI, 2 * PI, 14, 0, -.2, r * .95)[1:-1], h, (0, .3, z), bevel=.12, **CR)
    m.box((3.6, 1.9, .12), (0, -1.9, .98), bevel=.04, **NTD); m.paw(.55, (0, -1.9, 1.08), h=.05, **CR)
    # chimney at the back
    m.box((2.6, 2.6, 6.2), (6.2, 13.5, 14.2), bevel=.2, taper=.92, wob=.03, **K("F2A7B4")); m.box((3.2, 3.2, .8), (6.2, 13.5, 20.2), bevel=.2, **CR); [ear(m, (6.2 + q * .9, 13.5, 20.9), .9, 1.0, .6, (0, q * .15, 0), inner="blossom", **K("F2A7B4")) for q in (-1, 1)]
    return cull(m)
def door():      # hinge at x = -2.45, foot at z = 0; both sides alike
    m = HM("HouseDoor", 61); W, zs = 4.9, 5.5; o = archline(W, 0, zs, 9); block(m, o, .5, (0, .25, 0), FRONT, bevel=.08, **NTD)
    for q in (0, PI):
        with moved(m, Matrix.Rotation(q, 4, "Z")):
            up(m, rr(3.6, 2.2, .5, 4), .16, (0, -.24, .6), bevel=.06, **NT); g = archline(3.5, 0, 1.75, 8); g = [(a, b) for a, b in g]; strip(m, g, ins(g, .34), .2, (0, -.24, 3.9), bevel=.06, closed=True, **CR); m.on("Glow", material="Neon", ao=False); up(m, ins(g, .32), .06, (0, -.24, 3.9), bevel=0, col="FFE9AE", hi="FFF5CF", lo="FFD28C"); m.on("Main"); pawp(m, .75, (0, -.3, 5.4), h=.16, n=10, **NTD)
            m.cyl(.36, .14, (1.95 * (1 if q == 0 else -1), -.24, 3.5), FRONT, n=10, bevel=.04, col="gold_lo", hi="gold", lo="gold_lo"); m.ball(.3, (1.95 * (1 if q == 0 else -1), -.52, 3.5), sub=2, **GOLD)
    return m
def fence():     # 6.3 long along x, three pickets with ears
    m = HM("FenceBit", 62); W_ = PICK
    for i in range(3): x = -2.1 + 2.1 * i; block(m, [(x - .62, .35), (x + .62, .35), (x + .62, 2.85), (x + .46, 3.55), (x + .16, 3.0), (x - .16, 3.0), (x - .46, 3.55), (x - .62, 2.85)], .42, (0, -.1, 0), FRONT, bevel=.1, **W_)
    [m.box((6.3, .42, .46), (0, .12, z), bevel=.1, **CR) for z in (.95, 2.0)]; return m
def fpost(): m = HM("FencePost2", 63); m.box((1.35, 1.35, 3.9), (0, 0, 0), bevel=.16, taper=.92, **CR); m.box((1.7, 1.7, .7), (0, 0, 0), bevel=.14, **NT); m.box((1.7, 1.7, .42), (0, 0, 3.75), bevel=.14, **NT); m.ball((.62, .62, .6), (0, 0, 4.6), sub=2, **NT); [ear(m, (q * .34, 0, 4.95), .42, .5, .3, (0, q * .25, 0), inner="blossom", **NT) for q in (-1, 1)]; return m
def gate():      # posts at x = +-5
    m = HM("HouseGate", 64)
    for q in (-1, 1): m.box((1.5, 1.5, 9.6), (q * 5, 0, 0), bevel=.18, taper=.9, **CR); m.box((2.0, 2.0, 1.4), (q * 5, 0, 0), bevel=.18, **NT); m.box((1.9, 1.9, .6), (q * 5, 0, 9.1), bevel=.16, **NT); m.tube([(q * 5, -.7, 8.2), (q * 5, -1.5, 8.6), (q * 5, -1.9, 8.2), (q * 5, -1.9, 7.8)], .11, 5, **IRON); lantern(m, (q * 5, -1.9, 5.7), .62, plain=True)
    f = lambda x: 9.6 + 2.0 * math.cos(x / 6.4 * PI / 2); X = np.linspace(-6.3, 6.3, 17); strip(m, [(x, f(x) + 1.0) for x in X], [(x, f(x) - .55) for x in X], 1.5, (0, .75, 0), bevel=.22, back=True, **NT)
    n = 10
    for i in range(n): x = -4.4 + 8.8 * (i + .5) / n; [up(m, [(x + .44 * math.cos(a), f(x) - .5 + .72 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 7)], .2, (0, y, 0), bevel=.05, **(NT if i % 2 else CR)) for y in (-.3, .5)]
    for s in (-1, 1): ear(m, (s * 3.3, 0, f(3.3) + .75), 2.6, 3.0, 1.2, (0, s * .26, 0), inner="blossom", **NT)
    for y, r in ((-.7, 0), (.7, PI)):
        with moved(m, mat((0, y, 0), (0, 0, r))): m.cyl(1.35, .3, (0, 0, f(0) + .25), FRONT, n=18, bevel=.08, **CR); pawp(m, .95, (0, -.28, f(0) + .15), h=.2, n=12, **NT)
    m.leaves((-5, 0, 1.9), (1.2, 1.1, .8), 60, .6); m.leaves((5, 0, 1.9), (1.2, 1.1, .8), 60, .6); [blossom(m, (q * 5 + a, -1.1, 2.0 + b), .34, k, tilt=(1.2, 0, 0)) for q in (-1, 1) for a, b, k in ((-.6, .1, PINK), (.1, -.25, WHITE), (.7, .2, BUT))]; return m
def mailbox():   # a cat's head on a post, looking to the front; its slot is the mouth
    m = HM("HouseMail", 65); m.box((.9, .9, 4.0), (0, 0, 0), bevel=.14, taper=.9, **CR); m.box((1.7, 1.7, .5), (0, 0, 0), bevel=.14, **NT); soft(m, (3.0, 3.4, 2.7), (0, 0, 3.8), e=.5, nu=18, nv=10, **NT); [ear(m, (q * .95, -.5, 6.1), 1.15, 1.3, .7, (0, q * .22, 0), inner="blossom", **NT) for q in (-1, 1)]
    face(m, -1.70, 5.75, 1.1); m.ball((.9, .3, .6), (0, -1.5, 4.95), sub=2, **CR) if 0 else None; up(m, rr(1.9, .42, .2), .14, (0, -1.62, 4.35), bevel=.05, **CR); up(m, rr(1.5, .16, .07), .04, (0, -1.75, 4.48), bevel=0, **INK); m.box((.9, .08, .42), (.2, -1.76, 4.52), (0, .15, 0), bevel=.02, **WHITE)
    m.tube([(1.5, .2, 4.8), (1.75, .2, 4.8), (1.75, .2, 7.0)], .11, 6, **GOLD); up(m, [(1.75, 6.2), (2.9, 6.6), (1.75, 7.0)], .16, (0, .28, 0), bevel=.04, **REDK); m.leaves((0, 0, .7), (1.1, 1.0, .6), 50, .5); [blossom(m, (a, -.95, .8 + b), .3, k, tilt=(1.1, 0, 0)) for a, b, k in ((-.55, .1, BUT), (.1, .25, WHITE), (.65, 0, PINK))]; return m
def path():      # flagstones from the gate (y = 0) to the steps (y = 34)
    m = HM("HousePath", 66); y = 0.; r = m.rng
    for i in range(9):
        d = r.uniform(3.0, 3.6); cut = r.uniform(-1.2, 1.2); xs = [-2.7, cut, 2.7] if i % 3 != 1 else [-2.5, 2.5]
        for a, b in zip(xs, xs[1:]):
            j = lambda: r.uniform(-.22, .22); g = .14; o = [(a + g + .5, y + g + j()), (b - g - .5, y + g + j()), (b - g + j(), y + .75), (b - g + j(), y + d - .8), (b - g - .55, y + d - g + j()), (a + g + .55, y + d - g + j()), (a + g + j(), y + d - .8), (a + g + j(), y + .75)]; t = r.uniform(-.04, .03); m.slab(o, .26, (0, 0, 0), bevel=.1, col=np.clip(P["path"] * (1 + t), 0, 1), hi="path_hi", lo="path_lo")
        y += d
    return m
def kerb():      # 6 long along x
    m = HM("YardKerb", 67); x = -3.
    for w in (1.9, 2.2, 1.9): m.box((w - .1, 1.0, .75), (x + w / 2, 0, 0), bevel=.14, wob=.03, **STONE); x += w
    return m
# ---- the rooms ----
def rlamp():     # hangs from z = 0
    m = HM("RoomLamp", 71); m.on("LampRod"); m.cyl(.7, .3, (0, 0, -.3), n=12, bevel=.08, **CR); m.tube([(0, 0, 0), (0, 0, -1.5)], .11, 6, **GOLD); m.lathe([(.2, -1.4), (1.2, -1.75), (2.0, -2.6), (2.05, -2.75), (1.95, -2.7)], n=20, **CR); [ear(m, (q * .95, 0, -1.9), .9, 1.0, .5, (0, q * .3, 0), inner="blossom", **CR) for q in (-1, 1)]
    for i in range(12): a = i * PI / 6; m.ball((.34, .34, .3), (2.0 * math.cos(a), 2.0 * math.sin(a), -2.75), sub=1, **(PINK if i % 2 else CR))
    m.on("Lamp", material="Neon", ao=False); m.lathe([(0, -3.35), (.9, -3.15), (1.25, -2.6), (.8, -2.0), (0, -1.9)], n=16, col="FFEFCB", hi="FFF6DE", lo="FFE6B4"); return m
def wpanel():    # 8 wide, 4.7 high, back at y = 0
    m = HM("WallPanel", 72); W_ = dict(col=hx("FBF5F3"), hi=hx("FFFFFF"), lo=hx("E9DEEA")); m.box((8, .22, 4.7), (0, -.11, 0), bevel=0, **W_); m.box((8, .42, .95), (0, -.21, 0), bevel=.1, **W_)
    for x in (-2.67, 0, 2.67): o = [(a + x, b) for a, b in rr(2.2, 2.9, .25, 2)]; rim(m, o, .22, .16, (0, -.2, 1.35), bevel=.06, **W_); up(m, ins(o, .5), .12, (0, -.2, 1.35), bevel=.05, **W_)
    return m
def wtrim():     # 8 wide: a rail with scallops hanging from it, z = 0 at the ceiling
    m = HM("WallTrim", 73); n = 8
    for i in range(n): x = -4 + 1.0 * (i + .5); m.on("Wainscot" if i % 2 else "Crown"); up(m, [(x + .5 * math.cos(a), .78 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 7)], .24, (0, 0, -.72), bevel=.06, col=NT["col"], hi=hx("FFFFFF"), lo=NT["lo"])
    m.on("Crown"); m.box((8, .5, .75), (0, -.25, -.76), bevel=.12, **CR); return m
def doorway(name, w, h, rise):   # an arched frame in a square opening; both sides alike, middle of the wall at y = 0
    m = HM(name, 74); n = 12; A = [(w / 2 * math.cos(a), h - rise + rise * math.sin(a)) for a in np.linspace(0, PI, n + 1)]; ins_ = [(w / 2 - .5, 0)] + [(a * (w - 1.0) / w, b - .45) for a, b in A] + [(-w / 2 + .5, 0)]; out = [(w / 2 + .75, 0), (w / 2 + .75, h + .75), (-w / 2 - .75, h + .75), (-w / 2 - .75, 0)]
    for q in (0, PI):
        with moved(m, mat((0, 0, 0), (0, 0, q))):
            # spandrels between the arch and the square hole, then a raised moulding
            for s in (-1, 1): P_ = [(s * (w / 2 + .02), 0)] + [(s * a, b) for a, b in ins_[:n // 2 + 2]] + [(0, h + .05), (s * (w / 2 + .02), h + .05)]; P_ = P_ if s < 0 else P_[::-1]; m.slab(P_, .64, (0, 0, 0), FRONT, bevel=0, **CR)
            strip(m, [(w / 2 + .75, 0)] + [((w / 2 + .75) * math.copysign(abs(math.cos(a)) ** .4, math.cos(a)), h - rise + (rise + .75) * abs(math.sin(a)) ** .4) for a in np.linspace(0, PI, n + 1)] + [(-w / 2 - .75, 0)], [(w / 2 - .3, 0)] + [(a * (w - .6) / w, b - .25) for a, b in A] + [(-w / 2 + .3, 0)], 1.14, (0, 0, 0), bevel=.16, back=False, **CR); m.cyl(.8, .22, (0, -1.09, h + .2), FRONT, n=14, bevel=.06, **CR); pawp(m, .5, (0, -1.29, h + .14), h=.14, n=9, **PINK)
    return m
OUT = dict(HouseTiny=house, HouseDoor=door, FenceBit=fence, FencePost2=fpost, HouseGate=gate, HouseMail=mailbox, HousePath=path, YardKerb=kerb, RoomLamp=rlamp, WallPanel=wpanel, WallTrim=wtrim, Doorway6=lambda: doorway("Doorway6", 6, 9.4, 2.4), Doorway9=lambda: doorway("Doorway9", 9, 10.5, 2.8), Doorway5=lambda: doorway("Doorway5", 5.0, 8.4, 2.4))
if __name__ == "__main__":
    if "--tint" in ARGS:
        T = dict(TintMain="FFB6CE", TintDark="EC78A4", TintLight="FFCADB", TintWall="C3CBFA", Curtain="FFB6CE", Wainscot="FFB6CE"); o0 = Model.objects
        def tinted(s, *a, **k):
            for n, L in s.L.items():
                if n in T: L["c"] = [[np.asarray(x) * hx(T[n]) for x in f] for f in L["c"]]
            return o0(s, *a, **k)
        Model.objects = tinted
    homemain("home_out", OUT, cols=4, px=480, views=((-28, 18),))
