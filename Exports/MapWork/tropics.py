# The rainforest fishing island "Toucan Tropics" (2026-12-23): its shop, waterfall, plants, docks' decorations, birds. The big jungle trees come from the
# Tangled Jungle's models. Run: blender -b -t 3 --factory-startup -P tropics.py -- [Names] --sheet   -> out/tropics.glb
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "wild.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "wild.py", "exec"))
import zone_c as ZC
P.update({k: hx(v) for k, v in dict(tblk="3A3452", tblk_hi="6E6796", tblk_lo="211D35", bkg="A2E044", bkg_hi="E2FF9A", bkg_lo="5CA636", bko="FF9234", bko_hi="FFCB80", bko_lo="DE5C28", bkr="EA3E44", bkr_hi="FF9488", bkr_lo="A42636", ttq="30C2BC", ttq_hi="A4F4EC", ttq_lo="1B8290", ftb="4AA2F0", ftb_hi="B0E0FF", ftb_lo="2A62B8",
    straw="E2B65E", straw_hi="FFE9A6", straw_lo="B07C3C", bam="B9C765", bam_hi="EDF2A6", bam_lo="7C9144", banan="FFDF4E", banan_hi="FFF7AE", banan_lo="D9A62E", frogb="2A8CF2", frogb_hi="98D6FF", frogb_lo="1B4AA6", morph="2F8BFF", morph_hi="A4EEFF", morph_lo="1E3FB4").items()})
BK = lambda n: KW(n); DW = KW("jbark")
def toucan(m, at, k=1.0, yaw=0, perch=True, wings=True, tail=True, look=0):
    """a sitting toucan, about 4.6 k tall, looking to the front"""
    with moved(m, mat(at, (0, 0, yaw), k)):
        m.ball((.95, 1.05, 1.45), (0, .15, 1.75), (.28, 0, 0), sub=2, **BK("tblk"))
        with moved(m, mat((0, 0, 0), (0, 0, look))):
            m.ball((.80, .62, .98), (0, -.62, 2.35), (.1, 0, 0), sub=2, **BK("tyel")); m.ball((.86, .86, .84), (0, -.10, 3.42), sub=2, **BK("tblk")); m.ball((.74, .60, .70), (0, -.42, 3.32), sub=2, **BK("tyel"))
            pr = [(-.55, .62, 0), (-1.0, .66, .06), (-1.75, .60, .02), (-2.5, .42, -.16), (-2.95, .22, -.40), (-3.1, .05, -.62)]; n = 10; cs = ("bkg", "bkg", "bkg", "bkr", "bkr", "bkr")
            for i in range(5):      # the big painted beak
                a, b = pr[i], pr[i + 1]; vs = [(p[1] * .62 * cos(t), p[0], 3.42 + p[2] + p[1] * sin(t)) for p in (a, b) for t in (TAU * j / n + PI / 2 for j in range(n))]; c_ = cs[i + 1] if i < 2 else cs[i]
                raw(m, vs, [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)], [mix(P["bko_hi"], P["bko"], .5) if sin(TAU * j / n + PI / 2) > .55 and i < 3 else ramp(tr(c_), .5 + .45 * sin(TAU * j / n + PI / 2)) for _ in (0, 1) for j in range(n)])
            m.tube([(.40, -.60, 3.36), (.38, -1.5, 3.36), (.24, -2.6, 3.12)], .035, 4, "tblk_lo"); m.tube([(-.40, -.60, 3.36), (-.38, -1.5, 3.36), (-.24, -2.6, 3.12)], .035, 4, "tblk_lo")
            for s in (-1, 1):
                m.ball((.16, .36, .36), (s * .66, -.56, 3.70), (0, 0, -s * .35), sub=1, **BK("bkg")); m.ball((.14, .24, .24), (s * .74, -.62, 3.72), (0, 0, -s * .35), sub=1, col="ttq", hi="ttq_hi", lo="ttq"); m.ball((.13, .16, .17), (s * .81, -.68, 3.73), (0, 0, -s * .35), sub=1, col="tblk_lo", hi="tblk_lo", lo="tblk_lo"); m.ball((.05, .05, .05), (s * .92, -.76, 3.81), sub=0, col="white", hi="white", lo="white")
                m.slab([(-.22, 0), (.22, 0), (0, .5)], .16, (s * .44, .05, 4.06), (PI / 2, s * .35, 0), bevel=.03, **BK("tblk"))      # cat ear tufts
        if wings: [m.ball((.30, .85, 1.12), (s * .92, .35, 1.75), (.35, 0, s * .1), sub=2, **BK("tblk")) for s in (-1, 1)]
        m.ball((.52, .42, .34), (0, .72, .62), sub=1, **BK("bkr"))
        if tail: [m.slab([(-.22, 0), (.22, 0), (.26, 1.9), (0, 2.2), (-.26, 1.9)], .12, (x, .75, .85), (-1.0, 0, -x * .5), bevel=.03, **BK("tblk")) for x in (-.3, 0, .3)]
        [m.tube([(s * .38, -.05, .55), (s * .38, -.15, .1)], .11, 5, "ftb") for s in (-1, 1)]; [m.tube([(s * .38 + q * .16, -.05, .10), (s * .38 + q * .22, -.5, .06)], .085, 4, "ftb") for s in (-1, 1) for q in (-1, 1)]
def bamboo(m, a, b, r=.4, n=7, col="bam", nodes=None):
    a, b = V(a), V(b); m.tube([a, b], r, n, col, hi=col + "_hi", lo=col + "_lo", smooth=True); L = (b - a).length; d = (b - a).normalized(); R_ = V((0, 0, 1)).rotation_difference(d).to_euler()
    for i in range(1, nodes if nodes is not None else int(L / 2.6) + 1): p = a.lerp(b, (i + .2 * sin(i * 5)) / (nodes if nodes is not None else int(L / 2.6) + 1)); m.lathe([(r * 1.0, -.10), (r * 1.18, 0), (r * 1.0, .10)], tuple(p), tuple(R_), n, col + "_lo", hi=col, lo=col + "_lo")
def frond(m, p, a, L, w=1.0, droop=1.0, up=.3, col="jleaf"): palmleaf(m, p, a, L, w, up, col, droop, 4)
def frog(m, at, k=1.0, yaw=0, col="frogb"):
    with moved(m, mat(at, (0, 0, yaw), k)):
        m.ball((.72, .85, .55), (0, 0, .55), (-.25, 0, 0), sub=2, **BK(col)); m.ball((.60, .40, .34), (0, -.42, .45), sub=1, **BK("tyel"))
        for s in (-1, 1): m.ball((.27, .27, .30), (s * .38, -.42, 1.02), sub=1, **BK(col)); m.ball((.15, .10, .18), (s * .42, -.66, 1.06), sub=1, col="tblk_lo", hi="tblk_lo", lo="tblk_lo"); m.ball((.05, .04, .05), (s * .38, -.76, 1.14), sub=0, col="white", hi="white", lo="white"); m.ball((.34, .50, .26), (s * .74, .25, .26), sub=1, **BK(col)); m.ball((.16, .22, .09), (s * .58, -.62, .10), sub=1, **BK("tyel"))
        [m.ball((.13, .15, .05), p, (-.25, 0, 0), sub=1, col="tblk", hi="tblk", lo="tblk_lo") for p in ((0, .25, 1.07), (.32, .1, .98), (-.3, -.05, 1.02), (.12, -.2, 1.09))]
