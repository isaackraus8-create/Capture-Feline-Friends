# The 12 pet collars (Config.Collars): a band (its middle line has radius R, on the origin) and a charm hanging in front of it at PIV.
# Shared.CollarKit stretches the band to the cat's neck and hangs the charm on it. Layers: Band, Charm, Glow (Neon, on the band), CharmGlow.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from contextlib import contextmanager
PI = math.pi; R = 2.6; UP = 10.0; PIV = (0, -(R + .30), -.10)
@contextmanager
def moved(m, M):
    n = {k: len(L["v"]) for k, L in m.L.items()}; yield
    for k, L in m.L.items(): b = n.get(k, 0); L["v"][b:] = [tuple(M @ V(p)) for p in L["v"][b:]]
def K(a, lo=None, hi=None): a = hx(a); return dict(col=a, lo=hx(lo) if lo else a * np.array([.70, .66, .80]), hi=hx(hi) if hi else mix(a, [1, 1, 1], .35))
GOLD, SILV = K("FFC83E", "D07F2A", "FFF0A8"), K("D9E2F4", "8E9AC4", "FFFFFF")
def start(name): m = Model("Collar" + name, sum(map(ord, name))); m.on("Band"); return m
def on(a, r=R, z=0, tip=0): return mat((r * math.sin(a), -r * math.cos(a), z), (tip, 0, a))      # a spot on the band; -Y there points outwards
def band(m, k, h=.80, t=.30, r=R, n=36, puff=0.0, bev=.10, z=0):
    """a soft strap: bevelled edges, a little rounder outside with puff"""
    p = [(r - .55, z - h / 2 + bev * .5), (r + t - bev, z - h / 2), (r + t, z - h / 2 + bev)] + ([(r + t + puff, z)] if puff else []) + [(r + t, z + h / 2 - bev), (r + t - bev, z + h / 2), (r - .55, z + h / 2 - bev * .5)]; m.lathe(p, n=n, **k)
def piping(m, k, z, r=R + .28, w=.085, n=36): m.lathe([(r + w * math.cos(a), z + w * math.sin(a)) for a in np.linspace(-PI, PI, 7)], n=n, **k)
def around(n, skip=0, off=0.0): return [a for a in (2 * PI * (i + off) / n for i in range(n)) if min(a, 2 * PI - a) > skip]
@contextmanager
def charm(m, layer="Charm", tilt=0.0):
    old = m.layer; m.on(layer)
    with moved(m, mat(PIV, (tilt, 0, 0))): yield
    m.on(old)
def plate(m, pts, d, k, y=0.0, bevel=.09, back=None):
    """a chunky flat shape facing the front: pts (x, z) counter-clockwise, d deep"""
    m.slab([(x, z) for x, z in pts], d, (0, y, 0), (PI / 2, 0, 0), bevel=bevel, **k)
def heart(s, z=0): P_ = [(16 * math.sin(t) ** 3 / 17 * s, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17 * s + z) for t in np.linspace(0, 2 * PI, 23)[:-1]]; return P_[::-1]
def star(s, z=0, k=.50, n=5): return [(s * (1 if i % 2 == 0 else k) * math.sin(-i * PI / n), s * (1 if i % 2 == 0 else k) * math.cos(-i * PI / n) + z) for i in range(2 * n)]
def loop(m, k, z=.02, r=.17): m.tube([(0, -.02 + r * math.cos(a) * .9, z + r * math.sin(a)) for a in np.linspace(0, 2 * PI, 9)], .065, 5, **k)
def gem(m, r, at, k, n=8, deep=.9, rot=(PI / 2, 0, 0)): m.lathe([(0, -deep * r), (r, 0), (r * .92, r * .16), (r * .58, r * .42), (0, r * .42)], at, rot, n=n, smooth=False, **k)      # a cut stone; its table faces the front
def flower(m, r, k, c, n=6):
    """a daisy facing the front, lying on y = 0"""
    for i in range(n): m.ball((r * .30, r * .15, r * .44), (math.sin(2 * PI * i / n) * r * .56, 0, math.cos(2 * PI * i / n) * r * .56), (0, 2 * PI * i / n, 0), sub=1, **k)
    m.ball((r * .32, r * .26, r * .32), (0, -r * .08, 0), sub=1, **c)
