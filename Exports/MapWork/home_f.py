# The furniture update of 2026-12-27 (owner request): repaired pieces (piano, gumball machine, arcade, rocking chair, milk fountain, washing
# machine) and the new catalogue: counters that join, wall cupboards, pictures, showers, loveseats, chairs, and many one-of-a-kind pieces.
# Counter pieces are exactly 4 x 4 with flat sides, so neighbours meet without a gap. Run: bash hm.sh home_f [Names]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import home_d, homekit
from home_d import *
LOOK = ("Basic", "Cozy", "Fancy", "Royal")
def four(k, f): return {k + n: (lambda f=f, i=i: f(i)) for i, n in enumerate(LOOK)}
def prof(m, o, x0, x1, **k):
    """the outline o (y, z) drawn along x with flat ends"""
    with moved(m, Matrix.Translation((x0, 0, 0)) @ Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))): m.slab(o, x1 - x0, (0, 0, 0), bevel=0, **k)
def ring(m, r, th, at, rot=(0, 0, 0), n=24, k=GOLD, seg=6): M = mat(at, rot); m.tube([M @ V((r * math.cos(a), r * math.sin(a), 0)) for a in np.linspace(0, 2 * PI, n + 1)], th, seg, **k)
# ================================================================ repaired
def piano():
    m = N("Piano"); o = [(4.0, -1.6), (4.0, 1.0), (3.4, 2.4), (2.0, 3.0), (.6, 2.6), (-.6, 1.8), (-2.0, 1.6), (-3.4, 1.2), (-4.0, .4), (-4.0, -1.6)]; o = [(a, b + .4) for a, b in o]
    block(m, o, 1.3, (0, 0, 3.1), bevel=.18, **PINK); lay(m, ins(o, .25), .12, (0, 0, 4.36), bevel=.04, **BLUSH); m.box((8.0, 1.5, .5), (0, -1.75, 3.1), bevel=.12, **ROSE); [m.box((.54, 1.64, .75), (q * 3.76, -1.75, 3.3), bevel=.12, **PINK) for q in (-1, 1)]; m.box((7.0, .14, .5), (0, -1.12, 3.6), bevel=.03, **REDK); n = 14; kw = 6.9 / n
    [m.box((kw * .93, 1.15, .18), (-3.45 + kw * (i + .5), -1.8, 3.56), bevel=.03, **WHITE) for i in range(n)]; [m.box((.24, .66, .16), (-3.45 + kw * (i + 1), -1.5, 3.72), bevel=.03, **INK) for i in range(n - 1) if i % 7 not in (2, 6)]
    for x, y in ((-3.2, -.8), (3.2, -.8), (2.0, 2.4)): m.lathe([(.4, 0), (.45, .3), (.25, .6), (.35, 2.4), (.5, 3.15)], (x, y, 0), n=10, **GOLD)
    m.box((3.4, .16, 1.5), (0, -.5, 4.5), (-.25, 0, 0), bevel=.05, **ROSE); [m.box((1.25, .05, 1.2), (q * .66, -.62, 4.6), (-.25, 0, 0), bevel=0, **WHITE) for q in (-1, 1)]; [m.box((.95, .03, .05), (q * .66, -.66 + .08 * i, 4.9 + .28 * i), (-.25, 0, 0), bevel=0, **LILA) for q in (-1, 1) for i in range(3)]; ears2(m, 6.4, 4.3, 1.6, 1.4, PINK, spread=.4, d=.8)
    m.lathe([(.9, 0), (.95, .2), (.3, .5), (.3, 1.6), (.9, 1.9)], (0, -3.9, 0), n=14, **GOLD); soft(m, (2.4, 1.9, .7), (0, -3.9, 1.8), e=.6, **ROSE); spot(m, "Seat", (0, -3.8, 2.5)); return top(m, 4.5, 2.6, .8, 0, .9)
def gumball():
    m = N("GumballMachine"); m.lathe([(1.3, 0), (1.35, .3), (.5, .7), (.45, 2.6), (1.2, 3.1), (1.3, 4.3), (1.18, 4.62), (0, 4.62)], n=18, **REDK); up(m, rr(.9, .8, .2), .2, (0, -1.15, 3.3), bevel=.05, **GOLD); m.ball(.18, (.0, -1.42, 3.8), sub=1, **CREAM); r = random.Random(4); C = (PINK, BUT, MINTK, BLUE, LILA, CORAL)
    # layers of balls that fill the glass right up to its wall, heaped in the middle
    for j, (z, R, n) in enumerate(((4.78, .78, 7), (5.08, 1.05, 10), (5.45, 1.16, 11), (5.85, 1.18, 11), (6.2, 1.05, 10), (6.5, .72, 7), (6.7, .3, 3))):
        for i in range(n): a = 6.28318 * i / n + j * .4; m.ball(.33, (R * math.cos(a), R * math.sin(a), z + r.uniform(-.04, .04)), sub=1, **C[(i * 5 + j * 2 + (i > n / 2)) % 6])
        if 0 < j < 6: [m.ball(.33, (R * .45 * math.cos(a), R * .45 * math.sin(a), z + .08), sub=1, **C[(i + j) % 6]) for i, a in enumerate((0, 2.1, 4.2))]
    m.lathe([(.98, 0), (1.02, .12), (.5, .5), (0, .62)], (0, 0, 7.12), n=16, **REDK); [ear(m, (q * .5, 0, 7.4), .55, .66, .38, (0, q * .25, 0), inner="blossom", **REDK) for q in (-1, 1)]; m.on("Water", transparency=.72, ao=False); m.ball(1.6, (0, 0, 5.85), sub=3, col="DDF5FF", hi="FFFFFF", lo="B9E4FA"); return m.on("Main")
def arcade():
    m = N("Arcade"); o = [(1.9, 0), (1.9, 9.2), (-1.7, 9.2), (-2.0, 8.0), (-.6, 7.4), (-.2, 5.0), (-1.9, 4.2), (-1.9, 3.7), (-1.4, 3.3), (-1.4, 0)]
    with moved(m, Matrix.Rotation(PI / 2, 4, "Z")): up(m, o, 4.2, (0, 2.1, 0), bevel=.14, **LILA)
    m.box((4.5, 4.0, .4), (0, .1, 0), bevel=.1, **INK)
    def on(p, q, w, h, t, off, **k):      # a plate that lies flat on the side from p up to q (y, z)
        a = math.atan2(-(q[0] - p[0]), q[1] - p[1]); M = mat((0, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2), (a, 0, 0))
        with moved(m, M): up(m, rr(w, h, .22, 3, -h / 2), t, (0, off, 0), bevel=.05, **k)
    on((-.2, 5.0), (-.6, 7.4), 3.8, 2.4, .16, .04, **INK); glow(m); on((-.2, 5.0), (-.6, 7.4), 3.3, 1.95, .05, -.1, col="8FE6F0", hi="E0FCFF", lo="B99AF5"); m.on("Main"); on((-2.0, 8.0), (-1.7, 9.2), 4.0, 1.06, .14, .04, **GOLD); on((-2.0, 8.0), (-1.7, 9.2), 3.7, .8, .06, -.08, **ROSE)
    a = math.atan2(.3, -1.2) - PI
    with moved(m, mat((0, -1.85, 8.6), (-.245, 0, 0))): pawp(m, .3, (0, -.13, 0), h=.08, **CREAM); [pawp(m, .2, (q * 1.2, -.13, 0), h=.07, **BUT) for q in (-1, 1)]
    with moved(m, mat((0, -1.05, 4.6), (.44, 0, 0))): m.cyl(.3, .08, (-1.0, 0, 0), n=12, bevel=.03, **INK); m.tube([(-1.0, 0, 0), (-1.0, 0, .62)], .09, 6, **INK); m.ball(.25, (-1.0, 0, .75), sub=2, **REDK); [m.cyl(.23, .18, (x, .12 * (-1) ** i, 0), n=12, bevel=.05, **k) for i, (x, k) in enumerate(((.2, BUT), (.78, MINTK), (1.36, CORAL)))]
    ears2(m, 4.0, 9.1, 0, 1.6, LILA, spread=.33, d=.9); pawp(m, 1.0, (0, -1.4, 1.8), h=.12, **PINK); return m
def rocking():
    m = N("RockingChair"); m.on("Rock", thin=True); R = 7.0      # runners: a piece of a circle, so that it rolls
    for q in (-1, 1): m.tube([(q * 1.7, R * math.sin(a), .2 + R * (1 - math.cos(a))) for a in np.linspace(-.40, .40, 11)], .2, 8, **OAK); m.tube([(q * 1.7, -1.3, .32), (q * 1.7, -1.3, 3.8)], .2, 7, **OAK); m.tube([(q * 1.7, 1.3, .32), (q * 1.6, 1.8, 7.0)], .22, 7, **OAK); m.box((.55, 3.4, .3), (q * 1.7, 0, 3.8), bevel=.1, **OAKL)
    m.box((3.6, 3.2, .4), (0, 0, 2.0), bevel=.12, **OAKL); soft(m, (3.0, 2.8, .7), (0, -.1, 2.35), e=.5, **CORAL); [m.box((.4, .22, 3.6), (x, 1.6, 2.6), (-.1, 0, 0), bevel=.06, **OAKL) for x in (-.9, 0, .9)]; soft(m, (3.6, .5, 1.3), (0, 1.75, 6.0), (-.08, 0, 0), e=.5, **OAK); block(m, heart(.4), .1, (0, 1.42, 6.6), FRONT, bevel=.02, **CREAM); m.on("Main"); move(m, "Rock", (0, 0, R + 0.0), (1, 0, 0), 7, "Rock"); return top(m, 3.05, 1.2, 1.1, 0, -.2)
MILK = dict(col="FFFDF6", hi="FFFFFF", lo="F3EAF6")
def fountain_():      # the falling milk itself is drawn by HouseThingsController
    m = N("Fountain"); m.lathe([(4.0, 0), (4.1, .3), (3.7, .6), (3.8, 1.6), (4.1, 1.8), (4.1, 2.1), (3.5, 2.1), (3.4, 1.0), (0, 1.0)], n=28, **PINK); m.lathe([(4.12, 0), (4.22, .14), (4.1, .28)], (0, 0, 1.65), n=28, **GOLD); [pawp(m, .6, (3.75 * math.sin(a), -3.75 * math.cos(a), 1.1), rot=(PI / 2, 0, a), h=.14, **CREAM) for a in np.linspace(0, 2 * PI, 7)[:-1]]
    m.lathe([(.9, 1.0), (.6, 1.8), (.5, 3.4), (1.5, 3.95), (2.0, 4.4), (2.12, 4.7), (1.95, 4.74), (1.8, 4.6), (0, 4.4)], n=24, **PINK); m.lathe([(1.86, 0), (1.95, .1), (1.7, .16)], (0, 0, 4.15), n=20, **GOLD)
    kitty(m, (0, .1, 4.62), 1.1, WHITE, k2=BLUSH); m.lathe([(.5, 0), (.62, .08), (.5, .2)], (0, .05, 5.9), n=12, **ROSE)
    m.on("Milk", ao=False); m.lathe([(3.52, 0), (0, .03)], (0, 0, 1.75), n=28, **MILK); m.lathe([(1.93, 0), (0, .03)], (0, 0, 4.68), n=22, **MILK); m.on("Main"); spot(m, "Fall", (0, 0, 4.7)); spot(m, "Pool", (0, 0, 1.78)); return m
def washer():
    m = N("Washer"); f = -1.9; o = rect(-2.1, 2.1, .2, 4.8); hole = sh(oval(1.3, 1.3, 24), 0, 2.2); holed(m, o, hole, 3.3, (0, 1.4, 0), bevel=.16, **WHITE); m.box((4.2, .55, 4.6), (0, 1.62, .2), bevel=.14, **WHITE); m.box((3.6, 3.2, .3), (0, 0, 0), bevel=0, **GREY); m.on("Drum", thin=True)
    with moved(m, mat((0, 0, 2.2))): strip(m, oval(1.3, 1.3, 24), oval(1.22, 1.22, 24), 2.4, (0, 1.25, 0), FRONT, bevel=0, closed=True, **SIL); up(m, oval(1.24, 1.24, 20), .1, (0, 1.3, 0), bevel=0, **SIL); [m.cyl(.09, .04, (r * math.cos(a), 1.2, r * math.sin(a)), FRONT, n=8, bevel=0, **DARK) for r, n in ((.4, 5), (.85, 9)) for a in np.linspace(0, 2 * PI, n + 1)[:-1]]; [m.box((.22, 2.1, .3), (1.05 * math.cos(a), .1, 1.05 * math.sin(a) - .15), bevel=.05, **SKYB) for a in (PI / 2, PI * 7 / 6, -PI / 6)]
    move(m, "Drum", (0, 0, 2.2), (0, 1, 0), 200, "Spin")
    z = 1.42      # the clothes lie at the bottom; HouseThingsController tumbles them
    for i, k in enumerate((ROSE, BUT, BLUE, MINTK)):
        n = "Cloth%d" % (i + 1); m.on(n, thin=True); x = (-.45, .4, -.1, .15)[i]; y = (-.55, -.35, .35, .8)[i]
        with moved(m, mat((x, y, z), (.2 * i, .5 - .4 * i, .7 * i))):
            if i % 2 == 0: up(m, [(.42, -.4), (.36, .1), (.62, .0), (.72, .28), (.34, .48), (.12, .4), (-.12, .4), (-.34, .48), (-.72, .28), (-.62, 0), (-.36, .1), (-.42, -.4)], .24, (0, .12, 0), bevel=.08, **k); block(m, heart(.17), .05, (0, -.12, .02), FRONT, bevel=.01, **CREAM)
            else: soft(m, (.95, .5, .62), (0, 0, -.3), (.2, .3, 0), e=.75, nu=10, nv=6, **k); soft(m, (.5, .42, .8), (.3, 0, -.35), (0, .7, 0), e=.75, nu=10, nv=6, **k)
        m.on("Main"); move(m, n, (0, 0, 2.2), (0, 1, 0), i * 90, "Tumble")
    m.on("Wash", transparency=.4, ao=False); lev = -.28; a0 = math.asin(lev / 1.2); arc = [(1.2 * math.cos(a), 1.2 * math.sin(a)) for a in np.linspace(PI - a0, 2 * PI + a0, 18)]
    with moved(m, mat((0, 0, 2.2))): up(m, arc, 2.2, (0, 1.15, 0), bevel=0, col="8FD3F2", hi="D8F5FF", lo="6FB4E0")
    m.on("Main"); move(m, "Wash", (0, 0, 2.2), (0, 1, 0), 6, "Slosh")
    m.on("Door", thin=True); rim(m, sh(oval(1.62, 1.62, 26), 0, 2.2), .38, .26, (0, f + .06, 0), bevel=.09, **SKYB); m.box((.2, .16, .7), (-1.36, f - .22, 1.85), bevel=.05, **WHITE); m.on("Main"); move(m, "Door", (1.62, f, 2.2), (0, 0, 1), 110); m.on("Water", transparency=.8, ao=False); m.ball((1.28, .22, 1.28), (0, f + .02, 2.2), sub=3, **GLASS); m.on("Main")
    up(m, rr(3.8, .62, .25), .1, (0, f + .02, 4.02), bevel=.04, **SKYB); m.cyl(.24, .14, (1.3, f - .06, 4.33), FRONT, n=14, bevel=.04, **WHITE); m.box((.06, .05, .2), (1.3, f - .22, 4.36), bevel=0, **ROSE); [m.cyl(.13, .1, (x, f - .06, 4.33), FRONT, n=10, bevel=.03, **k) for x, k in ((-1.5, CORAL), (-1.1, BUT), (-.7, MINTK))]; glo(m, up, m, rr(.9, .3, .1), .04, (.2, f - .06, 4.18), bevel=0, col="9FF0E0", hi="D8FFF6", lo="7FD8D0"); ears2(m, 3.8, 4.75, 1.0, 1.0, SKYB, spread=.35, d=.5); return top(m, 4.8, 1.8, 1.0, 0, -.7)
