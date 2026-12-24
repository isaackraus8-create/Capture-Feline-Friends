# The interface's icons (2026-12-22): small models in the map's style, rendered from the front with soft light into one 8 x 8 sheet
# (out/ui/icons.png, 1024 x 1024, transparent). The order below is the order in UIKit's icon list. blender -b --factory-startup -P icons.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gear import *
from gear import main as _m
ST = FRONT
def I(name, f): m = Model("I" + name, 7); f(m); return m
def disc(m, r, h, at=(0, 0, 0), n=28, b=.12, **k): return m.cyl(r, h, at, FRONT, n=n, bevel=b, **k)      # a coin that faces the front, its face at y = at.y - h
def ball(m, r, at, sub=3, **k): return m.ball(r, at, sub=sub, **k)
def paw(m): pawp(m, 1.0, (0, .15, 0), h=.5, bevel=.2, n=18, **PI_)
def bell(m): m.lathe([(0, -.05), (.8, -.03), (.95, .05), (.92, .2), (.72, .42), (.62, .9), (.5, 1.25), (.25, 1.45), (0, 1.5)], (0, 0, -.65), n=24, **G3("sun")); m.ball(.2, (0, -.05, -.72), sub=2, **G3("gold", )); bow(m, (0, -.12, .92), .62, dict(col="ruby", hi="ruby_hi", lo="ruby_lo"))
def frommodel(fn, rot=0, sc=1):
    def f(m):
        q = fn(); M = Matrix.Rotation(rot, 4, "Z") @ Matrix.Scale(sc, 4)
        for n, L in q.L.items():
            D = m.L.setdefault(n, dict(v=[], f=[], c=[], s=[])); b = len(D["v"]); D["v"] += [tuple(M @ V(p)) for p in L["v"]]; D["f"] += [[i + b for i in x] for x in L["f"]]; D["c"] += L["c"]; D["s"] += L["s"]; m.flags.setdefault(n, {}).update(q.flags.get(n, {}))
    return f
def gift(m): m.box((1.7, 1.7, 1.3), (0, 0, -.8), bevel=.14, **PI_); m.box((1.95, 1.95, .42), (0, 0, .4), bevel=.12, **PI_); m.box((.42, 2.0, 1.66), (0, 0, -.82), bevel=.05, **CREAM); m.box((2.0, .42, 1.66), (0, 0, -.82), bevel=.05, **CREAM); bow(m, (0, 0, .95), .75, CREAM)
def bed(m): m.lathe([(0, 0), (1.25, 0), (1.5, .2), (1.55, .5), (1.35, .78), (1.1, .74), (.98, .5)], (0, 0, -.6), n=26, **PI_); m.lathe([(1.02, .42), (.7, .56), (0, .6)], (0, 0, -.6), n=22, **CREAM); [ear(m, (a * .85, .85, .02), .7, .8, .45, (0, a * .2, 0), inner="blossom_hi", **PI_) for a in (-1, 1)]; pawp(m, .5, (0, -.15, -.02), (.0, 0, 0), h=.08, n=10, **PI_)
def wheel(m):
    m.tube([(1.1 * math.cos(t), 0, 1.1 * math.sin(t)) for t in np.linspace(0, 2 * PI, 33)], .24, 8, **PI_); [m.tube([(0, 0, 0), (1.05 * math.cos(a), 0, 1.05 * math.sin(a))], .1, 6, **CREAM) for a in [i * PI / 3 for i in range(6)]]; disc(m, .32, .5, (0, .25, 0), 14, **GD)
    for a in (-1, 1): m.tube([(0, .3, 0), (a * .8, .3, -1.45)], .15, 6, **WOOD)
    m.box((2.3, .8, .24), (0, .15, -1.62), bevel=.08, **WOOD)
def collar(m): m.tube([(1.0 * math.cos(t), .5 * math.sin(t), .25) for t in np.linspace(0, 2 * PI, 29)], .24, 8, **G3("ruby")); disc(m, .44, .24, (0, -.55, -.35), 18, .1, **GD); pawp(m, .26, (0, -.8, -.35), h=.06, n=8, **G3("ruby")); [m.ball(.11, (1.0 * math.cos(t), .5 * math.sin(t) - .2, .28), sub=1, **GD) for t in (-2.5, -2.1, -1.05, -.65)]
def purse(m): m.lathe([(0, 0), (.8, .05), (1.1, .5), (.95, 1.05), (.45, 1.45), (.55, 1.7), (.7, 1.95), (0, 1.8)], (0, 0, -.95), n=22, **WOOD); m.tube([(.5 * math.cos(t), .5 * math.sin(t), .52) for t in np.linspace(0, 2 * PI, 19)], .12, 6, **GD); disc(m, .48, .16, (0, -.92, -.35), 20, .06, **GD); pawp(m, .3, (0, -1.08, -.35), h=.06, n=8, col="wood", hi="wood_hi", lo="wood_lo")
def starry(m): block(m, star(1.3, 5, .52), .55, (0, .3, -.05), FRONT, bevel=.18, **G3("sun"))
def fishy(m):
    m.ball((1.05, .5, .72), (-.15, 0, 0), sub=3, **G3("sky")); block(m, [(.75, 0), (1.5, -.75), (1.3, 0), (1.5, .75)], .26, (0, .13, 0), FRONT, bevel=.08, **G3("sun")); block(m, [(-.5, .55), (.35, .5), (.45, 1.05), (.0, 1.0)], .24, (0, .12, 0), FRONT, bevel=.08, **G3("sun")); block(m, [(-.25, -.15), (.35, -.4), (.3, .15)], .14, (0, -.42, -.05), FRONT, bevel=.05, **G3("sun"))
    m.ball((.2, .1, .22), (-.68, -.36, .16), sub=2, **CREAM); m.ball((.11, .07, .13), (-.70, -.45, .15), sub=2, col="iron", hi="iron", lo="iron_lo")