def orchid(m, p, r, col="tpink", n=(0, -1, .5)): bloom(m, p, n, r, col, 5, "petal_yellow")
# ---------------------------------------------------------------- shop
def hut():
    """the rod shop: a bamboo hut under thatch with a giant toucan on the gable. Same measures as the Cove Shop (counters at x -7 and 7, sign at 14.2)"""
    m = Model("TropicHut", 601); W, D, H = 12.0, 9.0, 10.6; zr = 18.4; m.box((2 * W + 1.0, 2 * D + 1.0, .9), (0, 0, -.35), bevel=.18, **DW); m.box((2 * W - .7, 2 * D - .7, H), (0, 0, .2), bevel=.1, **KW("straw"))
    r = .44; step = r * 1.9
    for s in (-1, 1):
        for i in range(int(2 * W / step) + 1):
            x = -W + i * step
            if s < 0 and abs(x) < 2.35: continue
            m.tube([(x, s * D, .3), (x, s * D, H)], r, 6, ("bam", "bam_lo", "bam")[i % 3], hi="bam_hi", lo="bam_lo")
        for i in range(int(2 * D / step) + 1): m.tube([(s * W, -D + i * step, .3), (s * W, -D + i * step, H)], r, 6, ("bam", "bam_lo", "bam")[i % 3], hi="bam_hi", lo="bam_lo")
        for z in (1.0, 9.9): m.tube([(-W - .3, s * (D + .35), z), (W + .3, s * (D + .35), z)], .28, 6, **DW) if s > 0 or z > 5 else [m.tube([(q * 2.4, -D - .35, z), (q * (W + .3), -D - .35, z)], .28, 6, **DW) for q in (-1, 1)]; m.tube([(s * (W + .35), -D - .3, z), (s * (W + .35), D + .3, z)], .28, 6, **DW)
    for a in (-1, 1):
        for b in (-1, 1): limb(m, [(a * W, b * D, -.2, .95), (a * W, b * D, H, .75)], ("jbark_lo", "jbark", "jbark_hi"), 8, end="point")
    # gables of planks
    for y in (-D, D): m.slab([(-12.6, H - .3), (12.6, H - .3), (0, zr - .8)], .5, (0, y + .25, 0), (PI / 2, 0, 0), bevel=.05, **KW("straw"))
    # door, windows, counters
    m.slab([(-2.3, 0), (2.3, 0), (2.3, 6.4), (1.4, 7.8), (-1.4, 7.8), (-2.3, 6.4)], .5, (0, -D - .02, .2), (PI / 2, 0, 0), bevel=.12, **DW); m.slab([(-1.75, 0), (1.75, 0), (1.75, 6.1), (1.05, 7.2), (-1.05, 7.2), (-1.75, 6.1)], .5, (0, -D - .12, .3), (PI / 2, 0, 0), bevel=.10, **KW("ttq")); [m.box((.12, .1, 6.4), (x, -D - .66, .5), bevel=0, col="ttq_lo") for x in (-.6, .6)]; m.paw(.75, (0, -D - .64, 5.4), (PI / 2, 0, 0), .12, "tyel"); m.ball(.24, (1.2, -D - .75, 3.6), sub=1, **KW("gold"))
    m.box((9.8, 2.4, .3), (0, -D - 1.2, -.5), bevel=.1, **KW("wood"))
    for e, col, c2 in ((-1, "ttq", "white"), (1, "bko", "tyel")):
        x = e * 7.0; m.box((5.0, .5, 5.0), (x, -D - .30, 3.9), bevel=.14, **DW); m.box((4.0, .5, 4.0), (x, -D - .42, 4.4), bevel=.08, col="FFE7A8", hi="FFF6D4", lo="FFCF86"); [m.box((.26, .5, 4.0), (x + q, -D - .50, 4.4), bevel=.04, **DW) for q in (-.7, .7)]; m.box((4.0, .5, .26), (x, -D - .50, 6.3), bevel=.04, **DW)
        m.box((7.4, 2.3, 3.3), (x, -D - 1.35, .1), bevel=.18, **KW(col)); [m.tube([(x - 3.5 + .78 * i, -D - 2.55, .3), (x - 3.5 + .78 * i, -D - 2.55, 3.05)], .33, 6, "bam", hi="bam_hi", lo="bam_lo") for i in range(10) if not 2 < i < 7]; m.box((8.0, 2.8, .4), (x, -D - 1.4, 3.03), bevel=.12, **KW("wood")); m.box((6.1, .3, 1.8), (x, -D - 2.85, 1.05), bevel=.1, **DW); m.box((5.5, .2, 1.3), (x, -D - 3.0, 1.3), bevel=.05, **KW("bone"))
        for i in range(9):      # a leaf awning
            u = (i - 4) / 4; m.slab([(-.72, 0), (.72, 0), (.62, 2.6), (0, 3.7), (-.62, 2.6)], .14, (x + u * 4.1, -D - .4, 9.4), (PI / 2 + PI / 2 + .62, 0, PI), bevel=.05, **KW((col, c2)[i % 2])) if False else None
        L = m.layer; m.on("Leaves"); [N.spade(m, (x + (i - 4) * 1.08, -D - .5, 9.3 - .05 * (i % 2)), (0, -.62, .78), (0, -.78, -.62), 4.3, .42, .35, tr("jlime" if i % 2 else "jleaf")) for i in range(9)]; m.on(L)
        bamboo(m, (x - 4.8, -D - 2.7, 8.2), (x + 4.8, -D - 2.7, 8.2), .22, 7); [m.tube([(x + q * 4.5, -D - 2.7, 8.1), (x + q * 4.5, -D - .3, 6.4)], .17, 6, **DW) for q in (-1, 1)]
    # thatch: rows of straw with a cut edge, leaves on the ridge
    xe, ze, yo = 14.4, 9.6, 11.0; rows = 6; rg = random.Random(5)
    for s in (-1, 1):
        for i in range(rows):
            t0, t1 = i / rows, min(1, (i + 1.45) / rows); p = lambda t, o: (s * xe * (1 - t), ze + (zr - ze) * t + o); n = 30; vs, ks, fs = [], [], []
            for j in range(n + 1):
                y = -yo + 2 * yo * j / n; tooth = (.0 if j % 2 else -.045) + rg.uniform(-.015, .015); a = p(t1, .15); b = p(max(-.06, t0 + tooth), 1.05); b2 = p(max(-.06, t0 + tooth), .25); q = rg.uniform(-.08, .08)
                vs += [(a[0], y, a[1]), (b[0], y, b[1]), (b2[0] * .97, y, b2[1])]; ks += [np.clip(mix(P["straw_lo"], P["straw"], .75 + q), 0, 1), np.clip(mix(P["straw"], P["straw_hi"], .55 + 3 * q), 0, 1), P["straw_lo"] * .8]
            for j in range(n):
                for k in (0, 1): f = [3 * j + k, 3 * j + k + 1, 3 * j + k + 4, 3 * j + k + 3]; fs.append(f if s > 0 else f[::-1])
            for j in (0, n): f = [3 * j, 3 * j + 1, 3 * j + 2]; fs.append(f if (j == 0) == (s < 0) else f[::-1])
            raw(m, vs, fs, ks)
        for y in (-yo + .3, yo - .3): bamboo(m, (s * (xe + .3), y, ze - .1), (0, y, zr + .35), .42, 7)
    m.slab([(-xe, ze + .1), (xe, ze + .1), (0, zr)], 2 * yo - 1.2, (0, yo - .6, 0), (PI / 2, 0, 0), bevel=0, **KW("straw"))
    bamboo(m, (0, -yo - .9, zr + .9), (0, yo + .9, zr + .9), .5, 7); m.on("Leaves"); [frond(m, (0, -yo + 1.4 + 2.1 * i, zr + .7), (0 if q > 0 else PI) + .15 * sin(i * 3), 4.4, 1.0, 1.25, .25, ("jleaf", "jlime")[i % 2]) for i in range(11) for q in (-1, 1)]; [orchid(m, p, r, c_, n_) for p, r, c_, n_ in (((-12.0, -yo - .6, 10.9), 1.1, "tpink", (-.3, -1, .3)), ((-10.6, -yo - .6, 11.6), .8, "tyel", (0, -1, .3)), ((12.0, -yo - .6, 10.9), 1.1, "torange", (.3, -1, .3)), ((10.6, -yo - .6, 11.6), .8, "tpink", (0, -1, .3)))]; hang(m, (-13.4, -9.8, 9.6), 4.4, 5); hang(m, (13.4, -9.6, 9.6), 5.2, 6); hang(m, (13.6, 4, 9.4), 4.0, 5); hang(m, (-13.6, 5, 9.4), 5.0, 6); m.on("Main")
    # the sign board (its words are a part in Studio) and the giant toucan above it
    sz, sy = 14.2, -yo - .32; m.slab([(-5.7, -1.9), (5.7, -1.9), (6.2, 0), (5.7, 1.9), (-5.7, 1.9), (-6.2, 0)], .7, (0, sy + .35, sz), (PI / 2, 0, 0), bevel=.18, **DW); m.slab([(-5.2, -1.45), (5.2, -1.45), (5.2, 1.45), (-5.2, 1.45)], .3, (0, sy - .25, sz), (PI / 2, 0, 0), bevel=.08, **KW("bone")); [m.box((.6, 3.0, .6), (x, -D - .9, sz - 1.4), bevel=.1, **DW) for x in (-3.8, 3.8)]
    toucan(m, (0, -yo + .6, zr + 1.2), 1.7); m.on("Main")
    # sides: round shutters, a net, baskets of fruit
    for s in (-1, 1):
        m.cyl(2.3, .5, (s * (W + .2), 0, 5.6), (0, s * PI / 2, 0), n=14, bevel=.12, **DW); m.cyl(1.8, .55, (s * (W + .25), 0, 5.6), (0, s * PI / 2, 0), n=14, bevel=.08, col="FFE7A8", hi="FFF6D4", lo="FFCF86"); m.box((.3, 3.6, .24), (s * (W + .72), 0, 5.48), bevel=.04, **DW); m.box((.3, .24, 3.6), (s * (W + .72), 0, 3.8), bevel=.04, **DW)
    m.cyl(2.6, .5, (0, D + .35, 5.8), (-PI / 2, 0, 0), n=14, bevel=.12, **DW); m.cyl(2.05, .55, (0, D + .4, 5.8), (-PI / 2, 0, 0), n=14, bevel=.08, col="FFE7A8", hi="FFF6D4", lo="FFCF86"); m.box((4.0, .3, .24), (0, D + .9, 5.7), bevel=.04, **DW); m.box((.24, .3, 4.0), (0, D + .9, 3.8), bevel=.04, **DW)
    for x, y, cs in ((-13.9, -5, ("banan", "banan", "bko")), (13.9, 5.6, ("tpink", "bkg", "tyel"))): m.lathe([(.9, 0), (1.25, .5), (1.2, 1.1), (1.05, 1.0), (0, .9)], (x, y, 0), n=9, smooth=False, **KW("straw")); [m.ball((.55, .55, .55), (x + .55 * cos(q * 2.1), y + .55 * sin(q * 2.1), 1.2), sub=1, **KW(c_)) for q, c_ in enumerate(cs)]
    return m
