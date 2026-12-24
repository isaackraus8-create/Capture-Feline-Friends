# Second set (2026-12-22): the glowing crystals that float over the Crystal Garden, dock decks, pilings, ropes, pads, buoys and signs.
# Run: blender -b -t 3 --factory-startup -P gear2.py -- [Names] --sheet
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gear import *

# ---------------------------------------------------------------- floating crystals: no rock, pointed at both ends, made of light
def shard(m, r, up, dn, at, rot, cols, n=6):
    """a cut crystal pointed at both ends; cols: dark foot, middle, bright tip. Every facet has its own tone"""
    M = mat(at, rot); g = m.rng; q = g.random() * 6; bm = bmesh.new(); P0 = [bm.verts.new((r * math.cos(2 * PI * i / n + q), r * math.sin(2 * PI * i / n + q), up * g.uniform(.28, .42))) for i in range(n)]
    P1 = [bm.verts.new((r * .92 * math.cos(2 * PI * i / n + q), r * .92 * math.sin(2 * PI * i / n + q), -dn * g.uniform(.18, .32))) for i in range(n)]; T, D = bm.verts.new((0, 0, up)), bm.verts.new((0, 0, -dn))
    for i in range(n): j = (i + 1) % n; bm.faces.new([P1[i], P1[j], P0[j], P0[i]]); bm.faces.new([P0[i], P0[j], T]); bm.faces.new([P1[j], P1[i], D])
    bm.normal_update(); L = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"] += [tuple(M @ v.co) for v in bm.verts]; bm.verts.index_update(); lo, mi, hi = [c(x) for x in cols]
    for f in bm.faces:
        w = .5 + .5 * math.sin(math.atan2(f.normal.y, f.normal.x) * 2 + 1); L["f"].append([b + v.index for v in f.verts]); L["s"].append(False); cs = []
        for v in f.verts: t = (v.co.z + dn) / (up + dn); k = mix(lo, mi, min(1, t * 2)) if t < .5 else mix(mi, hi, t * 2 - 1); cs.append(mix(k * .80, mix(k, hi, .35), w))
        L["c"].append(cs)
def floater(name, cols, seed):
    m = Model(name, seed); m.on("Glow", material="Neon", ao=False); shard(m, .82, 3.3, 2.7, (0, 0, 0), (.04, .05, 0), cols)
    for i, (a, d, z, s, t) in enumerate(((.4, 1.25, -.35, .50, .32), (2.5, 1.35, .45, .44, -.28), (4.3, 1.20, -.75, .40, .30))): shard(m, .95 * s, 2.7 * s, 2.2 * s, (d * math.cos(a), d * math.sin(a), z), (math.sin(a) * -t, math.cos(a) * t, 0), cols)
    for i in range(6): a = i * PI / 3 + .5; shard(m, .13, .34, .30, (2.1 * math.cos(a), 2.1 * math.sin(a), .5 * math.sin(a * 2 + seed)), (.3, .2, a), cols, 4)
    return m
def f_pink(): return floater("FloatCrystalPink", ("8A35D8", "E06CFF", "FFC8FF"), 201)
def f_blue(): return floater("FloatCrystalBlue", ("2C5BE0", "45BEFF", "C4F4FF"), 202)

# ---------------------------------------------------------------- docks. A deck piece: 12 wide (x), 8 long (y), its walking surface at z 0
WD_ = lambda m, t=.07: dict(col=np.clip(c("wood_hi") * m.rng.uniform(1 - t, 1 + t * .6) * np.array([1, m.rng.uniform(.96, 1.0), m.rng.uniform(.92, 1.02)]), 0, 1), hi=mix(P["wood_hi"], P["path"], .45), lo=mix(P["wood"], P["wood_hi"], .35))
def deck(name, seed, w=12.0, n=4, brk=True):
    m = Model(name, seed); g = m.rng
    for i in range(n):
        y = -n + 1 + 2 * i; cut = [0] if not brk or i % 2 == 0 else [g.uniform(-w * .22, w * .22)]; xs = [-w / 2 - g.uniform(.05, .22)] + (cut if len(cut) and i % 2 else []) + [w / 2 + g.uniform(.05, .22)]
        for a, b in zip(xs, xs[1:]):
            m.box((b - a - .06, 1.86, .52), ((a + b) / 2, y, -.52 - g.uniform(0, .035)), (0, 0, g.uniform(-.004, .004)), bevel=.1, **WD_(m))
            for x in (a + .5, b - .5):
                for q in (-.45, .45): m.lathe([(.13, 0), (.10, .05), (0, .06)], (x, y + q, -.02), n=6, smooth=False, **IRON)
    for s in (-1, 1): m.box((.6, 2 * n, .62), (s * (w / 2 - .75), 0, -1.1), bevel=0, **DKW)
    return cull(m)
