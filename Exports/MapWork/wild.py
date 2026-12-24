# Wildlife for the six older zones and the night city (2026-12-23), moved by FlyerController like the parrots: Main, WingL, WingR; look along -Y here.
# Run: blender -b -t 3 --factory-startup -P wild.py -- [Names] --sheet
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "zone_h.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "zone_h.py", "exec"))
P.update({k: hx(v) for k, v in dict(bird="4E9BEE", bird_hi="BFE6FF", bird_lo="2C58B8", peach="FFB27C", peach_hi="FFE2C0", peach_lo="E07A54", owl="F4F1F8", owl_hi="FFFFFF", owl_lo="B9B8D8", owlg="A9A6C4", owlg_hi="DAD8EA", owlg_lo="77739C", hawk="A9683E", hawk_hi="E3AE74", hawk_lo="6A3A2A", gull="E9EEF6", gull_hi="FFFFFF", gull_lo="A9B6D2",
    gullw="A8B8D2", gullw_hi="E4ECF8", gullw_lo="6E7FA6", dove="FFF6F4", dove_hi="FFFFFF", dove_lo="D9C2DC", tumble="C08A4E", tumble_hi="EAC584", tumble_lo="7C5232", wing_="D8F4FF", wing__hi="FFFFFF", wing__lo="9CC8F0", ltail="FFD340", dfly="B66BF2", dfly_hi="F2D0FF", dfly_lo="6A35B8", crane="FBF7F4", crane_hi="FFFFFF", crane_lo="CDC4D8", ink="3A3450", ink_hi="6E668C", ink_lo="221E34").items()})
def eyes(m, x, y, z, r, white=True):
    for s in (-1, 1):
        if white: m.ball((r * .55, r, r), (s * x, y, z), sub=1, col="white", hi="white", lo="white")
        m.ball((r * .5, r * .62, r * .66), (s * (x + r * (.32 if white else 0)), y - r * .25, z), sub=1, col="ink_lo", hi="ink", lo="ink_lo"); m.ball((r * .2, r * .2, r * .2), (s * (x + r * (.62 if white else .32)), y - r * .5, z + r * .3), sub=0, col="white", hi="white", lo="white")
def feather_wing(m, s, hinge, rows, th=.03):
    """three overlapping rows of feathers; rows = (front y, back y, span, colour)"""
    hx_, hy, hz = hinge
    for r, (y0, y1, x1, col) in enumerate(rows):
        k = 6; z = hz + .03 * (len(rows) - r); o = [(hx_, hy + y0), (x1 * .55, hy + y0 - .14 * x1 / 2), (x1 * .95, hy + y0 + .10)] + [(x1 + (hx_ + .06 - x1) * i / k + (.09 if i % 2 else 0), hy + y0 + .12 + (y1 - y0) * (.22 + .78 * i / k)) for i in range(1, k + 1)]
        vs = [(s * x, y, z) for x, y in o]; fs = [[0, i, i + 1] if s > 0 else [0, i + 1, i] for i in range(1, len(o) - 1)]; ks = [mix(P[col], P[col + "_hi"], .45 if i % 2 else .08) for i in range(len(o))]; raw(m, vs + [(x, y, q - th) for x, y, q in vs], fs + [[q + len(o) for q in f[::-1]] for f in fs], ks + [q * .84 for q in ks])
def tailfan(m, y, z, L, W, col, n=5, tl=.08):
    for i in range(n): a = (i - (n - 1) / 2) * .22; m.slab([(-W * .5, 0), (W * .5, 0), (W * .6, L * .75), (0, L), (-W * .6, L * .75)], .06, (sin(-a) * .1, y, z + .015 * (i % 2)), (tl, 0, a), bevel=.02, **KW(col))
