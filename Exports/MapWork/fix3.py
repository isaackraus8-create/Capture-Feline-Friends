# Third fix list of the owner (2026-12-24): the models of fix2.py were too detailed for the game. Chunky, simple versions in the map's
# own style (STYLE.md: few big shapes, wide bevels). These win over the same names in fix2.py. Every shape is closed: nothing is see-through.
# Run: blender -b -t 3 --factory-startup -P fix3.py -- [Names] --sheet      (CULL=1 draws it as Roblox does, front faces only)
import os; _H3 = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H3, "fix2.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "fix2.py", "exec"))
pal(seastone="A9DCE0 E6FBF8 5C9DB8", sph="E9BE7E FFE2AE B9824E", arm="B4C0DC F0F5FF 7482AC")
_za = {"__file__": os.path.join(_H3, "zone_a.py"), "__name__": "zone_a_"}; _t = open(_za["__file__"], encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "zone_a.py", "exec"), _za); trunk, pine_snow = _za["trunk"], _za["pine_snow"]
def crown(m, at, r, h, n=5, col="gold", gem="tred"):
    """a solid crown: a band, a filled top and fat points"""
    x, y, z = at; m.lathe([(0, 0), (r, 0), (r * 1.08, .18 * h), (r * 1.0, .5 * h), (0, .5 * h)], at, n=n * 2, smooth=False, **KW(col))
    for i in range(n): a = -PI / 2 + TAU * i / n; m.lathe([(0, 0), (r * .36, 0), (r * .30, h * .35), (0, h * .8)], (x + cos(a) * r * .74, y + sin(a) * r * .74, z + h * .42), (0, 0, a), 5, smooth=False, **KW(col)); m.ball(r * .17, (x + cos(a) * r * 1.04, y + sin(a) * r * 1.04, z + h * .27), sub=1, **KW(gem if i % 2 == 0 else "cyanx"))