def rodicon(m):
    with moved(m, Matrix.Rotation(.0, 4, "Y") @ mat((-.9, 0, -.9), (0, 0, 0)) @ mat((0, 0, 0), (.78, 0, -PI / 2), 1)): pass
    m.tube([(-1.2, 0, -1.2), (.2, 0, .3), (1.0, 0, 1.15)], [.17, .11, .06], 8, **PI_); m.tube([(-1.3, 0, -1.32), (-.7, 0, -.66)], .22, 8, **CREAM); disc(m, .36, .5, (-.35, .1, -.6), 16, .1, **G3("sky")); m.tube([(1.0, 0, 1.15), (1.15, 0, .5), (1.05, 0, -.1)], .035, 4, col="white"); m.ball(.24, (1.05, 0, -.3), sub=2, **G3("ruby")); m.ball((.25, .25, .12), (1.05, 0, -.4), sub=2, **CREAM)
def book(m):
    for a in (-1, 1): m.box((1.35, .22, 1.9), (a * .68, .12, -.95), (0, 0, a * -.22), bevel=.08, **G3("teal")); m.box((1.2, .24, 1.7), (a * .64, -.04, -.85), (0, 0, a * -.22), bevel=.08, **CREAM)
    pawp(m, .42, (-.66, -.2, 0), (PI / 2, 0, .22), h=.06, n=8, **PI_); [m.box((.75, .06, .11), (.66, -.2, z), (0, 0, -.22), bevel=.02, **G3("lilac")) for z in (.35, .02, -.3)]
def question(m): m.tube([(.62 * math.cos(t), 0, .5 + .58 * math.sin(t)) for t in np.linspace(2.9, -.9, 14)] + [(.0, 0, -.22), (0, 0, -.55)], .26, 10, **G3("lilac")); m.ball(.3, (0, 0, -1.12), sub=2, **G3("lilac"))
def note(m): [m.ball((.42, .28, .32), (x, 0, z), (0, .3, 0), sub=2, **G3("sky")) for x, z in ((-.75, -.95), (.6, -.7))]; [m.tube([(x, 0, z), (x, 0, z + 1.75)], .11, 7, **G3("sky")) for x, z in ((-.42, -.9), (.93, -.65))]; m.tube([(-.42, 0, .85), (.93, 0, 1.1)], .24, 7, **G3("sky"))
def speaker(m, mute=False):
    m.box((.6, .7, .9), (-.95, 0, -.45), bevel=.12, **G3("lilac")); m.lathe([(.35, 0), (1.05, .85), (1.05, 1.0), (.8, .95), (0, .8)], (-.75, 0, 0), (0, PI / 2, 0), 18, **G3("lilac"))
    if mute: [m.box((.24, .24, 1.2), (.95, -.1, 0), (0, a * PI / 4, 0), bevel=.06, **G3("ruby")) or None for a in (1,)]; m.tube([(.5, -.2, -.45), (1.35, -.2, .45)], .14, 6, **G3("ruby")); m.tube([(.5, -.2, .45), (1.35, -.2, -.45)], .14, 6, **G3("ruby"))
    else: [m.tube([(.35 + r * math.cos(t), 0, r * math.sin(t)) for t in np.linspace(-.8, .8, 8)], .12, 7, **PI_) for r in (.45, .9)]
def sun(m):
    [m.box((.34, .3, .5), (1.12 * math.cos(a), 0, 1.12 * math.sin(a)), (0, PI / 2 - a, 0), bevel=.09, taper=.45, **dict(col="FFA63A", hi="FFD27A", lo="E07C2A")) for a in np.linspace(0, 2 * PI, 11)[:-1]]; m.ball((.92, .55, .92), sub=3, **G3("sun")); [m.ball((.09, .06, .12), (x, -.53, .12), sub=2, col="wood_lo") for x in (-.28, .28)]; m.tube([(-.16, -.55, -.12), (0, -.57, -.2), (.16, -.55, -.12)], .04, 5, col="wood_lo"); [m.ball((.12, .05, .07), (x, -.5, -.1), sub=2, **PI_) for x in (-.5, .5)]
