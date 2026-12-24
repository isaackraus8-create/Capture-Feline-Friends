# Fixes and extras of the 2026-12-23 Tokyo update for the older zones: the mining drill again (complete from all sides), stone planters for
# every plant in the castle. Run: blender -b -t 3 --factory-startup -P zone_h.py -- [Names] --sheet   (CULL=1 VIEWS="((150,20),)" looks from behind)
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "zone_g.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nmain(")], "zone_g.py", "exec"))
AM = KW("amber")
def drill():
    """a cat-eared mining drill: treads, a cab with windows on all sides, an engine with pipes at the back, a fluted drill head"""
    m = Model("CavernDrill", 245)
    for s in (-1, 1):
        x0 = s * 2.95 - .8; o = [((3.9 if cos(a) > 0 else -3.9) + 1.45 * cos(a) + .4, 1.45 * sin(a)) for a in (TAU * i / 16 + .01 for i in range(16))]
        m.slab(o, 1.6, (x0, 0, 1.45), (PI / 2, 0, PI / 2), bevel=.16, **I_)
        L = 4 * 3.9 + TAU * 1.45; n = 22      # treads all the way round
        for i in range(n):
            d = L * i / n
            if d < 7.8: p, q = (-3.5 + d, 2.9), 0
            elif d < 7.8 + PI * 1.45: t = (d - 7.8) / 1.45; p, q = (4.3 + 1.45 * sin(t), 1.45 + 1.45 * cos(t)), -t
            elif d < 15.6 + PI * 1.45: p, q = (4.3 - (d - 7.8 - PI * 1.45), 0), 0
            else: t = (d - 15.6 - PI * 1.45) / 1.45; p, q = (-3.5 - 1.45 * sin(t), 1.45 - 1.45 * cos(t)), -t
            m.box((1.9, .62, .34), (s * 2.95, p[0], p[1] - .17), (q, 0, 0), bevel=.07, **KW("hull") if i % 2 else I_)
        for y in (-3.4, -.9, 1.7, 4.2): m.cyl(.92, .5, (s * 3.62 - (.5 if s < 0 else 0), y, 1.45), (0, PI / 2, 0), n=12, bevel=.10, **KW("gold")); m.ball((.2, .34, .34), (s * 4.12, y, 1.45), sub=1, **KW("amber"))
        m.box((2.2, 10.2, .4), (s * 2.95, .4, 3.05), bevel=.12, **AM); [m.box((2.24, .5, .42), (s * 2.95, y, 3.05), bevel=.10, **I_) for y in (-4.2, 5.0)]      # mudguards
    m.box((4.6, 10.0, 2.7), (0, .6, 1.3), bevel=.45, **AM); m.box((4.0, 1.2, .5), (0, 5.7, 1.5), bevel=.12, **I_)
    # cab with a window on every side
    m.box((4.6, 4.4, 3.7), (0, .4, 3.9), bevel=.5, taper=.9, wob=.02, **AM); m.box((4.7, 4.5, .45), (0, .4, 7.45), bevel=.18, **KW("torange"))
    GB = dict(col="gblue", hi="gblue_hi", lo="gblue_lo")
    for at, yaw, w in (((0, -1.72, 5.05), 0, 3.0), ((0, 2.5, 5.05), PI, 2.8), ((2.22, .4, 5.05), PI / 2, 2.8), ((-2.22, .4, 5.05), -PI / 2, 2.8)):
        with moved(m, mat(at, (0, 0, yaw))): m.box((w + .5, .3, 2.1), (0, .06, -.25), bevel=.12, **I_); m.box((w, .3, 1.6), (0, -.06, 0), bevel=.10, **GB); m.slab([(-w * .32, .15), (-w * .16, .15), (w * .02, 1.4), (-w * .14, 1.4)], .05, (0, -.2, 0), (PI / 2, 0, 0), bevel=0, col="white")
    for s in (-1, 1): ear(m, (s * 1.4, .4, 7.7), 1.6, 1.8, 1.0, (0, s * .2, 0), "amber", inner="tpink")
    m.cyl(.5, .5, (0, .4, 7.85), n=10, bevel=.1, **I_); glow(m); m.ball((.45, .45, .5), (0, .4, 8.5), sub=2, col="torange", hi="star_hi", lo="torange"); [m.ball((.42, .24, .42), (s * 1.85, -4.55, 4.0), sub=2, col="star_hi", hi="white", lo="star") for s in (-1, 1)]; [m.ball((.28, .14, .28), (s * 1.7, 6.32, 3.1), sub=1, col="tred", hi="tred_hi", lo="tred") for s in (-1, 1)]; m.on("Main")
    [m.cyl(.58, .55, (s * 1.85, -3.95, 4.0), (PI / 2, 0, 0), n=12, bevel=.08, **I_) for s in (-1, 1)]
    # engine: ribs, pipes, a grille at the back
    m.box((3.9, 2.9, 1.9), (0, 4.3, 3.8), bevel=.3, **KW("torange")); [m.box((3.95, .3, 1.5), (0, y, 4.0), bevel=.08, **I_) for y in (3.4, 4.2, 5.0)]; m.box((3.2, .3, 1.7), (0, 5.75, 3.0), bevel=.1, **I_); [m.box((2.8, .18, .22), (0, 5.95, 3.2 + .36 * i), bevel=.05, **KW("hull")) for i in range(4)]
    for s in (-1, 1): m.tube([(s * 1.3, 4.2, 5.5), (s * 1.3, 4.2, 7.6), (s * 1.3, 4.7, 8.3), (s * 1.3, 5.3, 8.4)], [.34, .34, .34, .42], 8, "iron", hi="iron_hi", lo="iron_lo"); m.lathe([(.42, 0), (.5, .1), (.5, .35), (.42, .45)], (s * 1.3, 4.2, 6.3), n=8, smooth=False, **KW("gold")); m.paw(.85, (s * 2.33, -2.9, 3.0), (PI / 2, 0, s * PI / 2), .12, "white")
    # neck, gear ring, drill head with a spiral blade
    m.cyl(1.75, 1.0, (0, -4.3, 3.0), (PI / 2, 0, 0), n=14, bevel=.12, **I_); C_ = mat((0, -5.2, 3.0), (PI / 2, 0, 0))
    with moved(m, C_):
        m.lathe([(0, 0), (2.5, 0), (2.7, .2), (2.7, .75), (2.45, .95), (0, .95)], n=18, smooth=False, **KW("gold")); [m.box((.55, .5, .6), (2.75 * cos(a), 2.75 * sin(a), .18), (0, 0, a), bevel=.1, **KW("gold")) for a in (TAU * i / 12 for i in range(12))]
        R_ = lambda h: 2.25 * (1 - h / 6.2) ** .85 + .02; m.lathe([(R_(h), .9 + h) for h in (0, 1.2, 2.4, 3.6, 4.8, 5.7)] + [(0, 7.1)], n=16, smooth=True, col="hull", hi="hull_hi", lo="iron_hi"); vs, cs, fs = [], [], []; K = 58
        for i in range(K + 1):
            t = i / K; h = 5.7 * t; a = t * TAU * 3.4; r = R_(h); w = .62 * (1 - .72 * t); vs += [(cos(a) * (r - .1), sin(a) * (r - .1), .75 + h), (cos(a) * (r + w), sin(a) * (r + w), 1.0 + h), (cos(a) * (r - .1), sin(a) * (r - .1), 1.3 + h)]; cs += [P["iron_lo"], P["hull_hi"], P["iron"]]
        fs = [f for i in range(K) for f in ([3 * i, 3 * i + 3, 3 * i + 4, 3 * i + 1], [3 * i + 1, 3 * i + 4, 3 * i + 5, 3 * i + 2])]; raw(m, vs, fs, cs)
    for s in (-1, 1): m.tube([(s * 2.0, -1.4, 3.9), (s * 2.35, -4.9, 3.9)], .24, 7, **KW("hull")); m.tube([(s * 2.0, -1.4, 3.9), (s * 2.18, -3.1, 3.9)], .36, 7, **I_)      # pushing arms
    [m.box((.9, .14, .14), (-2.62, y, h), bevel=.03, **KW("hull")) for y, h in ((.4, 3.5), (.4, 4.1))]; m.box((4.62, .2, .5), (0, -4.42, 1.7), bevel=.05, **I_)
    [m.box((.42, .06, .5), (x, -4.54, 1.7), (0, .5, 0), bevel=0, **KW("star")) for x in (-1.8, -1.0, -.2, .6, 1.4)]; rocks_(m, ((1.9, -10.6, 2.0), (-1.8, -11.4, 2.3), (.2, -13.2, 2.8), (3.6, -12.4, 1.3)), "crock"); [ball2(m, (.36, .34, .3), p, "gold") for p in ((-.6, -10.6, .2), (.8, -11.6, .3), (-3.2, -10.4, .2))]; return m