def flier(name, seed, body, belly, head, rows, tail, beak, k=1.0, hook=False, br=(.5, 1.0, .5), hr=.5, eye=.15, brow=None, legs=None, cap=None, nx=.32, tailn=5, tailw=.3, taill=1.1):
    m = Model(name, seed); m.ball(br, (0, 0, 0), (-.10, 0, 0), sub=2, **KW(body)); m.ball((br[0] * .86, br[1] * .82, br[2] * .8), (0, -.10, -br[2] * .28), (-.10, 0, 0), sub=2, **KW(belly)); hy, hz = -br[1] * .98, br[2] * .55
    m.ball((hr, hr, hr), (0, hy, hz), sub=2, **KW(head)); eyes(m, hr * .74, hy - hr * .42, hz + hr * .16, eye)
    if beak: pts = [(0, hy - hr * .82, hz - .02), (0, hy - hr * 1.35, hz - .06), (0, hy - hr * (1.45 if hook else 1.75), hz - (.30 if hook else .10))]; m.tube(pts, [hr * .40, hr * .28, .03], 6, beak, hi=beak + "_hi", lo=beak + "_lo")
    if cap: m.ball((hr * .86, hr * .86, hr * .5), (0, hy + hr * .08, hz + hr * .62), sub=2, **KW(cap))
    [(m.slab([(-hr * .30, 0), (hr * .30, 0), (hr * .06, hr * .62), (-hr * .06, hr * .62)], hr * .28, (s * hr * .50, hy + hr * .16, hz + hr * .66), (PI / 2, s * .42, 0), bevel=.03, **KW(head)), m.slab([(-hr * .17, 0), (hr * .17, 0), (0, hr * .38)], .03, (s * hr * .53, hy - hr * .10, hz + hr * .74), (PI / 2, s * .42, 0), bevel=0, **KW('tpink'))) for s in (-1, 1)]     # tiny ear tufts: everything here is a bit of a cat
    if legs: [m.tube([(s * .2, br[1] * .2, -br[2] * .8), (s * .2, br[1] * .55, -br[2] * 1.0)], .07, 4, legs) for s in (-1, 1)]
    tailfan(m, br[1] * .72, .02, taill, tailw, tail, tailn)
    for s, n in ((1, "WingL"), (-1, "WingR")): m.on(n, ao=False, two=True); feather_wing(m, s, (nx, 0, .14), rows); m.on("Main")
    return m
def bluebird(): return flier("Bluebird", 501, "bird", "peach", "bird", ((-.45, .5, 1.0, "bird"), (-.32, .85, 1.55, "bird"), (-.2, 1.1, 2.05, "gblue")), "gblue", "tyel", br=(.5, .85, .5), hr=.48)
def hawk(): return flier("DesertHawk", 502, "hawk", "peach", "hawk", ((-.6, .7, 1.7, "hawk"), (-.45, 1.1, 2.9, "hawk"), (-.3, 1.35, 4.0, "ink")), "hawk", "tyel", hook=True, br=(.58, 1.25, .55), hr=.5, eye=.14, legs="tyel", tailw=.36, taill=1.4)
def owl():
    m = flier("SnowOwl", 503, "owl", "owl", "owl", ((-.6, .8, 1.5, "owl"), (-.45, 1.15, 2.4, "owl"), (-.3, 1.4, 3.2, "owlg")), "owl", None, br=(.68, 1.1, .64), hr=.72, eye=.01, tailw=.38)
    y, z = -1.08, .35; [(m.ball((.36, .12, .36), (s * .30, y - .58, z + .06), (0, 0, -s * .35), sub=2, col="white", hi="white", lo="owl_lo"), m.ball((.23, .10, .24), (s * .29, y - .68, z + .08), sub=2, col="tyel", hi="star_hi", lo="torange"), m.ball((.13, .08, .15), (s * .28, y - .76, z + .08), sub=1, col="ink_lo", hi="ink_lo", lo="ink_lo"), m.ball((.045, .04, .05), (s * .22, y - .84, z + .15), sub=0, col="white")) for s in (-1, 1)]; m.tube([(0, y - .68, z - .06), (0, y - .84, z - .16), (0, y - .80, z - .30)], [.10, .08, .02], 5, "torange")
    for i in range(12): a = i * 2.4; m.ball((.09, .12, .04), (.42 * cos(a), -.1 + (i - 6) * .13, .58 - .16 * abs(cos(a))), sub=0, col="owlg", hi="owlg", lo="owlg")
    return m
def gull(): return flier("Seagull", 504, "gull", "gull", "gull", ((-.4, .55, 1.4, "gullw"), (-.3, .75, 2.5, "gullw"), (-.18, .7, 3.4, "ink")), "gull", "torange", br=(.5, 1.05, .48), hr=.44, legs="torange", tailn=3, tailw=.34, taill=.9)
def dove():
    m = flier("RoyalDove", 505, "dove", "dove", "dove", ((-.45, .6, 1.15, "dove"), (-.32, .95, 1.85, "dove"), (-.2, 1.2, 2.4, "dove")), "dove", "tpink", br=(.5, .95, .5), hr=.46, legs="tpink", tailn=5, tailw=.36, taill=1.2)
    m.lathe([(.44, 0), (.50, .05), (.50, .14), (.44, .18)], (0, -.72, .06), (PI / 2 - .6, 0, 0), n=12, **KW("gold")); m.ball((.12, .12, .14), (0, -1.0, -.30), sub=1, **KW("gold")); return m