def leaf(m, L, k, rot): m.ball((L * .26, L * .10, L * .5), tuple(Euler(rot).to_matrix() @ V((0, 0, L * .42))), rot, sub=1, **k)
def bell(m, s, k, dark):
    m.lathe([(0, -1.32 * s), (.36 * s, -1.24 * s), (.62 * s, -.98 * s), (.70 * s, -.70 * s), (.80 * s, -.66 * s), (.80 * s, -.54 * s), (.70 * s, -.50 * s), (.60 * s, -.22 * s), (.34 * s, -.03 * s), (0, .02 * s)], n=14, **k)
    m.box((.92 * s, .10 * s, .10 * s), (0, -.60 * s, -1.02 * s), (.5, 0, 0), bevel=.02, **dark); m.ball(.12 * s, (-.46 * s, -.54 * s, -.98 * s), sub=1, **dark); m.ball(.12 * s, (.46 * s, -.54 * s, -.98 * s), sub=1, **dark)
DARK = K("6B3B22")
def ribbon():
    m = start("Ribbon"); p = K("FF8DBE", "E0569A", "FFD0E6"); w = K("FFF4FA", "F2C4DE"); band(m, p, .92, .24, puff=.05); piping(m, w, .34, R + .22, .06); piping(m, w, -.34, R + .22, .06)
    with charm(m):
        for x in (-1, 1):
            with moved(m, mat((x * .16, -.12, -.05), (0, x * -.16, 0))):
                m.ball((.86, .34, .60), (x * .88, 0, 0), sub=2, **p); m.ball((.40, .20, .30), (x * .92, -.24, 0), sub=1, **K("E0569A", "C23F84", "F57FB5"))
            plate(m, [(x * .05, -.1), (x * .42, -.12), (x * 1.08, -1.30), (x * .78, -1.22), (x * .60, -1.52)][::x], .16, p, y=.04, bevel=.05)
        m.ball((.36, .34, .38), (0, -.22, -.02), sub=2, **K("FFA9D0", "E868A6", "FFE3F0"))
    return m
def bellc():
    m = start("Bell"); band(m, K("E5484F", "A32748", "FF8A80"), .86, .28); c_ = K("FFF1D6", "E8B98A")
    for a in around(26, .22): 
        for z in (-.27, .27):
            with moved(m, on(a, R + .29, z)): m.box((.24, .07, .08), (0, 0, -.04), bevel=.02, **c_)
    with charm(m): m.box((.92, .22, 1.02), (0, .02, -.44), bevel=.10, **GOLD); 
    with charm(m):
        with moved(m, mat((0, -.30, -.18))): bell(m, 1.0, GOLD, DARK)
    return m
def daisy():
    m = start("Daisy"); g, g2 = K("6CC95A", "3B8F4E", "B4EE86"), K("4FAE54", "2F7F4C", "8FE07A"); T = np.linspace(0, 2 * PI, 49)
    for ph, k in ((0, g), (2 * PI / 3, g2), (4 * PI / 3, g)): m.tube([((R + .06 + .20 * math.cos(6 * t + ph)) * math.sin(t), -(R + .06 + .20 * math.cos(6 * t + ph)) * math.cos(t), .22 * math.sin(6 * t + ph)) for t in T], .20, 6, **k)
    W, Y = K("FFFDF6", "DDD3EA"), K("FFD23F", "E59A2A", "FFF0A0")
    for i, a in enumerate(around(9, .3, .5)):
        with moved(m, on(a, R + .36, .10 * (-1) ** i)): flower(m, .46, W, Y, 5) if i % 2 == 0 else [leaf(m, .62, g, (0, x, 0)) for x in (-1.0, 1.0)]
    with charm(m):
        for x in (-2.1, 2.1, 1.25, -1.25): leaf(m, 1.05, g, (0, x, 0))
        with moved(m, mat((0, -.22, -.15))): flower(m, 1.0, W, Y, 8)
    return m
