# Living room and bedroom furniture of the houses, four looks each. Run: blender -b -t 3 --factory-startup -P home_a.py -- [Names] --sheet
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from homekit import *
def M_(kind, t, seed=0): return Model(kind + ("Basic", "Cozy", "Fancy", "Royal")[t], 900 + t * 7 + seed)
def sofa(t, w=12.0, kind="Sofa"):
    m = M_(kind, t); s = S[t]; one = kind == "Armchair"; d = 5.2 if not one else 5.0; n = 1 if one else (2 if t in (0, 2) else 3); aw = 1.35
    legs(m, t, w - 1.4, d - 1.4, .9, .34); bk = 4.6 if t < 2 else 5.2
    if t == 0:
        m.box((w - .3, d - .5, .55), (0, 0, .75), bevel=.14, **OAK); m.box((w * .9, .35, 3.6), (0, d / 2 - .35, 1.2), bevel=.12, **OAK)
        for q in (-1, 1): x = q * (w / 2 - .45); m.box((.6, .6, 3.6), (x, -d / 2 + .6, 0), bevel=.14, **OAK); m.box((.6, .6, 4.6), (x, d / 2 - .5, 0), bevel=.14, **OAK); m.box((.9, d - .1, .5), (x, 0, 3.5), bevel=.16, col="wood_hi", hi="wood_hi", lo="wood")
        seatcloth(m, w - 2, d - 1.0, 1.25, 0, -.25, 1.2, BLUE, n); q = (w - 2) / n
        for i in range(n): soft(m, (q * .97, 1.3, 3.3), (-w / 2 + 1 + q * (i + .5), d / 2 - 1.2, 2.2), (-.16, 0, 0), e=.36, **BLUE)
        pillow(m, 1.9, (-w / 2 + 2.3 if not one else 0, .1, 2.35), (-.3, 0, .15), BUT); 
        if not one: pillow(m, 1.8, (w / 2 - 2.3, .1, 2.35), (-.3, 0, -.2), CREAM)
    elif t == 1:
        soft(m, (w - .8, d - .3, 1.7), (0, 0, .6), e=.3, **PINK); back(m, 1, w - .7, 5.4, 1.5, d / 2, 1.4, PINK, BLUSH); seatcloth(m, w - 2.6, d - 1.4, 1.1, 0, -.45, 1.75, BLUSH, n)
        for q in (-1, 1):      # arms = big paws
            x = q * (w / 2 - .75); m.tube([(x, d / 2 - .7, 2.5), (x, -d / 2 + .9, 2.5)], [1.0, 1.0], 12, **PINK); m.ball((1.12, .95, 1.15), (x, -d / 2 + .7, 2.45), sub=2, **BLUSH); [m.ball((.36, .3, .4), (x + e * .52, -d / 2 - .1, 2.72 + (.25 if e == 0 else 0)), sub=1, **PINK) for e in (-1, 0, 1)]; m.ball((.5, .25, .4), (x, -d / 2 - .15, 2.12), sub=1, **PINK)
        if not one: pillow(m, 1.9, (-w * .28, .5, 2.8), (-.25, 0, 0), ROSE, 1); pillow(m, 1.9, (w * .28, .5, 2.8), (-.25, 0, 0), CREAM, 1)
    elif t == 2:
        soft(m, (w - .6, d - .4, 1.3), (0, 0, .8), e=.35, **LILA); rim(m, [(a, b) for a, b in rr(w - .4, d - .2, 1.0, 3, .1 - d / 2)], .3, .3, (0, 0, .75), (0, 0, 0), **GOLD); back(m, 2, w - .6, 5.9, 1.1, d / 2, 1.4, LILA, WHITE); seatcloth(m, w - 2.4, d - 1.2, 1.0, 0, -.3, 1.75, S[2]["two"], n)
        for q in (-1, 1): x = q * (w / 2 - .7); m.tube([(x * .97, d / 2 - .8, 3.4), (x, .3, 2.9), (x, -d / 2 + .8, 2.5)], [.85, .75, .7], 12, **LILA); up(m, oval(.8, .8, 14), .3, (x, -d / 2 + .3, 2.5), bevel=.1, **GOLD); m.ball((.4, .2, .4), (x, -d / 2, 2.5), sub=2, **WHITE)
        if not one: [pillow(m, 1.0, (e * w * .31, .1, 2.65), (0, 0, e * .25), WHITE, 2) for e in (-1, 1)]
    else:
        m.box((w - .4, d - .4, .8), (0, 0, .9), bevel=.2, **GOLD); back(m, 3, w - .5, 6.6, 1.2, d / 2, 1.5, VIOL, GOLD); K_ = K("8A4FC8"); seatcloth(m, w - 2.8, d - 1.2, 1.2, 0, -.3, 1.55, K_, n)
        for q in (-1, 1):
            x = q * (w / 2 - .8); soft(m, (1.3, d - .6, 2.4), (x, -.05, 1.5), e=.35, **VIOL); m.tube([(x, d / 2 - .8, 3.9), (x, -d / 2 + .5, 3.9)], .7, 12, **K_); up(m, oval(.78, .78, 12), .26, (x, -d / 2 + .52, 3.9), bevel=.08, **GOLD); m.ball(.26, (x, -d / 2 + .2, 3.9), sub=1, **REDK); up(m, rr(.9, 2.0, .3), .2, (x, -d / 2 + .3, 1.6), bevel=.06, **GOLD)
        if not one: [pillow(m, 1.8, (e * w * .3, .4, 2.7), (-.25, 0, 0), BUT) for e in (-1, 1)]
    return top(m, 2.72 if t != 1 else 2.8, w / 2 - 1.9, d / 2 - 1.9, 0, -.5)
def armchair(t): return sofa(t, 6.6, "Armchair")
def coffeetable(t):
    m = M_("CoffeeTable", t)
    if t == 0: legs(m, 0, 5.6, 3.4, 2.1, .3); [m.box((6.6 / 1, 1.12, .42), (0, -1.75 + 1.165 * i, 2.1), bevel=.12, wob=.02, **(OAKL if i % 2 else OAK)) for i in range(4)]; m.box((5.6, 3.2, .25), (0, 0, .8), bevel=.08, **NUT); books(m, -1.9, -.3, 0, 1.05, .9, 1.4, 5); return top(m, 2.52, 3.0, 2.0)
    if t == 1:
        m.lathe([(1.5, 0), (1.6, .15), (.7, .5), (.6, 1.6), (1.5, 2.1)], n=14, **CREAM); lay(m, oval(2.45, 2.0, 22, -.55), .5, (0, 0, 2.1), bevel=.16, **PINK); lay(m, oval(2.05, 1.6, 22, -.55), .06, (0, 0, 2.58), bevel=.03, **BLUSH)
        for x, y in ((-2.0, 1.45), (-.75, 2.25), (.75, 2.25), (2.0, 1.45)): lay(m, oval(.78, .85, 14), .5, (x, y, 2.05), bevel=.14, **ROSE); m.tube([(x * .8, y * .8, 0), (x * .85, y * .85, 2.1)], [.3, .24], 7, **CREAM)
        return top(m, 2.64, 1.65, 1.2, 0, -.55)
    if t == 2:
        for i in range(3): a = i * 2.0944 + .5; m.tube([(math.cos(a) * 2.0, math.sin(a) * 2.0, .1), (math.cos(a) * 1.0, math.sin(a) * 1.0, 1.0), (math.cos(a) * 1.7, math.sin(a) * 1.7, 2.15)], [.24, .3, .2], 8, **GOLD); m.ball(.3, (math.cos(a) * 2.05, math.sin(a) * 2.05, .28), sub=1, **GOLD)
        m.ball(.6, (0, 0, 1.0), sub=2, **WHITE); lay(m, flowerout(2.85, 8, .1), .36, (0, 0, 2.15), bevel=.12, **WHITE); m.lathe([(2.0, 0), (2.06, .06), (1.9, .06)], (0, 0, 2.5), n=24, **GOLD); return top(m, 2.52, 1.95, 1.95)
    o = oval(3.0, 3.0, 8); legs(m, 3, 3.2, 3.2, 2.1, .3); lay(m, o, .5, (0, 0, 2.05), bevel=.14, **GOLD); lay(m, ins(o, .3), .08, (0, 0, 2.53), bevel=.03, **DEEP); m.box((3.4, 3.4, .5), (0, 0, 1.6), bevel=.1, **DEEP); return top(m, 2.62, 2.0, 2.0)