FIX = dict(Piano=piano, GumballMachine=gumball, Arcade=arcade, RockingChair=rocking, Fountain=fountain_, Washer=washer)
# ================================================================ counters that join (4 x 4 studs, 4.4 high like the big counter)
CB = (K("F7EFE4"), CREAM, LILA, VIOL); CF = (OAKL, BLUSH, WHITE, DEEP); CT = (OAKL, PINK, WHITE, GOLD); CP = (NUT, ROSE, GOLD, GOLD); H0 = 4.0
def slabtop(m, t, x0=-2, x1=2):
    prof(m, [(-2.0, .06), (-1.94, 0), (2.0, 0), (2.0, .4), (-1.9, .4), (-2.0, .3)][::1], x0, x1, **CT[t]) if 0 else None
    with moved(m, Matrix.Translation((0, 0, H0))): prof(m, [(-1.93, 0), (2.0, 0), (2.0, .4), (-1.9, .4), (-2.0, .3), (-2.0, .07)], x0, x1, **flatk(CT[t])); t == 3 and prof(m, [(-1.7, .4), (1.8, .4), (1.8, .44), (-1.7, .44)], x0, x1, **K("F6E7FF"))
def cbase(m, t, sink=False):
    m.box((4, 3.3, .6), (0, .35, 0), bevel=0, **CP[t]); m.box((4, 3.7, 2.5 if sink else 3.5), (0, .15, .5), bevel=0, **CB[t])
def cdone(m, t): return top(m, H0 + (.44 if t == 3 else .4), 1.8, 1.55, 0, 0)
def ccab(t):
    m = M_("CounterCabinet", t); f = -1.7; cbase(m, t); slabtop(m, t)
    if t == 0: [fr(m, 0, 1.8, 2.9, q * .97, f, .8, CF[0], [(-q * .6, .7)]) for q in (-1, 1)]
    elif t == 1: up(m, rr(3.5, 2.95, 1.0, 5), .2, (0, f, .8), bevel=.07, **CF[1]); pawp(m, .6, (0, f - .2, 2.3), h=.12, **PINK)
    elif t == 2: [up(m, sh(archline(1.75, 0, 2.0, 7), q * .97), .2, (0, f, .8), bevel=.06, **CF[2]) or rim(m, sh(ins(archline(1.75, 0, 2.0, 7), .18), q * .97), .12, .08, (0, f - .18, .8), bevel=.02, **GOLD) or m.ball(.18, (q * .3, f - .3, 2.2), sub=1, **GOLD) for q in (-1, 1)]
    else: [fr(m, 3, 1.82, 3.0, q * .97, f, .7, CF[3], [(-q * .55, 0)]) for q in (-1, 1)]
    return cdone(m, t)
def cdraw(t):
    m = M_("CounterDrawers", t); f = -1.7; cbase(m, t); slabtop(m, t)
    for i in range(3): fr(m, t, 3.6, .92, 0, f, .75 + 1.06 * i, CF[t], [(0, 0)] if t % 2 else [(-.8, 0), (.8, 0)])
    return cdone(m, t)
def ccorner(t):
    """the block for the corner of a room: neighbours join at its front and at its right side"""
    m = M_("CounterCorner", t); m.box((3.65, 3.65, .6), (-.175, .175, 0), bevel=0, **CP[t]); m.box((3.7, 3.7, 3.5), (-.15, .15, .5), bevel=0, **CB[t]); m.box((4, 4, .4), (0, 0, H0), bevel=0, **flatk(CT[t])); t == 3 and m.box((3.7, 3.7, .04), (0, 0, H0 + .4), bevel=0, **K("F6E7FF"))
    if t == 1: pawp(m, .7, (0, -1.7, 2.2), h=.1, **PINK); pawp(m, .7, (1.7, 0, 2.2), rot=(PI / 2, 0, PI / 2), h=.1, **PINK)
    else:
        fr(m, t, 3.0, 2.8, -.15, -1.7, .85, CF[t])
        with moved(m, Matrix.Translation((0, 0, 0)) @ Matrix.Rotation(PI / 2, 4, "Z")): fr(m, t, 3.0, 2.8, .15, -1.7, .85, CF[t])
    return cdone(m, t)
def csink(t):
    m = M_("CounterSink", t); f = -1.7; cbase(m, t, True); hole = sh(rr(2.7, 1.9, .5, 4, -.95), 0, -.25); holed(m, rect(-2, 2, -1.7, 2), ins(hole, -.12), 1.0, (0, 0, 3.0), (0, 0, 0), bevel=0, **flatk(CB[t])); holed(m, rect(-2, 2, -2, 2), hole, .4, (0, 0, H0), (0, 0, 0), bevel=0, **flatk(CT[t]))
    if t == 3: holed(m, rect(-2, 2, -1.7, 1.8), ins(hole, -.3), .04, (0, 0, H0 + .4), (0, 0, 0), bevel=0, **K("F6E7FF"))
    if t == 1: up(m, rr(3.5, 2.5, .9, 5), .2, (0, f, .8), bevel=.07, **CF[1]); face(m, f - .22, 2.3, .8)
    else: [fr(m, t, 1.8, 2.3, q * .97, f, .75, CF[t], [(-q * .55, .3)]) for q in (-1, 1)]; fr(m, t, 3.7, .62, 0, f, 3.2, CF[t])
    sk = (SIL, WHITE, GOLD, GOLD)[t]; z = H0 + .4; basin(m, hole, z, 1.0, (SIL, WHITE, WHITE, GOLD)[t]); rim(m, ins(hole, -.16), .2, .07, (0, 0, z - .02), (0, 0, 0), bevel=.03, **sk); tap(m, 0, 1.15, z, (SIL, ROSE, GOLD, GOLD)[t]); spot(m, "Spout", (0, .3, z + .8)); spot(m, "Basin", (0, -.25, z - .95)); return m
def wallcab(t):      # hangs above a counter
    m = M_("WallCabinet", t)
    with moved(m, mat((0, 0, 7.0))):
        d = 1.9; f = -d; m.box((4, d, 3.4), (0, -d / 2, 0), bevel=0, **CB[t]); m.box((4, d + .2, .25), (0, -d / 2 - .1, 3.4), bevel=0, **CT[t])
        if t == 0: [fr(m, 0, 1.85, 2.9, q * .97, f, .25, CF[0], [(-q * .6, -.8)]) for q in (-1, 1)]
        elif t == 1: [up(m, sh(rr(1.8, 2.9, .8, 5), q * .97), .2, (0, f, .25), bevel=.07, **CF[1]) or pawp(m, .36, (q * .97, f - .2, 1.6), h=.1, **PINK) for q in (-1, 1)]; ears2(m, 4, 3.55, -1.2, 1.1, PINK, spread=.34, d=.7)
        elif t == 2: [rim(m, sh(archline(1.85, 0, 2.0, 7), q * .97), .22, .2, (0, f, .2), bevel=.05, **GOLD) or up(m, sh(ins(archline(1.85, 0, 2.0, 7), .15), q * .97), .05, (0, f, .2), bevel=0, **SKYB) for q in (-1, 1)]; [f_jar(m, x, f - .02, .5 + zz, k, .6) for x, zz, k in ((-1.2, 0, ROSE), (-.7, 0, BUT), (.8, 0, MINTK), (1.3, 0, CORAL))]
        else: [fr(m, 3, 1.85, 3.0, q * .97, f, .2, CF[3], [(-q * .55, 0)]) for q in (-1, 1)]; crown(m, (0, -1.1, 3.65), .5)
    return note(m, Wall=1)
def picture(t):
    m = M_("Picture", t); w, h = (4.2, 3.4) if t in (0, 2) else (3.4, 4.2)
    with moved(m, mat((0, 0, 8.4))):
        o = sh(rr(w, h, (.2, 1.2, .5, .2)[t], 5, -h / 2)); strip(m, sh(rr(w + .8, h + .8, (.3, 1.5, .8, .3)[t], 5, -h / 2 - .4)), ins(o, .02), .35, (0, 0, 0), bevel=.12, closed=True, **(OAK, PINK, GOLD, GOLD)[t]); up(m, o, .08, (0, 0, 0), bevel=0, **(SKYB, BLUSH, dict(col="FFB48A", hi="8C7BE0", lo="FFE0A0"), DEEP)[t])
        if t == 0: land(m, o, lambda x: -.6 + .3 * math.sin(x * 1.5), -.08, .05, col="grass_hi", hi="grass_hi", lo="grass"); m.ball((.42, .05, .42), (1.2, -.1, .9), sub=2, **BUT); kitty(m, (-.4, -.16, -1.3), .62, K("FFC08A"))
        elif t == 1: m.ball((1.15, .1, 1.0), (0, -.12, -.15), sub=3, **CREAM); [ear(m, (q * .72, -.12, .5), .8, .85, .16, (0, q * .3, 0), inner="blossom", **CREAM) for q in (-1, 1)]; face(m, -.24, 0, .75); block(m, heart(.3), .06, (1.1, -.08, 1.5), FRONT, bevel=.02, **ROSE); ears2(m, 3.6, h / 2 + .25, -.17, 1.2, PINK, spread=.33, d=.35)
        elif t == 2: m.ball((.7, .05, .7), (0, -.08, -.1), sub=2, **BUT); land(m, o, lambda x: -.35 + .12 * math.sin(x * 3), -.1, .05, col="4FA3E0", hi="7FC8F2", lo="2F6FC0"); [m.box((1.0 - .25 * i, .04, .07), (0, -.17, -.62 - .28 * i), bevel=0, **BUT) for i in range(3)]; fish(m, (-1.2, -.2, .5), .32, CORAL)
        else: m.ball((1.05, .1, .95), (0, -.12, -.2), sub=3, **K("C9A2F5")); [ear(m, (q * .66, -.12, .45), .75, .8, .16, (0, q * .3, 0), inner="blossom", **K("C9A2F5")) for q in (-1, 1)]; face(m, -.24, -.05, .7); crown(m, (0, -.2, .75), .45); lay(m, [(0, 0)] * 0 or rr(.1, .1, .02), .01, (0, 0, 0), bevel=0, **DEEP); up(m, [(1.3, -2.0), (.9, -1.1), (-.9, -1.1), (-1.3, -2.0)], .12, (0, -.08, 0), bevel=.03, **REDK); crown(m, (0, -.17, h / 2 + .3), .55)
    return note(m, Wall=1)