def bee():
    """a plump bumblebee with cat ears"""
    m = Model("MeadowBee", 506); m.ball((.60, .82, .58), (0, .1, 0), sub=2, **KW("tyel"))
    for y, r in ((.0, .625), (.42, .55)): m.lathe([(r * .98, -.11), (r * 1.03, 0), (r * .96, .11)], (0, y, 0), (PI / 2, 0, 0), n=16, **KW("ink"))
    m.ball((.50, .46, .48), (0, -.78, .08), sub=2, **KW("ink")); [(m.ball((.17, .08, .21), (s * .20, -1.18, .14), sub=1, col="white", hi="white", lo="white"), m.ball((.09, .06, .13), (s * .18, -1.25, .13), sub=1, col="ink_lo", hi="ink_lo", lo="ink_lo"), m.slab([(-.17, 0), (.17, 0), (0, .36)], .12, (s * .26, -.72, .44), (PI / 2, 0, -s * .3), bevel=.03, **KW("ink"))) for s in (-1, 1)]; m.tube([(0, .86, 0), (0, 1.1, -.05)], [.09, .01], 5, "ink"); m.ball((.14, .05, .06), (0, -1.2, -.10), sub=1, **KW("tpink"))
    for s, n in ((1, "WingL"), (-1, "WingR")):
        m.on(n, ao=False, two=True, transparency=.25)
        for l, w, a, y in ((1.35, .55, -.10, -.15), (.95, .42, .55, .15)): o = [(s * (.3 + l * (.5 + .5 * -cos(t)) * cos(a) - w * sin(t) * sin(a) * .5), y + l * (.5 + .5 * -cos(t)) * sin(a) + w * sin(t) * .5, .42) for t in (TAU * i / 12 for i in range(12))]; f = list(range(12)) if s > 0 else list(range(11, -1, -1)); raw(m, o + [(x, q, z - .03) for x, q, z in o], [f, [i + 12 for i in f[::-1]]], [P["wing_"]] * 12 + [P["wing__lo"]] * 12)
        m.on("Main")
    return m
def dragonfly():
    m = Model("CrystalDragonfly", 507); m.ball((.24, .46, .26), (0, -.3, 0), sub=2, **KW("dfly")); m.ball((.24, .24, .24), (0, -.86, .06), sub=2, **KW("dfly")); [m.ball((.20, .20, .22), (s * .18, -.96, .12), sub=2, col="cyanx", hi="cyanx_hi", lo="cyanx_lo") for s in (-1, 1)]; [m.lathe([(.05, 0), (.14 - .008 * i, .06), (.14 - .008 * i, .24), (.05, .30)], (0, .10 + .30 * i, .01 * i), (-PI / 2, 0, 0), n=8, smooth=False, **KW("dfly" if i % 2 else "cyanx")) for i in range(7)]; m.ball((.15, .22, .15), (0, 2.28, .08), sub=1, **KW("tpink"))
    for s, n in ((1, "WingL"), (-1, "WingR")):
        m.on(n, ao=False, two=True, transparency=.2)
        for l, w, a, y, c_ in ((2.3, .5, -.16, -.45, "wing_"), (2.0, .62, .20, -.05, "dfly")):
            o = [(s * (.15 + l * t), y + l * t * a + sg * w * (.35 + .65 * t) * (1 - t ** 6) * .5, .22) for sg, ts in ((-1, (0, .3, .6, .85, 1)), (1, (.95, .7, .4, .1))) for t in ts]; f = list(range(len(o))) if s > 0 else list(range(len(o)))[::-1]; ks = [mix(P[c_ + "_hi"], P[c_], abs(p[0]) / 3) for p in o]; raw(m, o + [(x, q, z - .025) for x, q, z in o], [f, [i + len(o) for i in f[::-1]]], ks + ks)
        m.on("Main")
    return m
def tumbleweed():
    """a ball of dry twigs"""
    m = Model("Tumbleweed", 508); r = m.rng
    for i in range(30):
        n = V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(); u = n.orthogonal().normalized(); v = n.cross(u); R = r.uniform(1.25, 2.0); a0 = r.uniform(0, TAU); L = r.uniform(2.2, 4.4); d = r.uniform(-.5, .5)
        m.tube([tuple((u * cos(a0 + L * t / 7) + v * sin(a0 + L * t / 7)) * R * (1 + .06 * sin(5 * t)) + n * d) for t in range(8)], [.05, .10, .11, .10, .11, .09, .07, .03], 4, "tumble", hi="tumble_hi", lo="tumble_lo")
    m.leaves((0, 0, 0), 1.5, n=90, size=.7, col="tumble", hi="tumble_hi", lo="tumble_lo", core=False); return m