def moon(m):
    o = [(1.2 * math.cos(t), 1.2 * math.sin(t)) for t in np.linspace(.75, 2 * PI - .75, 22)]; i = [(.52 + 1.0 * math.cos(t) * .92, .98 * math.sin(t) * .84) for t in np.linspace(2 * PI - 1.35, 1.35, 16)]; block(m, o + i, .5, (.15, .25, 0), FRONT, bevel=.14, col="FFE9A8", hi="FFFBE2", lo="E3B45E"); block(m, star(.36, 5, .5), .2, (.75, -.05, .35), FRONT, bevel=.06, **G3("sun"))
def catface(m, col=None, sad=False, hearts=False):
    k = col or dict(col="FFC78A", hi="FFE7C4", lo="E0925A"); m.ball((1.12, .8, .95), (0, 0, -.1), sub=3, **k); [ear(m, (a * .68, 0, .55), .85, .85, .5, (0, a * .32, 0), inner="blossom", **k) for a in (-1, 1)]
    for a in (-1, 1):
        if sad: m.tube([(a * .2, -.78, -.02), (a * .42, -.76, .1), (a * .62, -.68, .02)], .05, 5, col="iron_lo"); m.ball((.09, .07, .16), (a * .45, -.8, -.3), sub=2, **G3("sky"))
        else: m.ball((.17, .1, .22), (a * .42, -.72, .06), sub=2, col="iron", hi="iron", lo="iron_lo"); m.ball(.07, (a * .42 + .06, -.82, .15), sub=1, col="white", hi="white", lo="white")
        m.ball((.17, .06, .1), (a * .72, -.62, -.25), sub=2, **PI_); [m.tube([(a * .75, -.62, -.2 + d * .08), (a * 1.35, -.6, -.2 + d * .2)], .03, 4, col="white") for d in (-1, 1)]
    m.ball((.1, .07, .07), (0, -.83, -.16), sub=2, **G3("rose")); [m.tube([(0, -.82, -.24), (a * .09, -.81, -.34), (a * .2, -.78, -.3)], .035, 5, col="iron_lo") for a in (-1, 1)]; [m.tube([(x, -.62 + abs(x) * .3, .62), (x * .9, -.74, .38)], .055, 5, col="E0925A" if not col else "iron_hi") for x in (-.22, 0, .22)]
def clover(m):
    m.tube([(0, .1, -.1), (.12, .1, -.75), (.35, .1, -1.35)], [.11, .11, .08], 6, **G3("mint"))
    for a in range(4): t = PI / 4 + a * PI / 2; block(m, [(x * math.cos(t) + (y + .74) * math.sin(t), -x * math.sin(t) + (y + .74) * math.cos(t)) for x, y in heartsh(.66)], .42, (0, .2, .15), FRONT, bevel=.15, **G3("mint"))