# ================================================================ bathroom
def shower(t):
    m = M_("Shower", t); w = 5.6; T = (SKYB, BLUSH, WHITE, VIOL)[t]; G = (WHITE, PINK, LILA, DEEP)[t]; k = (SIL, ROSE, GOLD, GOLD)[t]; q = w / 2
    lay(m, rr(w, w, .5, 4, -q), .35, (0, 0, 0), bevel=.1, **G); rim(m, rr(w, w, .5, 4, -q), .4, .3, (0, 0, .3), (0, 0, 0), bevel=.1, **G); m.lathe([(.42, 0), (.38, .05), (0, .05)], (0, 0, .35), n=14, **k); n = 5; s = (w - .3) / n
    m.box((w - .1, .3, 8.6), (0, q - .2, .4), bevel=.05, **G); m.box((.3, w - .1, 8.6), (-q + .2, 0, .4), bevel=.05, **G)
    for i in range(n):
        for j in range(8): c1 = T if (i + j) % 2 else WHITE if t else CREAM; x = -q + .3 + s * (i + .5) * .985; m.box((s * .94, .08, .98), (x, q - .38, .55 + 1.04 * j), bevel=.03, **c1); m.box((.08, s * .94, .98), (-q + .38, -x, .55 + 1.04 * j), bevel=.03, **(T if (i + j + 1) % 2 else WHITE if t else CREAM))
    m.box((w + .1, .55, .4), (0, q - .2, 8.9), bevel=.1, **k); m.box((.55, w + .1, .4), (-q + .2, 0, 8.9), bevel=.1, **k)
    m.tube([(0, q - .4, 3.6), (0, q - .6, 3.9), (0, q - .6, 8.0), (0, q - 1.0, 8.5), (0, .5, 8.5), (0, .2, 8.2)], .13, 8, **k)
    if t == 1: m.ball((1.0, .9, .4), (0, .1, 8.0), sub=2, **PINK); [m.ball((.3, .28, .2), (.62 * math.sin(a), .1 - .62 * math.cos(a) * .9, 7.75), sub=1, **BLUSH) for a in (-1.2, -.4, .4, 1.2)]
    else: m.lathe([(1.0, 0), (1.05, .12), (.5, .35), (.2, .6)], (0, .1, 7.65), n=20, **k)
    [m.cyl(.32, .3, (x, q - .4, 3.6), FRONT, n=12, bevel=.06, **kk) for x, kk in ((-.7, CORAL), (.7, BLUE))]; m.box((1.7, .8, .16), (1.7, q - .8, 4.6), bevel=.05, **k); m.lathe([(.22, 0), (.24, .7), (.1, .85), (.1, 1.0)], (1.3, q - .8, 4.76), n=10, **MINTK); m.lathe([(.24, 0), (.26, .55), (.14, .7), (.12, .85)], (1.85, q - .8, 4.76), n=10, **ROSE); m.ball((.24, .2, .22), (2.3, q - .8, 4.95), sub=1, **BUT)
    if t < 2:      # a curtain, drawn aside
        m.tube([(-q + .2, -q + .3, 8.2), (q - .2, -q + .3, 8.2)], .1, 7, **k); m.tube([(q - .2, -q + .3, 8.2), (q - .2, q - .3, 8.2)], .1, 7, **k); m.tube([(q - .2, -q + .3, .5), (q - .2, -q + .3, 8.9)], .16, 8, **k); C = (WHITE, PINK)[t]
        [m.tube([(q - .25, q - .6 - .42 * i, 8.1), (q - .2, q - .6 - .4 * i, 4.5), (q - .25, q - .6 - .42 * i, .7)], [.2, .24, .28], 7, **(C if i % 2 else (BLUE, BLUSH)[t])) for i in range(6)]
    else:
        m.tube([(q - .15, -q + .15, .4), (q - .15, -q + .15, 8.8)], .17, 8, **k); m.tube([(q - .15, -q + .15, 8.75), (q - .15, q - .2, 8.75)], .15, 8, **k); m.on("Water", transparency=.75, ao=False); m.box((.1, w - .6, 8.2), (q - .15, 0, .6), bevel=0, **GLASS); m.on("Main")
        crown(m, (0, q - .2, 9.25), .7) if t == 3 else up(m, shellout(2.6, 1.3, 6), .3, (0, q, 9.25), bevel=.08, **GOLD)
    if t == 1: ears2(m, w, 9.2, q - .2, 1.5, PINK, spread=.33, d=.5)
    spot(m, "Rain", (0, .1, 7.6)); return m
def hottub():
    m = N("HotTub"); m.lathe([(4.0, 0), (4.1, .2), (4.1, 2.9), (4.35, 3.0), (4.35, 3.4), (3.5, 3.4), (3.4, 3.2), (3.3, 1.2), (0, 1.0)], n=26, **OAKL); [m.box((.12, .12, 2.8), (4.12 * math.cos(a), 4.12 * math.sin(a), .15), (0, 0, a), bevel=0, **NUT) for a in np.linspace(0, 2 * PI, 25)[:-1]]; [ring(m, 4.16, .12, (0, 0, z), n=30, k=GOLD) for z in (.6, 2.5)]
    m.lathe([(3.45, 1.3), (3.45, 1.9), (2.3, 1.9), (2.2, 1.2)], n=26, **WHITE); m.on("Water", transparency=.25, ao=False); m.lathe([(3.42, 0), (0, .02)], (0, 0, 2.95), n=26, **WAT); m.on("Main"); rubber = (2.2, 1.6, 3.0); m.ball((.45, .36, .3), rubber, sub=2, **BUT); m.ball(.27, (2.0, 1.6, 3.42), sub=2, **BUT); m.ball((.14, .1, .06), (1.74, 1.6, 3.4), sub=1, **CORAL)
    m.box((2.4, 1.3, .9), (0, -4.7, 0), bevel=.14, **OAK); m.box((2.4, .8, 1.8), (0, -4.35, 0), bevel=.14, **OAK); soft(m, (1.5, 1.0, .4), (-3.0, 2.8, 3.35), (0, 0, .7), e=.4, **PINK); return m
def towelrack():
    m = N("TowelRack"); [m.tube([(q * 1.9, 0, .2), (q * 1.9, 0, 5.2)], .16, 8, **GOLD) or m.box((.4, 1.9, .3), (q * 1.9, 0, 0), bevel=.1, **GOLD) or m.ball(.26, (q * 1.9, 0, 5.35), sub=1, **GOLD) for q in (-1, 1)]; [m.tube([(-1.9, 0, z), (1.9, 0, z)], .12, 7, **GOLD) for z in (2.3, 4.8)]
    for x, w, k, z in ((-.75, 1.5, PINK, 4.8), (.95, 1.1, SKYB, 4.8), (.1, 2.4, CREAM, 2.3)): [m.box((w, .16, 1.9), (x, q * .19, z - 1.85), bevel=.06, **k) for q in (-1, 1)]; m.box((w, .56, .2), (x, 0, z + .04), bevel=.08, **k); m.box((w + .01, .18, .22), (x, -.2, z - 1.5), bevel=.04, **WHITE)
    return m
def laundry(): m = N("LaundryBasket"); m.lathe([(1.3, 0), (1.35, .1), (1.6, 2.7), (1.75, 2.8), (1.75, 3.0), (1.45, 3.0), (1.35, 2.2), (0, 2.2)], n=18, **K("F0D3A8")); [m.tube([(1.36 * math.cos(a), 1.36 * math.sin(a), .2), (1.62 * math.cos(a), 1.62 * math.sin(a), 2.7)], .07, 4, **OAKL) for a in np.linspace(0, 2 * PI, 19)[:-1]]; [soft(m, s_, p, r_, e=.7, nu=10, nv=6, **k) for s_, p, r_, k in (((1.7, 1.4, .8), (-.4, .2, 2.3), (.2, .1, .3), PINK), ((1.4, 1.3, .8), (.55, -.3, 2.4), (-.2, .2, 0), BLUE), ((1.1, 1.0, .7), (.2, .6, 2.6), (.1, -.3, .5), BUT))]; m.box((.7, .3, 1.2), (-1.0, -1.15, 1.9), (.35, 0, .4), bevel=.12, **WHITE); return m
def plantshelf():
    m = N("PlantLadder"); [m.tube([(q * 1.9, -1.2, 0), (q * 1.6, .9, 7.2)], .17, 7, **OAK) for q in (-1, 1)]
    for i, (z, y, w, d) in enumerate(((1.4, -.4, 3.9, 1.9), (3.6, .1, 3.7, 1.6), (5.8, .5, 3.5, 1.3))): m.box((w, d, .25), (0, y, z), bevel=.08, **OAKL); [pot(m, .48, .75, (x, y, z + .25), k=k, n=12) or [leafup(m, (x, y, z + .95), a * 1.26 + x, .8, .5, droop=.5, up_=1.2) for a in range(5)] for x, k in ((-.95, (PINK, BLUE, BUT)[i]), (.85, (MINTK, CORAL, LILA)[i]))]
    return m
# ================================================================ living room
def loveseat(t): return sofa(t, 8.8, "Loveseat")
import home_a
sofa = home_a.sofa
def chair(t):
    m = M_("DiningChair", t); z = 2.3
    if t == 0: legs(m, 0, 1.8, 1.8, z, .22); m.box((2.5, 2.4, .35), (0, 0, z - .1), bevel=.1, **OAKL); soft(m, (2.2, 2.1, .45), (0, -.05, z + .2), e=.5, **ROSE); [m.tube([(q * 1.0, 1.0, z), (q * 1.05, 1.25, 5.6)], .17, 7, **OAK) for q in (-1, 1)]; [m.box((2.0, .22, .6), (0, 1.16 + .04 * i, 3.5 + 1.2 * i), (-.06, 0, 0), bevel=.08, **OAKL) for i in range(2)]
    elif t == 1: legs(m, 1, 1.7, 1.6, z, .2); soft(m, (2.6, 2.5, .9), (0, 0, z - .25), e=.5, **PINK); up(m, rr(2.6, 3.0, 1.1, 5), .5, (0, 1.3, z + .2), bevel=.18, **PINK); ears2(m, 2.6, 5.3, 1.05, .95, PINK, spread=.32, d=.45); face(m, .78, 4.2, .55)
    elif t == 2: legs(m, 2, 1.7, 1.7, z, .2); lay(m, flowerout(1.35, 8, .08), .3, (0, 0, z - .1), bevel=.1, **GOLD); soft(m, (2.3, 2.2, .6), (0, 0, z + .1), e=.7, **LILA); up(m, shellout(2.8, 3.4, 6), .35, (0, 1.3, z), bevel=.1, **LILA); [m.tube([(math.cos(a) * .3, .93, z + .6), (math.cos(a) * 1.1, .93, z + .9 + 1.9 * math.sin(a))], .06, 5, **GOLD) for a in np.linspace(.4, PI - .4, 5)]
    else: legs(m, 3, 1.7, 1.7, z, .24); m.box((2.7, 2.6, .4), (0, 0, z - .1), bevel=.1, **GOLD); soft(m, (2.4, 2.3, .6), (0, -.05, z + .25), e=.4, **K("8A4FC8")); up(m, archout(2.6, 4.2, 9, .7), .4, (0, 1.3, z + .2), bevel=.1, **GOLD); up(m, archout(2.0, 3.4, 9, .7), .12, (0, .92, z + .5), bevel=.04, **K("8A4FC8")); crown(m, (0, 1.1, 6.6), .4)
    return top(m, (2.92, 2.92, 2.96, 3.1)[t], .9, .8, 0, -.15)
def xmastree():
    m = N("CozyFir"); m.cyl(1.0, 1.0, (0, 0, 0), n=14, r2=1.25, **REDK); m.cyl(.45, 1.4, (0, 0, .6), n=8, col="bark", hi="bark_hi", lo="bark_lo"); PN = dict(col="pine", hi="pine_hi", lo="2A7A66")
    for i, (r, z, h) in enumerate(((3.0, 1.7, 3.0), (2.45, 3.6, 2.7), (1.85, 5.4, 2.4), (1.2, 7.1, 2.1))): m.lathe([(r * .55, .25), (r, 0), (r * .98, .16), (r * .5, h * .55), (0, h)], (0, 0, z), n=14, **PN)
    r_ = random.Random(3); C = (REDK, BUT, BLUE, PINK, LILA)
    for i, (r, z) in enumerate(((3.0, 1.8), (2.45, 3.7), (1.85, 5.5), (1.2, 7.2))): n = 9 - i; [m.ball(.27, (r * math.cos(a), r * math.sin(a), z), sub=1, **C[(j + i) % 5]) for j, a in enumerate(np.linspace(i * .3, 2 * PI + i * .3, n + 1)[:-1])]
    glow(m); up(m, star5(.75), .3, (0, .15, 9.5), bevel=.08, col="FFE27A", hi="FFF3B8", lo="FFC94A"); [m.ball(.12, (r * .78 * math.cos(a), r * .78 * math.sin(a), z), sub=1, col="FFF3C4", hi="FFFFFF", lo="FFE08A") for r, z in ((3.0, 2.55), (2.45, 4.3), (1.85, 6.0), (1.2, 7.6)) for a in np.linspace(.2, 2 * PI + .2, 8)[:-1]]; m.on("Main")
    def gift(x, y, s, k, k2): m.box((s, s, s * .9), (x, y, 0), bevel=.08, **k); m.box((s + .04, .24, s * .92), (x, y, 0), bevel=.03, **k2); m.box((.24, s + .04, s * .92), (x, y, 0), bevel=.03, **k2); [m.ball((.3, .16, .2), (x + q * .26, y, s * .9 + .16), (0, q * -.4, 0), sub=1, **k2) for q in (-1, 1)]
    gift(-2.0, -1.9, 1.4, PINK, WHITE); gift(1.8, -2.1, 1.2, BLUE, BUT); gift(.1, -2.8, 1.0, BUT, ROSE); return m
def jukebox():
    m = N("Jukebox"); o = archline(4.4, 0, 5.4, 9); up(m, o, 2.6, (0, 1.3, .3), bevel=.2, **REDK); m.box((4.7, 3.0, .5), (0, 0, 0), bevel=.14, **INK); glow(m); rim(m, sh(ins(o, .3)), .34, .14, (0, -1.28, .3), bevel=.05, col="FFC46B", hi="FF9CCB", lo="8FE6F0"); m.on("Main"); up(m, archline(3.0, 0, 1.0, 8), .1, (0, -1.28, 4.0), bevel=0, **INK); up(m, oval(1.05, 1.05, 22), .06, (0, -1.38, 5.05), bevel=.02, **DARK); up(m, oval(.38, .38, 14), .05, (0, -1.43, 5.05), bevel=0, **PINK)
    m.box((3.2, .5, .5), (0, -1.45, 3.35), bevel=.08, **GOLD); [m.box((.3, .1, .22), (-1.2 + .4 * i, -1.74, 3.5), bevel=.03, **k) for i, k in enumerate((CORAL, BUT, MINTK, BLUE, LILA, PINK, CREAM))]; [m.box((.16, .16, 2.2), (-1.2 + .4 * i, -1.36, .9), bevel=.05, **GOLD) for i in range(7)]; ears2(m, 3.4, 7.3, 0, 1.2, REDK, spread=.33, d=.6); return m