def balloon():
    """a hot air balloon with a cat face and a basket (looks along -Y)"""
    m = Model("CatBalloon", 509); cols = ("tpink", "cream", "gblue", "cream", "tyel", "cream"); n = 12
    prof = [(1.3, 0), (2.6, 1.6), (4.3, 3.8), (5.3, 6.2), (5.4, 8.2), (4.7, 10.3), (3.1, 11.9), (1.2, 12.7), (0, 12.85)]; z0 = 4.6
    for i in range(n):
        a0, a1 = TAU * i / n, TAU * (i + 1) / n; vs, ks, fs = [], [], []; col = cols[i % 6]
        for j, (r, z) in enumerate(prof):
            for t in (0, .5, 1): a = a0 + (a1 - a0) * t; q = r * (1.05 if t == .5 else 1); vs.append((q * cos(a), q * sin(a), z0 + z)); ks.append(mix(mix(P.get(col + "_lo", P[col] * .8), P[col], min(1, j / 3)), P.get(col + "_hi", P["white"]), max(0, (j - 3) / 6) + (.2 if t == .5 else 0)))
        for j in range(len(prof) - 1): fs += [[3 * j + t, 3 * j + t + 1, 3 * j + t + 4, 3 * j + t + 3] for t in (0, 1)]
        raw(m, vs, fs, ks)
    m.lathe([(1.35, 0), (1.55, .1), (1.55, .45), (1.35, .55)], (0, 0, z0 - .3), n=14, **KW("gold")); [ear(m, (s * 3.1, 0, z0 + 11.0), 3.2, 3.6, 1.0, (0, s * .42, 0), "tpink", inner="cream") for s in (-1, 1)]
    for s in (-1, 1): m.ball((.62, .22, .82), (s * 1.75, -5.15, z0 + 7.9), (.05, 0, s * .33), sub=2, col="ink_lo", hi="ink", lo="ink_lo"); m.ball((.2, .12, .24), (s * 1.75 - .2, -5.42, z0 + 8.3), sub=1, col="white", hi="white", lo="white"); m.ball((.7, .16, .4), (s * 2.7, -4.72, z0 + 6.5), (0, 0, s * .52), sub=1, **KW("tpink"))
    m.ball((.34, .2, .24), (0, -5.5, z0 + 6.9), sub=1, **KW("tpink")); [m.tube([(0, -5.55, z0 + 6.75), (s * .3, -5.52, z0 + 6.35), (s * .85, -5.42, z0 + 6.45)], .09, 5, "ink_lo") for s in (-1, 1)]
    [m.tube([(sx * 1.05, sy * 1.05, 2.0), (sx * 1.0, sy * 1.0, z0 + .1)], .07, 4, "wood") for sx in (-1, 1) for sy in (-1, 1)]; m.box((2.7, 2.7, 1.9), (0, 0, 0), bevel=.25, taper=1.12, **W_); [m.box((2.86 + .06 * i, 2.86 + .06 * i, .16), (0, 0, .35 + .5 * i), bevel=.05, **KW("tumble")) for i in range(3)]; m.box((3.25, 3.25, .34), (0, 0, 1.75), bevel=.14, **KW("gold")); m.paw(.5, (0, -1.52, 1.0), (PI / 2, 0, 0), .10, "white")
    m.ball((.62, .56, .56), (0, -.35, 2.65), sub=2, **KW("peach")); m.ball((.55, .5, .8), (0, -.1, 1.9), sub=2, **KW("peach")); [m.slab([(-.2, 0), (.2, 0), (0, .42)], .14, (s * .34, -.3, 3.08), (PI / 2, 0, 0), bevel=.03, **KW("peach")) for s in (-1, 1)]; eyes(m, .22, -.82, 2.72, .13, False); m.ball((.08, .06, .06), (0, -.92, 2.58), sub=0, **KW("tpink")); [m.ball((.2, .2, .17), (s * .6, -1.62, 2.12), sub=1, col="white", hi="white", lo="cream") for s in (-1, 1)]
    glow(m); m.lathe([(0, 0), (.42, .3), (.3, .9), (0, 1.5)], (0, 0, 3.4), n=8, col="torange", hi="star_hi", lo="torange"); m.on("Main"); return m
W = dict(Bluebird=bluebird, MeadowBee=bee, CatBalloon=balloon, DesertHawk=hawk, Tumbleweed=tumbleweed, SnowOwl=owl, Seagull=gull, CrystalDragonfly=dragonfly, RoyalDove=dove)
if __name__ == "__main__": main(os.environ.get("SHEET", "wild"), W, px=400, cols=6, views=eval(os.environ.get("VIEWS", "((-35, 25), (150, 30))")))