def velvet():
    m = start("Velvet"); v = K("8D5BD6", "55309C", "C39CF7")
    n = 14
    for i in range(n):                                            # quilted cushions with a gold stud between them
        a = 2 * PI * i / n
        with moved(m, on(a, R + .02)): m.ball((.66, .36, .44), (0, 0, 0), sub=2, **v)
        with moved(m, on(a + PI / n, R + .27)): m.ball(.12, (0, 0, 0), sub=1, **GOLD)
    piping(m, GOLD, .40, R + .02, .09); piping(m, GOLD, -.40, R + .02, .09)
    with charm(m):
        loop(m, GOLD, -.02); plate(m, heart(.98, -.98), .26, GOLD, y=0, bevel=.10); plate(m, heart(.74, -.98), .30, K("FF7DB8", "D9468E", "FFC4E0"), y=-.16, bevel=.14); m.ball((.13, .06, .17), (-.32, -.46, -.74), (0, .6, 0), sub=1, **K("FFF6FB", "FFF6FB"))
    return m
def pearl():
    m = start("Pearl"); p = K("FFF6F0", "D8C2E2", "FFFFFF"); n = 20
    for i in range(n):
        a = 2 * PI * i / n
        with moved(m, on(a, R + .04)): m.ball(.40, (0, 0, 0), sub=2, **p)
        with moved(m, on(a + PI / n, R + .02)): m.cyl(.23, .10, (-.05, 0, 0), (0, PI / 2, 0), n=8, bevel=.02, **GOLD)
    with charm(m):                                                # an open shell with its pearl
        loop(m, GOLD, .04); s = K("FFC2D6", "E583B2", "FFEFF4")
        for i in range(7): a = (i / 6 - .5) * 2.0; L = 1.10 - .16 * abs(a); m.ball((.20, .15, L * .52), (math.sin(a) * L * .55, .04, -1.22 + math.cos(a) * L * .55), (0, a, 0), sub=1, **s)
        m.ball((.52, .20, .20), (0, 0, -1.26), sub=1, **s); m.ball(.36, (0, -.26, -1.0), sub=2, **p)
    return m
def starc():
    m = start("Star"); band(m, K("3D55C8", "26307F", "7F9BF5"), .90, .28); piping(m, GOLD, .43, R + .20, .085); piping(m, GOLD, -.43, R + .20, .085)
    for i, a in enumerate(around(13, .3)):
        with moved(m, on(a, R + .28, .06 * (-1) ** i)): plate(m, star(.27 if i % 2 else .20), .12, K("FFE27A", "F0A83A", "FFF8D0"), bevel=.03)
    with charm(m): loop(m, GOLD, .0); plate(m, star(1.08, -1.0, .56), .34, GOLD, y=.02, bevel=.15); plate(m, star(.70, -1.0, .56), .22, K("FFF3B0", "FFD152", "FFFFFF"), y=-.26, bevel=.10)
    return m
def crystal():
    m = start("Crystal"); band(m, SILV, .46, .20); k = [K("7FD8FF", "3F8BE0", "E6FBFF"), K("B9A8FF", "7A62E0", "F0EAFF")]
    for i, a in enumerate(around(18, .16)):
        with moved(m, on(a, R + .16, 0)): m.lathe([(0, -.62), (.23, -.24), (.23, .20), (0, .70 if i % 2 else .52)], (0, -.06, 0), (.12 * (-1) ** i, .16 * (-1) ** i, 0), n=5, smooth=False, **k[i % 2])
    with charm(m):
        loop(m, SILV, .0); m.lathe([(.12, 0), (.46, -.18), (.52, -.34), (.30, -.36)], (0, -.02, -.05), n=8, **SILV); m.lathe([(0, -1.75), (.42, -1.05), (.46, -.48), (.22, -.22), (0, -.2)], (0, -.02, 0), n=6, smooth=False, **k[0])
        for x in (-1, 1): m.lathe([(0, -.95), (.22, -.5), (.22, -.12), (0, .1)], (x * .46, .02, -.32), (0, x * -.42, 0), n=5, smooth=False, **k[1])
    return m
