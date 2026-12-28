# The Santa Crate (owner request 2026-12-25, limited tab of the shop): a crate in a Santa suit. blender -b -P santa.py ; out/santa.glb. Parts as in fix1.py's GroupCrate: Main, Lid (opens at the back), Glow.
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "fix1.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nF1 = ")], "fix1.py", "exec"))
RD = dict(col="E2404C", hi="FF7A78", lo="A8202F"); FU = dict(col="FFF6F2", hi="FFFFFF", lo="E3D6E2"); BK = dict(col="4A3A4C", hi="75607A", lo="2E2232"); HO = dict(col="3FAE68", hi="7FDF98", lo="237A48")
def fur(m, W, D, z, r=.5, n=(7, 6)):
    """a ring of soft white puffs round a W x D box"""
    for a in (-1, 1):
        for i in range(n[0]): m.ball((r * 1.12, r, r * .95), ((i / (n[0] - 1) - .5) * W, a * D / 2, z), sub=2, **FU)
        for i in range(1, n[1] - 1): m.ball((r, r * 1.12, r * .95), (a * W / 2, (i / (n[1] - 1) - .5) * D, z), sub=2, **FU)
def crate():
    m = Model("SantaCrate", 521); W, D, H = 5.6, 4.6, 3.5; m.box((W, D, H), (0, 0, .25), bevel=.5, **RD); fur(m, W - .1, D - .1, .5, .52)
    m.box((W + .22, D + .22, .9), (0, 0, 1.75), bevel=.12, **BK)
    m.box((1.9, .34, 1.5), (0, -D / 2 - .14, 1.45), bevel=.2, **GD); m.box((1.1, .3, .72), (0, -D / 2 - .22, 1.84), bevel=.08, **BK); pawp(m, .5, (0, -D / 2 - .38, 2.12), FRONT, h=.12, **GD)
    for a in (-1, 1): m.ball((.3, .2, .3), (a * 1.75, -D / 2 - .02, 3.1), sub=2, **GD)
    m.on("Glow", material="Neon", ao=False); m.box((W - .5, D - .5, .22), (0, 0, H + .22), bevel=0, col="FFF0B8", hi="FFF8DC", lo="FFD98A")
    m.on("Lid"); z = H + .4; m.box((W + .3, D + .3, .75), (0, 0, z), bevel=.24, **FU); fur(m, W + .25, D + .25, z + .36, .56)
    m.box((W - .1, D - .1, 1.25), (0, 0, z + .55), bevel=.5, taper=.78, **RD)
    for a in (-1, 1): ear(m, (a * 1.75, .1, z + 1.5), 1.7, 1.7, .85, (0, a * .22, 0), inner="pink_hi", **RD)
    # the hat's tip flops over the front corner, with a pompom; holly between the ears
    m.tube([(.0, .55, z + 1.6), (.25, .35, z + 2.5), (.75, -.2, z + 3.05), (1.35, -1.0, z + 2.85), (1.6, -1.6, z + 2.2)], [1.05, .85, .62, .42, .26], 12, **RD); m.ball(.58, (1.66, -1.8, z + 1.85), sub=2, **FU)
    for a, r in ((-1, .5), (1, -.5)): block(m, [(0, -.12), (.35, -.42), (.5, -.2), (.85, -.36), (.95, -.08), (1.3, 0), (.95, .08), (.85, .36), (.5, .2), (.35, .42), (0, .12)] if a > 0 else [(-0, .12), (-.35, .42), (-.5, .2), (-.85, .36), (-.95, .08), (-1.3, 0), (-.95, -.08), (-.85, -.36), (-.5, -.2), (-.35, -.42), (0, -.12)], .22, (-.75, -2.35, z + 1.35), FRONT, bevel=.06, **HO)
    for x, y in ((-.95, 1.2), (-.55, 1.22), (-.75, 1.55)): m.ball(.25, (x, -2.55, z + y), sub=2, **RD)
    return m
if __name__ == "__main__": main("santa", dict(SantaCrate=crate), px=520, cols=2, views=((-24, 16), (155, 18)))