def deckA(): return deck("DockDeckA", 203)
def deckB(): return deck("DockDeckB", 204)
def deckwide(): return deck("DockDeckWide", 205, 26.0)
def ramp():
    m = Model("DockRamp", 206); g = m.rng; n = 5      # 10 wide, 16.75 long, planks along the slope with cleats across
    for i in range(n): x = -4 + 2 * i; m.box((1.86, 16.75, .52), (x, 0, -.52 - g.uniform(0, .03)), bevel=.1, **WD_(m))
    for i in range(7): y = -7.2 + 2.4 * i; m.box((9.3, .42, .2), (0, y, -.04), bevel=.07, **WOOD); [m.lathe([(.13, 0), (.10, .05), (0, .06)], (x, y, .15), n=6, smooth=False, **IRON) for x in (-4, -2, 0, 2, 4)]
    return cull(m)
def piling():
    """a mooring post seen from the side: 10 high, top at z 0, thick bark rings, a rope and a wet dark foot"""
    m = Model("DockPiling", 207); m.lathe([(.60, -10), (.66, -7), (.60, -4.2), (.68, -4.0), (.62, -2.2), (.66, -.3), (.52, 0), (0, .02)], n=9, smooth=False, **{**WOOD, "lo": "wood_lo"})
    m.lathe([(.64, -1.9), (.80, -1.8), (.70, -1.66), (.80, -1.5), (.70, -1.36), (.80, -1.22), (.64, -1.1)], n=9, smooth=False, col="path", hi="path_hi", lo="path_lo"); m.lathe([(.66, -5.4), (.76, -5.2), (.74, -4.7), (.64, -4.5)], n=9, smooth=False, col="leaf_teal", hi="leaf_teal_hi", lo="pine")
    for a, z in ((.4, -4.3), (1.1, -4.6), (2.9, -4.2), (4.4, -4.5), (5.3, -4.25)): m.ball((.18, .18, .14), (.70 * math.cos(a), .70 * math.sin(a), z), sub=1, **CREAM)
    return m
def pcap(): m = Model("DockPilingCap", 208); m.lathe([(.78, 0), (.86, .12), (.80, .36), (.3, .62), (0, .66)], n=9, smooth=False, col="wood_hi", hi="path", lo="wood"); return m
def mrope():
    m = Model("MooringRope", 209); m.tube([(x, 0, .9 * ((x / 7) ** 2 - 1) * .9) for x in np.linspace(-7, 7, 13)], .17, 6, col="path", hi="path_hi", lo="path_lo"); return m      # 14 long, ends at z 0, sags .8
def ringpost(): m = Model("BuoyPost", 210); m.box((.5, .5, 4.3), (0, 0, 0), bevel=.1, taper=.9, wob=.02, **WOOD); m.box((.8, .8, .34), (0, 0, 4.2), bevel=.1, col="wood_hi", hi="wood_hi", lo="wood"); m.ball((.28, .28, .22), (0, 0, 4.62), sub=1, **PI_); m.box((1.1, 1.1, .35), (0, 0, 0), bevel=.1, **DKW); return cull(m)
def buoy():
    m = Model("RopeBuoy", 211); m.lathe([(0, -.62), (.55, -.5), (.84, 0), (.80, .16)], n=12, **CREAM); m.lathe([(.86, .1), (.86, .4)], n=12, smooth=False, **G3("coralr")); m.lathe([(.80, .36), (.50, .72), (.2, .82), (0, .84)], n=12, **CREAM); m.lathe([(.14, .8), (.16, 1.0), (0, 1.1)], n=6, **GD); return m