# ---------------------------------------------------------------- the centrepiece
def falls():
    """a mossy cliff with a stone cat head; water pours from its mouth into a pool, two side falls beside it. Front toward -Y"""
    m = Model("TropicFalls", 603); S = lambda size, at, rz=0, seed=0, cuts=4, tp=.86: m.rock(size, at, (0, 0, rz), col="jstone", cuts=cuts, seed=seed, taper=tp)
    for a in (((15, 13, 15), (-11.5, 3.5, -1), .1, 1), ((14, 13, 18), (11.5, 4.0, -1), -.15, 2), ((22, 13, 24), (0, 5.5, -1), .05, 3), ((11, 9, 8), (-18.5, -.5, -1), .4, 4), ((10, 9, 7), (18.5, -.5, -1), -.5, 5), ((7, 6, 5), (-14.5, -7, -1), .2, 6), ((7, 6, 4.6), (14.8, -6.6, -1), -.3, 7), ((11, 9, 9), (4, 6, 20), .2, 8, 4, .7)): S(*a)
    # the head: broad, ears, brow, glowing eyes, muzzle with an open mouth
    J = dict(col="jstone", hi="jstone_hi", lo="jstone_lo"); m.box((13.0, 8.0, 11.5), (0, -1.6, 9.2), bevel=1.3, taper=.92, wob=.12, **J); [ear(m, (s * 4.4, -1.8, 20.2), 4.6, 5.2, 3.0, (0, s * .18, 0), "jstone", inner="ttq") for s in (-1, 1)]
    for s in (-1, 1): m.box((3.9, 1.0, 1.1), (s * 3.2, -5.5, 17.5), (0, s * .22, 0), bevel=.25, **J); m.box((3.6, 3.0, 3.4), (s * 1.75, -5.6, 11.2), bevel=.8, **J); [m.box((2.8, .4, .42), (s * 5.2, -5.55, 12.0 + 1.15 * q), (0, s * (-.18 + .16 * q), 0), bevel=.08, **KW("ttq")) for q in (0, 1)]; m.slab([(.5, 0), (4.2, -.3), (3.4, .9), (1.0, 1.0)] if s > 0 else [(-4.2, -.3), (-.5, 0), (-1.0, 1.0), (-3.4, .9)], .4, (0, -5.5, 19.0), (PI / 2, 0, 0), bevel=.08, **KW("ttq"))
    m.box((3.4, 2.2, .5), (0, -5.6, 14.3), bevel=.2, **J); m.slab([(-1.0, .7), (0, -.4), (1.0, .7), (.5, 1.0), (-.5, 1.0)], .7, (0, -6.8, 14.3), (PI / 2, 0, 0), bevel=.16, **KW("ttq")); m.box((4.6, 1.0, 1.9), (0, -5.3, 9.4), bevel=.2, col="263A3E", hi="355055", lo="1A2A30"); m.box((5.6, 2.6, .9), (0, -5.6, 8.5), bevel=.3, **J)
    m.slab([(0, -1.5), (.8, 0), (0, 1.5), (-.8, 0)], .4, (0, -5.4, 19.3), (PI / 2, 0, 0), bevel=.1, **KW("gold")); l = m.layer; glow(m); [m.ball((1.35, .5, 1.05), (s * 3.2, -5.55, 16.0), (0, s * .15, 0), sub=2, col="bkg", hi="bkg_hi", lo="bkg") for s in (-1, 1)]; m.on(l); [m.ball((.38, .35, .95), (s * 3.0, -6.0, 16.0), sub=1, col="263A3E", hi="263A3E", lo="1A2A30") for s in (-1, 1)]
    # pool
    m.on("Water", ao=False, transparency=0); o = [(12.5 * cos(a) * (1 + .06 * sin(3 * a)), -11.5 + 7.6 * sin(a) * (1 + .05 * cos(4 * a))) for a in (TAU * i / 26 for i in range(26))]; C = tr("water"); raw(m, [(0, -11.5, .62)] + [(x * .62, -11.5 + (y + 11.5) * .62, .61) for x, y in o] + [(x, y, .6) for x, y in o], [[0, 1 + i, 1 + (i + 1) % 26] for i in range(26)] + [[1 + i, 27 + i, 27 + (i + 1) % 26, 1 + (i + 1) % 26] for i in range(26)], [ramp(C, .35)] + [ramp(C, .5 + .1 * (i % 3)) for i in range(26)] + [ramp(C, .95)] * 26)
    def sheetw(x, w0, w1, y0, z0, y1, z1, bulge=1.6, n=7):
        vs, ks, fs = [], [], []; U = 7
        for i in range(n + 1):
            t = i / n; y = y0 + (y1 - y0) * (1 - (1 - t) ** 2.2); z = z0 + (z1 - z0) * t ** 1.6; w = w0 + (w1 - w0) * t
            for j in range(U + 1): u = j / U * 2 - 1; vs.append((x + u * w / 2, y - bulge * .3 * (1 - u * u) + .12 * sin(j * 2.6), z)); ks.append(mix(P["foam"], P["water_hi"] if j % 2 else P["water"], .85 * (1 - .75 * t ** 3) * (.4 if j in (0, U) else 1)))
        fs = [[i * (U + 1) + j, (i + 1) * (U + 1) + j, (i + 1) * (U + 1) + j + 1, i * (U + 1) + j + 1] for i in range(n) for j in range(U)]; raw(m, vs, fs, ks)
    sheetw(0, 4.2, 6.2, -5.9, 9.9, -9.2, .7); sheetw(-10.2, 3.0, 3.8, -3.0, 13.2, -5.8, .7, 1.0); sheetw(10.4, 2.6, 3.4, -2.7, 15.6, -5.7, .7, 1.0)
    m.on("Foam", ao=False); [m.ball((r, r * .9, r * .55), (x, y, .65), sub=1, col="foam", hi="white", lo="water_hi") for x, y, r in ((-2.6, -9.4, 1.1), (-1.0, -10.2, 1.3), (.9, -10.1, 1.25), (2.6, -9.3, 1.05), (0, -9.2, 1.2), (-11.2, -6.4, .9), (-9.6, -6.9, .95), (10.0, -6.8, .9), (11.4, -6.3, .8))]; m.on("Main")
    for i in range(17):
        a = PI + PI * (i + .5) / 17; k = m.rng.uniform(1.7, 2.7); m.rock((k * 1.5, k * 1.1, k * .8), (13.2 * cos(a), -11.5 + 8.4 * sin(a), -.5), (0, 0, a + PI / 2), col="jstone", cuts=2, seed=i + 30)
    [moss(m, p, rx, ry, h, d, 14, i, "jlime", (0, 0, 0)) for i, (p, rx, ry, h, d) in enumerate((((-11.8, 3.2, 13.7), 6.2, 5.4, 1.0, 2.4), ((11.6, 4.0, 16.7), 5.6, 5.2, 1.0, 2.6), ((4.2, 6.2, 28.6), 4.2, 3.6, .9, 2.0), ((-18.5, -.6, 6.7), 4.6, 3.8, .8, 1.6), ((18.5, -.6, 5.7), 4.2, 3.8, .8, 1.5), ((-6.4, 7.6, 22.6), 4.2, 4.4, .9, 2.0), ((0, -1.4, 20.5), 3.0, 3.0, .7, 1.2)))]
    m.on("Leaves"); crown(m, [((-13.0, 4.6, 17.6), (4.2, 3.8, 2.6), "jleaf"), ((13.0, 5.4, 20.4), (4.0, 3.8, 2.5), "jteal"), ((5.4, 6.8, 32.2), (4.4, 4.0, 2.9), "jlime"), ((-6.8, 8.6, 26.2), (4.0, 3.6, 2.5), "jleaf")], 190, 2.7); [frond(m, p, a, L, 1.0, 1.0, .9, c_) for p, c_ in (((-18.6, -1, 7), "jleaf"), ((18.6, -1, 6), "jteal"), ((-7.6, -1.8, 20.2), "jleaf"), ((7.8, -1.6, 20.2), "jlime")) for a, L in ((-2.6, 4.2), (-1.7, 4.6), (-.8, 4.2), (.6, 3.6), (2.4, 3.6))]
    [hang(m, p, L, n, w=1.2) for p, L, n in (((-7.0, -5.4, 19.4), 8, 8), ((7.2, -5.2, 19.2), 6.4, 7), ((-15.6, -3.8, 13.0), 6.5, 6), ((15.4, -2.6, 15.8), 8.4, 8))]; [orchid(m, p, r, c_) for p, r, c_ in (((-5.6, -5.5, 20.6), 1.3, "tpink"), ((-4.0, -5.9, 21.2), .9, "tyel"), ((6.0, -5.4, 20.6), 1.2, "torange"), ((-13.6, -5.6, 5.6), 1.1, "torange"), ((14.4, -8.4, 3.9), 1.1, "tpink"), ((16.4, -4.6, 6.2), .9, "tyel"), ((-17.8, -4.4, 7.4), 1.0, "tpink"))]
    # the back: ledges with moss, long vines, ferns and flowers, a little cat face
    m.on("Main"); [S(*q) for q in (((9, 6, 7), (-6, 12.4, -1), .2, 11), ((8, 6, 11), (4.5, 12.2, -1), -.2, 12), ((7, 5, 5), (12.6, 10.6, -1), .3, 13))]; [moss(m, p, rx, ry, .8, 1.8, 13, i + 20, "jlime") for i, (p, rx, ry) in enumerate((((-6, 12.4, 5.7), 3.9, 2.8), ((4.5, 12.2, 9.7), 3.4, 2.7), ((12.6, 10.6, 3.7), 3.0, 2.4)))]
    m.on("Leaves"); [hang(m, p, L, n, w=1.35, yaw=PI) for p, L, n in (((-9.4, 11.4, 21.6), 11, 9), ((-1.2, 12.6, 21.4), 12, 10), ((8.4, 11.4, 17.0), 8, 7), ((1.2, 12.5, 19.6), 6.5, 6), ((-14.6, 10.2, 12.6), 7, 6), ((15.4, 10.6, 15.4), 9, 8))]; [frond(m, p, a, L, .95, 1.0, .9, c_) for p, c_ in (((-6, 13.4, 5.9), "jleaf"), ((4.5, 13.2, 9.9), "jteal"), ((12.6, 11.4, 3.9), "jlime"), ((-1.2, 14.6, 0), "jleaf"), ((9.4, 14.0, 0), "jteal")) for a, L in ((.5, 3.4), (1.2, 3.8), (2.0, 3.8), (2.7, 3.4))]; [orchid(m, p, r, c_, (0, 1, .5)) for p, r, c_ in (((-7.6, 14.6, 5.6), 1.1, "tpink"), ((3.2, 14.4, 9.8), 1.1, "torange"), ((13.4, 12.6, 3.8), .9, "tyel"))]
    for x, y, r in ((-6.6, -14.0, 1.9), (6.8, -13.2, 2.2), (4.0, -16.2, 1.5)): m.slab([(0, 0)] + [(r * cos(.8 + t), r * sin(.8 + t)) for t in np.linspace(.22, TAU - .22, 13)], .22, (x, y, .66), col="jlime", bevel=.07, hi="jlime_hi", lo="jleaf_lo")
    m.on("Main"); frog(m, (6.8, -13.2, .86), .9, -.4); toucan(m, (13.6, -7.2, 3.1), .8, -.5); return m