def telescope():
    m = N("Telescope"); [m.tube([(1.5 * math.cos(a), 1.5 * math.sin(a), 0), (.12 * math.cos(a), .12 * math.sin(a), 4.2)], [.13, .16], 7, **OAK) for a in (.5, 2.6, 4.71)]; m.cyl(.35, .5, (0, 0, 4.0), n=12, **GOLD)
    with moved(m, mat((0, 0, 4.9), (-.55, 0, 0))): m.cyl(.62, 3.0, (0, .6, 0), FRONT, n=16, bevel=.08, **BLUE); m.cyl(.45, 1.6, (0, 2.0, 0), FRONT, n=14, bevel=.06, **CREAM); [m.cyl(r, .3, (0, y, 0), FRONT, n=16, bevel=.06, **GOLD) for r, y in ((.74, -2.2), (.7, .7), (.36, 2.2))]; m.cyl(.6, .05, (0, -2.47, 0), FRONT, n=16, bevel=0, **GLASS); block(m, star5(.28), .06, (.62, -.8, 0), (PI / 2, 0, PI / 2), bevel=.02, **BUT)
    return m
def easel():
    m = N("Easel"); [m.tube([(q * 1.7, -.6, 0), (q * .5, .3, 6.6)], .14, 7, **OAK) for q in (-1, 1)]; m.tube([(0, 1.7, 0), (0, .35, 6.0)], .14, 7, **OAK); m.box((3.8, .6, .25), (0, -.45, 2.3), bevel=.08, **OAKL)
    with moved(m, mat((0, -.35, 2.55), (-.13, 0, 0))): m.box((3.6, .22, 3.2), (0, 0, 0), bevel=.05, **WHITE); m.ball((.95, .05, .8), (0, -.12, 1.5), sub=2, **K("FFC08A")); [ear(m, (q * .6, -.12, 2.0), .65, .7, .12, (0, q * .3, 0), inner="blossom", **K("FFC08A")) for q in (-1, 1)]; face(m, -.18, 1.6, .55); [m.ball((.3, .05, .22), (x, -.12, z), sub=1, **k) for x, z, k in ((-1.4, 2.7, BLUE), (1.4, 2.6, PINK), (-1.4, .5, MINTK), (1.35, .5, BUT))]
    lay(m, [(a * .8 + 1.1, b * .55 - .9) for a, b in oval(1, 1, 14)], .1, (0, 0, 2.55), bevel=.03, **OAKL); [m.ball((.13, .13, .07), (1.1 + .5 * math.cos(a), -.9 + .32 * math.sin(a), 2.68), sub=1, **k) for a, k in ((0, REDK), (1.2, BUT), (2.4, MINTK), (3.6, BLUE), (4.8, LILA))]; return m
def trampoline():
    m = N("Trampoline"); [m.tube([(3.4 * math.cos(a), 3.4 * math.sin(a), 0), (3.4 * math.cos(a), 3.4 * math.sin(a), 1.5)], .17, 7, **GREY) for a in np.linspace(.3, 2 * PI + .3, 9)[:-1]]; n = 16
    for i in range(n):
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n; m.slab([(3.8 * math.cos(a0), 3.8 * math.sin(a0)), (3.8 * math.cos(a1), 3.8 * math.sin(a1)), (2.95 * math.cos(a1), 2.95 * math.sin(a1)), (2.95 * math.cos(a0), 2.95 * math.sin(a0))], .34, (0, 0, 1.4), bevel=.08, **(PINK if i % 2 else CREAM))
    m.lathe([(2.98, 0), (0, .02)], (0, 0, 1.6), n=26, **K("4E63A8")); m.paw(1.6, (0, -.1, 1.62), h=.03, **PINK); return m