def planter(name, R, h, n=16, sq=1.0):
    """a castle flower pot: foot, belly, gold band, thick lip, earth inside"""
    m = Model(name, 401); S = K3_("castle"); G = KW("gold"); L = K3_("clilac")
    m.lathe([(R * .72, -.4), (R * .72, .16), (R * .6, .3)], n=n, smooth=False, sy=sq, **L); m.lathe([(R * .56, .22), (R * .74, h * .32), (R * .93, h * .72), (R * .95, h * .82)], n=n, smooth=False, sy=sq, **S)
    m.lathe([(R * .80, h * .44), (R * .87, h * .46), (R * .91, h * .58), (R * .87, h * .60)], n=n, smooth=False, sy=sq, **G); m.lathe([(R * .93, h * .78), (R * 1.08, h * .82), (R * 1.08, h * .98), (R * 1.0, h * 1.04), (R * .86, h * 1.04), (R * .84, h * .92)], n=n, smooth=False, sy=sq, **L)
    m.lathe([(R * .86, h * .93), (R * .45, h * .99), (0, h * 1.02)], n=n, sy=sq, col="soil", hi="B98262", lo="soil_lo"); m.paw(h * .17, (0, -R * .955 * sq - .02, h * .72 - .0), (PI / 2 - .30, 0, 0), .10, "gold"); return m