def bezel(m, o, hole, at, ath, y, k):
    """the frame in front of a screen: it covers the edges and corners of the flat picture (owner request 2026-12-27)"""
    from home_d import holed, sh
    holed(m, sh(o, *at), sh(hole, *ath), .16, (0, y, 0), bevel=.05, **k)
def tv(t):
    m = M_("Tv", t); s = S[t]
    def console(w, d, h, k):
        m.box((w, d, h), (0, 0, .5), bevel=.18, **k); legs(m, t, w - 1.2, d - .9, .6, .28); n = 2 if w < 8 else 3; [fr(m, t, w / n - .35, h - .5, -w / 2 + w / n * (i + .5), -d / 2, .75, s["light"], [(0, 0)]) for i in range(n)]
    if t == 0:
        console(7.6, 2.8, 2.0, OAK); m.box((5.4, 2.0, 4.0), (0, .1, 2.6), bevel=.4, **K("F2C46A")); up(m, rr(3.7, 3.0, .8, 4), .25, (-.6, -.85, 3.1), bevel=.1, **INK); glo(m, up, m, rr(3.2, 2.5, .7, 4), .1, (-.6, -1.06, 3.35), bevel=0, col="8FD8F0", hi="D5F6FF", lo="6FB4E8")
        bezel(m, rr(3.7, 3.0, .8, 4), rr(2.96, 2.26, .62, 6), (-.6, 3.1), (-.6, 3.47), -1.09, INK)
        for z in (5.3, 4.3): m.cyl(.36, .3, (1.95, -.85, z), FRONT, n=10, bevel=.06, **CREAM)
        [m.box((1.0, .16, .14), (1.95, -.92, 3.1 + .28 * i), bevel=0, **NUT) for i in range(3)]; [m.tube([(0, .3, 6.5), (q * 1.4, .3, 8.0)], .09, 5, **INK) or m.ball(.2, (q * 1.4, .3, 8.1), sub=1, **CORAL) for q in (-1, 1)]
    elif t == 1:
        console(7.8, 2.8, 1.8, CREAM); up(m, rr(6.6, 4.5, 1.3, 5), 1.3, (0, .7, 2.9), bevel=.3, **PINK); m.box((2.4, 1.2, .5), (0, 0, 2.3), bevel=.12, **ROSE); ears2(m, 6.6, 7.0, 0, 1.7, PINK, spread=.33); up(m, rr(5.6, 3.5, .62, 4), .16, (0, -.55, 3.4), bevel=.06, **INK); glo(m, up, m, rr(5.2, 3.1, .5, 4), .08, (0, -.68, 3.6), bevel=0, col="FFC4DC", hi="FFE9F2", lo="C9B4F5")
        bezel(m, rr(5.6, 3.5, .62, 4), rr(4.9, 2.8, .62, 6), (0, 3.4), (0, 3.75), -.7, INK)
        [m.tube([(q * 3.2, -.4, 4.7 + e * .35), (q * 4.2, -.5, 4.75 + e * .7)], .07, 5, **CREAM) for q in (-1, 1) for e in (-1, 0, 1)]
    elif t == 2:
        lay(m, rr(8.0, 2.8, 1.35, 5, -1.4), 1.5, (0, 0, .8), bevel=.16, **WHITE); legs(m, 2, 6, 1.8, .9, .28); rim(m, rr(8.1, 2.9, 1.4, 5, -1.45), .2, .2, (0, 0, 2.2), (0, 0, 0), **GOLD); [up(m, shellout(1.7, 1.0, 5), .16, (x, -1.38, 1.05), bevel=.05, **GOLD) for x in (-1.6, 1.6)]
        m.lathe([(1.2, 0), (1.25, .15), (.3, .35), (.25, 1.0)], (0, 0, 2.35), n=14, **GOLD); up(m, rr(7.6, 4.6, .5), .5, (0, .3, 3.1), bevel=.14, **GOLD); glo(m, up, m, rr(7.0, 4.0, .35), .1, (0, -.2, 3.4), bevel=0, col="B9A5F5", hi="FFD9EE", lo="7FB0F0")
        bezel(m, rr(7.36, 4.36, .4), rr(6.76, 3.76, .5, 6), (0, 3.22), (0, 3.52), -.24, GOLD)
    else:
        m.box((8.4, 3.0, 1.9), (0, 0, .2), bevel=.2, **DEEP); m.box((8.7, 3.2, .35), (0, 0, 2.0), bevel=.1, **GOLD); pawp(m, .7, (0, -1.5, 1.15), h=.14, **GOLD); up(m, rr(7.8, 5.6, .3), .9, (0, .9, 2.35), bevel=.16, **GOLD); glo(m, up, m, rr(6.0, 4.2, .2), .1, (0, 0, 3.0), bevel=0, col="FFE3A0", hi="FFF6D8", lo="FFB6C8")
        bezel(m, rr(6.44, 4.64, .3), rr(5.76, 3.96, .5, 6), (0, 2.78), (0, 3.12), -.04, GOLD)
        for q in (-1, 1):
            for i in range(4): x = q * (2.35 + .42 * i); m.tube([(x, -.1 - .12 * (i % 2), 7.6), (x + q * .15, -.12 - .12 * (i % 2), 5.2), (x + q * .3, -.1, 2.4)], [.3, .26, .32], 7, **REDK)
            m.ball(.32, (q * 3.7, -.4, 4.3), sub=1, **GOLD)
        scall(m, -3.9, 3.9, 7.9, -.35, REDK, GOLD); crown(m, (0, .4, 7.95), .95)
    return m
def scall(m, x0, x1, z, y, k1, k2, r=.5):
    n = max(1, round((x1 - x0) / (2 * r))); w = (x1 - x0) / n
    for i in range(n): up(m, [(x0 + w * (i + .5) + w * .5 * math.cos(a), r * 1.2 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 7)], .22, (0, y, z), bevel=.06, **(k1 if i % 2 else k2))
    m.box((x1 - x0 + .1, .4, .34), ((x0 + x1) / 2, y - .1, z - .08), bevel=.1, **k1)
