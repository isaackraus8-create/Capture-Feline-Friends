# Shop windows for the two empty walls of the pet store, the group board and the epic group crate (2026-12-23).
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "store.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "store.py", "exec"))
_s = open(os.path.join(_H, "signs.py"), encoding="utf-8").read(); _p = dict(PK=PK, CR=CR, shopwindow=shopwindow, awning=awning, flowerbox=flowerbox, walllamp=walllamp, glass=glass, pawp0=pawp); exec(compile(_s[:_s.rindex("\nif __name__")], "signs.py", "exec")); globals().update(_p)
VI = G3("viol"); cos, sin = math.cos, math.sin; TAU = 2 * PI
def plush(m, x, y, z, s, k, line="lilac_lo"):
    """a little toy cat sitting on the sill"""
    m.ball((.62 * s, .55 * s, .68 * s), (x, y, z + .6 * s), sub=2, **k); m.ball((.58 * s, .52 * s, .50 * s), (x, y - .10 * s, z + 1.5 * s), sub=2, **k)
    for a in (-1, 1): ear(m, (x + a * .34 * s, y - .08 * s, z + 1.8 * s), .44 * s, .50 * s, .26 * s, (0, a * .3, 0), inner="pink_hi", **k); m.ball((.07 * s, .05 * s, .09 * s), (x + a * .2 * s, y - .60 * s, z + 1.54 * s), sub=1, col="iron_lo", hi="iron_lo", lo="iron_lo"); m.ball((.2 * s, .26 * s, .17 * s), (x + a * .3 * s, y - .45 * s, z + .17 * s), sub=1, **k)
    m.ball((.07 * s, .05 * s, .05 * s), (x, y - .63 * s, z + 1.42 * s), sub=1, col="pink", hi="pink", lo="pink"); m.tube([(x + .5 * s, y + .1 * s, z + .2 * s), (x + 1.0 * s, y - .1 * s, z + .25 * s), (x + 1.05 * s, y - .15 * s, z + .8 * s)], .12 * s, 6, **k)
def bay():
    """a big shop window with toys on its sill, under a striped awning, a lamp on each side; the wall is at y 0"""
    m = Model("StoreBay", 511); shopwindow(m, 0, 0, 3.6, 12.6, 6.8); awning(m, 0, 0, 13.2, 14.6, out=3.2, n=9)
    m.box((13.4, 2.1, .55), (0, -.85, 3.0), bevel=.16, **PK); [m.box((.7, 1.3, 1.2), (a * 5.2, -.55, 1.9), bevel=.16, taper=1.2, **CR) for a in (-1, 1)]
    W3 = lambda n: dict(col=n, hi=n + "_hi" if n + "_hi" in P else "white", lo=n + "_lo" if n + "_lo" in P else P[n] * .85)
    plush(m, -4.5, -1.0, 3.5, 1.15, dict(col="cream", hi="white", lo="cream_lo")); plush(m, 1.0, -1.0, 3.5, 1.3, W3("gold")); plush(m, 4.7, -1.0, 3.5, 1.05, W3("lilac")); yarn(m, (-2.0, -1.05, 4.25), .72, "pink", tail=False); m.ball((.55, .5, .5), (3.0, -1.1, 4.05), sub=2, **W3("blue")); m.box((1.1, .9, .8), (-.75, -1.05, 3.52), (0, 0, .15), bevel=.1, **W3("blue")); m.box((1.16, .24, .84), (-.75, -1.05, 3.52), (0, 0, .15), bevel=.03, **W3("gold"))
    [walllamp(m, a * 8.5, 0, 8.2, .62) for a in (-1, 1)]; [pawp(m, .85, (a * 8.5, 0, 12.2), h=.12, n=9, col="blue_hi", hi="white", lo="blue_hi") for a in (-1, 1)]; return m
