# Pictures of the Bells, Gold and speed bundles (2026-12-28): six containers, from a handful to a mountain, each filled with bells, coins or shoes and bolts.
# out/ui/packs_bells.png, packs_gold.png, packs_speed.png (3 x 2 cells of 256 px, for the shop) and packs_*_big.png (400 px, for packart.py). blender -b --factory-startup -P packs.py [-- bells]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons, buttons, passes4, random; from icons import *
from buttons import put, kitten, hand, ORANGE
from passes4 import at, coin, pawc, fishc, GREY, WHITE
PINK = dict(col="F58CB4", hi="FFD0E2", lo="C4527F"); BLUE = dict(col="6CB8F2", hi="C4E8FF", lo="3A7CC0"); VIOLET = dict(col="A98BF5", hi="DDD0FF", lo="7253C4"); CREAMY = dict(col="FFF1D6", hi="white", lo="E0C79A")
def plainbell(m): m.lathe([(0, -.05), (.8, -.03), (.95, .05), (.92, .2), (.72, .42), (.62, .9), (.5, 1.25), (.25, 1.45), (0, 1.5)], (0, 0, -.7), n=22, **G3("sun")); m.ball(.2, (0, -.05, -.76), sub=2, **G3("gold")); m.ball(.17, (0, 0, .9), sub=2, **G3("gold"))
def bells(k): return bell if k == 0 else plainbell
def coins(k): return lambda q: put(q, lambda r: coin(r, fishc if k % 2 else pawc), at(0, 0, 0, .8))
def speed(k): return shoe if k % 2 == 0 else (lambda q: put(q, bolt, at(0, 0, 0, .82)))
def one(m, it, k, x, y, z, s, tilt=0.0, turn=0.0): put(m, it(k), at(x, y, z, s, (0, tilt, turn)))
def heap(m, it, z, w, rows, s, y=0.0, seed=4):
    # rows of things that lie on each other, the row at the back higher
    r = random.Random(seed); k = 1
    for j, n in enumerate(rows):
        for i in range(n):
            x = (i - (n - 1) / 2) * (w / max(1, max(rows) - .3)); one(m, it, k, x + r.uniform(-.06, .06), y + .42 * j + (.34 if i % 2 else 0), z + j * s * .95 + r.uniform(-.05, .05) - abs(x) * .10, s, r.uniform(-.42, .42)); k += 1
def handful(m, it, c): one(m, it, 0, -.35, .2, .1, 1.05, -.16); one(m, it, 1, .95, -.75, -.55, .68, .25)
def pouch(m, it, c):
    heap(m, it, 1.05, 1.4, (3, 2), .5, -.25)
    m.lathe([(0, 0), (1.0, .04), (1.42, .55), (1.34, 1.25), (.86, 1.75), (.92, 1.95), (1.18, 2.2), (1.02, 2.18), (.7, 1.9)], (0, 0, -1.5), n=26, **c); m.tube([(.93 * math.cos(t), .93 * math.sin(t), .3) for t in np.linspace(0, 2 * PI, 25)], .12, 7, **GD); pawp(m, .62, (0, -1.36, -.72), h=.12, n=12, **CREAMY)
def basket(m, it, c):
    put(m, lambda q: kitten(q, ORANGE), at(0, .35, 1.25, .92)); heap(m, it, .42, 2.05, (4,), .52, -.72)
    m.lathe([(0, 0), (1.25, .03), (1.62, 1.25), (1.72, 1.3), (1.72, 1.5), (1.5, 1.5), (1.4, 1.1)], (0, 0, -1.5), n=28, **WOOD); m.lathe([(1.36, .42), (1.5, .44), (1.6, .82), (1.46, .84)], (0, 0, -1.5), n=28, **c); pawp(m, .4, (0, -1.6, -.86), h=.1, n=12, **CREAMY)
def chest(m, it, c):
    put(m, lambda q: kitten(q, GREY, True), at(-.1, .75, 1.75, .9)); heap(m, it, .1, 3.0, (4, 3), .62, -.35)
    m.box((3.7, 2.0, 1.45), (0, 0, -2.0), bevel=.16, **c); [m.box((.34, 2.14, 1.6), (a * 1.3, 0, -2.0), bevel=.07, **GD) for a in (-1, 1)]; m.box((3.86, 2.14, .26), (0, 0, -.62), bevel=.08, **GD)
    m.box((3.7, .5, 1.5), (0, 1.35, -.2), (-.35, 0, 0), bevel=.16, **c); m.box((.8, .22, .8), (0, -1.05, -1.0), bevel=.1, **GD); pawp(m, .27, (0, -1.18, -1.02), h=.08, n=10, **PI_)
def cart(m, it, c):
    put(m, lambda q: kitten(q, WHITE), at(.85, .9, 2.35, .95)); heap(m, it, .05, 4.0, (5, 4, 3), .72, -.4)
    m.box((4.6, 2.2, 1.25), (0, 0, -2.0), bevel=.2, taper=1.1, **c); m.box((4.95, 2.45, .24), (0, 0, -.8), bevel=.1, **CREAMY); pawp(m, .5, (0, -1.24, -1.45), h=.1, n=12, **CREAMY)
    for a in (-1, 1): m.cyl(.82, .34, (a * 1.4, -1.0, -2.2), FRONT, n=24, bevel=.1, **GD); m.cyl(.5, .1, (a * 1.4, -1.3, -2.2), FRONT, n=20, bevel=.04, **CREAMY); m.ball(.2, (a * 1.4, -1.42, -2.2), sub=2, **PI_)
def mountain(m, it, c):
    k = 0; r = random.Random(9)
    for j, n in enumerate((7, 6, 5, 4, 3)):
        for i in range(n): x = (i - (n - 1) / 2) * 1.12; one(m, it, 1 + k, x + r.uniform(-.08, .08), -1.6 + j * .62 + abs(x) * .14 + (.4 if i % 2 else 0), -2.4 + j * .88 + r.uniform(-.08, .08), .84, r.uniform(-.4, .4)); k += 1
    put(m, lambda q: kitten(q, ORANGE, True), at(0, .9, 2.7, 1.25)); put(m, crownic, at(0, .75, 4.1, .62, (0, .1, 0)))
    for x, z, s in ((-3.2, -2.1, .62), (3.15, -2.2, .7), (1.5, -2.7, .5)): put(m, lambda q: q.lathe([(0, 0), (1.2, 1.15), (1.05, 1.5), (.65, 1.72), (0, 1.72)], (0, 0, -.95), (0, 0, .3), 8, smooth=False, **c), at(x, -2.3, z, s, (0, .2 * (1 if x > 0 else -1), 0)))
if __name__ == "__main__":
    for name, it, c in (("bells", bells, PINK), ("gold", coins, BLUE), ("speed", speed, VIOLET)):
        if ARGS and name not in ARGS: continue
        icons.ORDER[:] = [(f.__name__, lambda m, f=f, it=it, c=c: f(m, it, c)) for f in (handful, pouch, basket, chest, cart, mountain)]
        render(px=256, cols=3, out="packs_" + name); render(px=400, cols=6, out="packs_%s_big" % name)