def shelf(t):
    m = M_("Shelf", t); s = S[t]; w, d = 7.0, 2.3
    if t == 0:
        for q in (-1, 1): m.box((.4, d, 9.4), (q * (w / 2 - .2), 0, 0), bevel=.1, **OAK)
        m.box((w - .5, .2, 9.1), (0, d / 2 - .2, .15), bevel=0, **NUT); [m.box((w - .7, d - .5, .36), (0, .1, z), bevel=.08, **OAKL) for z in (.3, 3.0, 5.7)]; m.box((w + .3, d + .24, .36), (0, 0, 9.3), bevel=.1, **OAKL)      # (the boards end inside the case)
        books(m, -3.0, .4, 0, .66, 1.9, 1.4, 1); m.box((2.2, 1.6, 1.5), (1.7, 0, .66), bevel=.16, **BUT); up(m, rr(1.0, .4, .19), .1, (1.7, -.78, 1.3), bevel=.03, **NUT); books(m, -.8, 2.9, 0, 3.36, 1.8, 1.4, 2); m.ball(.75, (-2.0, 0, 4.1), sub=2, **ROSE); m.tube([(-2.7, -.2, 4.2), (-2, -.72, 4.4), (-1.3, -.2, 4.1)], .08, 5, **BLUSH); books(m, -3.0, -.6, 0, 6.06, 2.3, 1.4, 7); pot(m, .6, .9, (1.6, 0, 6.06)); [m.ball((.5, .5, .55), (1.6 + a, b, 7.35 + e), sub=1, **GREEN) for a, b, e in ((-.35, 0, 0), (.35, .1, .05), (0, -.1, .45))]
        return top(m, 9.66, 3.1, 1.0)
    if t == 1:      # a cat's head house with round holes
        o = rr(w, 8.3, 1.1, 4); up(m, o, d, (0, d / 2, .3), bevel=.2, **CREAM); ears2(m, w, 8.35, 0, 2.2, PINK, spread=.33, d=1.3); m.box((w - 1, d - .2, .4), (0, 0, 0), bevel=.1, **PINK)
        for x, z, a, b in ((-1.6, 5.7, 2.7, 2.2), (1.6, 5.7, 2.7, 2.2), (-1.6, 3.2, 2.7, 2.0), (1.6, 3.2, 2.7, 2.0), (0, .75, 5.9, 2.0)):
            up(m, [(p + x, q) for p, q in rr(a, b, .6, 4)], .06, (0, -d / 2 + .02, z), bevel=0, **K("D9A6C8")); rim(m, [(p + x, q) for p, q in rr(a + .3, b + .3, .7, 4)], .24, .3, (0, -d / 2 + .03, z - .15), bevel=.08, **PINK)
        books(m, -2.7, -.6, -d / 2 - .1, 5.85, 1.5, .5, 11); kitty(m, (1.6, -d / 2 - .15, 5.85), .5, ROSE); books(m, .5, 2.6, -d / 2 - .1, 3.35, 1.35, .5, 13); m.ball((.55, .4, .55), (-1.6, -d / 2 - .1, 3.9), sub=2, **BLUE); books(m, -2.6, .6, -d / 2 - .1, .9, 1.4, .5, 14); block(m, heart(.6), .4, (1.7, -d / 2, 1.6), FRONT, bevel=.1, **ROSE); face(m, -d / 2 - .02, 8.15, .5); return m
    if t == 2:
        for q in (-1, 1): m.lathe([(.5, 0), (.5, .3), (.3, .5), (.26, 7.4), (.45, 7.7), (.45, 8.0)], (q * 3.1, 0, 0), n=10, **GOLD); m.ball(.42, (q * 3.1, 0, 8.3), sub=2, **WHITE)
        up(m, shellout(5.6, 3.0, 7, .1), .3, (0, 1.0, 7.4), bevel=.1, **LILA); m.box((5.8, .15, 7.0), (0, 1.0, .6), bevel=0, **S[2]["two"])
        for z in (.5, 2.9, 5.2, 7.5): lay(m, rr(6.6, 2.2, .5, 4, -1.1), .3, (0, 0, z), bevel=.1, **WHITE); m.tube([(-3, -1.12, z + .15), (3, -1.12, z + .15)], .1, 5, **GOLD)
        books(m, -2.6, .8, 0, .8, 1.7, 1.3, 21); books(m, -.4, 2.6, 0, 3.2, 1.6, 1.3, 22); m.lathe([(.3, 0), (.6, .5), (.3, 1.1), (.45, 1.35)], (-1.8, 0, 3.2), n=12, **PINK); [blossom(m, (-1.8 + a, b, 4.8 + e), .3, WHITE) for a, b, e in ((-.3, 0, 0), (.3, 0, .1), (0, -.2, .3))]; m.ball(.7, (-1.5, 0, 6.3), sub=2, **BLUE); m.lathe([(.5, 0), (.2, .15), (.1, .2)], (-1.5, 0, 5.5), n=10, **GOLD); books(m, .2, 2.6, 0, 5.5, 1.6, 1.3, 23); return m
    for q in (-1, 1): m.box((.9, 1.9, 9.2), (q * 3.1, 0, .3), bevel=.14, **VIOL); m.box((1.15, 2.2, .7), (q * 3.1, 0, 0), bevel=.14, **GOLD); m.box((1.15, 2.2, .5), (q * 3.1, 0, 9.0), bevel=.14, **GOLD); [m.box((.14, .12, 7.6), (q * 3.1 + e, -.98, 1.1), bevel=0, **GOLD) for e in (-.2, .2)]
    m.box((5.4, .2, 9.0), (0, .8, .2), bevel=0, **DEEP); up(m, [(3.7, 0), (3.7, .4), (0, 1.9), (-3.7, .4), (-3.7, 0)], 2.0, (0, 1.0, 9.5), bevel=.16, **VIOL); m.ball((.5, .2, .5), (0, -1.0, 10.2), sub=2, **REDK); crown(m, (0, 0, 11.2), .7); [m.box((5.6, 1.9, .36), (0, 0, z), bevel=.08, **GOLD) for z in (.3, 3.2, 6.1)]
    books(m, -2.6, 2.0, 0, .66, 2.2, 1.4, 31); books(m, .2, 2.6, 0, 3.56, 2.1, 1.4, 32); books(m, -2.6, .6, 0, 6.46, 2.2, 1.4, 33); m.lathe([(.5, 0), (.2, .3), (.7, 1.0), (.6, 1.3)], (-1.3, 0, 3.56), n=12, **GOLD); kitty(m, (1.7, 0, 6.46), .6, GOLD, k2=GOLD); return m
def lamp(t):
    m = M_("Lamp", t)
    if t == 0:
        for i in range(3): a = i * 2.0944 + .52; m.tube([(math.cos(a) * 1.3, math.sin(a) * 1.3, 0), (math.cos(a) * .1, math.sin(a) * .1, 6.6)], [.17, .15], 7, **OAK)
        m.cyl(.4, .4, (0, 0, 6.4), n=10, **NUT); m.lathe([(1.75, 6.9), (1.8, 7.0), (1.15, 9.4), (1.1, 9.4), (1.7, 6.95)], n=18, **BUT); glo(m, m.ball, .62, (0, 0, 7.5), sub=2); return m
    if t == 1:      # the shade is a cat's head, the stem its tail
        m.lathe([(1.5, 0), (1.55, .3), (1.1, .5), (0, .6)], n=18, **PINK); m.tube([(0, 0, .4), (.5, 0, 2.0), (-.3, 0, 4.2), (.1, 0, 6.8)], [.3, .26, .24, .24], 9, **CREAM); glo(m, soft, m, (3.0, 2.6, 2.4), (0, 0, 6.8), e=.75, col="FFEFC8", hi="FFF8E4", lo="FFDCA8"); ears2(m, 3.0, 8.65, 0, 1.15, PINK, spread=.3); face(m, -1.27, 7.9, .8); m.lathe([(1.2, 6.8), (1.35, 6.9), (1.25, 7.05), (1.1, 7.0)], n=16, **ROSE); return m
    if t == 2:      # three glowing bellflowers
        m.lathe([(1.35, 0), (1.4, .2), (.5, .55), (.22, .9)], n=16, **GOLD); m.tube([(0, 0, .7), (0, 0, 6.2)], .2, 8, **GOLD)
        for i, (a, h) in enumerate(((.4, 8.6), (2.6, 9.4), (4.6, 7.8))):
            x, y = math.cos(a), math.sin(a); m.tube([(0, 0, 5.6), (x * .5, y * .5, h - .6), (x * 1.0, y * 1.0, h), (x * 1.35, y * 1.35, h - .5)], [.18, .15, .13, .12], 7, **GOLD); leafup(m, (x * .1, y * .1, 4.6 + i * .5), a + 1, 1.0, .5); p = (x * 1.35, y * 1.35, h - 2.0); m.lathe([(.95, 0), (.98, .06), (.62, .5), (.55, 1.0), (.2, 1.5), (0, 1.55)], p, n=12, **LILA); glo(m, m.ball, (.62, .62, .4), (p[0], p[1], p[2] + .12), sub=2)
        return m
    m.lathe([(1.5, 0), (1.5, .3), (.7, .6), (.3, 1.2), (.45, 3.0), (.25, 3.3), (.22, 6.4), (.5, 6.7), (.3, 7.0)], n=12, **GOLD); crown(m, (0, 0, 7.0), .7)
    for i in range(5):
        a = i * 1.2566 + .3; x, y = math.cos(a), math.sin(a); m.tube([(0, 0, 6.2), (x * .8, y * .8, 5.7), (x * 1.4, y * 1.4, 6.2), (x * 1.45, y * 1.45, 6.8)], .13, 6, **GOLD); m.cyl(.42, .16, (x * 1.45, y * 1.45, 6.75), n=8, bevel=.03, **GOLD); m.cyl(.24, .9, (x * 1.45, y * 1.45, 6.9), n=8, bevel=.04, **CREAM); glo(m, m.ball, (.2, .2, .42), (x * 1.45, y * 1.45, 8.1), sub=1); m.ball((.15, .15, .3), (x * 1.0, y * 1.0, 5.35), sub=1, **LILA)
    return m