# ---- the sea king's temple
_src = open(os.path.join(_H3, "zone_k.py"), encoding="utf-8").read()
def temple3():
    """the round ruin with a chunky stone cat king: a mermaid tail, a beard, a crown, a fat golden trident"""
    m = Model("LagoonTemple", 744); m.lathe([(0, -.5), (13, -.5), (13, .6), (12, .7), (12, 1.4), (11, 1.5), (11, 2.2), (0, 2.25)], n=20, smooth=False, **AQ)
    for i in range(8):
        a = TAU * i / 8 + PI / 8; x, y = 9.4 * cos(a), 9.4 * sin(a); h = 13 if y > -1 or abs(x) > 6 else 0
        if i == 7: h = 6.5
        if h: m.box((3.0, 3.0, .8), (x, y, 2.2), (0, 0, a), bevel=.2, **AQ); m.lathe([(0, 0), (1.15, 0), (1.3, .3), (1.05, h * .5), (.95, h), (0, h)], (x, y, 2.9), n=11, smooth=False, **AQ)
        if h > 10: m.box((2.8, 2.8, .9), (x, y, 2.9 + h), (0, 0, a), bevel=.2, **AQ)
    for i in range(12): a = TAU * (i + .5) / 24 * 1.06 - .12; m.box((2.7, 2.6, 2.0), (9.4 * cos(a), 9.4 * sin(a), 16.7), (0, 0, a + PI / 2), bevel=.22, wob=.05, **AQ)
    S, T = KW("seastone"), KW("tritn"); Y = 1.2
    m.lathe([(0, 0), (4.6, 0), (4.6, .9), (4.0, 1.15), (4.0, 1.9), (0, 1.95)], (0, Y, 2.2), n=12, smooth=False, **AQ); B = 4.1
    # body, tail with a big fluke round to the left
    m.ball((2.35, 2.05, 2.9), (0, Y + .2, B + 2.7), sub=2, **S); limb(m, spl([(.6, Y + .4, B + 1.3, 2.0), (-1.6, Y - .5, B + .95, 1.5), (-3.1, Y - .3, B + .8, 1.05), (-3.9, Y + 1.0, B + 1.5, .75), (-4.1, Y + 1.5, B + 3.0, .5)], 3), ("tritn_lo", "tritn", "tritn_hi"), 9, end="round")
    m.slab([(0, -.3), (1.0, .4), (2.0, 1.7), (1.0, 1.75), (0, 1.1), (-1.0, 1.75), (-2.0, 1.7), (-1.0, .4)], .55, (-4.1, Y + 1.7, B + 3.0), FRONT, bevel=.16, **T)
    m.lathe([(0, 0), (2.15, 0), (2.4, .35), (2.2, .75), (0, .75)], (0, Y + .15, B + 1.5), n=12, smooth=False, sy=.9, **KW("gold"))
    # arms: one on the belt, one with the trident
    m.tube([(-1.9, Y, B + 4.3), (-2.8, Y - .7, B + 3.0), (-1.7, Y - 1.9, B + 2.3)], [.8, .72, .7], 8, "seastone"); m.ball((.82, .8, .75), (-1.6, Y - 1.95, B + 2.25), sub=2, **S)
    m.tube([(1.9, Y, B + 4.3), (3.0, Y - .6, B + 4.1), (3.7, Y - 1.3, B + 4.9)], [.8, .72, .7], 8, "seastone"); m.ball((.9, .9, .85), (3.75, Y - 1.4, B + 5.0), sub=2, **S)
    tx, ty = 3.75, Y - 1.5; m.tube([(tx, ty, B - .1), (tx, ty, B + 9.2)], .27, 7, "gold"); m.box((3.1, .55, .55), (tx, ty, B + 8.6), bevel=.15, **KW("gold"))
    for d in (-1.3, 0, 1.3): k = .5 if d == 0 else 0; m.tube([(tx + d, ty, B + 8.8), (tx + d, ty, B + 10.0 + k)], .25, 6, "gold"); m.lathe([(0, 0), (.52, 0), (0, 1.25)], (tx + d, ty, B + 9.9 + k), n=5, smooth=False, **KW("gold"))
    # head: round and wide, a beard in three lobes, a calm carved face
    H = B + 7.1; F = Y - .15; m.ball((2.45, 2.15, 2.05), (0, F, H), sub=3, **S); [ear(m, (s * 1.45, F + .1, H + 1.35), 1.5, 1.8, .95, (0, s * .3, 0), "seastone", inner="cpink") for s in (-1, 1)]
    m.ball((1.15, .75, .75), (0, F - 1.85, H - .62), sub=2, **KW("seastone")); m.ball((.36, .26, .24), (0, F - 2.55, H - .32), sub=1, **KW("cpink"))
    for x, z, a, b in ((0, -2.35, 1.0, 1.55), (-1.05, -1.85, .85, 1.25), (1.05, -1.85, .85, 1.25)): m.ball((a, .75, b), (x, F - 1.55, H + z), sub=2, col="white", hi="white", lo="seastone")
    [m.tube([(s * .1, F - 2.5, H - .85), (s * 1.1, F - 2.35, H - 1.1), (s * 2.0, F - 1.75, H - .7)], [.36, .38, .14], 7, "white", hi="white", lo="seastone") for s in (-1, 1)]
    for s in (-1, 1): m.ball((.40, .22, .50), (s * 1.05, F - 1.93, H + .28), (0, 0, s * .45), sub=2, **KW("ink")); m.ball((.14, .1, .15), (s * 1.05 - .1, F - 2.12, H + .48), sub=1, **KW("snow"))
    crown(m, (0, F + .05, H + 1.55), 1.45, 1.7)
    m.lathe([(0, -3), (1.1, -3), (1.1, 3), (0, 3)], (5.0, -9.6, 1.6), (PI / 2, 0, 1.0), n=11, smooth=False, **AQ); [moss(m, p, r, r * .7, .7, 1.2, 9, i, "cteal") for i, (p, r) in enumerate((((-9, 3.8, 18.6), 2.4), ((2.6, 9.4, 18.6), 2.6), ((-10, -6, 1.6), 2.2)))]; tubes_at(m, -11.6, -7.4, "cpink", 1.1); tubes_at(m, 11.8, 6.4, "cviolet", 1.2); return m