def bb(r=(.36, .2, .42)): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); bm.transform(Matrix.Diagonal((*r, 1))); return bm
def clock(m): disc(m, 1.2, .4, (0, .2, 0), 30, .12, **PI_); disc(m, .95, .1, (0, -.16, 0), 28, .04, **CREAM); m.tube([(0, -.32, 0), (0, -.32, .62)], .08, 6, col="iron"); m.tube([(0, -.32, 0), (.42, -.32, -.18)], .08, 6, col="iron"); m.ball(.13, (0, -.33, 0), sub=2, **GD); m.box((.5, .3, .3), (0, 0, 1.15), bevel=.08, **GD)
def glass(m): [m.lathe([(.85, 0), (.85, .2), (.7, .24), (0, .24)], (0, 0, z), n=22, smooth=False, **WOOD) for z in (-1.25, 1.0)]; m.lathe([(.62, -1.0), (.66, -.6), (.14, 0), (.66, .6), (.62, 1.0)], n=20, col="blue_hi", hi="white", lo="blue"); [m.tube([(a * .72, 0, -1.1), (a * .72, 0, 1.1)], .09, 6, **WOOD) for a in (-1, 1)]; m.lathe([(.645, -.95), (.67, -.7), (.3, -.3), (0, -.25)], n=20, **G3("sun"))
def heartsh(r): return [(r * .062 * 16 * math.sin(t) ** 3, r * .062 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in np.linspace(2 * PI, 0, 27)[:-1]]
def heart(m): block(m, heartsh(1.2), .6, (0, .3, .05), FRONT, bevel=.2, **dict(col="rose", hi="rose_hi", lo="rose_lo"))
def sparkle(m): [block(m, star(r, 4, .32), .34, (x, .1, z), FRONT, bevel=.08, col="FFE08A", hi="FFFBE0", lo="F2B24A") for r, x, z in ((1.05, -.2, -.1), (.55, .85, .75), (.42, .75, -.85))]
def crownic(m): m.lathe([(.95, 0), (1.0, .05), (1.0, .35), (.92, .4)], (0, 0, -.85), n=24, smooth=False, **GD); [m.box((.72, .14, .95), (.93 * math.sin(a), -.93 * math.cos(a), -.55), (0, 0, a), bevel=.04, taper=.1, **GD) for a in np.linspace(0, 2 * PI, 8)[:-1]]; [m.ball(.16, (.93 * math.sin(a), -.93 * math.cos(a), .46), sub=2, **G3("ruby")) for a in np.linspace(0, 2 * PI, 8)[:-1]]; m.lathe([(.9, .1), (.7, .6), (0, .8)], (0, 0, -.75), n=20, **G3("ruby")); m.ball(.16, (0, -1.0, -.66), sub=2, **G3("sky"))
def gemic(m): m.lathe([(0, 0), (1.2, 1.15), (1.05, 1.5), (.65, 1.72), (0, 1.72)], (0, 0, -.95), (0, 0, .3), 8, smooth=False, **G3("sky"))
def plate(m): disc(m, 1.0, .16, (0, 0, 0), 28, .06, **CREAM); disc(m, .7, .06, (0, -.12, 0), 24, .02, **G3("blue")); m.tube([(-1.35, -.1, -1.0), (-1.35, -.1, .2)], .08, 6, **SILV); [m.tube([(-1.35 + d, -.1, .2), (-1.35 + d, -.1, .9)], .05, 5, **SILV) for d in (-.16, 0, .16)]; m.tube([(-1.52, -.1, .22), (-1.18, -.1, .22)], .07, 5, **SILV); m.tube([(1.35, -.1, -1.0), (1.35, -.1, .2)], .08, 6, **SILV); m.ball((.2, .08, .4), (1.35, -.1, .55), sub=2, **SILV); [m.ball((.42, .2, .24), (0, -.2, .0), sub=2, **G3("sky")), block(m, [(.35, 0), (.65, -.22), (.65, .22)], .12, (0, -.14, 0), FRONT, bevel=.03, **G3("sky"))]
def shoe(m):
    block(m, [(-1.2, -.35), (1.15, -.35), (1.4, -.1), (1.3, .2), (.85, .38), (.35, .55), (.0, 1.0), (-.25, 1.15), (-1.0, 1.05), (-1.12, .5)], .9, (0, .45, 0), FRONT, bevel=.22, **PI_); m.ball((.42, .3, .14), (-.62, 0, 1.08), sub=2, col="wood_lo"); m.box((2.75, 1.05, .34), (.08, 0, -.7), bevel=.14, **CREAM); m.ball((.4, .5, .34), (1.05, 0, -.12), sub=2, **CREAM)
    [m.box((.5, .14, .14), (.42 - i * .24, -.44, .30 + i * .2), (0, .5, 0), bevel=.04, **CREAM) for i in range(3)]; pawp(m, .34, (-.6, -.46, .18), h=.07, n=8, **CREAM); [m.box((.6, .2, .14), (-1.75, 0, z), bevel=.05, **G3("sky")) for z in (.55, .1, -.35)]
def house(m): m.box((1.9, 1.4, 1.35), (0, 0, -1.05), bevel=.1, **CREAM); block(m, [(-1.35, 0), (1.35, 0), (0, 1.25)], 1.7, (0, .85, .2), FRONT, bevel=.14, **PI_); m.box((.55, .16, .85), (0, -.72, -1.0), bevel=.06, **WOOD); m.lathe([(.26, 0), (.26, .1), (0, .12)], (0, -.86, .62), FRONT, 14, **G3("sky"))
def lock(m): m.box((1.7, .8, 1.35), (0, 0, -1.05), bevel=.2, **GD); m.tube([(-.52, 0, .2)] + [(.52 * math.cos(t), 0, .55 + .52 * math.sin(t)) for t in np.linspace(PI, 0, 9)] + [(.52, 0, .2)], .17, 8, **SILV); disc(m, .2, .1, (0, -.38, -.3), 12, .03, col="iron"); m.box((.16, .1, .42), (0, -.43, -.78), bevel=.03, col="iron")
def check(m): block(m, [(-1.15, .05), (-.75, .45), (-.3, 0), (.75, 1.05), (1.15, .65), (-.3, -.8)], .55, (0, .28, -.1), FRONT, bevel=.15, **G3("mint"))
def cross(m): block(m, [(0, -.42), (.7, -1.1), (1.1, -.7), (.42, 0), (1.1, .7), (.7, 1.1), (0, .42), (-.7, 1.1), (-1.1, .7), (-.42, 0), (-1.1, -.7), (-.7, -1.1)], .55, (0, .28, 0), FRONT, bevel=.15, **CREAM)
def bang(m): m.lathe([(.18, 0), (.28, .1), (.42, 1.4), (.3, 1.6), (0, 1.65)], (0, 0, -.35), n=16, **G3("ruby")); m.ball(.32, (0, 0, -.95), sub=2, **G3("ruby"))
def bag(m): m.box((1.7, .9, 1.7), (0, 0, -1.15), bevel=.14, taper=.92, **PI_); [m.tube([(-.42, y, .45)] + [(.42 * math.cos(t), y, .72 + .42 * math.sin(t)) for t in np.linspace(PI, 0, 8)] + [(.42, y, .45)], .09, 6, **CREAM) for y in (-.32, .32)]; pawp(m, .55, (0, -.46, -.35), h=.1, n=10, **CREAM)
def medal(m): block(m, [(-.75, 1.3), (-.2, 1.3), (.1, .3), (-.25, .1)], .2, (0, .15, 0), FRONT, bevel=.04, **G3("sky")); block(m, [(.75, 1.3), (.2, 1.3), (-.1, .3), (.25, .1)], .2, (0, .05, 0), FRONT, bevel=.04, **G3("ruby")); disc(m, .85, .35, (0, .1, -.4), 26, .1, **GD); pawp(m, .5, (0, -.24, -.4), h=.09, n=9, **CREAM)
def leafic(m): m.tube([(-1.0, 0, -1.1), (0, 0, 0), (.8, 0, .85)], [.1, .09, .04], 6, **G3("mint")); m.add(bb((.72, .22, 1.15)), "mint", hi="mint_hi", lo="mint_lo", M=mat((.12, .05, .15), (0, .75, 0)), smooth=True)
def bambooic(m): [m.lathe([(.26, 0), (.32, .05), (.26, .1), (.26, .72), (.32, .78)], (x, 0, -1.3 + i * .82), n=12, **G3("bamboo")) for x, n in ((-.42, 3), (.38, 2)) for i in range(n)]; leafy(m, (.4, 0, .45), (0, .6, 0), .8, **G3("mint")); leafy(m, (-.42, 0, 1.0), (0, .9, 0), .6, **G3("mint")); leafy(m, (.35, 0, .4), (0, -.4, 0), .6, **G3("mint"))
def shellic(m): clam_(m)
def clam_(m): [m.tube([(0, 0, -.95), (.55 * math.sin(a), -.15, .0), (1.15 * math.sin(a), 0, -.15 + 1.1 * math.cos(a))], [.14, .24, .3], 8, **(PI_ if i % 2 else TRIM)) for i, a in enumerate(np.linspace(-1.1, 1.1, 7))]; m.box((.8, .5, .35), (0, 0, -1.2), bevel=.12, **PI_)
def flower_(col, mid): return lambda m: [[m.add(bb((.46, .2, .5)), M=mat((0, 0, 0), (0, a, 0)) @ mat((0, 0, .72)), smooth=True, **col) for a in np.linspace(0, 2 * PI, 6)[:-1]], m.ball((.42, .32, .42), sub=2, **mid)]
def butter(m): [m.add(bb((w, .1, h)), M=mat((a * x, 0, z), (0, a * r, 0)), smooth=True, **k) for a in (-1, 1) for w, h, x, z, r, k in ((.55, .72, .68, .42, .5, G3("viol")), (.42, .5, .55, -.5, 2.4, G3("sky")))]; m.ball((.13, .15, .75), sub=2, col="iron", hi="iron_hi"); [m.tube([(0, 0, .65), (a * .15, 0, 1.0), (a * .4, 0, 1.15)], .04, 4, col="iron") for a in (-1, 1)]
def boat(m): m.tube([(0, 0, -.6), (0, 0, 1.35)], .09, 6, **WOOD); block(m, [(.12, -.35), (1.1, -.35), (.12, 1.25)], .12, (0, .06, 0), FRONT, bevel=.03, **CREAM); block(m, [(-.12, -.35), (-.12, .95), (-.85, -.35)], .12, (0, .06, 0), FRONT, bevel=.03, **PI_); block(m, [(-1.25, -.5), (1.25, -.5), (.85, -1.15), (-.85, -1.15)], .8, (0, .4, 0), FRONT, bevel=.14, **PI_); m.box((2.5, .95, .16), (0, 0, -.56), bevel=.05, **CREAM)
def candy(m): m.ball((.62, .5, .62), sub=3, **PI_); [block(m, [(a * .5, 0), (a * 1.3, .5), (a * 1.2, 0), (a * 1.3, -.5)][:: a], .22, (0, .11, 0), FRONT, bevel=.06, **G3("sky")) for a in (1, -1)]; m.tube([(.4 * math.cos(t), -.42, .4 * math.sin(t)) for t in np.linspace(-1, 2.4, 9)], .07, 5, **CREAM)
def galaxy(m): m.ball(.75, sub=3, col="viol", hi="pink_hi", lo="cosmos"); m.tube([(1.3 * math.cos(t), 1.3 * math.sin(t) * .9, .55 * math.cos(t) * .8) for t in np.linspace(0, 2 * PI, 31)], .11, 6, **GD); block(m, star(.3, 5, .5), .14, (.85, -.5, .85), FRONT, bevel=.03, **G3("sun"))
def cactus(m): m.lathe([(.4, 0), (.48, .4), (.48, 1.6), (.3, 2.05), (0, 2.15)], (0, 0, -1.0), n=12, **G3("mint")); m.tube([(-.4, 0, -.2), (-.95, 0, -.15), (-1.0, 0, .5)], .22, 8, **G3("mint")); m.tube([(.4, 0, .1), (.9, 0, .15), (.95, 0, .75)], .2, 8, **G3("mint")); m.lathe([(.5, 0), (.65, .5), (.72, .55), (.72, .75), (0, .7)], (0, 0, -1.6), n=14, col="soil", hi="wood_hi", lo="soil_lo"); m.ball(.2, (.1, -.2, 1.1), sub=2, **PI_)
def snow(m):
    K = dict(col="blue_hi", hi="white", lo="blue")
    for a in range(6): t = a * PI / 3; m.tube([(0, 0, 0), (1.2 * math.cos(t), 0, 1.2 * math.sin(t))], .13, 6, **K); [m.tube([(.75 * math.cos(t), 0, .75 * math.sin(t)), (.75 * math.cos(t) + .38 * math.cos(t + d), 0, .75 * math.sin(t) + .38 * math.sin(t + d))], .1, 6, **K) for d in (-.8, .8)]
    m.ball(.26, sub=2, **K)
def crystal(m): [gem(m, r, h, (x, 0, -1.1), (0, t, 0), 6, **k) for x, h, r, t, k in ((0, 2.3, .5, 0, G3("viol")), (-.5, 1.5, .38, -.4, dict(col="lilac", hi="white", lo="viol")), (.5, 1.6, .38, .4, G3("sky")))]; m.rock((1.9, 1.1, .5), (0, 0, -1.35), seed=2)
def castle(m): m.box((1.7, 1.0, 1.2), (0, 0, -1.1), bevel=.08, **CS); [(m.cyl(.42, 1.7, (x, -.1, -1.1), n=12, bevel=.05, **CS), m.lathe([(.56, 0), (0, .95)], (x, -.1, .6), n=12, **PI_)) for x in (-.9, .9)]; m.cyl(.45, 1.0, (0, .1, -.1), n=12, bevel=.05, **CS); m.lathe([(.6, 0), (0, 1.0)], (0, .1, .85), n=12, **G3("lilac")); m.box((.5, .1, .65), (0, -.52, -1.1), bevel=.05, **WOOD)
def scale(m): m.tube([(0, 0, -1.0), (0, 0, .95)], .1, 7, **GD); m.box((1.1, .7, .2), (0, 0, -1.2), bevel=.07, **GD); m.tube([(-1.0, 0, .85), (1.0, 0, .85)], .09, 6, **GD); [(m.lathe([(0, 0), (.45, .08), (.55, .3)], (x, 0, -.45), n=14, **PI_), [m.tube([(x, 0, .85), (x + d, 0, -.15)], .03, 4, col="path") for d in (-.5, .5)]) for x in (-.95, .95)]; m.ball(.16, (0, 0, 1.05), sub=2, **GD)
def bolt(m): block(m, [(-.1, 1.35), (-.75, -.15), (-.1, -.05), (-.35, -1.35), (.8, .3), (.12, .25), (.5, 1.2)], .5, (0, .25, 0), FRONT, bevel=.12, **G3("sun"))
def pencil(m):
    with moved(m, Matrix.Rotation(PI / 4, 4, "Y")): m.box((.5, .5, 1.6), (0, 0, -.5), bevel=.08, **G3("sun")); m.box((.52, .52, .3), (0, 0, 1.08), bevel=.05, **SILV); m.box((.5, .5, .35), (0, 0, 1.35), bevel=.12, **PI_); m.lathe([(0, -.65), (.3, 0)], (0, 0, -.5), n=8, **CORK); m.lathe([(0, -.66), (.1, -.45)], (0, 0, -.5), n=6, col="iron")
def wave(m): block(m, [(-1.3, -.9), (1.3, -.9), (1.3, -.3), (.9, -.45), (.55, -.2), (.3, .3), (.5, .7), (.95, .75), (.6, 1.05), (0, 1.05), (-.6, .7), (-1.0, .0)], .6, (0, .3, 0), FRONT, bevel=.14, **G3("sky")); m.tube([(-.95, -.3, .15), (-.5, -.33, .72), (.1, -.33, .95), (.65, -.3, .9)], .11, 6, **CREAM)
def rainbow(m): [m.tube([(r * math.cos(t), 0, -.5 + r * math.sin(t)) for t in np.linspace(0, PI, 17)], .15, 8, **k) for r, k in ((1.25, G3("ruby")), (1.0, G3("sun")), (.75, G3("mint")), (.5, G3("sky")))]; [m.ball(q, (x + d, -.05, -.6), sub=2, **CREAM) for x in (-.95, .95) for q, d in ((.32, 0), (.24, .3), (.24, -.3))]
def party(m): m.lathe([(0, 0), (.62, 1.5), (.7, 1.52), (.62, 1.6), (0, 1.45)], (-.7, 0, -1.1), (0, .75, 0), 14, **PI_); [m.ball(.12, (x, -.1, z), sub=1, **G3(k)) for x, z, k in ((.9, .9, "sun"), (.35, 1.0, "sky"), (1.05, .3, "mint"), (-.1, .8, "ruby"), (.6, .5, "viol"))]; m.tube([(.3, 0, .1), (.6, 0, .4), (.5, 0, .75), (.85, 0, 1.2)], .07, 5, **G3("sky")); m.tube([(.4, 0, 0), (.8, 0, .1), (1.0, 0, -.2), (1.35, 0, .0)], .07, 5, **G3("sun"))
def backpack(m): m.box((1.7, 1.0, 2.0), (0, 0, -1.2), bevel=.35, **PI_); m.box((1.3, .4, .85), (0, -.55, -1.0), bevel=.16, **TRIM); m.box((1.75, 1.05, .8), (0, -.02, .1), bevel=.3, **G3("rose")); m.tube([(-.3, 0, .85), (-.25, 0, 1.2), (.25, 0, 1.2), (.3, 0, .85)], .1, 6, **G3("rose")); pawp(m, .3, (0, -.78, -.6), h=.06, n=8, **CREAM)
def trophy(m): m.lathe([(.25, 0), (.3, .15), (.15, .35), (.3, .6), (.85, 1.0), (.95, 1.8), (.8, 1.8), (.7, 1.3), (0, 1.1)], (0, 0, -.75), n=20, **GD); m.box((1.2, .8, .4), (0, 0, -1.15), bevel=.1, **WOOD); [m.tube([(a * .85, 0, .85), (a * 1.35, 0, .75), (a * 1.25, 0, .25), (a * .6, 0, .1)], .1, 6, **GD) for a in (-1, 1)]
def sleepz(m): [block(m, [(-s, s * .95), (s, s * .95), (s, s * .5), (-.2 * s, -.5 * s), (s, -.5 * s), (s, -s), (-s, -s), (-s, -.52 * s), (.25 * s, .48 * s), (-s, .48 * s)], .3, (x, .1, z), FRONT, bevel=.07 * s ** .5, **G3("lilac")) for s, x, z in ((.72, -.5, -.45), (.45, .75, .6))]
def bubbles(m): [m.ball(r, (x, 0, z), sub=3, col="glass", hi="white", lo="sky") for r, x, z in ((.75, -.35, -.3), (.42, .75, .5), (.3, .6, -.7))]; [m.ball((r * .2, .05, r * .28), (x - r * .4, -r * .85, z + r * .4), sub=2, col="white", hi="white", lo="white") for r, x, z in ((.75, -.35, -.3), (.42, .75, .5))]
def orb(m): m.lathe([(.75, 0), (.6, .25), (.45, .5), (0, .5)], (0, 0, -1.3), n=16, **GD); m.ball(.95, (0, 0, .1), sub=3, col="viol", hi="pink_hi", lo="cosmos"); block(m, star(.42, 4, .4), .1, (0, -.9, .15), FRONT, bevel=.02, col="white", hi="white", lo="pink_hi")
def halo(m): m.tube([(.85 * math.cos(t), .35 * math.sin(t), 1.1) for t in np.linspace(0, 2 * PI, 25)], .11, 6, **G3("sun")); catface(m, dict(col="ivory", hi="white", lo="ivory_lo"))
def smiley(m): catface(m)
def plus(m): block(m, [(-.35, -1.1), (.35, -1.1), (.35, -.35), (1.1, -.35), (1.1, .35), (.35, .35), (.35, 1.1), (-.35, 1.1), (-.35, .35), (-1.1, .35), (-1.1, -.35), (-.35, -.35)], .5, (0, .25, 0), FRONT, bevel=.14, **CREAM)
def log(m): m.lathe([(.5, 0), (.55, .1), (.55, 2.0), (.5, 2.1)], (-1.05, 0, -.3), (0, PI / 2, 0), 14, **G3("bark")); m.lathe([(.5, 0), (0, .02)], (-1.05, 0, -.3), (0, -PI / 2, 0), 14, **CORK); m.box((.3, .3, .5), (.2, 0, .1), (0, .3, 0), bevel=.08, **G3("bark"))
ORDER = [("Paw", paw), ("Bell", bell), ("Box", frommodel(b_common, .5)), ("Gift", gift), ("Bed", bed), ("Wheel", wheel), ("Collar", collar), ("Purse", purse),
    ("Star", starry), ("Fish", fishy), ("Rod", rodicon), ("Book", book), ("Question", question), ("Music", note), ("Sound", speaker), ("Mute", lambda m: speaker(m, True)),
    ("Sun", sun), ("Moon", moon), ("Cat", catface), ("CatSad", lambda m: catface(m, dict(col="blue", hi="blue_hi", lo="blue_lo"), True)), ("Clover", clover), ("Clock", clock), ("Hourglass", glass), ("Heart", heart),
    ("Sparkles", sparkle), ("Crown", crownic), ("Gem", gemic), ("Plate", plate), ("Shoe", shoe), ("House", house), ("Lock", lock), ("Check", check),
    ("Cross", cross), ("Bang", bang), ("Bag", bag), ("Medal", medal), ("Leaf", leafic), ("Bamboo", bambooic), ("Shell", shellic), ("Blossom", flower_(PI_, G3("sun"))),
    ("Daisy", flower_(CREAM, G3("sun"))), ("Butterfly", butter), ("Boat", boat), ("Candy", candy), ("Galaxy", galaxy), ("Cactus", cactus), ("Snow", snow), ("Crystal", crystal),
    ("Castle", castle), ("Scale", scale), ("Bolt", bolt), ("Pencil", pencil), ("Wave", wave), ("Rainbow", rainbow), ("Party", party), ("Backpack", backpack),
    ("Trophy", trophy), ("Sleep", sleepz), ("Bubbles", bubbles), ("Orb", orb), ("Halo", halo), ("Plus", plus), ("Log", log), ("BoxEpic", frommodel(b_epic, .5))]
def render(px=128, ss=2, cols=8, names=None, out="icons"):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; mt = bpy.data.materials.new("vc"); mt.use_nodes = True; nt = mt.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Color"; g = nt.nodes.new("ShaderNodeGamma"); g.inputs[1].default_value = 2.0; nt.links.new(a.outputs[0], g.inputs[0]); nt.links.new(g.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .38; b.inputs["Specular IOR Level"].default_value = .45
    try: sc.render.engine = "BLENDER_EEVEE"
    except TypeError: sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.eevee.taa_render_samples = 24; sc.view_settings.view_transform = "Standard"; sc.render.film_transparent = True; sc.render.image_settings.color_mode = "RGBA"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs; bg[0].default_value = (.82, .80, 1.0, 1); bg[1].default_value = .85
    for e, rot, col in ((2.9, (.72, .1, -.55), (1, .95, .86)), (1.1, (-1.9, 0, 2.6), (1, .72, .9))): su = bpy.data.lights.new("s", "SUN"); su.energy = e; su.angle = .25; su.color = col; so = bpy.data.objects.new("s", su); so.rotation_euler = rot; sc.collection.objects.link(so)
    cd = bpy.data.cameras.new("c"); cd.type = "ORTHO"; cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam; P_ = px * ss; sc.render.resolution_x = sc.render.resolution_y = P_; T = []; d = V((-.24, -1, .30)).normalized()
    for name, f in [o for o in ORDER if not names or o[0] in names]:
        m = I(name, f); obs = m.objects(ao=.4)
        for o in obs:
            o.data.materials.append(mt)
            for p in o.data.polygons: p.use_smooth = p.use_smooth
        R = (-d).to_track_quat("-Z", "Y").to_matrix(); pts = np.concatenate([np.array([v.co[:] for v in o.data.vertices]) for o in obs]) @ np.array(R); lo, hi = pts.min(0), pts.max(0); mid = R @ V(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2)); cd.ortho_scale = max(hi[0] - lo[0], hi[1] - lo[1]) * 1.17; cam.location = mid + d * 30; cam.rotation_euler = R.to_euler()
        p = os.path.join(HERE, "renders", "_i%d.png" % os.getpid()); sc.render.filepath = p; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(p); q = np.array(i.pixels[:], np.float32).reshape(P_, P_, 4); bpy.data.images.remove(i); os.remove(p); T.append(q)
        for o in obs: bpy.data.objects.remove(o)
    def finish(q):
        """a dark violet rim and a white one around it, so an icon reads on any background; then smaller"""
        A = q[..., 3]; r1, r2 = int(P_ * .020), int(P_ * .034)
        def grow(a, r): o = a.copy(); yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; [np.maximum(o, np.roll(a, (y, x), (0, 1)), out=o) for y, x in zip(yy.ravel(), xx.ravel()) if r * r - 2 * r < x * x + y * y <= r * r + r]; return o
        k1 = grow(A, r1); col = np.zeros_like(q); col[..., :3] = np.array([.36, .22, .42]); rgb = q[..., :3] * A[..., None] + col[..., :3] * (1 - A[..., None]); al = np.maximum(A, k1)
        o = np.dstack([rgb * al[..., None], al]); o = o.reshape(px, ss, px, ss, 4).mean((1, 3)); a = np.maximum(o[..., 3:], 1e-4); return np.dstack([np.where(o[..., 3:] > .003, o[..., :3] / a, np.array([.36, .22, .42])), o[..., 3:]])
    T = [finish(q) for q in T]
    while len(T) % cols: T.append(np.zeros_like(T[0]))
    A = np.concatenate([np.concatenate(T[k:k + cols], 1) for k in range(0, len(T), cols)][::-1], 0).astype(np.float32); i = bpy.data.images.new("o", A.shape[1], A.shape[0], alpha=True); i.alpha_mode = "STRAIGHT"; i.pixels.foreach_set(A.ravel()); os.makedirs(os.path.join(HERE, "out", "ui"), exist_ok=True); i.filepath_raw = os.path.join(HERE, "out", "ui", out + ".png"); i.file_format = "PNG"; i.save(); print("ICONS", len(T), A.shape, flush=True)
if __name__ == "__main__": render(names=[a for a in ARGS if a[0] != "-"] or None, out="icons_part" if [a for a in ARGS if a[0] != "-"] else "icons")