# ---------------------------------------------------------------- plants
def mangrove(name, seed, k=1.0):
    m = Model(name, seed); rg = m.rng; limb(m, spl([(0, 0, 5.4 * k, 1.05 * k), (.5, .2, 9 * k, .85 * k), (-.4, .3, 13 * k, .6 * k)], 2), JB, 8, end="point")
    for i in range(9): a = TAU * i / 9 + rg.uniform(-.2, .2); R = rg.uniform(4.2, 6.6) * k; h = rg.uniform(5.2, 7.2) * k; limb(m, spl([(cos(a) * .4, sin(a) * .4, h, .44 * k), (cos(a) * R * .55, sin(a) * R * .55, h * .82, .36 * k), (cos(a) * R * .9, sin(a) * R * .9, h * .25, .30 * k), (cos(a) * R, sin(a) * R, -4.0, .24 * k)], 2), JB, 5, end="point")
    for a, z in ((.4, 10), (2.5, 9.4), (4.5, 11)): limb(m, [(0, .2, z * k, .5 * k), (cos(a) * 3 * k, sin(a) * 3 * k, (z + 2.2) * k, .3 * k)], JB, 5, end="point")
    m.on("Leaves"); crown(m, [((4.4 * k, 1.6 * k, 13.4 * k), (4.6 * k, 4.2 * k, 2.4 * k), "jleaf"), ((-4.8 * k, 2.2 * k, 12.8 * k), (4.6 * k, 4.2 * k, 2.4 * k), "jteal"), ((-.8 * k, -3.8 * k, 14.2 * k), (4.6 * k, 4.2 * k, 2.4 * k), "jleaf"), ((0, .6 * k, 16.4 * k), (5.2 * k, 4.8 * k, 2.7 * k), "jlime")], 220, 2.8 * k); [hang(m, p, L, 5, w=1.0) for p, L in (((7.4 * k, .6, 12 * k), 5), ((-7.6 * k, 1.0, 11.6 * k), 5.5))]; m.on("Main"); return m