def K3_(n): return dict(col=n, hi=n + "_hi", lo=n + "_lo") if n in P else dict(col="stone", hi="stone_hi", lo="stone_lo")
P.update({k: hx(v) for k, v in dict(castle="E9DEEA", castle_hi="FFFAF6", castle_lo="B9A6CF", clilac="C6AEE6", clilac_hi="E8DAFB", clilac_lo="8F76BE").items() if k not in P})
def trough():
    """the long pot of the hedge cats"""
    m = Model("RoyalTrough", 403); m.box((7.2, 3.9, .5), (0, 0, -.35), bevel=.14, **K3_("clilac")); m.box((6.4, 3.3, 1.5), (0, 0, .1), bevel=.2, taper=1.08, **K3_("castle")); m.box((6.95, 3.7, .24), (0, 0, .72), bevel=.07, **KW("gold")); m.box((7.4, 4.1, .45), (0, 0, 1.5), bevel=.16, **K3_("clilac")); m.box((6.5, 3.3, .3), (0, 0, 1.82), bevel=.12, **KW("leaf")); [ball2(m, (.42, .42, .42), (sx * 3.5, sy * 1.85, 1.9), "gold") for sx in (-1, 1) for sy in (-1, 1)]; m.paw(.42, (0, -1.80, .95), (PI / 2, 0, 0), .10, "gold"); return m
H_ = dict(CavernDrill=drill, RoyalPlanter=lambda: planter("RoyalPlanter", 2.0, 1.9), RoyalPlanterBig=lambda: planter("RoyalPlanterBig", 3.6, 2.6, 20), RoyalTrough=trough)
if __name__ == "__main__": main(os.environ.get("SHEET", "zone_h"), H_, px=440, cols=4, views=eval(os.environ.get("VIEWS", "((-28, 22), (150, 22))")))