# ---- the wreck: no golden head at the bow, a flat cat flag
def wreck3():
    global wreck; keep = wreck; a = _src.index("def wreck():"); t = _src[a:_src.index("\ndef octopus")]; c0 = 'm.ball((1.5, 1.9, 1.6), (0, -16.6, 8.6)'; assert t.count(c0) == 1
    i = t.index(c0); j = t.index("\n", i); exec(compile(t[:i].rstrip().rstrip(";") + t[j:], "wreck", "exec"), globals())
    try: return wreck2()
    finally: wreck = keep
# ---- seahorse: one clear S with a curled tail
def seahorse3():
    m = Model("LagoonSeahorse", 747); C = ("tyel_lo", "tyel", "tyel_hi"); O = KW("torange"); m.lathe([(0, -.4), (4.2, -.4), (4.2, .5), (3.4, .7), (3.2, 1.6), (0, 1.7)], n=12, smooth=False, **AQ)
    limb(m, spl([(-1.35, 0, 3.75, .34), (-1.75, 0, 2.95, .46), (-1.0, 0, 2.25, .58), (.2, 0, 2.35, .72), (1.0, 0, 3.4, .92), (.9, 0, 5.0, 1.25), (.3, 0, 7.2, 1.85), (.35, 0, 9.4, 2.1), (.9, 0, 11.6, 1.75), (.9, 0, 13.6, 1.35), (.2, 0, 15.2, 1.3)], 3), C, 10, end="round")
    m.ball((2.0, 1.75, 1.75), (-.35, 0, 15.9), sub=2, **KW("tyel")); m.tube([(-1.6, 0, 15.6), (-3.4, 0, 15.0), (-4.5, 0, 14.65)], [1.05, .68, .72], 9, "tyel"); m.ball((.32, .5, .5), (-4.75, 0, 14.6), sub=1, **O)
    for r, x, z, t in ((1.42, .78, 5.4, .22), (1.98, .30, 7.4, .08), (2.18, .42, 9.4, -.12), (1.86, .86, 11.4, -.2)): m.lathe([(r - .3, -.28), (r + .08, -.2), (r + .14, 0), (r + .08, .2), (r - .3, .28)], (x, 0, z), (0, t, 0), 10, smooth=False, **O)
    for s in (-1, 1): m.ball((.62, .3, .72), (-1.0, s * 1.52, 16.2), sub=2, **KW("ink")); m.ball((.2, .14, .22), (-1.2, s * 1.76, 16.5), sub=1, **KW("snow")); m.ball((.4, .16, .28), (-1.5, s * 1.38, 15.2), sub=1, **KW("cpink")); m.slab([(0, -.7), (1.5, -1.0), (1.8, 0), (1.4, .95), (0, .7)], .35, (1.0, s * 1.35, 13.4), (PI / 2, 0, s * .45), bevel=.12, **O)
    for x, z, a, h in ((-.6, 17.3, -.1, 1.5), (.7, 17.0, .55, 1.6), (1.55, 15.8, 1.0, 1.4)): m.lathe([(0, 0), (.72, 0), (.55, h * .5), (0, h)], (x, 0, z), (0, a, 0), 6, smooth=False, **O)
    m.slab([(0, -1.9), (1.7, -2.0), (2.5, -.7), (2.5, .8), (1.6, 1.9), (0, 1.6)], .6, (2.1, .3, 9.2), FRONT, bevel=.18, **O); return m