def banana():
    m = Model("TropicBanana", 610); limb(m, spl([(0, 0, -.4, .95), (.2, 0, 4, .72), (0, .1, 8.4, .5)], 2), ("bam_lo", "bam", "jlime"), 8, end="point"); [m.lathe([(r * 1.0, 0), (r * 1.16, .35), (r * .98, .7)], (0, 0, z), n=8, col="bam_lo", hi="bam", lo="jbark") for z, r in ((1.0, .92), (2.9, .82), (4.8, .74))]
    m.on("Leaves"); [palmleaf(m, (0, .1, 8.2), TAU * i / 7 + .3, 6.6 - .8 * (i % 2), 1.55, 1.05 - .35 * (i % 2), ("jlime", "jleaf")[i % 2], 1.15, 5) for i in range(7)]; m.on("Main")
    m.tube([(.2, -.3, 8.0), (.8, -1.4, 8.0), (1.0, -1.9, 6.6), (1.0, -1.9, 4.6)], [.22, .2, .17, .12], 6, "bam", hi="bam_hi", lo="bam_lo"); m.ball((.42, .42, .75), (1.0, -1.9, 4.2), sub=1, **KW("tpink"))
    for r_ in range(3):
        for i in range(8): a = TAU * i / 8 + r_ * .4; z = 7.0 - r_ * .85; m.tube([(1.0 + .15 * cos(a), -1.9 + .15 * sin(a), z - .25), (1.0 + .62 * cos(a), -1.9 + .62 * sin(a), z - .3), (1.0 + .78 * cos(a), -1.9 + .78 * sin(a), z + .35)], [.12, .19, .07], 5, "banan", hi="banan_hi", lo="banan_lo")
    return m
def pineapple():
    m = Model("TropicPineapple", 611)
    for x, y, k, a0 in ((0, -.2, 1.0, 0), (2.4, .7, .74, .7), (-2.2, .9, .8, .3)):
        m.on("Leaves"); [palmleaf(m, (x + cos(a) * .3, y + sin(a) * .3, 0), a, 2.7 * k, .36 * k, 1.1, "jteal", .8, 3) for a in (TAU * i / 9 + a0 for i in range(9))]; m.on("Main"); m.lathe([(.45 * k, .9 * k), (.92 * k, 1.35 * k), (1.0 * k, 2.1 * k), (.80 * k, 2.95 * k), (.3 * k, 3.25 * k)], (x, y, 0), n=9, smooth=False, col="bko", hi="tyel_hi", lo="bko_lo")
        for r_ in range(4):
            for i in range(7): a = TAU * (i + .5 * (r_ % 2)) / 7; R = (.93, 1.0, .95, .76)[r_] * k; m.ball((.13 * k, .13 * k, .16 * k), (x + R * cos(a), y + R * sin(a), (1.35 + .5 * r_) * k), sub=0, **KW("tyel"))
        m.on("Leaves"); [N.spade(m, (x + cos(a) * .1, y + sin(a) * .1, 3.1 * k), (-cos(a) * .7, -sin(a) * .7, .6), (cos(a) * u, sin(a) * u, 1), L * k, .34, .3, tr("jlime")) for u, L, n in ((.75, 1.3, 6), (.25, 1.7, 5)) for a in (TAU * i / n + u for i in range(n))]; m.on("Main")
    return m
def orchidlog():
    m = Model("TropicOrchidLog", 612); limb(m, [(-4.4, .4, .9, 1.25), (0, 0, 1.1, 1.35), (4.6, -.3, .9, 1.1)], JB, 9, end="point"); [m.cyl(r * .8, .12, (x, y, z), (0, s * PI / 2, 0), n=9, bevel=.03, col="bone", hi="bone_hi", lo="wood") for x, y, z, r, s in ((4.72, -.3, .9, 1.1, 1), (-4.52, .4, .9, 1.25, -1))]; limb(m, [(1.4, 0, 1.8, .5), (2.0, .4, 3.4, .36)], JB, 6, end="point")
    moss(m, (-1.6, .1, 2.25), 2.4, 1.2, .5, 1.2, 12, 3, "jlime"); m.on("Leaves"); [orchid(m, p, r, c_, n_) for p, r, c_, n_ in (((-2.8, -1.0, 2.5), .95, "tpink", (-.3, -1, .7)), ((-1.2, -1.2, 2.7), 1.1, "violx", (0, -1, .7)), ((.3, -1.2, 2.3), .8, "tpink", (.2, -1, .6)), ((2.0, .1, 3.7), .8, "torange", (0, -.8, 1)))]; [frond(m, p, a, 2.8, .7, 1.0, 1.0, "jleaf") for p in ((-3.9, -.8, .4), (3.4, -1.0, .3)) for a in (-2.6, -1.6, -.6)]; m.on("Main"); frog(m, (3.2, -.4, 1.85), .8, -.3); return m
def lilies():
    """giant water lily pads with turned-up rims, to float on the sea"""
    m = Model("TropicLilies", 613)
    for i, (x, y, r) in enumerate(((0, 0, 3.4), (5.4, 1.8, 2.5), (-4.6, 2.9, 2.7), (3.2, -4.4, 2.1), (-3.6, -4.0, 1.7))):
        m.lathe([(0, .05), (r * .92, .05), (r * 1.02, .22), (r * 1.05, .62), (r * .97, .62), (r * .93, .24), (0, .2)], (x, y, 0), (0, 0, i), 18, smooth=False, col="jlime", hi="jlime_hi", lo="jleaf_lo"); m.lathe([(r * .985, .56), (r * 1.07, .60), (r * 1.06, .72), (r * .97, .70)], (x, y, 0), (0, 0, i), 18, smooth=False, **KW("tpink")); [m.tube([(x + .2 * cos(a), y + .2 * sin(a), .22), (x + r * .88 * cos(a), y + r * .88 * sin(a), .22)], .05, 4, "jlime_lo") for a in (TAU * q / 9 for q in range(9))]
    m.on("Leaves"); [[N.spade(m, (x + cos(a) * .25 * k, y + sin(a) * .25 * k, .7), (-cos(a) * u, -sin(a) * u, .9), (cos(a), sin(a), u), 1.5 * k * r, .62, .2, (P["tpink"], P[col], P["white"])) for n, r, u in ((8, 1.0, .35), (6, .75, .9), (4, .5, 1.8)) for a in (TAU * q / n + r for q in range(n))] for x, y, k, col in ((-.6, .4, 1.1, "tpink_hi"), (5.6, 2.0, .8, "petal_white"))]; m.on("Main"); [m.ball(.32 * k, (x, y, 1.1), sub=1, **KW("tyel")) for x, y, k in ((-.6, .4, 1.1), (5.6, 2.0, .8))]; frog(m, (-4.5, 2.6, .24), .95, .4); return m
