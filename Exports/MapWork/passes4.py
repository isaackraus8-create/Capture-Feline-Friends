# Pictures of the passes +1 and +2 Hatching Slots, 2x Bells, 2x Gold (2026-12-25): out/ui/passes4.png (4 cells of 256 px, for the shop) and
# out/ui/passes4_big.png (4 cells of 400 px, for passart4.py). blender -b --factory-startup -P passes4.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons, buttons; from icons import *
from buttons import put, kitten, hand, ORANGE
GREY = dict(col="B9B4CC", hi="E4E1F0", lo="8C86A6"); WHITE = dict(col="ivory", hi="white", lo="ivory_lo"); CARD = dict(col="E9B982", hi="F8DDB4", lo="C08A55")
MINT = dict(col="5FD48E", hi="B4F5CB", lo="2FA366")
def at(x, y, z, s=1.0, r=(0, 0, 0)): return mat((x, y, z), r) @ Matrix.Scale(s, 4)
def plusbig(m, x, z, s=.8, y=-1.6): put(m, lambda q: block(q, [(-.38, -1.1), (.38, -1.1), (.38, -.38), (1.1, -.38), (1.1, .38), (.38, .38), (.38, 1.1), (-.38, 1.1), (-.38, .38), (-1.1, .38), (-1.1, -.38), (-.38, -.38)], .6, (0, .3, 0), FRONT, bevel=.16, **MINT), at(x, y, z, s))
def catbox(m, k, p=PI_, z=0.0):
    # an open box with a paw on it, flaps folded out, a kitten looking out
    m.box((2.6, 1.7, 1.55), (0, 0, -2.05 + z), bevel=.12, **k)
    [m.box((.85, 1.6, .16), (a * 1.6, 0, -.62 + z), (0, a * .42, 0), bevel=.06, **k) for a in (-1, 1)]
    m.box((2.5, .16, .5), (0, -.98, -.92 + z), (.5, 0, 0), bevel=.06, **k)
    pawp(m, .62, (0, -.88, -1.55 + z), h=.12, n=12, **p)
def slots1(m):
    put(m, lambda q: kitten(q, ORANGE), at(0, .1, .35, .98)); catbox(m, CARD); [hand(m, a * .78, -.95, -.42, r=.28) for a in (-1, 1)]; plusbig(m, 1.5, -1.45, .72)
def slots2(m):
    LIL = G3("lilac"); m.box((2.9, 1.8, 1.5), (0, .05, -3.45), bevel=.14, **LIL); m.box((3.1, 1.95, .42), (0, .05, -2.35), bevel=.12, **LIL); m.box((.5, 2.0, 1.95), (0, .03, -3.46), bevel=.05, **PI_)
    put(m, lambda q: kitten(q, GREY, True), at(0, .1, .35, .98)); catbox(m, CARD); [hand(m, a * .78, -.95, -.42, GREY, .28) for a in (-1, 1)]; plusbig(m, 1.75, -2.75, .8, -1.7)
def onebell(m): bell(m)
def bells(m):
    put(m, lambda q: kitten(q, WHITE), at(-.1, .5, 1.1, .92)); put(m, onebell, at(-.75, -.45, -1.05, 1.32, (0, .16, 0))); put(m, onebell, at(1.05, -1.0, -1.3, 1.08, (0, -.2, 0)))
def coin(m, s): m.cyl(1.25, .42, (0, .1, 0), FRONT, n=34, bevel=.12, **G3("sun")); m.tube([(1.02 * math.cos(t), -.33, 1.02 * math.sin(t)) for t in np.linspace(0, 2 * PI, 41)], .1, 7, **GD); s(m)
def pawc(m): pawp(m, .74, (0, -.3, -.02), h=.16, n=14, **GD)
def fishc(m): m.ball((.52, .16, .34), (-.14, -.36, 0), sub=3, **GD); block(m, [(.25, 0), (.72, -.36), (.6, 0), (.72, .36)], .2, (0, -.28, 0), FRONT, bevel=.06, **GD); m.ball((.07, .05, .08), (-.4, -.5, .08), sub=1, col="iron", hi="iron", lo="iron_lo")
def gold(m):
    put(m, lambda q: kitten(q, ORANGE, True), at(0, .5, 1.2, .95)); put(m, lambda q: coin(q, fishc), at(-.62, -.3, -.95, 1.12, (0, .1, 0))); put(m, lambda q: coin(q, pawc), at(1.12, -.95, -1.35, .86, (0, -.12, 0)))
    put(m, lambda q: hand(q, 0, 0, 0), at(-1.2, -.75, .32)); put(m, lambda q: hand(q, 0, 0, 0), at(.8, -.6, .0, .95))
icons.ORDER[:] = [("Slots1", slots1), ("Slots2", slots2), ("Bells2", bells), ("Gold2", gold)]
if __name__ == "__main__": render(px=256, cols=4, out="passes4"); render(px=400, cols=4, out="passes4_big")