def plant(t):
    m = M_("Plant", t)
    if t == 0:
        pot(m, 1.35, 2.0)
        for i in range(9): leafup(m, (0, 0, 1.8), i * 2.4, 1.7 + .25 * (i % 3), 1.5, droop=.55, up_=1.3 + .45 * (i % 4))
        return m
    if t == 1:
        pot(m, 1.45, 2.1, k=BLUSH, lip=False); ears2(m, 2.6, 1.9, -.6, .9, BLUSH, spread=.32, d=.5); face(m, -1.3, 1.2, .75); m.tube([(0, 0, 1.8), (.25, 0, 3.2), (-.1, 0, 4.4)], [.34, .28, .2], 8, col="bark", hi="bark_hi", lo="bark_lo"); m.tube([(.2, 0, 3.0), (.9, .2, 4.0)], [.2, .12], 6, col="bark", hi="bark_hi", lo="bark_lo")
        m.leaves((-.2, 0, 5.0), (1.5, 1.4, 1.15), 150, .7, "blossom", "blossom_hi", "blossom_lo"); m.leaves((1.1, .2, 4.4), (.85, .85, .7), 70, .6, "blossom", "blossom_hi", "blossom_lo"); return m
    if t == 2:      # a hedge cat in an urn
        m.lathe([(.9, 0), (.95, .25), (.45, .6), (.5, .9), (1.3, 1.5), (1.5, 2.1), (1.55, 2.3), (1.25, 2.3), (0, 2.2)], n=16, **WHITE); m.lathe([(1.5, 0), (1.62, .1), (1.5, .2)], (0, 0, 2.15), n=16, **GOLD); G = dict(col="leaf", hi="leaf_hi", lo="leaf_lo")
        m.leaves((0, 0, 3.4), (1.25, 1.15, 1.35), 150, .55); m.leaves((0, -.1, 5.2), (1.15, 1.0, .95), 130, .5); [ear(m, (q * .65, -.1, 5.85), .85, .95, .55, (0, q * .25, 0), inner="blossom", **G) for q in (-1, 1)]; [m.ball(.12, (q * .42, -1.12, 5.35), sub=1, **INK) for q in (-1, 1)]; m.ball(.13, (0, -1.16, 5.1), sub=1, **PINK); m.lathe([(1.0, 4.45), (1.12, 4.55), (1.0, 4.68)], n=14, **GOLD); return m
    m.lathe([(1.2, 0), (1.25, .3), (.8, .55), (1.5, 1.3), (1.6, 2.0), (1.4, 2.4), (1.55, 2.6), (1.3, 2.6), (0, 2.5)], n=12, smooth=False, **VIOL); m.lathe([(1.62, 0), (1.72, .14), (1.6, .28)], (0, 0, 1.75), n=12, **GOLD); m.lathe([(1.22, 0), (1.32, .12), (1.2, .28)], n=12, **GOLD); pawp(m, .5, (0, -1.5, 1.2), h=.2, **GOLD); m.tube([(0, 0, 2.4), (.3, 0, 4.2), (0, 0, 6.2)], [.4, .32, .26], 9, col="gold_lo", hi="gold", lo="bark")
    for i in range(9): leafup(m, (0, 0, 6.1), i * 2.4, 2.5, .8, ("leaf_teal", "leaf_teal", "leaf_teal_hi"), droop=1.05 - .2 * (i % 2), up_=.75 + .3 * (i % 3))
    return m
def flat(m): return note(m, Flat=True)
def rug(m, o, k, h=.1, z=0, bev=.03): lay(m, o, h, (0, 0, z), bevel=bev, **k)
def roundrug(t):
    m = M_("RoundRug", t); r = 7.4
    if t == 0: [m.lathe([(q, z), (q - .06, z + .07), (max(q - 1.3, 0), z + .07)] if q > 2.5 else [(q, z), (q - .06, z + .07), (0, z + .07)], n=40, smooth=False, **k) for q, z, k in ((r, 0, BLUE), (6.1, .03, CREAM), (4.8, .06, BLUE), (3.5, .09, CREAM), (2.2, .12, BLUE))]
    elif t == 1:      # a cat's face
        o = [(a, b * .86 - .6) for a, b in oval(6.6, 6.6, 36)]
        for q in (-1, 1): e = [(q * 6.0, 1.6), (q * 5.4, 7.0), (q * 1.8, 4.8)][::q]; rug(m, e, PINK); rug(m, [(q * 5.3, 3.0), (q * 5.0, 5.9), (q * 2.9, 4.7)][::q], BLUSH, .1, .04)
        rug(m, o, PINK, .12); rug(m, ins(o, .6), CREAM, .1, .05); [lay(m, oval(.75, 1.0, 14, .4) if 0 else [(x + q * 2.5, y + .5) for x, y in oval(.7, .95, 14)], .06, (0, 0, .13), bevel=.02, **INK) for q in (-1, 1)]; [lay(m, [(x + q * 4.1, y - 1.5) for x, y in oval(.95, .6, 14)], .06, (0, 0, .13), bevel=.02, **PINK) for q in (-1, 1)]; lay(m, [(x, y - .9) for x, y in oval(.6, .42, 12)], .07, (0, 0, .13), bevel=.02, **ROSE)
        for q in (-1, 1): m.tube([(0, -1.2, .16), (q * .5, -1.9, .16), (q * 1.2, -1.7, .16)], .1, 4, **INK)
    elif t == 2: rug(m, flowerout(r, 10, .1, 5), LILA, .1); rug(m, flowerout(r - .7, 10, .1, 5), CREAM, .1, .04); rug(m, flowerout(4.4, 10, .1, 5), LILA, .1, .08); rug(m, flowerout(3.9, 10, .1, 5), BLUSH, .1, .11); m.paw(1.9, (0, 0, .15), h=.1, **GOLD)
    else: rug(m, oval(r, r, 40), GOLD, .1); rug(m, oval(r - .4, r - .4, 40), DEEP, .1, .04); rug(m, star5(6.4, .74, 12), GOLD, .1, .08); rug(m, star5(5.9, .74, 12), VIOL, .1, .11); rug(m, oval(3.2, 3.2, 28), GOLD, .1, .14); rug(m, oval(2.9, 2.9, 28), DEEP, .1, .16); m.paw(1.7, (0, 0, .2), h=.1, **GOLD)
    return flat(m)
