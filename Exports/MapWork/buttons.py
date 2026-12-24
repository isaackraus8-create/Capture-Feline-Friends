# Pictures for the Inventory and Index buttons and the Auto Wheel pass (2026-12-24): out/ui/buttons.png, 3 cells of 256 px. blender -b --factory-startup -P buttons.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons; from icons import *
ORANGE = dict(col="FFB56B", hi="FFE0B4", lo="E08A4A")
def put(m, f, M):
    """the model f draws, moved by M"""
    q = Model("q", 7); f(q)
    for n, L in q.L.items():
        D = m.L.setdefault(n, dict(v=[], f=[], c=[], s=[])); b = len(D["v"]); D["v"] += [tuple(M @ V(p)) for p in L["v"]]; D["f"] += [[i + b for i in x] for x in L["f"]]; D["c"] += L["c"]; D["s"] += L["s"]; m.flags.setdefault(n, {}).update(q.flags.get(n, {}))
def kitten(m, k=ORANGE, happy=False):
    m.ball((1.15, .8, .98), (0, 0, -.1), sub=3, **k); [ear(m, (a * .68, 0, .55), .9, .95, .5, (0, a * .32, 0), inner="blossom", **k) for a in (-1, 1)]
    m.ball((.46, .2, .32), (0, -.68, -.3), sub=3, **CREAM)
    for a in (-1, 1):
        if happy: m.tube([(a * .24, -.76, .0), (a * .33, -.77, .13), (a * .46, -.74, .17), (a * .59, -.68, .12), (a * .67, -.64, -.02)], .06, 6, col="iron_lo")
        else: m.ball((.2, .1, .27), (a * .45, -.70, .08), sub=3, col="iron", hi="iron", lo="iron_lo"); m.ball(.085, (a * .45 + .07, -.81, .2), sub=2, col="white", hi="white", lo="white"); m.ball(.045, (a * .45 - .07, -.80, -.04), sub=1, col="white", hi="white", lo="white")
        m.ball((.18, .06, .1), (a * .78, -.58, -.24), sub=2, **PI_); m.tube([(0, -.87, -.28), (a * .1, -.86, -.38), (a * .22, -.82, -.33)], .038, 5, col="iron_lo")
    m.ball((.11, .08, .08), (0, -.88, -.18), sub=2, **G3("rose")); [m.tube([(x, -.6 + abs(x) * .3, .66), (x * .9, -.74, .42)], .06, 5, col="D9793A") for x in (-.24, 0, .24)]
def hand(m, x, y, z, k=ORANGE, r=.3): m.ball((r, r * .8, r * .86), (x, y, z), sub=3, **k); [m.tube([(x + d, y - r * .78, z - r * .1), (x + d, y - r * .68, z - r * .55)], .03, 4, col="D9793A") for d in (-r * .3, r * .3)]
def bagcat(m):
    # a plump backpack that is a cat itself: ears, a face pocket; a kitten looks out of the top
    put(m, kitten, mat((0, .15, 1.0), (0, .06, 0)) @ Matrix.Scale(.78, 4))
    m.box((2.5, 1.35, 2.1), (0, 0, -1.75), bevel=.5, **PI_); m.box((2.62, 1.45, .62), (0, -.02, -.05), bevel=.26, **G3("rose"))
    [m.tube([(a * 1.2, .1, -.2), (a * 1.62, .1, -.5), (a * 1.62, .1, -1.2), (a * 1.2, .1, -1.5)], .16, 8, **G3("rose")) for a in (-1, 1)]
    m.box((1.75, .5, 1.05), (0, -.72, -1.6), bevel=.24, **TRIM); pawp(m, .62, (0, -.98, -1.08), h=.12, n=12, **PI_)
    m.box((.42, .3, .5), (0, -.78, -.28), bevel=.09, **GD); [hand(m, a * .82, -.5, .5, r=.27) for a in (-1, 1)]
def bookcat(m):
    # a thick album with a cat on its cover: ears on top, a paw clasp, a ribbon
    K = G3("teal"); m.box((2.3, .75, 2.7), (.05, .1, -1.5), bevel=.16, **K); m.box((2.2, .55, 2.5), (.17, .1, -1.4), bevel=.04, **CREAM); m.box((2.3, .2, 2.7), (.05, -.3, -1.5), bevel=.09, **K); m.box((.3, .9, 2.74), (-1.05, .08, -1.52), bevel=.16, col="teal_lo", hi="teal", lo="teal_lo")
    [ear(m, (.05 + a * .66, .05, 1.1), .8, .8, .5, (0, a * .2, 0), inner="blossom", **K) for a in (-1, 1)]
    put(m, lambda q: kitten(q, dict(col="ivory", hi="white", lo="ivory_lo"), True), mat((.05, -.30, .0)) @ Matrix.Diagonal((.72, .32, .72, 1)))
    [m.box((.36, .12, .36), (x, -.4, z), bevel=.07, **GD) for x in (-.86, .98) for z in (-1.42, .82)]
    m.tube([(.05, -.15, -1.45), (.07, -.3, -1.75), (.03, -.3, -2.05)], .13, 5, **G3("ruby"))
def autowheel(m):
    R = 1.75; ring = [(R * math.cos(t), 0, R * math.sin(t)) for t in np.linspace(0, 2 * PI, 49)]
    for y in (-.42, .5): m.tube([(x, y, z) for x, _, z in ring], .17, 9, **PI_)
    [m.box((.2, 1.1, .5), (1.72 * math.cos(a), .04, 1.72 * math.sin(a)), (0, -a, 0), bevel=.05, **CREAM) for a in np.linspace(0, 2 * PI, 19)[:-1]]
    m.lathe([(1.6, 0), (1.6, .1), (0, .1)], (0, .9, 0), FRONT, 32, col="lilac", hi="white", lo="lilac")
    put(m, lambda q: kitten(q, ORANGE, False), mat((0, -.1, -.1)) @ Matrix.Scale(1.0, 4)); [hand(m, a * .72, -.68, -1.28) for a in (-1, 1)]
    for a in (-1, 1): m.tube([(a * .95, .7, -1.2), (a * 1.55, .5, -2.35)], .2, 7, **WOOD)
    m.box((3.7, 1.3, .32), (0, .2, -2.62), bevel=.12, **WOOD)
    # two golden arrows going round: it runs by itself
    for s in (0, PI):
        q = 2.32; T = np.linspace(.35, 2.35, 15) + s; m.tube([(q * math.cos(t), -.25, q * math.sin(t)) for t in T], .17, 8, **G3("sun")); e = T[0]; p = V((q * math.cos(e), q * math.sin(e))); t = V((math.sin(e), -math.cos(e))); n = V((math.cos(e), math.sin(e)))
        block(m, [tuple(p + n * .46), tuple(p + t * .78), tuple(p - n * .46)], .36, (0, -.07, 0), FRONT, bevel=.08, **G3("sun"))
icons.ORDER[:] = [("Bag", bagcat), ("Album", bookcat), ("AutoWheel", autowheel)]
if __name__ == "__main__": render(px=256, cols=3, out="buttons"); render(px=400, cols=1, names=["AutoWheel"], out="auto_part")