def golden():
    m = start("Golden"); n = 14                                   # a heavy curb chain
    for i in range(n):
        a = 2 * PI * i / n; t = np.linspace(0, 2 * PI, 13)
        with moved(m, on(a, R + .06)):
            with moved(m, mat((0, 0, 0), (.62 if i % 2 else -.62, 0, 0))): m.tube([(.80 * math.cos(q), 0, .40 * math.sin(q)) for q in t], .165, 6, **GOLD)
    with charm(m): m.lathe([(.16, -.34), (.30, -.22), (.30, .10), (.16, .22)], (0, .06, 0), n=8, **GOLD)
    with charm(m):
        with moved(m, mat((0, -.10, -.28))): bell(m, 1.18, GOLD, DARK); m.paw(.40, (0, -.80, -.40), (PI / 2 + .25, 0, 0), .06, col=hx("FFF3B8"), lo=hx("FFE48A"), hi=hx("FFFFFF"))
    return m
def rainbow():
    m = start("Rainbow"); C_ = ("FF6B7E", "FFA552", "FFE063", "7BDC7A", "62BDF6", "B08CF5"); h = .20
    for i, x in enumerate(C_): m.lathe([(R - .5, .5 - h * i - h), (R + .20, .5 - h * i - h), (R + .29, .5 - h * i - h / 2), (R + .20, .5 - h * i), (R - .5, .5 - h * i)], (0, 0, .10), n=36, **K(x, None))
    w = K("FFFFFF", "CFDDF7")
    for a in around(5, .3):
        with moved(m, on(a, R + .28, .02)): m.ball((.30, .16, .24), (0, 0, .04), sub=1, **w); m.ball((.20, .14, .17), (-.30, 0, -.05), sub=1, **w); m.ball((.20, .14, .17), (.30, 0, -.05), sub=1, **w)
    with charm(m):
        for i, x in enumerate(C_[:5]): r = 1.12 - i * .165; m.tube([(r * math.cos(a), 0, -1.18 + r * math.sin(a)) for a in np.linspace(0, PI, 11)], .105, 5, **K(x))
        for x in (-1, 1): m.ball((.40, .30, .30), (x * .80, -.02, -1.24), sub=1, **w); m.ball((.28, .24, .22), (x * .48, -.06, -1.34), sub=1, **w); m.ball((.24, .22, .2), (x * 1.14, 0, -1.34), sub=1, **w)
        plate(m, heart(.34, -1.08), .24, K("FF7DB8", "E0509A", "FFD0E6"), y=-.12, bevel=.08)
    return m
def galaxy():
    m = start("Galaxy"); band(m, K("3A2A86", "1E1650", "7452D8"), .92, .28, puff=.04); piping(m, K("8F6BFF", "5B3AD0", "D9C8FF"), .43, R + .20, .075); piping(m, K("8F6BFF", "5B3AD0", "D9C8FF"), -.43, R + .20, .075); rg = random.Random(4)
    m.on("Glow", material="Neon", ao=False)
    for i, a in enumerate(around(24, .30)):
        with moved(m, on(a, R + .30, rg.uniform(-.26, .26))): plate(m, star(.17 if i % 3 else .26, 0, .34, 4), .06, K("FFF6C8" if i % 2 else "BFE6FF", None), bevel=0)
    m.on("Band")
    for i, a in enumerate(around(4, .5, .5)):
        with moved(m, on(a, R + .34)): m.ball(.27, (0, 0, 0), sub=2, **K(("FF9A6B", "6BD6E8", "FF8BC4", "FFD76B")[i]))
    with charm(m):                                                # a planet with its ring
        loop(m, SILV, .02); m.ball(.72, (0, 0, -.92), sub=2, **K("9A6BFF", "4E2FB8", "F0B4FF"))
        with moved(m, mat((0, 0, -.92), (.38, .42, 0))): m.lathe([(.90, -.05), (1.24, -.03), (1.24, .03), (.90, .05), (.90, -.05)], n=20, **K("FFD98A", "F09A5A", "FFF4C8"))
    with charm(m, "CharmGlow"): m.on("CharmGlow", material="Neon", ao=False); [plate(m, [(x + p, z + q) for p, q in star(s, 0, .34, 4)], .06, K("FFF6C8"), y=-.5, bevel=0) for x, z, s in ((-.92, -.35, .24), (.88, -1.50, .20))]
    return m