def claw(m, x, y, z, s, k, n=3, d=.16, rot=FRONT):
    """three slashes: the mark of Claws Out Studios"""
    for i in range(n):
        q = (i - (n - 1) / 2) * .62 * s; l = (1.0 if i == n // 2 else .84) * s; o = [(q + .42 * l, l), (q + .06 * l, .2 * l), (q - .42 * l, -l), (q - .20 * l, .12 * l)]; block(m, [(x + a, z + b) for a, b in o], d, (0, y, 0), rot, bevel=.03, **k)
def board():
    K = VI; m = frame_("BoardGroup", 512, K, "blossom_hi", lambda m, z: claw(m, 0, -1.0, z, 1.05, VI, d=.3)); return m
def boardback(name, seed, K):
    """closes a board's back now that it stands free: a frame, a big paw, braces, the back of its medal (front of this piece looks to +Y)"""
    m = Model(name, seed); Z = 11.5
    with moved(m, side(PI, 0, 1.0)):
        rim(m, 18.6, 14.6, 1.0, .9, .45, .05, Z, K, .16); rim(m, 17.2, 13.2, .9, .2, .3, .05, Z, GD, .08); pawp(m, 4.2, (0, .02, Z - .6), FRONT, h=.4, n=14, **CREAM); m.lathe([(2.2, -1.3), (2.2, .2), (1.9, .45), (0, .45)], (0, 0, Z + 9.0), FRONT, 20, smooth=False, **GD); pawp(m, 1.2, (0, -.42, Z + 8.9), FRONT, h=.18, **CREAM)
        for a in (-1, 1): m.tube([(a * 7.2, -.2, 7.4), (a * 7.2, -3.4, .1)], .42, 6, **WOOD); m.box((1.9, 1.9, .8), (a * 7.2, -3.4, -.4), bevel=.2, **STONE)
    return m
def crate():
    """the epic group crate: Main = box, Lid = lid with cat ears (opens at the back edge), Glow = the light between them"""
    m = Model("GroupCrate", 513); W, D, H = 5.6, 4.6, 3.5; m.box((W, D, H), (0, 0, .25), bevel=.34, **VI); DK = dict(col="lilac_lo", hi="lilac", lo=P["lilac_lo"] * .7)
    for a in (-1, 1):
        for b in (-1, 1): m.box((.95, .95, H + .25), (a * (W / 2 - .32), b * (D / 2 - .32), .1), bevel=.18, **GD); m.ball((.62, .62, .4), (a * (W / 2 - .45), b * (D / 2 - .45), .22), sub=1, **GD)
    for a in (-1, 1): m.box((W - .9, .3, .5), (0, a * (D / 2 + .02), .35), bevel=.1, **GD); m.box((.3, D - .9, .5), (a * (W / 2 + .02), 0, .35), bevel=.1, **GD)
    block(m, rr(3.3, 2.3, .5, 4, 0, 2.0), .22, (0, -D / 2 + .02, 0), FRONT, bevel=.08, **CREAM); claw(m, 0, -D / 2 - .16, 2.0, .86, VI, d=.18); block(m, rr(3.3, 2.3, .5, 4, 0, 2.0), .22, (0, D / 2 + .22, 0), FRONT, bevel=.0, **CREAM)
    with moved(m, side(PI, 0, D / 2)): claw(m, 0, -.2, 2.0, .86, VI, d=.18)
    for s in (-1, 1):
        with moved(m, side(s * PI / 2, s * W / 2, 0)): pawp(m, 1.0, (0, -.02, 1.95), FRONT, h=.16, **PI_)
    m.on("Glow", material="Neon", ao=False); m.box((W - .5, D - .5, .22), (0, 0, H + .22), bevel=0, col="FFF0B8", hi="FFF8DC", lo="FFD98A")
    m.on("Lid"); z = H + .4; m.box((W + .5, D + .5, .75), (0, 0, z), bevel=.24, **VI); m.box((W - .1, D - .1, .75), (0, 0, z + .62), bevel=.34, taper=.82, **VI)
    for a in (-1, 1): m.box((.8, D + .62, .84), (a * 1.55, 0, z - .03), bevel=.12, **GD); m.box((.74, D * .84, .28), (a * 1.42, 0, z + 1.2), bevel=.1, **GD); ear(m, (a * 1.85, .1, z + 1.15), 1.7, 1.7, .85, (0, a * .22, 0), inner="pink_hi", **VI)
    m.box((1.5, .5, 1.5), (0, -D / 2 - .28, z - .75), bevel=.18, **GD); pawp(m, .46, (0, -D / 2 - .52, z - .02), FRONT, h=.12, col="iron", hi="iron", lo="iron_lo"); return m
F1 = dict(StoreBay=bay, BoardGroup=board, GroupCrate=crate, BoardBackA=lambda: boardback("BoardBackA", 514, PI_), BoardBackB=lambda: boardback("BoardBackB", 515, VI))
if __name__ == "__main__": main("fix1", F1, px=520, cols=4, views=eval(os.environ.get("VIEWS", "((-24, 16), (155, 18))")))