def ballpit():
    m = N("BallPit"); m.lathe([(3.9, 0), (4.0, .3), (4.0, 1.7), (3.8, 2.0), (3.4, 2.0), (3.2, 1.7), (3.2, .6), (0, .5)], n=26, **PINK); [ear(m, (q * 2.0, 3.0, 1.9), 1.7, 1.7, .7, (0, q * .2, -q * .3), inner="blossom", **PINK) for q in (-1, 1)]; pawp(m, .7, (0, -3.96, 1.0), h=.14, **CREAM); r_ = random.Random(2); C = (REDK, BUT, MINTK, BLUE, LILA, CORAL, CREAM)
    for i in range(110): q = 2.95 * math.sqrt((i + .5) / 110); a = i * 2.39996; m.ball(.4, (q * math.cos(a), q * math.sin(a), 1.35 + r_.uniform(-.1, .2) + .25 * (1 - q / 3)), sub=1, **C[(i * 3 + i // 7) % 7])
    return m
def eggchair():
    m = N("EggChair"); m.lathe([(2.4, 0), (2.45, .15), (2.2, .3), (0, .3)], (0, .4, 0), n=22, **CREAM); m.tube([(0, 2.4, .2), (0, 3.0, 3.0), (0, 3.0, 7.0), (0, 2.2, 8.8), (0, .9, 9.3), (0, .1, 8.9)], .2, 9, **CREAM); m.tube([(0, .1, 8.9), (0, .1, 7.8)], .08, 5, **GOLD)
    R = []      # the shell: ribs of a basket, open at the front
    for a in np.linspace(.62, 2 * PI - .62, 17): x, y = math.sin(a), -math.cos(a); m.tube([(x * r, .1 + y * r, z) for r, z in ((.15, 7.9), (1.3, 7.5), (2.05, 6.4), (2.35, 5.0), (2.2, 3.4), (1.5, 2.2), (.2, 1.8))], .1, 5, **OAKL)
    for r, z in ((1.75, 6.95), (2.3, 5.6), (2.35, 4.4), (1.95, 2.8)): m.tube([(math.sin(a) * r, .1 - math.cos(a) * r, z) for a in np.linspace(.62, 2 * PI - .62, 19)], .1, 5, **OAKL)
    m.tube([(math.sin(q) * r, .1 - math.cos(q) * r, z) for q, r, z in [(.62, r, z) for r, z in ((.15, 7.9), (1.3, 7.5), (2.05, 6.4), (2.35, 5.0), (2.2, 3.4), (1.5, 2.2))] + [(-.62, r, z) for r, z in ((1.5, 2.2), (2.2, 3.4), (2.35, 5.0), (2.05, 6.4), (1.3, 7.5), (.15, 7.9))]], .17, 7, **OAKL)
    soft(m, (3.6, 3.2, 1.0), (0, 0, 2.3), e=.7, **PINK); soft(m, (3.2, .9, 2.6), (0, 1.55, 3.0), (-.15, 0, 0), e=.7, **PINK); pillow(m, 1.5, (.7, .9, 3.3), (-.3, 0, .3), CREAM, 1); return top(m, 3.3, 1.2, .8, 0, -.4)
def hammock():
    m = N("Hammock"); [m.tube([(q * 5.0, -1.3, 0), (q * 4.4, 0, 1.0), (q * 5.2, 0, 5.2)], [.24, .3, .22], 8, **OAK) or m.tube([(q * 5.0, 1.3, 0), (q * 4.4, 0, 1.0)], [.24, .3], 8, **OAK) for q in (-1, 1)]; m.tube([(-4.4, 0, 1.0), (4.4, 0, 1.0)], .24, 8, **OAK); n = 14; C = (CORAL, CREAM, BUT, CREAM)
    Z = lambda x: 2.3 + 2.0 * (x / 3.7) ** 2
    for i in range(n):
        x0, x1 = -3.7 + 7.4 * i / n, -3.7 + 7.4 * (i + 1) / n; a = math.atan2(Z(x1) - Z(x0), x1 - x0)
        for j in range(5): y = (-1.5, -.8, 0, .8, 1.5)[j]; m.box((math.hypot(x1 - x0, Z(x1) - Z(x0)) + .05, .86, .16), ((x0 + x1) / 2, y, (Z(x0) + Z(x1)) / 2 + .22 * (y / 1.5) ** 2), (-.18 * y / 1.5 * -1, -a, 0), bevel=0, **C[(i // 1) % 4])
    [m.tube([(q * 3.7, y, Z(3.7) + .15), (q * 5.1, 0, 5.0)], .06, 4, **CREAM) for q in (-1, 1) for y in (-1.6, -.8, 0, .8, 1.6)]; [m.tube([(q * 3.7, -1.9, Z(3.7) + .2), (q * 3.7, 1.9, Z(3.7) + .2)], .13, 6, **OAKL) for q in (-1, 1)]; soft(m, (1.2, 2.4, .7), (2.6, 0, 3.25), (0, -.5, 0), e=.6, **WHITE); return top(m, 2.55, 1.6, 1.2)
def claw():
    m = N("ClawMachine"); m.box((4.6, 4.2, 3.2), (0, 0, 0), bevel=.2, **PINK); m.box((4.8, 4.4, .3), (0, 0, 3.1), bevel=.1, **GOLD); [m.box((.35, .35, 4.6), (a * 2.1, b * 1.9, 3.3), bevel=.08, **PINK) for a in (-1, 1) for b in (-1, 1)]; m.box((4.8, 4.4, 1.3), (0, 0, 7.8), bevel=.22, **PINK); ears2(m, 4.2, 9.0, 0, 1.5, PINK, spread=.34, d=.8); face(m, -2.24, 8.5, .8)
    C = (K("FFC08A"), LILA, CREAM, MINTK, BLUE, BUT); [kitty(m, (x, y, 3.3 + z), .42, C[i % 6], a) for i, (x, y, z, a) in enumerate(((-1.3, -1.0, 0, .3), (-.1, -1.1, 0, -.2), (-1.4, .4, 0, .5), (0, .3, .1, 0), (1.2, .7, 0, -.4), (-.6, 1.2, 0, .1)))]; m.tube([(0, 0, 7.8), (0, 0, 6.4)], .08, 5, **INK); m.cyl(.3, .3, (0, 0, 6.2), n=10, bevel=.06, **GOLD); [m.tube([(.2 * math.cos(a), .2 * math.sin(a), 6.25), (.6 * math.cos(a), .6 * math.sin(a), 5.9), (.35 * math.cos(a), .35 * math.sin(a), 5.4)], .07, 5, **GOLD) for a in (.5, 2.6, 4.7)]
    m.box((3.0, 1.0, .3), (-.4, -2.35, 2.6), bevel=.1, **ROSE); m.tube([(-1.2, -2.4, 2.8), (-1.2, -2.4, 3.3)], .08, 5, **INK); m.ball(.2, (-1.2, -2.4, 3.4), sub=1, **REDK); m.cyl(.2, .14, (0, -2.4, 2.9), n=10, bevel=.04, **BUT); up(m, rr(1.5, 1.4, .3), .1, (1.0, -2.08, .5), bevel=.03, **INK); m.on("Water", transparency=.8, ao=False); m.box((4.1, 3.7, 4.4), (0, 0, 3.4), bevel=0, **GLASS); return m.on("Main")
def popcorn():
    m = N("PopcornCart"); m.box((4.2, 2.6, 2.4), (0, 0, 1.0), bevel=.16, **REDK); [m.cyl(.95, .24, (q * 1.3, -1.35, .95), FRONT, n=18, bevel=.06, **GOLD) or m.cyl(.62, .28, (q * 1.3, -1.35, .95), FRONT, n=14, bevel=.04, **CREAM) for q in (-1, 1)]; [m.tube([(q * 1.3, 1.0, 0), (q * 1.3, 1.0, 1.2)], .18, 7, **GOLD) for q in (-1, 1)]; [m.box((.24, .24, 3.2), (a * 1.85, b * 1.05, 3.4), bevel=.05, **GOLD) for a in (-1, 1) for b in (-1, 1)]; m.box((4.3, 2.7, .25), (0, 0, 3.35), bevel=.08, **GOLD)
    n = 9; w = 4.8 / n
    for i in range(n): m.box((w, 3.2, .4), (-2.4 + w * (i + .5), 0, 6.5), bevel=.06, **(REDK if i % 2 else CREAM))
    scall(m, -2.4, 2.4, 6.6, -1.55, REDK, CREAM, .27); m.box((2.6, 1.4, .8), (0, 0, 6.8), bevel=.2, **REDK); r_ = random.Random(1); PC = K("FFF3C9")
    [m.ball(r_.uniform(.2, .3), (r_.uniform(-1.6, 1.6), r_.uniform(-.8, .8), 3.7 + r_.uniform(0, .9)), sub=1, **(PC if i % 4 else K("FFDE8A"))) for i in range(70)]; m.lathe([(.4, 0), (.6, .7), (.5, .7), (0, .5)], (0, 0, 5.4), n=12, **GOLD); m.on("Water", transparency=.8, ao=False); m.box((3.6, 2.0, 3.0), (0, 0, 3.5), bevel=0, **GLASS); return m.on("Main")
def vending():
    m = N("SnackMachine"); m.box((4.6, 3.4, 8.6), (0, 0, .2), bevel=.24, **BLUE); m.box((4.2, 3.0, .3), (0, 0, 0), bevel=0, **INK); up(m, rr(2.9, 5.6, .2), .06, (-.55, -1.7, 2.6), bevel=0, **DARK); rim(m, sh(rr(3.2, 5.9, .3), -.55), .24, .2, (0, -1.68, 2.45), bevel=.06, **WHITE); C = (ROSE, BUT, MINTK, CORAL, LILA, AQUA)
    for j in range(4): m.box((2.8, .35, .1), (-.55, -1.85, 2.75 + 1.35 * j), bevel=0, **GREY); [(m.lathe([(.22, 0), (.25, .1), (.25, .75), (.1, .95)], (-1.6 + .7 * i, -1.86, 2.85 + 1.35 * j), n=9, **C[(i + j * 2) % 6]) if (j % 2) else m.box((.5, .25, .8), (-1.6 + .7 * i, -1.86, 2.85 + 1.35 * j), bevel=.06, **C[(i * 2 + j) % 6])) for i in range(4)]
    glo(m, up, m, rr(.8, 1.0, .1), .05, (1.6, -1.7, 6.4), bevel=0, col="FFE9AE", hi="FFF5CF", lo="FFD28C"); [m.ball(.12, (1.4 + .4 * (i % 2), -1.75, 5.9 - .4 * (i // 2)), sub=1, **CREAM) for i in range(6)]; up(m, rr(2.6, .9, .2), .08, (-.55, -1.7, .9), bevel=.02, **INK); ears2(m, 4.0, 8.7, 0, 1.4, BLUE, spread=.34, d=.8); return m
def chest():
    m = N("TreasureChest"); m.box((4.6, 3.0, 2.2), (0, 0, 0), bevel=.14, **OAK); [m.box((.5, 3.14, 2.3), (x, 0, 0), bevel=.06, **GOLD) for x in (-1.9, 1.9)]; r_ = random.Random(6); [m.cyl(.32, .1, (r_.uniform(-1.9, 1.9), r_.uniform(-1.1, 1.0), 2.05 + r_.uniform(0, .45)), (r_.uniform(-.7, .7), r_.uniform(-.7, .7), 0), n=10, bevel=.03, **GOLD) for _ in range(46)]; [m.ball(.26, (x, y, 2.6), sub=0, smooth=False, **k) for x, y, k in ((-.9, -.5, REDK), (.8, -.6, AQUA), (.1, .3, LILA))]
    with moved(m, mat((0, 1.45, 2.2), (-.95, 0, 0))): prof(m, [(0, 0)] + [(-1.5 - 1.5 * math.cos(a), 1.15 * math.sin(a)) for a in np.linspace(PI - .02, .02, 9)][::-1][::-1] if 0 else [(-3.0, 0), (0, 0)] + [(-1.5 + 1.5 * math.cos(a), 1.15 * math.sin(a)) for a in np.linspace(.12, PI - .12, 8)], -2.3, 2.3, **OAKL); [prof(m, [(-3.08, 0), (.08, 0)] + [(-1.5 + 1.58 * math.cos(a), 1.23 * math.sin(a)) for a in np.linspace(.12, PI - .12, 8)], x - .25, x + .25, **GOLD) for x in (-1.9, 1.9)]
    m.box((.9, .3, .9), (0, -1.5, 1.2), bevel=.1, **GOLD); pawp(m, .26, (0, -1.66, 1.65), h=.06, **NUT); return m
def drums():
    m = N("DrumKit"); m.cyl(1.7, 1.7, (0, .5, 1.75), FRONT, n=24, bevel=.08, **CORAL); m.cyl(1.55, .06, (0, -1.2, 1.75), FRONT, n=22, bevel=0, **CREAM); pawp(m, .85, (0, -1.27, 1.75), h=.05, **PINK); [ring(m, 1.72, .12, (0, y, 1.75), (PI / 2, 0, 0), k=GOLD) for y in (-1.15, .45)]
    for x, y, z, r, h in ((-2.4, .6, 2.4, 1.0, .9), (2.3, .8, 1.0, 1.15, 1.9), (-.8, .2, 3.6, .8, .8), (.9, .2, 3.6, .8, .8)): m.cyl(r, h, (x, y, z), n=18, bevel=.05, **CORAL); m.cyl(r * .93, .05, (x, y, z + h), n=18, bevel=0, **CREAM); [ring(m, r, .08, (x, y, z + e), n=18, k=GOLD, seg=5) for e in (.08, h - .06)]
    [m.tube([(-2.4 + .8 * math.cos(a), .6 + .8 * math.sin(a), 0), (-2.4, .6, 1.2), (-2.4, .6, 2.4)], .08, 5, **GREY) for a in (0, 2.1, 4.2)]
    for x, y in ((-2.7, 2.1), (2.8, 2.2)): m.tube([(x, y, 0), (x, y, 5.6)], .09, 6, **GREY); [m.tube([(x + .9 * math.cos(a), y + .9 * math.sin(a), 0), (x, y, 1.0)], .08, 5, **GREY) for a in (.3, 2.4, 4.5)]; m.lathe([(1.35, 0), (.3, .16), (.2, .3), (0, .32)], (x, y, 5.6), (.12, 0, 0), n=20, **GOLD)
    m.cyl(1.0, .5, (0, 2.9, 2.0), n=16, bevel=.14, **INK); m.tube([(0, 2.9, 0), (0, 2.9, 2.1)], .16, 7, **GREY); return m
def guitar():
    m = N("Guitar"); [m.tube([(q * .9, -.9, 0), (q * .5, .1, 1.3), (q * .3, .7, 3.2)], .11, 6, **INK) for q in (-1, 1)]; m.tube([(0, 1.5, 0), (0, .6, 3.0)], .11, 6, **INK)
    with moved(m, mat((0, -.1, .7), (-.16, 0, 0))): o = [(1.45 * math.cos(a) * (1 - .22 * max(0, math.sin(a)) - .28 * math.exp(-((a - (.55 if math.cos(a) > 0 else PI - .55)) / .35) ** 2)), 1.75 + 1.75 * math.sin(a)) for a in np.linspace(0, 2 * PI, 41)[:-1]]; up(m, o, .75, (0, .37, 0), bevel=.12, **K("F0A860")); rim(m, ins(o, .02), .12, .05, (0, -.38, 0), bevel=.02, **CREAM); up(m, oval(.42, .42, 18, 2.0), .03, (0, -.37, 0), bevel=0, **INK); m.box((.9, .12, .22), (0, -.42, .95), bevel=.03, **NUT); m.box((.42, .3, 4.2), (0, -.35, 2.3), bevel=.05, **NUT); m.box((.7, .26, 1.1), (0, -.3, 6.4), bevel=.08, **OAKL); [m.ball(.12, (q * .45, -.3, 6.7 + .3 * i), sub=1, **GOLD) for q in (-1, 1) for i in range(3)]; [m.tube([(-.12 + .08 * i, -.52, 1.1), (-.12 + .08 * i, -.52, 6.5)], .015, 3, **WHITE) for i in range(4)]; pawp(m, .3, (.85, -.4, .75), h=.04, **PINK)
    return m
def balloons():
    m = N("Balloons"); m.box((1.0, 1.0, .9), (0, 0, 0), bevel=.1, **PINK); m.box((1.04, .22, .92), (0, 0, 0), bevel=.02, **WHITE); r_ = random.Random(8)
    for i, (x, y, z, k) in enumerate(((-1.1, .1, 7.0, PINK), (1.0, .3, 7.4, BLUE), (0, -.5, 8.4, BUT), (-.5, .9, 6.0, MINTK), (1.2, -.7, 5.9, LILA), (-1.4, -.8, 5.4, CORAL))): m.lathe([(.12, -1.2), (.08, -1.08), (.5, -.75), (.82, -.1), (.8, .4), (.5, .82), (0, .98)], (x, y, z), n=14, **k); m.tube([(0, 0, .9), (x * .5, y * .5, 3.0), (x, y, z - 1.15)], .025, 3, **WHITE)
    return m
def rocket():
    m = N("ToyRocket"); m.lathe([(.9, 1.3), (1.4, 2.0), (1.55, 3.8), (1.3, 5.8), (.75, 7.4), (0, 8.4)], n=20, **WHITE); m.lathe([(1.18, 6.18), (.76, 7.44), (.2, 8.3), (0, 8.5)], n=20, **REDK); m.lathe([(.8, .9), (1.1, 1.3), (.9, 1.35)], n=16, **GREY); up(m, oval(.62, .62, 18), .2, (0, -1.35, 4.4), bevel=.05, **GOLD); up(m, oval(.44, .44, 16), .22, (0, -1.36, 4.4), bevel=0, **SKYB); face(m, -1.55, 4.42, .28)
    for a in (0, 2 * PI / 3, 4 * PI / 3):
        with moved(m, Matrix.Rotation(a + PI / 6, 4, "Z")): up(m, [(1.1, 3.0), (1.3, 1.6), (2.5, .0), (2.3, 1.6), (1.4, 3.3)][::1], .3, (0, .15, 0), bevel=.08, **REDK)
    ring(m, 1.56, .1, (0, 0, 3.2), k=REDK); return m
def dollhouse():
    m = N("DollHouse"); m.box((5.4, 2.4, .4), (0, 0, 0), bevel=.1, **ROSE); m.box((5.0, .2, 5.2), (0, .9, .4), bevel=0, **PINK); [m.box((.25, 2.0, 5.0), (x, 0, .4), bevel=.04, **PINK) for x in (-2.4, 2.4)]; m.box((.2, 1.8, 2.3), (.2, .05, .4), bevel=0, **BLUSH); [m.box((5.0, 2.0, .22), (0, 0, z), bevel=.04, **CREAM) for z in (2.7, 5.2)]; [m.box((3.9, 2.6, .3), (q * 1.35, 0, 6.35), (0, q * .62, 0), bevel=.08, **LILA) for q in (-1, 1)]; up(m, [(2.4, 0), (0, 1.75), (-2.4, 0)], .2, (0, 1.0, 5.4), bevel=0, **BLUSH)
    m.box((1.3, 1.0, .6), (-1.5, .2, .62), bevel=.1, **BLUE); m.box((1.3, .3, 1.1), (-1.5, .65, .62), bevel=.08, **BLUE); m.cyl(.5, .1, (1.3, 0, 1.3), n=12, **OAKL); m.cyl(.1, .7, (1.3, 0, .62), n=6, **OAKL); m.box((1.2, 1.5, .5), (-1.4, 0, 2.92), bevel=.08, **BUT); m.box((.9, .4, .3), (-1.4, .5, 3.4), bevel=.08, **WHITE); m.lathe([(.3, 0), (.05, .1), (.05, .9), (.35, .95), (.2, 1.4)], (.3, .2, 2.92), n=8, **CORAL); kitty(m, (1.4, -.2, 2.92), .45, K("FFC08A")); kitty(m, (0, -.1, 5.42), .4, CREAM); block(m, heart(.4), .12, (0, -.95, 6.6), FRONT, bevel=.03, **ROSE); return m
def teepee():
    m = N("CatTeepee"); n = 8; H = 7.0
    for i in range(n):
        a0, a1 = PI * 2 * (i + .5) / n - PI / 2, PI * 2 * (i + 1.5) / n - PI / 2; f = i == n - 1
        if f: continue
        A, B, C = V((2.9 * math.cos(a0), 2.9 * math.sin(a0), .1)), V((2.9 * math.cos(a1), 2.9 * math.sin(a1), .1)), V((0, 0, H)); D = (C - A) * .93 + A, (C - B) * .93 + B; bm = bmesh.new(); P1 = [bm.verts.new(p) for p in (A, B, D[1], D[0])]; bm.faces.new(P1); P2 = [bm.verts.new(p * .97) for p in (A, B, D[1], D[0])]; bm.faces.new(P2[::-1]); m.add(bm, **(CREAM if i % 2 else BLUSH))
    for i in range(n): a = PI * 2 * (i + .5) / n - PI / 2; m.tube([(2.95 * math.cos(a), 2.95 * math.sin(a), 0), (-.55 * math.cos(a), -.55 * math.sin(a), H + 1.1)], .11, 6, **OAK)
    soft(m, (4.0, 4.0, .7), (0, 0, .05), e=.7, **PINK); a = -PI / 2 + PI / n; [m.tube([(q * .1, -.35, 6.2), (q * .95, -1.9, 3.0), (q * 1.25, -2.65, .2)], [.12, .34, .4], 7, **ROSE) for q in (-1, 1)]; [block(m, star5(.32), .08, (x, y, z), (PI / 2 - .3, 0, r), bevel=.02, **BUT) for x, y, z, r in ((-1.75, -1.0, 3.0, -.95), (1.6, -1.05, 3.6, .95))]; return m
def slide():
    m = N("CatSlide"); [m.tube([(x, y, 0), (x, y, 5.0)], .2, 8, **OAK) for x in (-1.2, 1.2) for y in (1.2, 3.2)]; m.box((2.9, 2.5, .35), (0, 2.2, 4.0), bevel=.1, **OAKL); [m.tube([(x, 3.3, 0), (x, 3.3, 5.8)], .13, 6, **OAK) for x in (-.9, .9)]; [m.box((1.9, .3, .24), (0, 3.35, .7 + .8 * i), bevel=.06, **OAKL) for i in range(5)]
    P = [(1.1, 4.3), (.2, 4.1), (-1.0, 3.1), (-2.4, 1.7), (-3.5, .9), (-4.4, .65)]
    for (y0, z0), (y1, z1) in zip(P, P[1:]): a = math.atan2(z1 - z0, y0 - y1); L_ = math.hypot(y1 - y0, z1 - z0) + .08; m.box((2.0, L_, .22), (0, (y0 + y1) / 2, (z0 + z1) / 2 - .11), (-a, 0, 0), bevel=0, **PINK)
    [m.tube([(q * 1.05, y, z + .22) for y, z in P], .22, 8, **ROSE) for q in (-1, 1)]; n = 6; [m.box((3.6 / n * 1.0, 3.1, .25), (-1.8 + 3.6 / n * (i + .5), 2.2, 7.0), bevel=.05, **(PINK if i % 2 else CREAM)) for i in range(n)]; [m.tube([(x, y, 4.8), (x, y, 7.0)], .16, 7, **OAK) for x in (-1.2, 1.2) for y in (1.2, 3.2)]; ears2(m, 3.2, 7.2, 1.2, 1.2, PINK, spread=.34, d=.5); return m
def train():
    m = N("ToyTrain"); o = oval(4.0, 2.6, 40); rim(m, ins(o, -.2), .5, .1, (0, 0, 0), (0, 0, 0), bevel=0, **NUT); [ring(m, 1, .001, (0, 0, -5), n=3) for _ in ()]; [strip(m, ins(o, e), ins(o, e + .1), .2, (0, 0, .05), (0, 0, 0), bevel=0, closed=True, **SIL) for e in (-.06, .28)]
    def car(a, fn):
        p = V((3.8 * math.cos(a), 2.4 * math.sin(a), 0)); d = V((-3.8 * math.sin(a), 2.4 * math.cos(a), 0)); r = math.atan2(d.y, d.x)
        with moved(m, mat(p, (0, 0, r))): fn(); [m.cyl(.24, .16, (x, y, .42), FRONT, n=10, bevel=.03, **INK) for x in (-.5, .5) for y in (-.3, .48)]
    def loco(): m.box((1.7, .9, .3), (0, 0, .4), bevel=.06, **INK); m.cyl(.42, 1.1, (-.1, 0, 1.1), (0, PI / 2, 0), n=14, bevel=.06, **REDK); m.box((.75, .95, 1.2), (-.5, 0, .7), bevel=.08, **REDK); m.box((.95, 1.15, .18), (-.5, 0, 1.9), bevel=.06, **BUT); m.lathe([(.14, 0), (.16, .4), (.26, .6)], (.65, 0, 1.4), n=9, **GOLD); m.ball(.13, (1.05, 0, 1.1), sub=1, **BUT)
    def wag(k, kk): return lambda: (m.box((1.5, .95, .7), (0, 0, .5), bevel=.1, **k), kitty(m, (0, 0, .95), .42, kk, PI / 2))
    car(-PI / 2, loco); car(-PI / 2 - .52, wag(BLUE, K("FFC08A"))); car(-PI / 2 - 1.02, wag(MINTK, CREAM)); m.lathe([(1.5, 0), (1.55, .1), (0, .25)], (0, .2, 0), n=18, col="grass", hi="grass_hi", lo="grass_lo"); m.cyl(.14, .8, (-.4, .4, .1), n=6, **OAK); m.lathe([(.75, 0), (.3, 1.0), (0, 1.6)], (-.4, .4, .7), n=9, **GREEN); m.box((.9, .8, .8), (.6, 0, .15), bevel=.06, **CREAM); up(m, [(.6, 0), (0, .55), (-.6, 0)], 1.0, (.6, .5, .95), bevel=.05, **ROSE); return m
def discoball(): m = N("DiscoBall"); m.lathe([(1.4, 0), (1.45, .2), (.4, .5), (.2, .9), (.16, 5.0)], n=16, **GOLD); m.on("Disc", thin=True); m.ball(1.55, (0, 0, 6.3), sub=3, smooth=False, col="C9D6F5", hi="FFFFFF", lo="B29AE8"); ring(m, 1.57, .06, (0, 0, 6.3), n=28, k=GOLD, seg=5); m.on("Main"); move(m, "Disc", (0, 0, 6.3), (0, 0, 1), 40, "Spin"); m.cyl(.3, .3, (0, 0, 4.7), n=10, bevel=.06, **GOLD); return m
def arclamp(): m = N("ArcLamp"); m.lathe([(1.4, 0), (1.45, .3), (.4, .55)], (1.6, 0, 0), n=18, **WHITE); m.tube([(1.6, 0, .4), (1.7, 0, 4.0), (1.2, 0, 7.4), (-.2, 0, 9.0), (-1.6, 0, 8.8), (-2.0, 0, 8.0)], .13, 8, **GOLD); m.lathe([(1.35, 0), (1.4, .06), (1.05, .9), (.3, 1.35), (.0, 1.4)], (-2.0, 0, 6.7), n=20, **CORAL); glo(m, m.ball, .62, (-2.0, 0, 6.95), sub=2); return m
def bigplant():
    m = N("BigMonstera"); pot(m, 1.5, 2.2, k=WHITE); m.lathe([(1.5, 0), (1.56, .12), (1.5, .24)], (0, 0, 1.0), n=18, **GOLD)
    for i in range(12): leafup(m, (0, 0, 2.0), i * 2.4, 2.2 + .35 * (i % 3), 2.0, droop=.55, up_=1.3 + .5 * (i % 4))
    return m
def surf(): m = N("SurfBoards"); [m.tube([(q * 2.3, .5, 0), (q * 2.3, .5, 3.6)], .16, 7, **OAK) or m.box((.4, 2.2, .3), (q * 2.3, 0, 0), bevel=.08, **OAK) for q in (-1, 1)]; [m.tube([(-2.3, .5, z), (2.3, .5, z)], .14, 7, **OAK) for z in (.6, 3.2)]; [[up(m, sh(oval(.85, 4.0, 26, 4.1), x), .26, (0, .1, .2), (0, 0, 0) and 0 or bev, **k) if 0 else block(m, sh(oval(.85, 4.0, 26, 4.1), x), .26, (0, .25, .25), FRONT, bevel=.09, **k), up(m, rr(.18, 7.2, .08, 2, .5), .02, (x, -.01, .25), bevel=0, **k2), pawp(m, .45, (x, -.02, 5.6), h=.03, **k2)] for x, k, k2 in ((-1.2, AQUA, WHITE), (.9, CORAL, CREAM))]; return m
def mirrorball(): return discoball()
# ================================================================ bedroom
def bunk():
    m = N("BunkBed"); w, d = 6.4, 11.4; [m.box((.7, .7, 9.6), (a * (w / 2 - .35), b * (d / 2 - .35), 0), bevel=.16, **MINTK) or m.ball(.45, (a * (w / 2 - .35), b * (d / 2 - .35), 9.8), sub=2, **CREAM) for a in (-1, 1) for b in (-1, 1)]
    for z, k in ((.9, PINK), (6.0, BLUE)): m.box((w - .3, d - .5, .6), (0, 0, z), bevel=.1, **MINTK); soft(m, (w - .8, d - 1.2, 1.1), (0, 0, z + .5), e=.25, **CREAM); soft(m, (w - .6, d * .6, 1.0), (0, -d * .17, z + .8), e=.24, **k); soft(m, (3.4, 1.8, .9), (0, d / 2 - 1.7, z + 1.5), (.15, 0, 0), e=.5, **WHITE); m.paw(1.0, (0, -2.4, z + 1.78), h=.08, **CREAM)
    [m.box((.3, d - 1, .35), (q * (w / 2 - .35), 0, z), bevel=.08, **MINTK) for q in (-1, 1) for z in (7.6, 8.4)]; [m.box((w - 1, .3, .35), (0, b * (d / 2 - .35), z), bevel=.08, **MINTK) for b in (-1, 1) for z in (3.4, 7.6, 8.4)]; [m.tube([(x, -d / 2 - .25, 0), (x, -d / 2 - .1, 8.4)], .16, 7, **OAK) for x in (.4, 2.2)]; [m.box((1.9, .3, .26), (1.3, -d / 2 - .2, 1.0 + 1.2 * i), bevel=.06, **OAKL) for i in range(6)]; return top(m, 2.75, 2.2, 3.0, 0, -1.8)
def canopy():
    m = N("CanopyBed"); w, d = 8.6, 12.2; y0, y1 = -d / 2, d / 2; m.box((w - .2, d - .3, 1.4), (0, 0, .4), bevel=.2, **WHITE); soft(m, (w - .8, d - 1.2, 1.3), (0, 0, 1.7), e=.25, **CREAM); soft(m, (w - .4, d * .62, 1.3), (0, y0 + .5 + d * .31, 2.0), e=.24, **PINK); up(m, shellout(w - .4, 5.0, 9), .6, (0, y1, 1.6), bevel=.16, **PINK); [m.ball((.62, .4, .45), (-w / 2 + .8 + (w - 1.6) * i / 7, y0 + .8 + d * .62, 3.1), sub=1, **WHITE) for i in range(8)]
    [m.lathe([(.45, 0), (.45, .4), (.24, .8), (.2, 9.6), (.4, 9.9)], (a * (w / 2 - .3), b * (d / 2 - .3), 0), n=10, **WHITE) or blossom(m, (a * (w / 2 - .3), b * (d / 2 - .3) - .1, 10.2), .5, PINK, tilt=(.6, 0, 0)) for a in (-1, 1) for b in (-1, 1)]
    for a in (-1, 1): m.box((.4, d - .4, .4), (a * (w / 2 - .3), 0, 9.6), bevel=.1, **WHITE); [m.tube([(a * (w / 2 - .3), y1 - .7 - .5 * i, 9.6), (a * (w / 2 - .15), y1 - .6 - .28 * i, 5.2), (a * (w / 2 - .2), y1 - .6 - .45 * i, .8)], [.3, .16, .3], 7, **(BLUSH if i % 2 else WHITE)) for i in range(5)]; [m.tube([(a * (w / 2 - .3), y0 + .7 + .4 * i, 9.6), (a * (w / 2 - .15), y0 + .6 + .22 * i, 5.2), (a * (w / 2 - .2), y0 + .6 + .36 * i, .8)], [.28, .15, .28], 7, **(BLUSH if i % 2 else WHITE)) for i in range(4)]
    [m.box((w - .4, .4, .4), (0, b * (d / 2 - .3), 9.6), bevel=.1, **WHITE) for b in (-1, 1)]; scall(m, -w / 2 + .3, w / 2 - .3, 9.7, y0 + .2, PINK, BLUSH, .55); [soft(m, (3.0, 1.9, 1.1), (x * 1.8, y1 - 2.0, 2.8), (.2, 0, 0), e=.5, **WHITE) for x in (-1, 1)]; pillow(m, 1.9, (0, y1 - 3.2, 3.1), (-.3, 0, 0), ROSE, 1); return top(m, 3.3, 3.2, 3.4, 0, -2.0)
def fishbed():
    m = N("FishBed"); w, d = 8.0, 12.4; o = [(3.9 * math.cos(a), 5.4 * math.sin(a) - .7) for a in np.linspace(0, 2 * PI, 33)[:-1]]; lay(m, o, 2.0, (0, 0, .2), bevel=.4, **BLUE); lay(m, ins(o, .7), .5, (0, 0, 2.0), bevel=.2, **CREAM); soft(m, (6.0, 5.4, 1.1), (0, -2.8, 1.9), e=.5, nu=20, **AQUA)
    with moved(m, mat((0, 4.2, 1.2), (.0, 0, 0))): up(m, [(3.6, 4.6), (1.0, 2.6), (0, 3.0), (-1.0, 2.6), (-3.6, 4.6), (-3.9, 2.4), (-2.6, .2), (2.6, .2), (3.9, 2.4)], .9, (0, 1.4, 0), bevel=.25, **BLUE); [m.tube([(x, .46, 1.0), (x * 2.2, .46, 3.0)], .13, 6, **SKYB) for x in (-1.2, 0, 1.2)] if 0 else [m.tube([(x * .6, .46, 1.0), (x * 2.1, .46, 3.0)], .13, 6, **SKYB) for x in (-1.3, -.7, .7, 1.3)]
    [m.ball((.6, .3, .6), (q * 2.3, -5.0, 1.6), (0, 0, q * .45), sub=2, **WHITE) or m.ball((.3, .16, .34), (q * 2.36, -5.28, 1.6), (0, 0, q * .45), sub=1, **INK) for q in (-1, 1)]; m.tube([(math.sin(a) * .8, -6.02 - .0 * a, 1.0 - .3 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 7)], .1, 5, **INK); [m.ball((.9, .5, 1.3), (q * 4.0, -.6, 1.3), (0, q * .7, 0), sub=2, **SKYB) for q in (-1, 1)]; soft(m, (3.6, 1.9, 1.0), (0, 2.6, 2.3), (.2, 0, 0), e=.5, **WHITE); return top(m, 3.0, 2.4, 2.4, 0, -2.6)
def toychest():
    m = N("ToyChest"); m.box((4.6, 2.8, 2.4), (0, 0, .3), bevel=.18, **LILA); legs(m, 0, 3.8, 2.0, .4, .3); [block(m, star5(.45), .1, (x, -1.4, 1.5), FRONT, bevel=.03, **k) for x, k in ((-1.4, BUT), (0, PINK), (1.4, MINTK))]
    with moved(m, mat((0, 1.35, 2.7), (-1.15, 0, 0))): m.box((4.8, 2.9, .4), (0, -1.45, 0), bevel=.14, **PINK)
    kitty(m, (-1.2, .1, 2.0), .72, K("FFC08A")); yarn(m, (.5, -.5, 2.9), .72, "blue", False, 3, 9); m.ball(.6, (1.55, .1, 2.8), sub=2, **BUT); fish(m, (.55, .5, 3.3), .5, CORAL, .5); return m
def clothes():
    m = N("ClothesRail"); [m.tube([(q * 2.4, 0, .3), (q * 2.4, 0, 7.0)], .15, 7, **GOLD) or m.box((.35, 2.4, .3), (q * 2.4, 0, .1), bevel=.08, **GOLD) for q in (-1, 1)]; m.tube([(-2.5, 0, 7.0), (2.5, 0, 7.0)], .15, 7, **GOLD); m.box((4.8, 1.8, .25), (0, 0, .7), bevel=.08, **OAKL)
    for i, k in enumerate((PINK, BLUE, BUT, LILA, CORAL, MINTK)):
        x = -1.9 + .76 * i; m.tube([(x, 0, 6.95), (x, 0, 6.6)], .04, 4, **SIL); L_ = (2.6, 2.2, 3.0, 2.4, 2.8, 2.2)[i]
        with moved(m, mat((x, 0, 6.6), (0, 0, PI / 2 + .12))): up(m, [(.75 + .25 * (i % 2), -L_), (.55, -1.0), (1.05, -1.1), (1.1, -.5), (.35, 0), (-.35, 0), (-1.1, -.5), (-1.05, -1.1), (-.55, -1.0), (-.75 - .25 * (i % 2), -L_)][::-1][::-1], .3, (0, .15, 0), bevel=.08, **k)
    [m.box((.7, 1.0, .45), (x, -.1, .95), bevel=.14, **k) for x, k in ((-1.6, REDK), (-.8, REDK), (.7, CREAM), (1.5, CREAM))]; return m
# ================================================================ kitchen
def bin_(): m = N("TrashCat"); m.lathe([(1.0, 0), (1.05, .15), (1.25, 2.9), (1.2, 3.0)], n=18, **GREY); m.lathe([(1.35, 0), (1.38, .2), (1.1, .75), (.5, 1.0), (0, 1.05)], (0, 0, 2.95), n=18, **SKYB); ears2(m, 2.2, 3.55, .1, .8, SKYB, spread=.34, d=.4); face(m, -1.2, 2.1, .7); m.box((.7, .5, .18), (0, -1.15, .1), bevel=.06, **INK); return m
def pantry():
    m = N("Pantry"); w, d, h = 5.0, 2.4, 9.4; [m.box((.3, d, h), (q * (w / 2 - .15), 0, 0), bevel=.08, **OAK) for q in (-1, 1)]; m.box((w - .4, .2, h - .3), (0, d / 2 - .15, .1), bevel=0, **NUT); [m.box((w - .5, d - .3, .28), (0, .05, z), bevel=.06, **OAKL) for z in (.2, 2.4, 4.4, 6.3)]; m.box((w + .3, d + .2, .4), (0, 0, h - .1), bevel=.1, **OAKL); C = (CORAL, BUT, MINTK, ROSE, LILA, BLUE)
    [f_jar(m, -1.8 + .72 * i, 0, 4.68, C[i], 1.0) for i in range(6)]; [m.lathe([(.35, 0), (.38, .1), (.38, 1.0), (.3, 1.1)], (-1.7 + .95 * i, 0, 6.58), n=12, **C[(i * 2 + 1) % 6]) or m.ball(.34, (-1.7 + .95 * i, 0, 7.75), sub=1, **CREAM) for i in range(4)]; m.box((1.7, 1.6, 1.0), (-1.2, 0, 2.68), bevel=.12, **K("E3C08E")); [f_apple(m, -1.6 + .5 * (i % 3), -.4 + .6 * (i // 3), 3.4, .9, REDK if i % 2 else K("A6D860")) for i in range(6)]; f_milk(m, .6, 0, 2.68, 1.3); f_milk(m, 1.5, 0, 2.68, 1.3); soft(m, (1.7, 1.4, 1.5), (-1.2, 0, .48), e=.5, **CREAM); soft(m, (1.6, 1.4, 1.3), (1.0, 0, .48), e=.5, **K("E3C08E")); return top(m, 9.7, 2.3, 1.0)
def cooler(): m = N("MilkCooler"); m.box((2.2, 2.2, 4.2), (0, 0, .1), bevel=.2, **WHITE); up(m, rr(1.6, 1.4, .3), .06, (0, -1.1, 2.5), bevel=0, **SKYB); [m.box((.24, .4, .3), (q * .35, -1.3, 3.4), bevel=.06, **k) for q, k in ((-1, BLUE), (1, CORAL))]; m.box((1.4, .5, .14), (0, -1.25, 2.4), bevel=.04, **GREY); m.lathe([(.5, 0), (.6, .4), (1.0, .7), (1.05, 2.4), (.85, 2.75), (0, 2.8)], (0, 0, 4.2), n=18, **dict(col="FFFDF6", hi="FFFFFF", lo="E8E2F6")); ring(m, 1.07, .09, (0, 0, 5.6), n=20, k=SKYB); ears2(m, 1.6, 6.85, 0, .7, WHITE, spread=.34, d=.35); return m
def bartable(): m = N("BarTable"); m.lathe([(1.5, 0), (1.55, .2), (.5, .5), (.3, 1.0), (.3, 4.6), (1.0, 5.1)], n=16, **GOLD); lay(m, oval(2.3, 2.3, 26), .35, (0, 0, 5.1), bevel=.12, **WHITE); ring(m, 1.0, .1, (0, 0, 1.5), k=GOLD); return top(m, 5.45, 1.55, 1.55)
# ================================================================ cats
def catwheel():
    m = N("RunningWheel"); m.box((4.6, 2.6, .5), (0, 0, 0), bevel=.16, **OAK); [m.tube([(q * 1.9, y, .4), (0, y, 3.9)], .18, 7, **OAK) for q in (-1, 1) for y in (-1.15, 1.15)]; m.on("Disc", thin=True)
    with moved(m, mat((0, 0, 3.9))): [strip(m, oval(3.3, 3.3, 32), oval(3.05, 3.05, 32), 1.9, (0, .95, 0), FRONT, bevel=0, closed=True, back=True, **PINK)]; [rim(m, oval(3.45, 3.45, 32), .5, .16, (0, y, 0), bevel=.05, **CREAM) for y in (-.9,)]; up(m, oval(3.2, 3.2, 30), .14, (0, .98, 0), bevel=0, **BLUSH); [pawp(m, .42, (2.1 * math.cos(a), .84, 2.1 * math.sin(a)), h=.06, **ROSE) for a in np.linspace(0, 2 * PI, 7)[:-1]]
    m.on("Main"); move(m, "Disc", (0, 0, 3.9), (0, 1, 0), 60, "Spin"); m.cyl(.4, .3, (0, 1.3, 3.9), FRONT, n=12, bevel=.06, **GOLD); return m
def yarnhill(): m = N("YarnMountain"); [yarn(m, p, r, k, i < 2, 4, 10) for i, (p, r, k) in enumerate((((-1.7, -.6, 1.25), 1.3, "pink"), ((1.6, -.8, 1.15), 1.2, "blue"), ((.0, 1.2, 1.4), 1.45, "lilac"), ((-.1, -.1, 3.1), 1.2, "F2C46A"), ((-2.4, 1.3, .8), .85, "9ADFC0")))]; return m
def catcastle():
    m = N("CatCastle"); m.box((7.4, 5.0, .4), (0, 0, 0), bevel=.12, **K("F0D3A8")); hole = sh(archline(2.0, 0, 1.2, 9), 0, .4); holed(m, rect(-2.2, 2.2, .4, 4.2), hole, .4, (0, -1.6, 0), bevel=.03, **LILA); m.box((4.4, .3, 3.8), (0, 1.9, .4), bevel=.03, **LILA); [m.box((.3, 3.6, 3.8), (q * 2.1, .1, .4), bevel=.03, **LILA) for q in (-1, 1)]; m.box((4.6, 4.0, .35), (0, 0, 4.2), bevel=.08, **PINK); soft(m, (3.4, 2.8, .5), (0, 0, 4.5), e=.6, **CREAM); rim(m, sh(archline(2.4, 0, 1.2, 9), 0, .4), .26, .22, (0, -1.98, 0), bevel=.06, **CREAM)
    for x in (-2.7, 2.7): m.cyl(1.05, 6.0, (x, -.6, .4), n=16, bevel=.08, **LILA); m.cyl(1.25, .4, (x, -.6, 6.2), n=16, bevel=.1, **PINK); cone(m, 1.35, 2.2, (x, -.6, 6.6), 16, **ROSE); m.ball(.22, (x, -.6, 8.85), sub=1, **GOLD); up(m, archline(.8, 0, .6, 7), .06, (x, -1.62, 3.6), bevel=0, **DARK); pawp(m, .4, (x, -1.62, 1.8), h=.1, **CREAM)
    [m.box((.5, .35, .5), (x, -1.85, 4.5), bevel=.06, **PINK) for x in (-1.4, -.5, .5, 1.4)]; m.tube([(0, 1.8, 4.4), (0, 1.8, 8.0)], .09, 6, **GOLD); up(m, [(0, 0), (1.5, -.5), (0, -1.0)][::-1], .08, (0, 1.85, 7.9), bevel=0, **BUT); return m
def milkbar():
    m = N("MilkBar"); m.box((6.0, 1.8, 3.6), (0, .6, .2), bevel=.14, **PINK); m.box((6.4, 2.6, .35), (0, .4, 3.7), bevel=.12, **CREAM); [m.box((.5, .1, 3.0), (-2.5 + 1.0 * i, -.32, .5), bevel=.03, **BLUSH) for i in range(6)]; [m.tube([(q * 2.8, 1.2, 3.8), (q * 2.8, 1.2, 8.0)], .16, 7, **GOLD) for q in (-1, 1)]; n = 8; w = 6.8 / n
    [m.box((w, 2.6, .25), (-3.4 + w * (i + .5), .3, 7.7), (.28, 0, 0), bevel=.04, **(PINK if i % 2 else WHITE)) for i in range(n)]; up(m, rr(3.0, 1.1, .4), .15, (0, -.35, 1.6), bevel=.05, **WHITE); f_milk(m, 0, -.5, 1.68, .8)
    for i, k in enumerate((WHITE, BLUSH, SKYB)): x = -1.9 + 1.0 * i; m.lathe([(.36, 0), (.4, .1), (.4, 1.0), (.2, 1.3), (.2, 1.6)], (x, .7, 4.05), n=12, **k)
    [m.lathe([(.2, 0), (.24, .1), (.34, .75), (.28, .75), (0, .6)], (1.2 + .8 * i, .1, 4.05), n=12, **GLASS) or m.lathe([(.28, .62), (0, .66)], (1.2 + .8 * i, .1, 4.05), n=12, **MILK) for i in range(2)]; return m
def boxfort():
    m = N("BoxFort"); C1 = K("D9A871"); C2 = K("C48F58"); hole = sh(oval(.95, .95, 20), -1.4, 1.6); holed(m, rect(-3.2, .4, .05, 3.4), hole, .2, (0, -1.4, 0), bevel=0, **C1); m.box((3.6, .2, 3.3), (-1.4, 1.6, .05), bevel=0, **C1); [m.box((.2, 3.0, 3.3), (x, .05, .05), bevel=0, **C1) for x in (-3.1, .3)]; m.box((3.7, 3.3, .2), (-1.4, .05, 3.35), bevel=0, **C2); m.box((3.72, .6, .04), (-1.4, .05, 3.55), bevel=0, **K("F0D3A8"))
    m.box((2.8, 2.8, 2.6), (1.9, .1, .05), bevel=.03, **C1); m.box((2.82, .5, .04), (1.9, .1, 2.64), bevel=0, **K("F0D3A8")); m.box((2.4, 2.4, 2.2), (.6, .2, 3.56), (0, 0, .15), bevel=.03, **C1); [m.box((1.1, .1, 2.3), (.6 + q * 1.6, .2, 5.7), (0, q * 1.0, .15), bevel=0, **C2) for q in ()]; pawp(m, .6, (1.9, -1.3, 1.4), h=.04, **NUT); block(m, heart(.4), .05, (.55, -1.0, 4.8), (PI / 2, 0, .15), bevel=0, **ROSE); kitty(m, (.6, .2, 5.76), .75, K("FFC08A")); m.tube([(-2.6, 1.2, 3.5), (-2.6, 1.2, 6.2)], .08, 5, **OAK); up(m, [(0, 0), (1.4, -.45), (0, -.9)][::-1], .06, (-2.6, 1.23, 6.1), bevel=0, **CORAL); return m
def cathammock(): m = N("CatHammock"); [m.tube([(a * 1.7, b * 1.4, 0), (a * 1.7, b * 1.4, 2.6)], .17, 7, **OAK) or m.ball(.24, (a * 1.7, b * 1.4, 2.7), sub=1, **OAKL) for a in (-1, 1) for b in (-1, 1)]; [m.tube([(-1.7, b * 1.4, .7), (1.7, b * 1.4, .7)], .12, 6, **OAK) for b in (-1, 1)]; [m.tube([(a * 1.7, -1.4, .7), (a * 1.7, 1.4, .7)], .12, 6, **OAK) for a in (-1, 1)]; m.lathe([(1.0, -.75), (1.55, -.35), (1.85, .1), (1.75, .15), (1.4, -.2), (.9, -.5), (0, -.62)], (0, 0, 2.2), n=20, sy=.86, **PINK); soft(m, (2.3, 1.9, .5), (0, 0, 1.55), e=.8, **CREAM); return m
def litter(): m = N("LitterBox"); o = rr(4.0, 3.0, .7, 5, -1.5); lay(m, ins(o, .2), .3, (0, 0, 0), bevel=.08, **SKYB); homekit_ring(m, o, .28, 1.2, .1, SKYB); lay(m, ins(o, .3), .25, (0, 0, .5), bevel=.05, **SAND); ears2(m, 3.4, 1.2, 1.36, .9, SKYB, spread=.36, d=.25); m.tube([(.9, -.3, .8), (1.5, .3, 1.9)], .08, 5, **ROSE); m.box((.5, .5, .14), (.8, -.4, .66), (.3, 0, .6), bevel=.03, **ROSE); return m
from home_b import ringwall
def homekit_ring(m, o, th, h, z, k): strip(m, o, ins(o, th), h, (0, 0, z), (0, 0, 0), bevel=.1, closed=True, **k)
ONE = dict(HotTub=hottub, TowelRack=towelrack, LaundryBasket=laundry, PlantLadder=plantshelf, CozyFir=xmastree, Jukebox=jukebox, Telescope=telescope, Easel=easel, Trampoline=trampoline, BallPit=ballpit, EggChair=eggchair, Hammock=hammock, ClawMachine=claw, PopcornCart=popcorn, SnackMachine=vending, TreasureChest=chest, DrumKit=drums, Guitar=guitar, Balloons=balloons, ToyRocket=rocket, DollHouse=dollhouse, CatTeepee=teepee, CatSlide=slide, ToyTrain=train, DiscoBall=discoball, ArcLamp=arclamp, BigMonstera=bigplant, SurfBoards=surf, BunkBed=bunk, CanopyBed=canopy, FishBed=fishbed, ToyChest=toychest, ClothesRail=clothes, TrashCat=bin_, Pantry=pantry, MilkCooler=cooler, BarTable=bartable, RunningWheel=catwheel, YarnMountain=yarnhill, CatCastle=catcastle, MilkBar=milkbar, BoxFort=boxfort, CatHammock=cathammock, LitterBox=litter)
# ================================================================ small things
def s_micro(): m = N("Microwave"); m.box((2.6, 1.7, 1.6), (0, 0, .1), bevel=.14, **MINTK); up(m, rr(1.6, 1.1, .2), .06, (-.35, -.85, .35), bevel=0, **DARK); m.box((.12, .16, 1.0), (.58, -.95, .4), bevel=.04, **WHITE); [m.ball(.1, (.95, -.88, 1.3 - .3 * i), sub=1, **k) for i, k in enumerate((CORAL, BUT, WHITE))]; return m
def s_coffee(): m = N("CoffeeMachine"); m.box((1.5, 1.7, .35), (0, 0, 0), bevel=.1, **INK); m.box((1.5, .8, 2.3), (0, .45, .2), bevel=.12, **REDK); m.box((1.5, 1.7, .7), (0, 0, 1.9), bevel=.14, **REDK); m.cyl(.2, .3, (0, -.4, 1.65), n=10, bevel=.04, **GOLD); m.lathe([(.26, 0), (.32, .5), (.26, .5), (0, .4)], (0, -.4, .35), n=12, **CREAM); [m.ball(.09, (x, -.88, 2.3), sub=1, **GOLD) for x in (-.4, 0, .4)]; return m
def s_blender(): m = N("Blender"); m.lathe([(.6, 0), (.62, .15), (.45, .8), (.4, .9)], n=14, **PINK); m.lathe([(.38, 0), (.55, 1.4), (.58, 1.5)], (0, 0, .9), n=14, **CORAL); m.lathe([(.6, 0), (.62, .15), (.2, .3), (0, .45)], (0, 0, 2.4), n=14, **PINK); m.ball(.1, (0, -.55, .45), sub=1, **CREAM); return m
def s_pancake(): m = N("PancakeStack"); m.lathe([(.7, 0), (1.1, .12), (1.05, .18), (0, .1)], n=20, **SKYB); [m.cyl(.75, .24, (.04 * (-1) ** i, .03 * i, .16 + .24 * i), n=16, bevel=.09, **K("E8B064")) for i in range(4)]; lay(m, flowerout(.55, 5, .3), .08, (0, 0, 1.12), bevel=.03, **K("B86A30")); m.box((.32, .32, .16), (0, 0, 1.2), bevel=.05, **BUT); return m
def s_cookiejar(): m = N("CookieJar"); m.lathe([(.7, 0), (.95, .3), (1.0, 1.0), (.8, 1.5), (.7, 1.6)], n=18, **CREAM); m.lathe([(.82, 0), (.85, .12), (.5, .4), (0, .5)], (0, 0, 1.55), n=18, **PINK); ears2(m, 1.5, 1.8, 0, .5, PINK, spread=.33, d=.25); face(m, -1.0, .95, .5); return m
def s_kettle(): m = N("Kettle"); m.lathe([(.75, 0), (.9, .2), (.85, .9), (.5, 1.3), (0, 1.35)], n=18, **CORAL); m.ball(.16, (0, 0, 1.48), sub=1, **CREAM); m.tube([(.7, 0, .7), (1.15, 0, 1.0), (1.3, 0, 1.35)], [.2, .14, .1], 7, **CORAL); m.tube([(-.6, 0, 1.0), (-.5, 0, 1.9), (.1, 0, 2.2), (.55, 0, 1.8), (.55, 0, 1.1)], .1, 6, **NUT); return m
def s_scale(): m = N("BathScale"); lay(m, rr(2.0, 2.0, .45, 4, -1.0), .3, (0, 0, .02), bevel=.09, **PINK); lay(m, sh(oval(.36, .24, 16), 0, .6), .04, (0, 0, .31), bevel=.01, **WHITE); m.paw(.5, (0, -.25, .31), h=.04, **BLUSH); return m
def s_paper(): m = N("PaperRolls"); [m.lathe([(.18, 0), (.48, .03), (.5, .1), (.5, .72), (.46, .8), (.18, .8)], p, n=16, **WHITE) or m.lathe([(.18, .5), (.18, .81)], p, n=10, **OAKL) for p in ((-.52, 0, 0), (.52, 0, 0), (0, 0, .82))]; return m
def s_bear(): m = N("BearPlush"); B = K("C98F5E"); m.ball((.72, .6, .72), (0, 0, .7), sub=2, **B); m.ball((.62, .56, .56), (0, -.05, 1.65), sub=2, **B); [m.ball((.2, .12, .2), (q * .45, 0, 2.1), sub=1, **B) or m.ball((.24, .36, .24), (q * .5, -.5, .28), sub=1, **B) or m.ball((.18, .24, .4), (q * .72, -.15, .9), (0, q * .5, 0), sub=1, **B) or m.ball(.07, (q * .22, -.56, 1.75), sub=1, **INK) for q in (-1, 1)]; m.ball((.26, .16, .2), (0, -.54, 1.52), sub=1, **CREAM); m.ball((.09, .06, .06), (0, -.7, 1.58), sub=1, **INK); m.ball((.45, .1, .45), (0, -.55, .75), sub=2, **CREAM); [m.ball((.2, .1, .13), (q * .18, -.55, 1.2), (0, q * .4, 0), sub=1, **REDK) for q in (-1, 1)]; return m
def s_axo(): m = N("AxolotlPlush"); A = K("FFB3CF"); m.ball((.55, .85, .45), (0, .3, .45), sub=2, **A); m.ball((.68, .5, .5), (0, -.5, .7), sub=2, **A); [m.tube([(q * .55, -.45, .7 + .2 * i), (q * 1.05, -.35, .8 + .35 * i)], [.12, .07], 5, **ROSE) for q in (-1, 1) for i in range(3)]; [m.ball(.08, (q * .36, -.92, .8), sub=1, **INK) for q in (-1, 1)]; m.tube([(-.15, -.99, .62), (0, -1.0, .56), (.15, -.99, .62)], .03, 4, **INK); m.ball((.12, .6, .3), (0, 1.3, .5), sub=1, **ROSE); return m
def s_duo(): m = N("PenguinPlush"); m.lathe([(.55, 0), (.75, .25), (.75, .9), (.5, 1.6), (0, 1.85)], n=16, **K("5A6BA8")); m.ball((.52, .2, .75), (0, -.58, .8), sub=2, **WHITE); m.ball((.15, .2, .09), (0, -.72, 1.35), sub=1, **BUT); [m.ball(.07, (q * .2, -.56, 1.5), sub=1, **INK) or m.ball((.12, .3, .45), (q * .74, 0, .85), (0, q * .35, 0), sub=1, **K("5A6BA8")) or m.ball((.24, .32, .1), (q * .3, -.4, .06), sub=1, **BUT) for q in (-1, 1)]; ring(m, .56, .12, (0, 0, 1.18), n=16, k=REDK); return m
def s_console(): m = N("GameConsole"); m.box((1.9, 1.3, .4), (0, .3, 0), bevel=.1, **GREY); m.box((.9, .3, .12), (0, .3, .38), bevel=.02, **INK); m.box((1.0, .2, .6), (0, .3, .42), bevel=.04, **ROSE); [m.box((.8, .45, .18), (x, -.75, 0), bevel=.08, **k) or m.ball(.07, (x + .22, -.75, .2), sub=1, **REDK) or m.box((.2, .07, .04), (x - .2, -.75, .17), bevel=0, **INK) for x, k in ((-.6, LILA), (.6, MINTK))]; return m
def s_uku(): m = N("PaintSet"); m.lathe([(.35, 0), (.4, .7), (.34, .7), (0, .5)], (-.4, 0, 0), n=12, **BLUE); [m.tube([(-.4, 0, .5), (-.4 + a, b, 1.5)], .04, 4, **OAKL) or m.ball((.08, .08, .14), (-.4 + a * 1.05, b * 1.05, 1.56), sub=1, **k) for a, b, k in ((-.2, .1, REDK), (.1, .15, BUT), (.2, -.1, MINTK))]; [m.cyl(.2, .28, (x, y, 0), n=10, bevel=.04, **k) for x, y, k in ((.3, -.3, CORAL), (.75, -.1, BUT), (.35, .3, LILA), (.8, .4, MINTK))]; return m
def s_orchid():
    m = N("Orchid"); pot(m, .5, .8, k=LILA, n=12); [leafup(m, (0, 0, .7), a, .9, .4, droop=.6, up_=.7) for a in (.4, 2.4, 3.8, 5.4)]
    for q in (-1, 1): m.tube([(0, 0, .7), (q * .25, 0, 1.9), (q * .8, -.1, 2.7), (q * 1.2, -.15, 2.6)], .045, 5, **GREEN); [blossom(m, (q * x, -.18, z), .27, k, tilt=(1.2, 0, 0)) for x, z, k in ((.5, 2.4, PINK), (.85, 2.75, WHITE), (1.2, 2.55, PINK))]
    return m
def s_sun(): m = N("Sunflowers"); m.lathe([(.4, 0), (.55, .4), (.35, 1.1), (.45, 1.3), (.38, 1.3), (0, 1.1)], n=14, **SKYB); [m.tube([(0, 0, 1.0), (x, y, z)], .05, 5, **GREEN) or blossom(m, (x, y - .05, z), .5, K("FFD34A"), 9, NUT, (1.15, 0, x * .4)) for x, y, z in ((-.55, 0, 2.4), (.5, .1, 2.6), (0, -.2, 3.1))]; return m
def s_sushi(): m = N("SushiPlate"); m.box((2.4, 1.3, .12), (0, 0, .15), bevel=.04, **NUT); [m.box((.2, 1.1, .16), (x, 0, 0), bevel=0, **NUT) for x in (-.9, .9)]; [soft(m, (.6, .4, .32), (x, .3, .26), e=.6, nu=10, nv=6, **WHITE) or soft(m, (.68, .42, .18), (x, .3, .52), e=.5, nu=10, nv=6, **k) for x, k in ((-.75, CORAL), (0, K("FFB08A")), (.75, BUT))]; [m.cyl(.24, .34, (x, -.3, .26), n=12, bevel=.03, **INK) or m.cyl(.19, .02, (x, -.3, .6), n=12, bevel=0, **WHITE) or m.ball((.08, .08, .04), (x, -.3, .62), sub=1, **k) for x, k in ((-.8, CORAL), (-.2, GREEN), (.4, BUT))]; return m
def s_icecream(): m = N("Sundae"); m.lathe([(.4, 0), (.42, .08), (.1, .2), (.1, .5), (.55, .8), (.75, 1.4), (.68, 1.4), (0, 1.1)], n=16, **SKYB); [m.ball(.42, p, sub=2, **k) for p, k in (((-.3, 0, 1.5), PINK), ((.32, .05, 1.5), CREAM), ((0, -.05, 1.95), K("B97A5A")))]; m.ball(.13, (0, -.05, 2.42), sub=1, **REDK); m.box((.14, .06, .8), (.5, .2, 1.6), (0, .35, 0), bevel=.02, **K("E8B064")); return m
def s_lantern(): m = N("StarLantern"); m.box((1.3, 1.3, .2), (0, 0, 0), bevel=.06, **GOLD); [m.box((.13, .13, 1.6), (a * .52, b * .52, .15), bevel=.02, **GOLD) for a in (-1, 1) for b in (-1, 1)]; m.lathe([(.95, 0), (.9, .12), (.25, .55), (0, .6)], (0, 0, 1.7), (0, 0, PI / 4), n=4, smooth=False, **GOLD); ring(m, .2, .05, (0, 0, 2.45), (PI / 2, 0, 0), n=12); glo(m, block, m, star5(.42), .24, (0, .12, .95), FRONT, bevel=.05); return m
def s_hat(): m = N("WizardHat"); m.lathe([(1.2, 0), (1.22, .08), (.7, .14), (.45, .9), (.2, 1.6), (0, 2.0)], n=18, **VIOL); m.lathe([(.72, .12), (.72, .32), (.62, .34)], n=18, **GOLD); [block(m, star5(.14), .05, (x, y, z), FRONT, bevel=0, **BUT) for x, y, z in ((-.2, -.58, .6), (.2, -.4, 1.0))]; return m
def s_sand(): m = N("SandCastle"); m.lathe([(1.2, 0), (1.1, .12), (0, .2)], n=18, **SAND); m.box((1.1, 1.0, .8), (0, 0, .15), bevel=.06, **SAND); [m.cyl(.32, 1.2, (x, y, .15), n=12, r2=.27, bevel=.04, **SAND) or cone(m, .34, .5, (x, y, 1.32), 12, **SAND) for x in (-.55, .55) for y in (-.45, .45)]; up(m, archline(.4, 0, .3, 6), .04, (0, -.5, .2), bevel=0, **NUT); m.tube([(0, 0, .9), (0, 0, 1.9)], .03, 4, **OAK); up(m, [(0, 0), (.45, -.15), (0, -.3)][::-1], .03, (0, .01, 1.88), bevel=0, **CORAL); return m
SM = dict(Microwave=s_micro, CoffeeMachine=s_coffee, Blender=s_blender, PancakeStack=s_pancake, CookieJar=s_cookiejar, Kettle=s_kettle, BathScale=s_scale, PaperRolls=s_paper, BearPlush=s_bear, AxolotlPlush=s_axo, PenguinPlush=s_duo, GameConsole=s_console, PaintSet=s_uku, Orchid=s_orchid, Sunflowers=s_sun, SushiPlate=s_sushi, Sundae=s_icecream, StarLantern=s_lantern, WizardHat=s_hat, SandCastle=s_sand)
KINDS = {**four("CounterCabinet", ccab), **four("CounterDrawers", cdraw), **four("CounterCorner", ccorner), **four("CounterSink", csink), **four("WallCabinet", wallcab), **four("Picture", picture), **four("Shower", shower), **four("Loveseat", loveseat), **four("DiningChair", chair)}
MF = {**FIX, **KINDS, **ONE, **SM}
if __name__ == "__main__": kit.TINT = "--plain" not in kit.ARGS; homemain("home_f", MF, cols=8, px=300, views=((28, 26),))