# ---- harp: the same harp, eight plain thick strings that run into the frame
def harp3():
    m = Model("CrystalHarp", 754); up_ = spl([(5.4, 0, -.6, 1.6), (5.8, 0, 5, 1.2), (4.6, 0, 11, 1.0), (1.6, 0, 15.6, .9), (-2.2, 0, 16.2, .85), (-4.6, 0, 18.4, .7), (-6.4, 0, 18.0, .5), (-6.2, 0, 16.6, .3)], 3); lo_ = spl([(5.4, 0, 0, 1.4), (1.2, 0, 1.3, 1.2), (-3.4, 0, 6.5, 1.0), (-5.6, 0, 12.0, .9), (-4.6, 0, 18.0, .7)], 3)
    limb(m, up_, ("wit_lo", "wit", "wit_hi"), 8, end="round"); limb(m, lo_, ("geo_lo", "geo", "geo_hi"), 8, end="round")
    def at(c_, x, best): return best([a[2] + (b[2] - a[2]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(c_, c_[1:]) if min(a[0], b[0]) <= x <= max(a[0], b[0]) and abs(a[0] - b[0]) > 1e-6])
    glow(m)
    for i in range(7): xb = 3.5 - 1.15 * i; xt = xb - .2; k = "geoi_hi" if i % 2 else "geob_hi"; m.tube([(xb, 0, at(lo_, xb, min)), (xt, 0, at(up_, xt, min))], .16, 5, k, hi="white", lo=k)
    m.on("Main"); cluster(m, [(6.6, -.6, -.3, 6.4, 1.2), (7.6, .9, -.55, 4.4, .9), (4.2, 1.4, .2, 3.6, .9)], (0, 0, -.3), xp("geoi")); cluster(m, [(-.8, -1.2, .1, 2.8, .7), (.6, 1.2, -.2, 2.4, .6)], (0, 0, -.3), xp("geob")); m.lathe([(0, -.3), (8, -.3), (7.6, .3), (0, .45)], (1, 0, 0), n=14, smooth=False, sy=.62, **KW("geo")); return m
# ---- sphinx: big smooth stone blocks, a solid striped head-cloth, a calm cat face
def sphinx3():
    m = Model("DesertSphinx", 711); S = KW("sph"); G, L_ = KW("goldx"), KW("lapis")
    m.box((18.5, 38, 1.6), (0, 3.5, -1.1), bevel=.4, **KW("sstone")); m.box((11.5, 24, 9.6), (0, 10, .3), bevel=2.4, taper=.86, **S); m.ball((6.3, 6.6, 6.2), (0, 18.4, 5.2), sub=2, **S)
    for s in (-1, 1):
        m.ball((3.0, 5.6, 4.9), (s * 5.2, 16.6, 3.8), sub=2, **S); m.box((3.4, 7.5, 2.6), (s * 7.0, 10.6, .3), bevel=.9, **S)
        m.box((4.0, 16.5, 3.8), (s * 4.5, -8.6, .3), bevel=1.0, **S); m.ball((2.6, 2.7, 2.2), (s * 4.5, -16.8, 2.1), sub=2, **S); [m.box((.34, 1.0, 1.3), (s * 4.5 + d, -19.0, 1.1), (.25, 0, 0), bevel=.1, **KW("sdark")) for d in (-.85, .85)]; m.box((4.5, 1.5, 4.25), (s * 4.5, -9.6, .15), bevel=.25, **G)
    limb(m, spl([(5.0, 23.6, 1.6, 1.1), (8.4, 21.6, 1.4, 1.05), (9.6, 17.0, 1.4, 1.0), (9.2, 13.4, 1.6, 1.3)], 3), ("sph_lo", "sph", "sph_hi"), 8, end="round")
    m.box((10.4, 8.0, 12.2), (0, -.6, .4), bevel=2.0, taper=.82, **S); m.lathe([(0, 0), (6.0, 0), (6.3, .5), (5.9, 1.3), (0, 1.3)], (0, -1.0, 9.6), n=14, smooth=False, sy=.78, **G); m.lathe([(0, 0), (5.3, 0), (5.6, .45), (5.2, 1.1), (0, 1.1)], (0, -1.1, 10.8), n=14, smooth=False, sy=.78, **L_)
    # head-cloth: solid blocks from the crown to the shoulders, striped, closed on every side
    for i in range(7): w = (10.6, 11.6, 12.8, 14.0, 15.0, 15.6, 15.2)[i]; m.box((w, 6.6 - .22 * i, 1.75), (0, .8, 20.3 - 1.62 * i), bevel=.32, **(G if i % 2 else L_))
    m.lathe([(0, 0), (5.3, 0), (5.6, .8), (5.1, 2.4), (3.4, 3.9), (0, 4.6)], (0, -.6, 21.6), n=14, smooth=False, sy=.86, **G); m.lathe([(0, 0), (5.75, 0), (6.0, .55), (5.75, 1.15), (0, 1.15)], (0, -.75, 21.0), n=14, smooth=False, sy=.88, **L_)
    [ear(m, (s * 3.3, -.6, 24.0), 3.0, 3.6, 1.9, (0, s * .34, 0), "sph", inner="tealt") for s in (-1, 1)]
    m.ball((4.75, 4.5, 4.9), (0, -2.7, 17.3), sub=3, **S); m.ball((2.0, 1.25, 1.35), (0, -6.75, 15.6), sub=2, col="sph_hi", hi="sph_hi", lo="sph"); m.ball((.72, .45, .45), (0, -7.95, 16.3), sub=1, **KW("sdark")); [m.tube([(0, -7.95, 15.8), (s * .6, -7.85, 15.3), (s * 1.3, -7.45, 15.55)], .16, 5, "sdark") for s in (-1, 1)]
    for s in (-1, 1): m.ball((1.0, .42, .82), (s * 2.05, -6.62, 18.2), (0, 0, s * .42), sub=2, col="canvas_hi", hi="canvas_hi", lo="canvas"); m.ball((.46, .3, .66), (s * 1.95, -6.92, 18.2), (0, 0, s * .3), sub=1, **KW("tealt")); m.tube([(s * .95, -6.95, 18.0), (s * 2.0, -7.0, 19.05), (s * 3.2, -6.1, 18.6), (s * 4.2, -4.9, 18.0)], [.16, .26, .24, .14], 6, "sdark")
    m.lathe([(0, 0), (.85, 0), (1.1, 3.0), (.8, 3.7), (0, 3.7)], (0, -6.1, 11.2), n=6, smooth=False, **L_); [m.lathe([(0, 0), (1.12 + .07 * i, 0), (1.2 + .07 * i, .3), (0, .3)], (0, -6.1, 11.9 + 1.0 * i), n=6, smooth=False, **G) for i in range(3)]
    m.lathe([(0, 0), (.8, 0), (1.15, 1.2), (.7, 2.4), (0, 2.8)], (0, -5.75, 21.6), n=6, smooth=False, sy=.7, **G); m.ball((.45, .3, .6), (0, -6.55, 23.0), sub=1, **KW("tealt"))
    m.slab([(-1.8, 0), (1.8, 0), (1.8, 4.2), (0, 5.6), (-1.8, 4.2)], .9, (0, -7.0, .3), FRONT, bevel=.2, **KW("sstone")); pawp(m, 1.05, (0, -7.95, 2.9), FRONT, .16, "sdark")
    [m.ball((rx, ry, rz_), p, sub=2, **KW("dune")) for p, rx, ry, rz_ in (((-9.6, 6, -1.2), 5, 11, 2.8), ((10.4, 9, -1.2), 5, 11, 2.6), ((0, 25, -1.2), 12, 6, 4.0), ((0, -13, -1.0), 2.4, 7, 1.7))]; return m
# ---- knight: round plates, one shield, one cape
def knight3():
    m = Model("RoyalKnight", 762); A, G = KW("arm"), KW("gold")
    m.box((5.4, 4.8, 1.3), (0, 0, -.3), bevel=.22, **KW("marble")); m.box((4.7, 4.1, .6), (0, 0, 1.0), bevel=.14, **G)
    for s in (-1, 1): m.lathe([(0, 0), (.85, 0), (.72, .8), (.8, 2.6), (0, 2.6)], (s * .95, .1, 1.6), n=9, smooth=False, **A); m.ball((.9, 1.25, .6), (s * .95, -.4, 1.95), sub=2, **A)
    m.lathe([(0, 0), (2.0, 0), (2.05, .4), (1.55, 1.3), (1.95, 2.8), (1.4, 3.7), (0, 3.8)], (0, 0, 3.8), n=12, sy=.82, smooth=False, **A); m.lathe([(0, 0), (1.72, 0), (1.85, .3), (1.72, .6), (0, .6)], (0, 0, 4.85), n=12, smooth=False, sy=.84, **G); pawp(m, .62, (0, -1.62, 6.35), FRONT, .16, "tred")
    m.tube([(-1.85, 0, 6.9), (-2.45, -.4, 5.7), (-2.0, -1.3, 5.2)], [.62, .56, .55], 8, "arm"); m.tube([(1.85, 0, 6.9), (2.5, -.4, 5.8), (2.45, -1.2, 5.5)], [.62, .56, .55], 8, "arm"); [m.ball((1.05, 1.0, .9), (s * 1.95, 0, 7.05), sub=2, **A) for s in (-1, 1)]; m.ball((.68, .68, .62), (2.5, -1.35, 5.5), sub=2, **A)
    m.slab([(-1.7, 0), (1.7, 0), (2.4, -5.0), (1.2, -5.5), (0, -5.0), (-1.2, -5.5), (-2.4, -5.0)], .4, (0, 1.75, 7.6), (PI / 2 + .1, 0, 0), bevel=.12, **KW("tred"))
    z = 9.35; m.ball((2.0, 1.85, 1.8), (0, 0, z), sub=2, **A); [ear(m, (s * 1.2, 0, z + 1.2), 1.35, 1.7, .95, (0, s * .3, 0), "arm", inner="gold") for s in (-1, 1)]; m.lathe([(0, 0), (1.98, 0), (2.12, .22), (1.98, .45), (0, .45)], (0, 0, z + .45), n=14, smooth=False, sy=.93, **G); m.box((2.9, 1.0, .62), (0, -1.22, z - .28), bevel=.2, **KW("ink")); glow(m); [m.ball((.3, .14, .2), (s * .72, -1.70, z + .03), sub=1, col="cyanx_hi", hi="cyanx_hi", lo="cyanx") for s in (-1, 1)]; m.on("Main")
    m.box((.42, .5, 1.1), (0, -1.68, z - .42), bevel=.14, **G); m.lathe([(0, 0), (1.35, 0), (1.72, .75), (1.8, 1.05), (0, 1.05)], (0, -.12, z - 1.62), n=12, smooth=False, sy=.95, **A); m.ball((.62, .3, .42), (0, -1.62, z - .92), sub=1, **A); m.ball((.24, .16, .18), (0, -1.95, z - .72), sub=1, **KW("tred"))
    m.tube([(0, .1, z + 1.6), (0, .5, z + 2.9), (0, 1.8, z + 3.1), (0, 2.8, z + 1.7)], [.34, .66, .66, .14], 8, "tred")
    sh = lambda k: [(-1.35 * k, 1.3 * k), (-1.35 * k, -.3 * k), (0, -1.75 * k), (1.35 * k, -.3 * k), (1.35 * k, 1.3 * k)]
    with moved(m, mat((-1.95, -1.9, 5.3), (0, 0, -.2))): m.slab(sh(1.05), .4, (0, 0, 0), FRONT, bevel=.12, **G); m.slab(sh(.8), .2, (0, -.36, 0), FRONT, bevel=.06, **KW("lapis")); pawp(m, .72, (0, -.58, .05), FRONT, .14, "gold")
    x, y = 2.55, -1.75; m.tube([(x, y, 1.6), (x, y, 13.0)], .24, 7, "hull"); m.lathe([(0, 0), (.48, 0), (.62, .7), (0, 2.5)], (x, y, 12.8), n=6, smooth=False, **A); m.slab([(0, -.5), (1.7, -1.3), (2.1, 0), (1.7, 1.3), (0, .5)], .34, (x, y + .17, 12.0), FRONT, bevel=.1, **A); m.lathe([(0, 0), (.42, 0), (.5, .25), (.42, .5), (0, .5)], (x, y, 11.0), n=7, smooth=False, **G); return m
# ---- snowy pines: the zone's own leaf tiers with thick snow, taller and each with a shape of its own; no ice on them
def cap(m, pts, n=10): limb(m, spl(pts, 3), ("snow_lo", "snow", "snow_hi"), n, end="round")
def pine_big3():
    m = Model("PineSnowBig", 21); trunk(m, 1.6, 6); pine_snow(m, ((3.4, 10.8, 8.4), (8.6, 15.8, 7.0), (13.6, 20.4, 5.6), (18.2, 24.8, 4.2), (22.6, 29.0, 2.8)), 0, 3.3, 14, 16, 1.0); return m
def pine_mid3():
    m = Model("PineSnowMid", 22); trunk(m, 1.05, 3.8); pine_snow(m, ((2.3, 8.4, 5.6), (6.6, 12.4, 4.3), (10.6, 16.2, 2.9)), 0, 2.5, 12, 14, .8); cap(m, [(0, 0, 14.4, 1.15), (.1, 0, 16.0, .85), (.7, 0, 17.4, .62), (1.7, 0, 17.8, .46), (2.3, 0, 17.0, .36)]); return m
def pine_small3():
    m = Model("PineSnowSmall", 23); trunk(m, .66, 2, 4); pine_snow(m, ((1.1, 5.2, 3.5), (3.7, 7.4, 2.7)), 0, 1.7, 10, 12, .6); m.ball((1.75, 1.7, 1.5), (0, 0, 7.4), sub=2, **SNOW); [ear(m, (s * .95, 0, 8.4), 1.15, 1.45, .8, (0, s * .3, 0), "snow", inner="ice") for s in (-1, 1)]; return m
def icicles3(name, seed, W, spec):
    m = Model(name, seed); g = m.rng; D = 9.0; n = 9; limb(m, spl([(-W / 2 + W * i / (n - 1), g.uniform(-.2, .2), D + g.uniform(-.1, .1), .75 if 0 < i < n - 1 else .3) for i in range(n)], 2), ("snow_lo", "snow", "snow_hi"), 7)
    for x, L, r in spec: m.lathe([(0, -L), (r * .55, -L * .5), (r, 0), (0, .2)], (x * W / 2, 0, D), n=6, smooth=False, **KW("ice"))
    return m
F3 = dict(LagoonTemple=temple3, LagoonWreck=wreck3, LagoonSeahorse=seahorse3, CrystalHarp=harp3, DesertSphinx=sphinx3, RoyalKnight=knight3, PineSnowBig=pine_big3, PineSnowMid=pine_mid3, PineSnowSmall=pine_small3,
    IcicleRowA=lambda: icicles3("IcicleRowA", 41, 12, [(-.82, 3.0, .7), (-.42, 5.6, 1.0), (-.02, 3.2, .75), (.38, 6.4, 1.1), (.78, 3.4, .75)]), IcicleRowB=lambda: icicles3("IcicleRowB", 42, 9, [(-.7, 2.8, .7), (-.15, 5.0, 1.0), (.42, 3.0, .75), (.82, 2.0, .5)]))
if __name__ == "__main__": main(os.environ.get("SHEET", "fix3"), F3, px=int(os.environ.get("PX", "560")), cols=int(os.environ.get("COLS", "4")), views=eval(os.environ.get("VIEWS", "((-28, 18),)")))