def rugs(t):
    m = M_("Rug", t); w, d = 9.4, 8.6 if t == 0 else 9.0
    if t == 0:
        for i in range(7): lay(m, [(-w / 2, 0), (w / 2, 0), (w / 2, 1.05), (-w / 2, 1.05)], .1, (0, -3.68 + 1.05 * i, 0), bevel=.03, **(BLUE, CREAM, ROSE, CREAM, BUT, CREAM, BLUE)[i])
        [lay(m, rr(.42, .7, .15), .06, (-w / 2 + .5 + i * .84, y, .01), bevel=.02, **CREAM) for i in range(11) for y in (-4.3, 3.6)]
    elif t == 1: rug(m, [(a * 1.1, b * .82 - 1.0) for a, b in oval(4.0, 4.0, 28)], PINK, .12); rug(m, [(a * 1.1, b * .82 - 1.0) for a, b in oval(3.4, 3.4, 28)], BLUSH, .1, .06); [(rug(m, [(a + x, b + y) for a, b in oval(1.25, 1.5, 18)], PINK, .12), rug(m, [(a + x, b + y) for a, b in oval(.85, 1.1, 16)], BLUSH, .1, .06)) for x, y in ((-3.4, 2.0), (-1.25, 3.3), (1.25, 3.3), (3.4, 2.0))]
    elif t == 2: rug(m, oval(4.7, 4.4, 36), GOLD, .1); rug(m, oval(4.4, 4.1, 36), LILA, .1, .04); rug(m, oval(3.7, 3.4, 36), CREAM, .1, .07); [lay(m, [(a * .5 + math.cos(q) * 2.7, b * .5 + math.sin(q) * 2.45) for a, b in heart(1)], .08, (0, 0, .12), bevel=.02, **PINK) for q in np.linspace(0, 2 * PI, 9)[:-1]]; lay(m, star5(1.4), .1, (0, 0, .12), bevel=.03, **GOLD)
    else: rug(m, rr(w, d, .3, 3, -d / 2), GOLD, .1); rug(m, rr(w - .7, d - .7, .3, 3, -d / 2 + .35), REDK, .1, .04); rug(m, rr(w - 1.7, d - 1.7, 1.4, 4, -d / 2 + .85), GOLD, .1, .08); rug(m, rr(w - 2.0, d - 2.0, 1.3, 4, -d / 2 + 1.0), DEEP, .1, .1); m.paw(1.8, (0, 0, .18), h=.1, **GOLD); [lay(m, [(a + x * 3.8, b + y * 3.6) for a, b in star5(.45, .5, 4)], .08, (0, 0, .13), bevel=.02, **GOLD) for x in (-1, 1) for y in (-1, 1)]
    return flat(m)
def bed(t):
    m = M_("Bed", t); s = S[t]; w, d = 8.6, 12.6      # the head at +y
    y0, y1 = -d / 2, d / 2
    if t == 0:
        for x in (-1, 1): m.box((.8, .8, 5.6), (x * (w / 2 - .4), y1 - .4, 0), bevel=.18, **OAK); m.ball(.55, (x * (w / 2 - .4), y1 - .4, 5.9), sub=2, **OAKL); m.box((.8, .8, 3.0), (x * (w / 2 - .4), y0 + .4, 0), bevel=.18, **OAK); m.ball(.5, (x * (w / 2 - .4), y0 + .4, 3.2), sub=2, **OAKL); m.box((.5, d - 1.2, .9), (x * (w / 2 - .4), 0, 1.0), bevel=.12, **OAK)
        [m.box((w - 1, .4, .8), (0, y1 - .4, z), bevel=.12, **OAKL) for z in (2.6, 3.7, 4.8)]; m.box((w - 1, .4, .9), (0, y0 + .4, 1.6), bevel=.12, **OAKL); soft(m, (w - 1.0, d - 1.4, 1.5), (0, 0, 1.3), e=.25, **CREAM); soft(m, (w - .7, d * .66, 1.35), (0, y0 + .6 + d * .33, 1.65), e=.22, **BLUE)
        n = 0
        for i in range(4):
            for j in range(4): n += 1; k = (CREAM, ROSE, BUT, SKYB)[(i + j * 3) % 4]; m.box((1.65, 1.65, .12), (-2.7 + 1.8 * i, y0 + 1.9 + 1.8 * j, 2.94), bevel=.05, **k)
        [soft(m, (3.2, 2.0, 1.1), (x * 1.9, y1 - 1.9, 2.6), (.18, 0, 0), e=.5, **WHITE) for x in (-1, 1)]; z = 3.06
    elif t == 1:
        soft(m, (w, d - .4, 1.9), (0, 0, .5), e=.22, **PINK); legs(m, 1, w - 1.6, d - 2, .8, .36); back(m, 1, w, 6.6, 1.2, y1, .6, PINK, BLUSH); soft(m, (w - .9, d - 1.8, 1.3), (0, -.3, 1.8), e=.25, **CREAM); soft(m, (w - .5, d * .6, 1.25), (0, y0 + .5 + d * .3, 2.1), e=.22, **BLUSH); m.box((w - .9, .9, .3), (0, y0 + .5 + d * .59, 3.12), bevel=.12, **WHITE); m.paw(1.7, (0, -2.6, 3.26), h=.14, **PINK)
        for x in (-1, 1): soft(m, (2.0, 1.7, 1.9), (x * 3.0, y0 + .5, .5), e=.6, **PINK); [m.ball((.32, .3, .38), (x * 3.0 + e * .55, y0 - .32, 1.6 + .2 * (e == 0)), sub=1, **BLUSH) for e in (-1, 0, 1)]
        soft(m, (5.6, 2.1, 1.2), (0, y1 - 2.4, 2.8), (.2, 0, 0), e=.5, **WHITE); pillow(m, 2.3, (0, y1 - 3.3, 3.2), (-.35, 0, 0), ROSE, 1); z = 3.36
    elif t == 2:
        lay(m, rr(w, d - .8, 2.2, 5, y0 + .3), 1.3, (0, 0, .7), bevel=.2, **WHITE); legs(m, 2, w - 2, d - 3, .8, .4); rim(m, rr(w + .1, d - .7, 2.2, 5, y0 + .25), .25, .3, (0, 0, 1.6), (0, 0, 0), **GOLD); back(m, 2, w + .2, 7.4, 1.1, y1, .7, LILA, WHITE); soft(m, (w - .8, d - 1.8, 1.3), (0, -.1, 1.9), e=.3, **WHITE); soft(m, (w - .3, d * .62, 1.4), (0, y0 + .6 + d * .31, 2.1), e=.26, **LILA)
        for i in range(7): x = -w / 2 + .75 + (w - 1.5) * i / 6; m.ball((.62, .4, .55), (x, y0 + .9 + d * .61, 3.3), sub=1, **WHITE)
        [soft(m, (3.0, 1.9, 1.1), (x * 1.8, y1 - 2.4, 2.9), (.2, 0, 0), e=.5, **S[2]["two"]) for x in (-1, 1)]; m.tube([(-1.8, y1 - 3.7, 3.7), (1.8, y1 - 3.7, 3.7)], .55, 12, **GOLD); z = 3.5
    else:
        m.box((w - .2, d - .3, 1.6), (0, 0, .4), bevel=.22, **DEEP); m.box((w + .1, d, .35), (0, 0, 1.7), bevel=.1, **GOLD); back(m, 3, w - 1.2, 6.8, .9, y1 - .1, 1.8, VIOL, GOLD); soft(m, (w - .9, d - 1.4, 1.5), (0, -.2, 1.9), e=.25, **K("F6E7FF")); soft(m, (w - .4, d * .64, 1.5), (0, y0 + .5 + d * .32, 2.15), e=.22, **K("8A4FC8")); m.box((w - .7, .8, .3), (0, y0 + .5 + d * .63, 3.5), bevel=.12, **GOLD); m.paw(1.8, (0, -2.4, 3.56), h=.14, **GOLD)
        for x in (-1, 1):
            for y in (y0 + .4, y1 - .4): m.lathe([(.55, 0), (.55, .5), (.3, .9), (.26, 9.4), (.5, 9.7)], (x * (w / 2 - .2), y, 0), n=10, **GOLD); m.ball(.45, (x * (w / 2 - .2), y, 10.6), sub=2, **GOLD)
            m.box((.45, d - .3, .5), (x * (w / 2 - .2), 0, 9.6), bevel=.12, **GOLD); [m.tube([(x * (w / 2 - .2), y1 - 1.0 - .55 * i, 9.6), (x * (w / 2 - .1), y1 - .9 - .5 * i, 5.0), (x * (w / 2 - .1), y1 - .9 - .55 * i, 1.8)], [.34, .24, .36], 7, **VIOL) for i in range(4)]
        for y in (y0 + .4, y1 - .4): m.box((w, .45, .5), (0, y, 9.6), bevel=.12, **GOLD)
        scall(m, -w / 2 + .3, w / 2 - .3, 9.6, y0 + .3, VIOL, K("8A4FC8"), .6); crown(m, (0, y0 + .4, 10.0), .8); [soft(m, (3.0, 1.9, 1.2), (x * 1.8, y1 - 2.0, 3.0), (.25, 0, 0), e=.5, **CREAM) for x in (-1, 1)]; pillow(m, 1.9, (0, y1 - 3.2, 3.4), (-.3, 0, 0), BUT); z = 3.68
    return top(m, z, 3.2, 3.6, 0, -2.0)