# ---------------------------------------------------------------- things
def totem():
    """a carved pole: frog, jaguar cat, toucan on top"""
    m = Model("TropicTotem", 620); jstones(m, [((5.4, 5.0, 1.2), (0, 0, -.5), 0)]); z = .6
    for i, (col, w, h) in enumerate((("ttq", 4.2, 3.8), ("bko", 3.8, 3.6))):
        f = -w * .46; m.box((w * 1.08, w * .98, .55), (0, 0, z), bevel=.16, **DW); z += .5; m.box((w, w * .9, h), (0, 0, z), bevel=.6, taper=.94, wob=.05, **KW(col))
        for s in (-1, 1): m.ball((w * .15, .3, w * .16), (s * w * .26, f + .08, z + h * .64), sub=2, col="bone_hi", hi="bone_hi", lo="bone"); m.ball((w * .07, .2, w * .11), (s * w * .26, f - .16, z + h * .64), sub=1, col="tblk_lo", hi="tblk_lo", lo="tblk_lo"); ear(m, (s * w * .40, -.1, z + h * .86), 1.1, 1.3, .8, (0, s * .7, 0), col)
        m.box((w * .62, .6, h * .16), (0, f - .02, z + h * .20), bevel=.12, **KW("bone")); [m.box((.10, .7, h * .16), (x, f - .05, z + h * .20), bevel=0, **DW) for x in (-w * .16, 0, w * .16)]; m.ball((w * .08, .22, w * .05), (0, f - .1, z + h * .48), sub=1, **DW); z += h
    m.box((3.9, 3.5, .5), (0, 0, z), bevel=.14, **DW); toucan(m, (0, .1, z + .4), 1.15); m.on("Leaves"); hang(m, (2.0, -1.8, 5.0), 3.2, 4); hang(m, (-1.9, -1.7, 8.8), 3.8, 5); m.on("Main"); return m
def arch():
    """the way in from the dock: two leaning bamboo bundles with a garland, a name board place and firefly jars"""
    m = Model("TropicArch", 621); W = 7.4
    for s in (-1, 1):
        for q, (dx, dy, r) in enumerate(((0, 0, .55), (.9, .3, .42), (.2, .95, .42), (.85, -.55, .34))): bamboo(m, (s * (W + dx), dy, -.5), (s * (W + dx * .6 - .3), dy * .6, 13.6 - q * .9), r, 7)
        [m.lathe([(1.35, 0), (1.5, .14), (1.5, .5), (1.35, .64)], (s * (W + .4), .2, z), n=9, smooth=False, **KW("straw")) for z in (2.4, 9.2)]; m.rock((3.6, 3.2, 2.0), (s * (W + .6), 0, -.6), (0, 0, s), col="jstone", cuts=3, seed=7 + s)
        m.tube([(s * (W - .4), -.5, 9.6), (s * (W - 1.4), -1.0, 9.4), (s * (W - 1.5), -1.0, 8.6)], .07, 4, **DW); jar(m, (s * (W - 1.5), -1.0, 6.9), .8)
    bamboo(m, (-W - 1.8, 0, 11.4), (W + 1.8, 0, 11.4), .5, 7); bamboo(m, (-W - 1.2, .2, 13.0), (W + 1.2, .2, 13.0), .4, 7); m.on("Leaves"); n = 15
    for i in range(n): t = i / (n - 1) * 2 - 1; p = (t * W * 1.02, -.5, 11.9 - 1.5 * (1 - t * t) * 0 - .2); a = -PI / 2 + t * .9; frond(m, p, a, 2.9, .85, 1.7, .5, ("jleaf", "jlime", "jteal")[i % 3])
    [orchid(m, (x, -1.1, 12.0 + .3 * abs(x) / 6), r, c_, (0, -1, .25)) for x, r, c_ in ((-6.2, 1.2, "tpink"), (-4.6, .85, "tyel"), (6.2, 1.2, "torange"), (4.6, .85, "tpink"), (-2.4, .8, "torange"), (2.4, .8, "tyel"))]; m.on("Main"); toucan(m, (-3.4, 0, 13.3), .95, .35); toucan(m, (3.0, 0, 13.3), .82, -.4); return m
def jar(m, at, k=1.0):
    """a jar of fireflies (its light is the Glow layer)"""
    x, y, z = at; m.lathe([(.55 * k, 0), (.62 * k, .1 * k), (.62 * k, .2 * k), (0, .25 * k)], at, n=9, **DW); m.lathe([(.42 * k, 1.5 * k), (.52 * k, 1.55 * k), (.5 * k, 1.8 * k), (0, 1.95 * k)], at, n=9, **DW); [m.tube([(x + .60 * k * cos(a), y + .60 * k * sin(a), z + .15 * k), (x + .44 * k * cos(a), y + .44 * k * sin(a), z + 1.6 * k)], .055 * k, 4, **DW) for a in (TAU * i / 5 for i in range(5))]
    l = m.layer; glow(m); m.lathe([(.30 * k, .25 * k), (.52 * k, .5 * k), (.52 * k, 1.1 * k), (.34 * k, 1.5 * k)], at, n=9, col="C6E86A", hi="EEFFB8", lo="9CD84E"); m.on(l)
def lantern_():
    m = Model("TropicLamp", 622); bamboo(m, (0, 0, -.6), (0, .1, 9.4), .34, 7); bamboo(m, (0, .1, 8.6), (0, -2.0, 9.6), .20, 6, nodes=1); m.tube([(0, -1.75, 9.4), (0, -1.75, 8.6)], .06, 4, **DW); jar(m, (0, -1.75, 6.75), .95); m.lathe([(.55, 8.2), (.66, 8.35), (.55, 8.5)], (0, .09, 0), n=8, smooth=False, **KW("straw")); m.on("Leaves"); [frond(m, (0, .1, 9.2), a, 2.2, .55, 1.2, .8, ("jleaf", "jlime")[i % 2]) for i, a in enumerate((.3, 1.5, 2.7, 3.9, 5.4))]; [frond(m, (cos(a) * .3, sin(a) * .3, 0), a, 1.9, .5, 1.0, 1.0, "jleaf") for a in (.5, 1.9, 3.1, 4.4, 5.6)]; m.on("Main"); return m
def welcome():
    m = Model("TropicWelcome", 623)
    for s in (-1, 1): bamboo(m, (s * 4.9, .5, -.6), (s * 4.7, .5, 8.4), .42, 7)
    m.box((10.2, .7, 3.8), (0, .35, 3.1), bevel=.2, wob=.05, **DW); m.box((9.3, .3, 3.0), (0, .02, 3.5), bevel=.1, **KW("bone")); bamboo(m, (-5.6, .4, 7.3), (5.6, .4, 7.3), .32, 7); m.on("Leaves"); [frond(m, (-5 + i * 1.12, .2, 7.4), -PI / 2 + (i - 4.5) * .12, 1.25, .62, 1.3, .5, ("jleaf", "jlime")[i % 2]) for i in range(10)]; orchid(m, (-4.9, -.5, 6.7), 1.0, "tpink"); orchid(m, (4.9, -.5, 3.0), .9, "torange"); m.on("Main"); toucan(m, (3.0, .3, 7.55), .85, -.35); return m
def perch():
    m = Model("TropicPerch", 624); limb(m, spl([(0, 0, -.6, .55), (.2, 0, 3, .42), (-.1, .1, 6.4, .34)], 2), JB, 7, end="point"); limb(m, [(-2.4, 0, 6.4, .22), (0, .1, 6.2, .3), (2.6, 0, 6.6, .2)], JB, 6, end="point"); m.on("Leaves"); [frond(m, (cos(a) * .3, sin(a) * .3, 0), a, 2.8, .7, 1.1, 1.0, "jleaf") for a in (.5, 1.7, 2.9, 4.1, 5.4)]; [N.spade(m, (2.6, 0, 6.6), (0, -.6, .8), (cos(a), sin(a) - .2, .3), 1.4, .6, .3, tr("jlime")) for a in (-.6, .3, 1.2)]; m.on("Main"); toucan(m, (-.9, -.05, 6.45), .92, .3); return m