def diamond():
    m = start("Diamond"); band(m, SILV, .72, .20, bev=.12); d = [K("CFF3FF", "7FBDF2", "FFFFFF"), K("F1FBFF", "A9D3F8", "FFFFFF")]
    for i, a in enumerate(around(17, .14)):
        with moved(m, on(a, R + .20)): gem(m, .34 if i % 2 else .27, (0, -.02, 0), d[i % 2], 8, .3)
    for z in (-.36, .36): piping(m, SILV, z, R + .18, .07)
    with charm(m):
        loop(m, SILV, .04); [m.tube([(x * .10, 0, -.10), (x * .46, -.05, -.22), (x * .70, -.02, -.52)], [.09, .10, .07], 5, **SILV) for x in (-1, 1)]
        m.lathe([(0, -1.72), (.92, -.76), (.94, -.66), (.58, -.34), (0, -.34)], (0, -.02, 0), n=8, smooth=False, **d[0]); m.ball(.13, (0, -.02, -.24), sub=1, **SILV)
        for x in (-1, 1): gem(m, .22, (x * .92, -.04, -.26), d[1], 6, .4)
    return m
def royal():
    m = start("Royal"); band(m, K("C22A52", "7A1540", "F06A86"), .70, .26, puff=.05, z=-.05); piping(m, GOLD, -.42, R + .16, .11); piping(m, GOLD, .32, R + .18, .11); f = K("FFFBF4", "D8CCE4"); n = 22
    for i in range(n):                                            # ermine below, crown points above
        a = 2 * PI * i / n
        with moved(m, on(a, R + .12, -.60)): m.ball((.40, .30, .27), (0, 0, 0), sub=1, **f); (i % 2 == 0) and m.ball((.07, .06, .12), (0, -.28, -.02), sub=1, **K("3A3048"))
    for i, a in enumerate(around(11)):
        with moved(m, on(a, R + .18, .30)): plate(m, [(-.42, 0), (.42, 0), (.10, .62), (-.10, .62)], .14, GOLD, y=.07, bevel=.05); m.ball(.15, (0, 0, .74), sub=1, **K(("FF4F6E", "5FC8FF", "7FE08A")[i % 3])); gem(m, .15, (0, -.05, .22), K("FF4F6E", "B01F4A", "FFC0CE"), 6, .3)
    with charm(m):
        with moved(m, mat((0, -.16, -.85))):
            m.lathe([(.62, -.32), (.74, -.30), (.74, -.02), (.62, 0)], n=12, **GOLD); m.lathe([(0, -.30), (.62, -.3), (.62, .1), (.36, .42), (0, .5)], n=12, **K("C22A52", "7A1540", "F06A86"))
            for i in range(6):
                with moved(m, on(2 * PI * i / 6, .68)): plate(m, [(-.32, -.06), (.32, -.06), (.09, .52), (-.09, .52)], .12, GOLD, y=.06, bevel=.04); m.ball(.13, (0, 0, .62), sub=1, **K("FFF6F0", "D8C2E2"))
            m.ball((.22, .16, .24), (0, -.76, -.15), sub=1, **K("FF4F6E", "B01F4A", "FFC0CE")); m.ball(.17, (0, 0, .62), sub=1, **GOLD)
        loop(m, GOLD, .02)
    return m
def up(f):
    def g():
        m = f()
        for L in m.L.values(): L["v"] = [(x, y, z + UP) for x, y, z in L["v"]]
        return m
    return g
MAKERS = {k: up(f) for k, f in dict(Ribbon=ribbon, Bell=bellc, Daisy=daisy, Velvet=velvet, Pearl=pearl, Star=starc, Crystal=crystal, Golden=golden, Rainbow=rainbow, Galaxy=galaxy, Diamond=diamond, Royal=royal).items()}
if __name__ == "__main__": main("collars", MAKERS, cols=4, px=420, views=((-18, 14),))