def nightstand(t):
    m = M_("Nightstand", t); s = S[t]
    if t == 0: legs(m, 0, 2.4, 2.3, .9, .22); m.box((3.0, 2.9, 2.0), (0, 0, .8), bevel=.16, **OAK); m.box((3.4, 3.2, .35), (0, 0, 2.75), bevel=.12, **OAKL); fr(m, 0, 2.4, 1.4, 0, -1.45, 1.05, OAKL, [(0, 0)]); return top(m, 3.1, 1.55, 1.45)
    if t == 1: m.cyl(1.55, 2.7, (0, 0, .2), n=20, bevel=0, **CREAM); m.cyl(1.7, .4, (0, 0, 2.75), n=20, bevel=.14, smooth=False, **PINK); m.cyl(1.65, .35, (0, 0, 0), n=20, bevel=.1, **PINK); face(m, -1.56, 1.75, .85); ears2(m, 3.0, 2.95, 1.0, 1.0, PINK, spread=.32, d=.5); return top(m, 3.15, 1.2, .95, 0, -.4)
    if t == 2: legs(m, 2, 1.9, 1.7, 1.6, .24); lay(m, rr(3.1, 2.8, .8, 4, -1.4), 1.2, (0, 0, 1.5), bevel=.12, **WHITE); fr(m, 2, 1.9, .8, 0, -1.4, 1.7, S[2]["light"], [(0, 0)]); lay(m, flowerout(1.85, 8, .1), .3, (0, 0, 2.7), bevel=.1, **LILA); m.lathe([(1.35, 0), (1.4, .05), (1.28, .05)], (0, 0, 2.99), n=20, **GOLD); return top(m, 3.01, 1.25, 1.25)
    m.box((3.1, 2.8, 2.5), (0, 0, .4), bevel=.16, **VIOL); [m.ball(.32, (x, y, .3), sub=2, **GOLD) for x in (-1.2, 1.2) for y in (-1.1, 1.1)]; [fr(m, 3, 2.5, .95, 0, -1.4, z, DEEP, [(0, 0)]) for z in (.65, 1.75)]; m.box((3.5, 3.2, .35), (0, 0, 2.85), bevel=.1, **GOLD); m.box((3.0, 2.7, .06), (0, 0, 3.18), bevel=.02, **DEEP); return top(m, 3.24, 1.5, 1.35)
def wardrobe(t):
    m = M_("Wardrobe", t); s = S[t]; w, d = 7.4, 3.4
    if t == 0:
        legs(m, 0, w - 1, d - .9, .7, .3); m.box((w, d, 9.0), (0, 0, .6), bevel=.2, **OAK); m.box((w + .5, d + .4, .5), (0, 0, 9.5), bevel=.16, **OAKL); up(m, [(w / 2, 0), (w * .3, .7), (0, 1.0), (-w * .3, .7), (-w / 2, 0)], .5, (0, -d / 2 + .5, 9.9), bevel=.12, **OAKL)
        for q in (-1, 1): fr(m, 0, 3.3, 5.6, q * 1.75, -d / 2, 3.2, OAKL, [(-q * 1.2, 0)]); block(m, [(a + q * 1.75, b) for a, b in heart(.6)], .12, (0, -d / 2 - .2, 6.8), FRONT, bevel=.03, **NUT); fr(m, 0, 3.3, 1.8, q * 1.75, -d / 2, 1.0, OAKL, [(0, 0)])
        return top(m, 9.98, 3.2, 1.0, 0, .5)
    if t == 1:      # a big sitting cat
        o = rr(w, 9.4, 2.4, 6); up(m, o, d, (0, d / 2, .4), bevel=.3, **CREAM); ears2(m, w, 9.0, 0, 2.4, CREAM, spread=.30, d=1.4); face(m, -d / 2 - .02, 8.0, 1.5); [m.box((.12, .2, 5.9), (0, -d / 2 - .02, .9), bevel=0, **K("DDB9CE"))]; [up(m, [(a + q * 1.75, b) for a, b in rr(2.9, 5.2, .9, 5)], .22, (0, -d / 2, 1.1), bevel=.08, **BLUSH) for q in (-1, 1)]; [pawp(m, .4, (q * .62, -d / 2 - .2, 3.7), h=.2, **ROSE) for q in (-1, 1)]; m.box((w - 2.8, .5, .34), (0, -d / 2 - .1, 6.75), bevel=.12, **ROSE); m.ball(.36, (0, -d / 2 - .4, 6.8), sub=2, **GOLD); [soft(m, (1.7, 1.2, .9), (q * 1.9, -d / 2 - .2, 0), e=.7, **CREAM) for q in (-1, 1)]; m.tube([(w / 2 - .3, 1, 1.0), (w / 2 + .5, .6, 1.6), (w / 2 + .5, .3, 3.2), (w / 2 + .1, .2, 4.2)], [.42, .42, .36, .26], 9, **PINK); return m
    if t == 2:
        legs(m, 2, w - 1.2, d - 1, 1.0, .34); m.box((w, d, 7.0), (0, 0, .9), bevel=.18, **WHITE); up(m, archout(w, 3.4, 12, .2), d, (0, d / 2, 7.6), bevel=.18, **WHITE); up(m, shellout(2.4, 1.7, 5), .4, (0, -d / 2 + .1, 9.0), bevel=.1, **GOLD); m.box((w + .3, d + .3, .3), (0, 0, .85), bevel=.1, **GOLD)
        for q in (-1, 1): o = [(a + q * 1.75, b) for a, b in rr(2.9, 6.6, 1.4, 6)]; up(m, o, .16, (0, -d / 2, 1.6), bevel=.05, col="A9D8F5", hi="E4F6FF", lo="8FB8EE"); rim(m, [(a + q * 1.75, b) for a, b in rr(3.1, 6.8, 1.5, 6)], .26, .3, (0, -d / 2, 1.5), **GOLD); m.tube([(q * .16, -d / 2 - .25, 3.8), (q * .16, -d / 2 - .4, 4.5), (q * .16, -d / 2 - .25, 5.2)], .1, 6, **GOLD)
        return m
    m.box((w, d, 9.0), (0, 0, .7), bevel=.18, **DEEP); [m.ball(.45, (x, y, .42), sub=2, **GOLD) for x in (-3, 3) for y in (-1.1, 1.1)]; [m.lathe([(.4, 0), (.4, .4), (.26, .6), (.26, 7.8), (.42, 8.1), (.42, 8.5)], (q * 3.45, -d / 2, .9), n=10, **GOLD) for q in (-1, 1)]; m.box((w + .7, d + .6, .5), (0, 0, 9.5), bevel=.14, **GOLD); up(m, archout(w * .7, 1.7, 9, .1), .8, (0, -.6, 9.9), bevel=.14, **VIOL); m.ball((.45, .25, .45), (0, -1.4, 10.6), sub=2, **REDK); crown(m, (0, -1.0, 11.4), .7)
    for q in (-1, 1): fr(m, 3, 2.9, 5.2, q * 1.6, -d / 2, 3.7, VIOL, [(-q * 1.1, 0)]); fr(m, 3, 2.9, 2.0, q * 1.6, -d / 2, 1.2, VIOL, [(0, 0)]); pawp(m, .7, (q * 1.6, -d / 2 - .22, 6.9), h=.12, **GOLD)
    return m
# ---- windows: they hang on a wall (FurnitureKit: WALL), their back at y = 0 ----
def reach_(o, x):
    z = [a[1] + (x - a[0]) / (b[0] - a[0]) * (b[1] - a[1]) for a, b in zip(o, o[1:] + o[:1]) if min(a[0], b[0]) <= x <= max(a[0], b[0]) and abs(a[0] - b[0]) > 1e-6]; return min(z), max(z)