def flytoucan():
    m = Model("ToucanFly", 625); m.ball((.52, 1.05, .52), (0, 0, 0), (-.10, 0, 0), sub=2, **BK("tblk")); m.ball((.44, .5, .42), (0, -.72, -.02), sub=2, **BK("tyel")); m.ball((.50, .50, .48), (0, -1.05, .28), sub=2, **BK("tblk")); m.ball((.44, .40, .40), (0, -1.22, .20), sub=2, **BK("tyel")); m.ball((.34, .34, .26), (0, .92, -.12), sub=1, **BK("bkr"))
    m.tube([(0, -1.45, .26), (0, -1.9, .30), (0, -2.35, .24)], [.30, .32, .26], 8, "bkg", hi="bkg_hi", lo="bkg_lo"); m.tube([(0, -1.42, .44), (0, -1.9, .50), (0, -2.40, .40)], [.16, .18, .14], 6, "bko", hi="bko_hi", lo="bko_lo"); m.tube([(0, -2.33, .24), (0, -2.7, .10), (0, -2.9, -.12)], [.27, .18, .03], 8, "bkr", hi="bkr_hi", lo="bkr_lo")
    for s in (-1, 1): m.ball((.10, .24, .24), (s * .42, -1.22, .42), sub=1, **BK("bkg")); m.ball((.10, .15, .15), (s * .47, -1.25, .43), sub=1, **BK("ttq")); m.ball((.09, .10, .10), (s * .52, -1.27, .43), sub=1, col="tblk_lo", hi="tblk_lo", lo="tblk_lo"); m.tube([(s * .2, .35, -.40), (s * .2, .75, -.46)], .08, 4, "ftb")
    tailfan(m, .85, .02, 1.7, .30, "tblk", 5)
    for s, n in ((1, "WingL"), (-1, "WingR")): m.on(n, ao=False, two=True); feather_wing(m, s, (.34, 0, .16), ((-.5, .6, 1.2, "tblk"), (-.38, .95, 1.9, "tblk"), (-.25, 1.2, 2.5, "ttq"))); m.on("Main")
    return m
def morpho():
    """a big blue morpho butterfly"""
    m = Model("MorphoButterfly", 626); m.ball((.14, .55, .14), (0, 0, 0), sub=2, **BK("tblk")); m.ball((.16, .16, .16), (0, -.6, .05), sub=1, **BK("tblk")); [m.tube([(s * .06, -.72, .1), (s * .25, -1.1, .35), (s * .32, -1.2, .42)], [.03, .025, .05], 4, "tblk") for s in (-1, 1)]
    for s, n in ((1, "WingL"), (-1, "WingR")):
        m.on(n, ao=False, two=True)
        for o, z in (([(.1, -.35), (.7, -1.0), (1.6, -1.25), (2.0, -.95), (1.8, -.3), (1.2, .1), (.1, .15)], .10), ([(.1, .0), (1.1, .05), (1.55, .45), (1.4, 1.05), (.9, 1.25), (.4, .9), (.1, .35)], .06)):
            cx, cy = sum(p[0] for p in o) / 7, sum(p[1] for p in o) / 7; q = [(cx + (x - cx) * .74, cy + (y - cy) * .74) for x, y in o]; k = len(o); vs = [(s * x, y, z) for x, y in o] + [(s * x, y, z + .02) for x, y in q] + [(s * cx, cy, z + .02)]; fs = [[i, (i + 1) % k, k + (i + 1) % k, k + i] for i in range(k)] + [[k + i, k + (i + 1) % k, 2 * k] for i in range(k)]; fs = fs if s > 0 else [f[::-1] for f in fs]; ks = [P["tblk"]] * k + [P["morph"]] * k + [P["morph_hi"]]; b = [(x, y, zz - .07) for x, y, zz in vs]; raw(m, vs + b, fs + [[i + len(vs) for i in f[::-1]] for f in fs], ks + [c_ * .85 for c_ in ks])
        m.on("Main")
    return m
def canoe():
    m = Model("TropicCanoe", 627); n = 9; Y = np.linspace(-6.4, 6.4, n); vs, ks, fs = [], [], []
    for i, y in enumerate(Y):
        t = abs(y) / 6.4; w = 1.75 * (1 - t ** 2.6) + .05; z = .15 + 1.5 * t ** 3; h = 1.9 + 1.3 * t ** 3
        for x, zz, c_ in ((-w, h, "bko"), (-w * .95, z + (h - z) * .66, "ttq"), (-w * .62, z + .1, "jbark"), (0, z - .1, "jbark_lo"), (w * .62, z + .1, "jbark"), (w * .95, z + (h - z) * .66, "ttq"), (w, h, "bko"), (w * .82, h - .1, "wood_hi"), (w * .5, z + .5, "wood"), (0, z + .35, "wood_lo"), (-w * .5, z + .5, "wood"), (-w * .82, h - .1, "wood_hi")): vs.append((x, y, zz)); ks.append(P[c_])
    for i in range(n - 1): fs += [[12 * i + j, 12 * i + (j + 1) % 12, 12 * i + 12 + (j + 1) % 12, 12 * i + 12 + j] for j in range(12)]
    raw(m, vs, fs + [list(range(12))[::-1], [12 * (n - 1) + j for j in range(12)]], ks); m.flags["Main"]["two"] = True; [m.box((2.9, .9, .25), (0, y, 1.35), bevel=.06, **KW("wood")) for y in (-2.2, 2.4)]
    m.ball((.62, .62, .62), (0, -6.5, 3.7), sub=2, **BK("tblk")); m.ball((.5, .46, .5), (0, -6.75, 3.6), sub=2, **BK("tyel")); m.tube([(0, -7.0, 3.7), (0, -7.7, 3.72), (0, -8.3, 3.4)], [.40, .36, .06], 8, "bkg", hi="bko", lo="bkg_lo"); [m.ball((.10, .16, .16), (s * .5, -6.85, 3.95), sub=1, col="tblk_lo") for s in (-1, 1)]
    m.tube([(.7, -1.6, 1.7), (1.5, 1.8, 2.3)], .1, 5, **KW("wood")); m.slab([(-.45, 0), (.45, 0), (.4, 1.6), (0, 1.9), (-.4, 1.6)], .12, (1.45, 1.7, 2.24), (.17, 0, -.23), bevel=.04, **KW("tyel")); return m