def pad_(name, seed, k, icon):
    m = Model(name, seed); m.lathe([(3.9, 0), (3.9, .16), (3.7, .28), (3.4, .28), (3.34, .2)], n=28, smooth=False, **CREAM); m.lathe([(3.36, .18), (0, .19)], n=28, smooth=False, **k); m.on("Glow", material="Neon", ao=False); pawp(m, 2.2, (0, -.35, .18), (0, 0, 0), h=.10, n=12, col=k["hi"], hi="white", lo=k["hi"]); m.on("Main"); return m
def rodpad(): return pad_("PadRods", 212, G3("sky"), None)
def marketpad(): return pad_("PadMarket", 213, G3("sun"), None)
def welcome():
    """front -Y; the text board is 9 x 2.8, its middle at z 5, front face at y -.2; ground at z 0"""
    m = Model("WelcomeFrame", 214); X, z0, z1 = 4.5, 3.6, 6.4
    for s in (-1, 1): signpost(m, s * 4.1, .55, 7.0, .8)
    A, B = [(-X - .5, z0 - .5), (X + .5, z0 - .5), (X + .5, z1 + .5), (-X - .5, z1 + .5)], [(-X, z0), (X, z0), (X, z1), (-X, z1)]
    strip(m, A, B, .7, (0, .30, 0), bevel=.15, closed=True, **PI_); m.box((2 * X + .8, .25, z1 - z0 + .8), (0, .42, z0 - .4), bevel=.08, **DKW)
    for a in (-1, 1): ear(m, (a * 2.9, .1, z1 + .35), 1.8, 1.6, .8, (0, a * .12, 0), inner="blossom_hi", **PI_)
    for i in range(5): a = -.9 + i * .45; block(m, [(math.cos(a + PI / 2) * .2 + q[0], math.sin(a + PI / 2) * .2 + q[1]) for q in ((-.2, 0), (.2, 0), (.34 * 1, .8), (0, 1.05), (-.34, .8))], .18, (0, -.28, z1 + .15), (PI / 2, -a, 0), bevel=.05, col="FFB7A0", hi="cream", lo="coralr")
    return cull(m)
def towel():
    m = Model("BeachTowel", 215)
    for i in range(7): m.box((3.4, .9, .12), (0, -2.7 + .9 * i, .02 * (i % 2)), bevel=.04, **(PI_ if i % 2 else CREAM))
    for y in (-3.25, 3.25): [m.box((.1, .34, .05), (-1.5 + .43 * i, y, .03), bevel=0, **PI_) for i in range(8)]
    pawp(m, .9, (0, 0, .13), (0, 0, 0), h=.05, n=9, **PI_); return m
MAKERS = dict(FloatCrystalPink=f_pink, FloatCrystalBlue=f_blue, DockDeckA=deckA, DockDeckB=deckB, DockDeckWide=deckwide, DockRamp=ramp, DockPiling=piling, DockPilingCap=pcap, MooringRope=mrope, BuoyPost=ringpost, RopeBuoy=buoy, PadRods=rodpad, PadMarket=marketpad, WelcomeFrame=welcome, BeachTowel=towel)
# built above the ground so the baked shade is right: place these this much lower
LOW = dict(DockDeckA=1.5, DockDeckB=1.5, DockDeckWide=1.5, DockRamp=1.5, DockPiling=10, MooringRope=1.5, RopeBuoy=.7)
def raised(f, dz):
    def g():
        m = f()
        for L in m.L.values(): L["v"] = [(p[0], p[1], p[2] + dz) for p in L["v"]]
        return m
    return g
MAKERS = {k: raised(f, LOW[k]) if k in LOW else f for k, f in MAKERS.items()}
if __name__ == "__main__": main("gear2", MAKERS, cols=int(os.environ.get("COLS", 5)), px=int(os.environ.get("PX", 380)), views=eval(os.environ.get("VIEWS", "((-28, 22),)")))