def land(m, o, f, y, h, **k):
    """the part of the pane o below the line f(x)"""
    a, b = min(p[0] for p in o) + .02, max(p[0] for p in o) - .02; X = [x for x in np.linspace(a, b, 15) if f(x) > reach_(o, x)[0] + .03]; m.slab([(x, reach_(o, x)[0]) for x in X] + [(x, min(f(x), reach_(o, x)[1])) for x in X[::-1]], h, (0, y, 0), FRONT, bevel=0, **k)
def bars(m, o, z, k, w=.24):
    """the cross in the pane: both ends run into the frame, the upright stands a little before the crossbar"""
    lo, hi = reach_(o, 0); X = [x for x in np.linspace(min(p[0] for p in o) + .01, max(p[0] for p in o) - .01, 60) if reach_(o, x)[0] <= z <= reach_(o, x)[1]]; m.box((w, .30, hi - lo + .36), (0, -.17, lo - .18), bevel=0, **k); m.box((X[-1] - X[0] + .36, .22, w), ((X[-1] + X[0]) / 2, -.15, z - w / 2), bevel=0, **k)
def curtain(m, k, w, top_, foot, y=-.78, tie=.25, n=4):
    for q in (-1, 1):
        for i in range(n): u = w - .42 * i; m.tube([(q * u, y + .04 - .1 * (i % 2), top_), (q * (w - .34 * i), y, top_ * .42), (q * (w - .1 * i), y - .05, -.3), (q * (w + .05 - .26 * i), y - .02, foot)], [.3, .27, .17, .3], 7, **k)
def window(t):
    m = M_("Window", t, 3)
    with moved(m, mat((0, 0, 8.9))): window_(m, t)      # (as high as it hangs: above the wooden panels)
    return note(m, Wall=1)
def window_(m, t):
    sky = dict(col="BFE6FF", hi="8FCBFA", lo="E9F8FF")
    def clouds(L): [m.slab([(a * s_ + x, b * s_ * .6 + z) for a, b in oval(1, 1, 10)], .03 + .02 * i, (0, -.05, 0), FRONT, bevel=0, col="FFFFFF", hi="FFFFFF", lo="F0F6FF") for i, (x, z, s_) in enumerate(L)]
    if t == 0:
        w, h = 4.8, 5.4; zs = h - w / 2; arch = lambda e, z0: [(a, b - h / 2) for a, b in archline(w + e, z0, zs + .1 + e * .2, 9)]; O = arch(.1, .35); m.slab(O, .06, (0, 0, 0), FRONT, bevel=0, **sky); strip(m, arch(1.0, 0), arch(0, .4), .55, (0, 0, 0), bevel=.14, closed=True, **CREAM)
        land(m, O, lambda x: -.5 + .3 * math.sin(x * 1.6 + 1), -.04, .07, col="grass_hi", hi="grass_hi", lo="grass"); land(m, O, lambda x: -1.35 + .22 * math.sin(x * 2.1), -.08, .08, col="leaf", hi="grass", lo="leaf"); clouds(((-1.1, 1.0, .7), (-.5, 1.2, .6), (1.3, .7, .5))); bars(m, O, .0, CREAM)
        m.box((w + .2, 1.1, .4), (0, -.5, -h / 2 - .3), bevel=.12, **CREAM); m.box((w + 1.8, .66, .3), (0, -.33, -h / 2 - .26), bevel=.08, **CREAM); pot(m, .42, .6, (1.5, -.6, -h / 2 + .1), n=10); [m.ball((.3, .28, .34), (1.5 + a, -.6, -h / 2 + 1.0 + b), sub=1, **GREEN) for a, b in ((-.2, 0), (.2, .05), (0, .25))]
        m.tube([(-3.9, -.75, 3.35), (3.9, -.75, 3.35)], .14, 7, **GOLD); [m.ball(.3, (q * 3.95, -.75, 3.35), sub=2, **GOLD) for q in (-1, 1)]; curtain(m, PINK, 3.45, 3.4, -3.3)
        for i in range(9): x = -3.6 + .8 * (i + .5); up(m, [(x + .4 * math.cos(a), 3.4 + 1.0 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 7)], .2, (0, -1.02, 0), bevel=.05, **(PINK if i % 2 else BLUSH))
    elif t == 1:      # a cat's head; flowers in the box under it
        f = lambda e: [(a, b - 2.7) for a, b in rr(5.0 + e, 4.6 + e, 1.7, 6, .2 - e / 2)]; O = f(.1); m.slab(O, .06, (0, 0, 0), FRONT, bevel=0, col="FFE0EC", hi="FFC3DA", lo="FFF3E6"); m.ball((.75, .06, .75), (1.2, -.06, .95), sub=2, col="FFF3C4", hi="FFFBE6", lo="FFE9A8")
        land(m, O, lambda x: -.7 + .35 * math.cos(x * 1.3), -.04, .07, col="A9DDB6", hi="C6EBC9", lo="8FCBA6"); land(m, O, lambda x: -1.4 + .2 * math.sin(x * 2 + 2), -.08, .08, col="grass", hi="grass_hi", lo="grass"); strip(m, f(1.2), f(0), .6, (0, 0, 0), bevel=.16, closed=True, **PINK); ears2(m, 6.2, 1.95, -.32, 1.9, PINK, spread=.33, d=.6, tilt=.28); bars(m, O, -.2, CREAM); pawp(m, .62, (0, -.32, -.42), h=.12, **ROSE)
        m.box((6.0, 1.15, 1.0), (0, -.6, -3.6), bevel=.2, **CREAM); [m.ball((.8, .45, .5), (x, -.62, -2.45), sub=2, **GREEN) for x in (-2.1, -.7, .7, 2.1)]; [blossom(m, (x, -1.0, -2.2 + .25 * (i % 2)), .36, k, tilt=(1.1, 0, 0)) for i, (x, k) in enumerate(((-2.4, WHITE), (-1.5, ROSE), (-.5, BUT), (.5, PINK), (1.5, WHITE), (2.4, LILA)))]
    elif t == 2:      # round, with the sea in it
        O = oval(2.75, 2.75, 28); m.slab(O, .06, (0, 0, 0), FRONT, bevel=0, **sky); clouds(((-1.1, 1.3, .6), (-.5, 1.45, .5), (1.4, .9, .45))); land(m, O, lambda x: -.25, -.04, .06, col="7FD0EE", hi="A6E4F6", lo="5FB6E4"); land(m, O, lambda x: -1.1 + .16 * abs(math.sin(x * 2.2)), -.08, .06, col="5FC0E0", hi="8FDDF0", lo="4AA6D6"); land(m, O, lambda x: -1.85 + .12 * math.sin(x * 1.7), -.12, .06, col="FFE3B4", hi="FFF0D0", lo="F2CB94")
        rim(m, oval(3.35, 3.35, 28), .75, .55, (0, 0, 0), bevel=.16, **WHITE); m.tube([(3.05 * math.cos(a), -.58, 3.05 * math.sin(a)) for a in np.linspace(0, 2 * PI, 29)], .1, 6, **GOLD); bars(m, O, .3, WHITE); m.ball((.42, .3, .42), (0, -.3, .3), sub=2, **GOLD)
        up(m, shellout(2.8, 1.7, 5), .45, (0, -.3, 2.75), bevel=.12, **LILA); [m.tube([(math.cos(a) * .25, -.78, 2.95), (math.cos(a) * 1.05, -.78, 2.95 + math.sin(a) * 1.15)], [.05, .09], 5, **GOLD) for a in (.6, 1.1, 1.57, 2.04, 2.54)]
        m.box((5.4, 1.0, .4), (0, -.5, -3.45), bevel=.12, **WHITE); m.box((5.0, .8, .14), (0, -.42, -3.55), bevel=0, **GOLD); m.ball((.45, .4, .32), (-1.3, -.6, -2.85), sub=2, **CORAL); m.lathe([(.35, 0), (.42, .3), (.2, .6), (.05, .95)], (1.3, -.6, -3.06), n=10, **BLUSH); m.ball(.24, (.55, -.65, -2.85), sub=2, **WHITE)
    else:             # tall and pointed, a night sky between velvet
        f = lambda e: [(a, b - 3.0) for a, b in [((4.2 + e) / 2, .4 - e / 2), ((4.2 + e) / 2, 3.7)] + [((4.2 + e) / 2 * math.cos(u) ** .8, 3.7 + (2.3 + e / 2) * math.sin(u) ** .9) for u in np.linspace(.15, PI / 2 - .12, 6)] + [(0, 6.15 + e / 2)] + [(-(4.2 + e) / 2 * math.cos(u) ** .8, 3.7 + (2.3 + e / 2) * math.sin(u) ** .9) for u in np.linspace(PI / 2 - .12, .15, 6)] + [(-(4.2 + e) / 2, 3.7), (-(4.2 + e) / 2, .4 - e / 2)]]
        O = f(.1); m.slab(O, .06, (0, 0, 0), FRONT, bevel=0, col="5B4BB0", hi="33277E", lo="A58BE0"); land(m, O, lambda x: -1.2 + .3 * math.sin(x * 1.5 + .5), -.04, .07, col="4A3A96", hi="5A48AC", lo="3C2E80"); m.ball((.62, .06, .62), (1.0, -.06, 1.35), sub=2, col="FFF3C4", hi="FFFBE6", lo="FFE9A8"); [m.slab([(a + x, b + z) for a, b in star5(s_, .45)], .06, (0, -.05, 0), FRONT, bevel=0, col="FFE9A0", hi="FFF6D0", lo="FFE9A0") for x, z, s_ in ((-1.2, 1.5, .26), (-.5, .55, .18), (1.3, .2, .2), (-1.5, -.2, .16), (.45, 2.2, .18))]
        strip(m, f(1.1), f(0), .6, (0, 0, 0), bevel=.16, closed=True, **GOLD); bars(m, O, .0, GOLD, .2); crown(m, (0, -.45, 3.45), .62); m.box((4.7, 1.1, .45), (0, -.5, -3.4), bevel=.12, **DEEP); m.box((4.9, 1.2, .16), (0, -.52, -3.0), bevel=.05, **GOLD); m.box((6.4, .66, .36), (0, -.33, -3.36), bevel=.08, **DEEP)
        m.tube([(-3.7, -.8, 3.0), (3.7, -.8, 3.0)], .16, 8, **GOLD); [m.ball(.36, (q * 3.75, -.8, 3.0), sub=2, **GOLD) for q in (-1, 1)]; curtain(m, VIOL, 3.35, 3.05, -3.7, y=-.84); [m.tube([(q * 3.75, -1.05, -.35), (q * 2.6, -1.12, -.35)], .14, 7, **GOLD) for q in (-1, 1)]