def hammock():
    m = Model("TropicHammock", 628)
    for s in (-1, 1): limb(m, spl([(s * 6.0, 0, -.6, .75), (s * 6.4, 0, 4, .55), (s * 6.2, .1, 9.4, .42)], 2), JB, 7, end="point"); m.on("Leaves"); [palmleaf(m, (s * 6.2, .1, 9.2), TAU * i / 7 + s, 5.0 - .5 * (i % 2), 1.0, .8 - .3 * (i % 2), ("jleaf", "jlime")[i % 2], 1.0, 4) for i in range(7)]; m.on("Main"); m.tube([(s * 6.2, 0, 5.4), (s * 3.9, 0, 3.9)], .08, 4, **KW("straw"))
    n, w = 12, 6; vs, ks, fs = [], [], []; cs = ("bkr", "bko", "tyel", "bkg", "ttq", "ftb")
    for i in range(n + 1):
        t = i / n * 2 - 1
        for j in range(w + 1): u = j / w * 2 - 1; q = 1.55 * (1 - t ** 4 * .75); vs.append((t * 3.9, u * q, 3.9 - 1.7 * (1 - t * t) + .55 * u * u * (1 - t * t))); ks.append(P[cs[min(5, i // 2)]] if i % 2 else P[cs[min(5, i // 2)] + "_hi"])
    fs = [[i * (w + 1) + j, i * (w + 1) + j + 1, (i + 1) * (w + 1) + j + 1, (i + 1) * (w + 1) + j] for i in range(n) for j in range(w)]; b = [(x, y, z - .12) for x, y, z in vs]; raw(m, vs + b, [f[::-1] for f in fs] + [[q + len(vs) for q in f] for f in fs], ks + ks); m.ball((.8, 1.2, .35), (-2.5, 0, 3.25), (0, .5, 0), sub=2, **KW("tyel")); return m
def parasol_():
    """a leaf parasol with two log seats"""
    m = Model("TropicParasol", 629); bamboo(m, (0, 0, -.6), (0, 0, 9.0), .34, 7)
    for i, (r, h, z) in enumerate(((5.0, 1.9, 7.3), (3.4, 1.7, 8.5))): wlathe(m, [(r, 0), (r * .98, .35), (r * .5, h * .7), (.2, h)], (0, 0, z), n=16, rad=lambda a, j: 1 + (.06 * sin(8 * a) if j < 2 else 0), cols=("straw_lo", "straw", "straw_hi"), smooth=False); wlathe(m, [(.2, h * .8), (r * .5, h * .5), (r * .97, 0)], (0, 0, z), n=16, rad=lambda a, j: 1 + (.06 * sin(8 * a) if j > 1 else 0), cols=("straw_lo", "straw_lo", "straw"), smooth=False)
    m.on("Leaves"); [frond(m, (0, 0, 10.0), a, 1.7, .5, 1.0, .9, "jlime") for a in (TAU * i / 6 for i in range(6))]; m.on("Main"); m.cyl(2.2, .3, (0, 0, 2.7), n=12, bevel=.08, **KW("wood")); [m.cyl(.85, 1.5, (3.2 * cos(a), 3.2 * sin(a), -.1), n=9, bevel=.1, **DW) for a in (.4, 2.6, 4.6)]; [m.cyl(.72, .1, (3.2 * cos(a), 3.2 * sin(a), 1.38), n=9, bevel=.03, col="bone", hi="bone_hi", lo="wood") for a in (.4, 2.6, 4.6)]
    m.lathe([(.36, 0), (.52, .3), (.48, .8), (.4, .75), (0, .6)], (.8, -.6, 3.0), n=9, **KW("jbark")); m.tube([(.85, -.6, 3.6), (1.05, -.7, 4.4)], .05, 4, "tpink"); m.lathe([(.36, 0), (.52, .3), (.48, .8), (.4, .75), (0, .6)], (-.7, .5, 3.0), n=9, **KW("jbark")); return m
def islet(name, seed, tall):
    m = Model(name, seed)
    if tall:
        [m.rock(s, at, (0, 0, r), col="jstone", cuts=4, seed=seed + i, taper=t) for i, (s, at, r, t) in enumerate((((16, 14, 20), (0, 0, -5), .2, .8), ((11, 10, 12), (-7, -3, -5), .6, .8), ((9, 9, 9), (7, -4, -5), -.4, .8), ((10, 9, 9), (2, 1, 13), .4, .7)))]; [moss(m, p, rx, ry, 1.0, 2.2, 14, i, "jlime") for i, (p, rx, ry) in enumerate((((-3, -1.5, 14.6), 5.4, 4.6), ((-7, -3, 6.8), 4.8, 4.2), ((7, -4, 3.8), 4.0, 3.8), ((2, 1, 21.6), 3.8, 3.4)))]
        m.on("Water", ao=False, transparency=0); raw(m, [(x + u * w, y, z) for x, y, z, w in ((-1.4, -5.6, 14.6, 1.3), (-1.4, -7.4, 13.6, 1.4), (-1.5, -8.0, 7, 1.6), (-1.5, -8.6, -.2, 2.0)) for u in (-1, -.3, .4, 1)], [[4 * i + j, 4 * i + 4 + j, 4 * i + 5 + j, 4 * i + 1 + j] for i in range(3) for j in range(3)], [mix(P["foam"], P["water"], .5 * (j % 2)) for i in range(4) for j in range(4)]); m.on("Foam", ao=False); [m.ball((r, r, r * .5), (x, -8.8, 0), sub=1, col="foam", hi="white", lo="water_hi") for x, r in ((-3.2, 1.2), (-1.5, 1.5), (.3, 1.2))]; m.on("Leaves"); crown(m, [((3, 2, 25.4), (5.4, 5.0, 3.0), "jleaf"), ((-5, 1, 18.6), (4.4, 4.2, 2.6), "jteal"), ((7.4, -2, 6.8), (3.4, 3.2, 2.0), "jlime")], 170, 2.9); hang(m, (6.0, -3.4, 13), 7, 7, w=1.2); hang(m, (-9.6, -6.8, 6.6), 5, 5); orchid(m, (-5.4, -6.0, 8.2), 1.3, "tpink"); m.on("Main")
    else:
        [m.rock(s, at, (0, 0, r), col="jstone", cuts=4, seed=seed + i, taper=t) for i, (s, at, r, t) in enumerate((((15, 12, 8), (0, 0, -5), .2, .85), ((8, 7, 6), (7.4, -2, -5), -.4, .8), ((6, 6, 5), (-8, 1.4, -5), .4, .8)))]; moss(m, (0, 0, 2.8), 7.0, 5.4, 1.1, 1.8, 16, 1, "jlime")
        for x, tl, h in ((-2.2, -3.4, 13), (2.4, 3.0, 10.4)): limb(m, spl([(x, 0, 2, .9), (x + tl * .4, 0, h * .55, .62), (x + tl, 0, h + 2, .46)], 3), ("jbark_lo", "wood", "wood_hi"), 7, end="point"); m.on("Leaves"); [palmleaf(m, (x + tl, 0, h + 2), TAU * i / 8 + x, 6.6 - .7 * (i % 2), 1.3, .75 - .3 * (i % 2), ("jleaf", "jlime")[i % 2], .95) for i in range(8)]; m.on("Main"); [m.ball(.55, (x + tl + .6 * cos(a), .6 * sin(a), h + 1.5), sub=1, col="wood_lo", hi="wood", lo="jbark_lo") for a in (0, 2.1, 4.2)]
        m.on("Leaves"); [frond(m, (6.8, -2.4, 1.0), a, 3.2, .8, 1.0, 1.0, "jteal") for a in (-2.6, -1.6, -.6, .6, 2.0)]; m.on("Main"); toucan(m, (.6, -3.2, 3.6), .9, .2)
    return m
MK = dict(TropicHut=hut, TropicFalls=falls, TropicMangroveA=lambda: mangrove("TropicMangroveA", 605), TropicMangroveB=lambda: mangrove("TropicMangroveB", 606, .78), TropicBanana=banana, TropicPineapple=pineapple, TropicOrchidLog=orchidlog, TropicLilies=lilies, TropicTotem=totem, TropicArch=arch, TropicLamp=lantern_, TropicWelcome=welcome, TropicPerch=perch,
    ToucanFly=flytoucan, MorphoButterfly=morpho, TropicCanoe=canoe, TropicHammock=hammock, TropicParasol=parasol_, TropicIsletA=lambda: islet("TropicIsletA", 640, True), TropicIsletB=lambda: islet("TropicIsletB", 650, False))
if __name__ == "__main__": main(os.environ.get("SHEET", "tropics"), MK, px=int(os.environ.get("PX", 460)), cols=5, views=eval(os.environ.get("VIEWS", "((-28, 18),)")))