MIR = dict(col="A9D8F5", hi="E9F8FF", lo="8FB8EE")
def vanity(t):
    m = M_("Vanity", t); s = S[t]; w, d = 6.2, 2.8; y = .9
    if t == 0: legs(m, 0, w - 1, d - .8, 2.6, .26); m.box((w, d, .9), (0, y - .2, 2.3), bevel=.14, **OAK); m.box((w + .3, d + .3, .3), (0, y - .2, 3.15), bevel=.1, **OAKL); [fr(m, 0, 2.6, .6, q * 1.45, y - .2 - d / 2, 2.45, OAKL, [(0, 0)]) for q in (-1, 1)]; m.box((.3, .3, 1.0), (0, y + .9, 3.4), bevel=.08, **OAK); up(m, oval(1.9, 1.9, 24), .35, (0, y + 1.0, 6.0), bevel=.1, **OAK); up(m, oval(1.6, 1.6, 24), .06, (0, y + .66, 6.0), bevel=.02, **MIR); z = 3.45
    elif t == 1: m.box((w, d, 2.7), (0, y - .2, .4), bevel=.3, **CREAM); m.box((w + .3, d + .3, .4), (0, y - .2, 3.05), bevel=.16, **PINK); [fr(m, 1, 1.7, 2.0, q * 2.05, y - .2 - d / 2, .7, BLUSH, [(0, 0)]) for q in (-1, 1)]; scall(m, -1.1, 1.1, 3.0, y - .2 - d / 2 + .1, PINK, CREAM, .36); up(m, rr(4.2, 4.2, 1.7, 6), .4, (0, y + 1.0, 3.4), bevel=.12, **PINK); ears2(m, 4.2, 7.2, y + .8, 1.4, PINK, spread=.33, d=.4); up(m, rr(3.5, 3.3, 1.4, 6), .06, (0, y + .6, 4.05), bevel=.02, **MIR); z = 3.45
    elif t == 2: legs(m, 2, w - 1.6, d - 1.2, 2.5, .28); lay(m, rr(w, d, 1.1, 5, -d / 2), .9, (0, y - .2, 2.3), bevel=.12, **WHITE); lay(m, rr(w + .3, d + .3, 1.2, 5, -d / 2 - .15), .26, (0, y - .2, 3.15), bevel=.08, **LILA); fr(m, 2, 2.4, .6, 0, y - .2 - d / 2, 2.45, S[2]["light"], [(0, 0)]); up(m, shellout(5.0, 4.8, 7), .36, (0, y + 1.0, 3.4), bevel=.12, **GOLD); up(m, shellout(4.2, 4.1, 7), .08, (0, y + .66, 3.7), bevel=.02, **MIR); [glo(m, m.ball, .2, (math.cos(a) * 2.3, y + .6, 5.2 + 2.6 * math.sin(a)), sub=1) for a in np.linspace(.3, PI - .3, 6)]; z = 3.41
    else: m.box((w, d, 2.8), (0, y - .2, .3), bevel=.18, **VIOL); m.box((w + .4, d + .3, .4), (0, y - .2, 3.05), bevel=.12, **GOLD); [fr(m, 3, 1.8, .95, q * 2.0, y - .2 - d / 2, z_, DEEP, [(0, 0)]) for q in (-1, 1) for z_ in (.6, 1.8)]; up(m, archout(4.6, 5.6, 11, .55), .4, (0, y + 1.0, 3.4), bevel=.12, **GOLD); up(m, archout(3.8, 4.8, 11, .55), .08, (0, y + .62, 3.75), bevel=.02, **MIR); crown(m, (0, y + .8, 8.8), .7); [m.lathe([(.2, 0), (.1, .2), (.1, .8), (.24, 1.0)], (q * 2.7, y + .7, 3.45), n=8, **GOLD) or glo(m, m.ball, (.2, .2, .34), (q * 2.7, y + .7, 4.75), sub=1) for q in (-1, 1)]; z = 3.45
    with moved(m, mat((0, -1.9, 0))):
        kk = (OAKL, PINK, LILA, VIOL)[t]; kc = (ROSE, BLUSH, WHITE, GOLD)[t]; m.lathe([(.85, 0), (.9, .15), (.3, .4), (.3, 1.2), (.9, 1.6)], n=14, **(OAK if t == 0 else CREAM if t == 1 else GOLD)); soft(m, (2.2, 2.0, .8), (0, 0, 1.5), e=.6, **kc)
    return top(m, z, w / 2 - .4, .85, 0, y - .55)
A = dict(Sofa=sofa, Armchair=armchair, CoffeeTable=coffeetable, Tv=tv, Shelf=shelf, Lamp=lamp, Plant=plant, RoundRug=roundrug, Rug=rugs, Bed=bed, Nightstand=nightstand, Wardrobe=wardrobe, Vanity=vanity, Window=window)
MK = {k + n: (lambda f=f, i=i: f(i)) for k, f in A.items() for i, n in enumerate(("Basic", "Cozy", "Fancy", "Royal"))}
if __name__ == "__main__": homemain("home_a", MK, cols=8, px=250, views=((28, 24),))
