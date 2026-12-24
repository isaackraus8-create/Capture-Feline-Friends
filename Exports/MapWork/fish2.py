# The 29 fish of the rainforest island (Config.Fish with Island = "Tropics"), built with the same kit and style as fish.py.
# Run: blender -b -t 3 --factory-startup -P fish2.py -- [Names] --sheet   -> out/fish2.glb
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "fish.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "fish.py", "exec"))
F.clear(); BLK = R(40, 36, 58); GO = R(255, 206, 74); LEAF, LEAFD, LIME = R(92, 184, 78), R(46, 122, 74), R(186, 240, 96); TEAL = R(44, 196, 190); ORG = R(255, 138, 40); RED = R(232, 60, 60); YEL = R(255, 218, 56)
def dots(s, spec, col, glow=False, th=.03):
    """round flat spots on both flanks: (t, angle share, radius)"""
    s.m.on("Glow", material="Neon") if glow else s.m.on("Main")
    for t, a, r in spec:
        for x in (-1, 1):
            p = V(s.at(t, x * a * PI)); n = (V(s.at(t, x * (a + .02) * PI)) - V(s.at(t, x * (a - .02) * PI))).cross(V(s.at(t + .02, x * a * PI)) - V(s.at(t - .02, x * a * PI))).normalized(); n = -n if n.x * x < 0 else n
            with moved(s.m, Matrix.Translation(p) @ V((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4()): s.m.ball((BL * r, BL * r, th), (0, 0, 0), sub=1, col=col, lo=col if glow else col * .9, hi=col if glow else mix(col, WHITE, .2), smooth=False)
    s.m.on("Main")
def beak(s, col, tip, l=.42, h=.30, w=.20, line=None):
    """a toucan's beak instead of a mouth: a big curved bill of several painted rings"""
    y0 = s.y(.045); pr = [(0, 1, 0), (.25, 1.04, .02), (.55, .86, .0), (.8, .56, -.06), (.96, .26, -.16), (1.02, .04, -.24)]; n = 10; R_ = [[(BL * w * .5 * k * math.sin(2 * PI * j / n), y0 + BL * l * t, BL * (dz * h + .5 * h * k * math.cos(2 * PI * j / n))) for j in range(n)] for t, k, dz in pr]; L = s.m.on("Main").L["Main"]
    for i in range(len(R_) - 1):
        for j in range(n):
            q = [R_[i][j], R_[i + 1][j], R_[i + 1][(j + 1) % n], R_[i][(j + 1) % n]]; u = math.cos(2 * PI * (j + .5) / n); k = tip if i >= 3 else (line if line is not None and u > .55 else col); k = mix(k, WHITE, max(0, u) * .22) * (1 if u > -.4 else .84); b = len(L["v"]); L["v"] += q; nr = (V(q[1]) - V(q[0])).cross(V(q[2]) - V(q[0])); o = V((q[0][0], 0, q[0][2] + .001)); ix = [b, b + 1, b + 2, b + 3]; ix = ix if nr.dot(V((sum(p[0] for p in q), 0, sum(p[2] for p in q) - 4 * BL * h * pr[i][2]))) > 0 else ix[::-1]; L["f"].append(ix); L["c"].append([np.clip(k, 0, 1)] * 4); L["s"].append(False)
    for x in (-1, 1): s.m.tube([(x * BL * w * .47, y0 + BL * l * .03, -.02), (x * BL * w * .49, y0 + BL * l * .35, -.0), (x * BL * w * .34, y0 + BL * l * .72, -.06)], BL * .009, 4, col=mix(tip, DARK, .6), smooth=False)
def leaf_(s, p, d, l, w, col, up=(0, 0, 1)):
    """a pointed leaf from p along d"""
    d = V(d).normalized(); u = V(up); n = (u - d * u.dot(d)).normalized(); r = d.cross(n); M = Matrix(((d.x, r.x, n.x), (d.y, r.y, n.y), (d.z, r.z, n.z))).to_4x4()
    with moved(s.m, Matrix.Translation(V(p)) @ M): s.m.slab([(0, -.06 * w), (l * .35, -w * .5), (l * .75, -w * .32), (l, 0), (l * .75, w * .32), (l * .35, w * .5), (0, .06 * w)], BL * .03, (0, 0, -BL * .015), col=col, bevel=BL * .01, lo=col * .8, hi=mix(col, WHITE, .25))
def flower_(s, p, n, r, col, mid=YEL, k=5):
    with moved(s.m, Matrix.Translation(V(p)) @ V((0, 0, 1)).rotation_difference(V(n).normalized()).to_matrix().to_4x4()):
        for i in range(k): a = 2 * PI * i / k; s.m.ball((r * .55, r * .36, r * .14), (r * .55 * math.cos(a), r * .55 * math.sin(a), .02), (0, -.25, a), sub=1, col=col, hi=mix(col, WHITE, .35), lo=col * .86, smooth=False)
        s.m.ball(r * .24, (0, 0, r * .1), sub=1, col=mid, smooth=False)
def on(s, t, a): return V(s.at(t, a * PI))
# ---------------------------------------------------------------- common
@fish
def NeonTetra(n): return basic(Fish(n, .72, .34, .22, "slim", R(78, 96, 150), R(196, 214, 240), R(236, 240, 250), -.35, eye=1.25, lines=[(.05, .42, R(60, 222, 255)), (-.62, -.02, R(255, 70, 84))]), dict(t0=.40, t1=.64, h=.6, kind="tri"), dict(kind="fork", h=1.0, l=.24))
@fish
def RiverCory(n): s = Fish(n, .82, .44, .36, "cod", R(196, 158, 108), R(226, 190, 136), R(252, 236, 204), -.20, saddles=[(-.36, -.16, .1, R(130, 94, 70)), (.08, .26, .1, R(130, 94, 70)), (.50, .64, .1, R(130, 94, 70))]); s.whisk(.14, n=2); return basic(s, dict(t0=.30, t1=.52, h=.75, kind="tri"), dict(kind="fork", h=1.0, l=.26))
@fish
def Hatchetfish(n):
    s = Fish(n, .74, .62, .18, "carp", R(196, 208, 224), R(222, 230, 242), R(246, 248, 255), -.1, eye=1.2, lines=[(.62, 1, R(108, 128, 156)), (.22, .34, R(255, 206, 110))]); s.flat([(s.y(.18), -s.h * .55), (s.y(.30), -s.h * 1.25), (s.y(.50), -s.h * 1.45), (s.y(.70), -s.h * 1.05), (s.y(.80), -s.h * .4)], BL * .09, R(226, 234, 246)); s.dorsal(.56, .74, .4, "tri"); s.tail("fork", .26, .62); s.side(.34, .5, .40, .14, 1.1, -.5); return s
@fish
def LeafFish(n):
    s = Fish(n, .95, .56, .20, "carp", R(188, 132, 62), R(160, 104, 52), R(224, 178, 94), -.35, lines=[(-.06, .06, R(118, 76, 46))]); s.dorsal(.20, .88, .42, "spiny", R(170, 112, 54)); s.dorsal(.45, .90, .42, "spiny", R(170, 112, 54), below=True); s.tail("fan", .24, .5, R(206, 156, 80)); s.side(l=.2)
    for t in (.36, .50, .64):
        for x in (-1, 1): p = on(s, t, x * .46); [s.m.tube([p + V((x * .03, 0, 0)), on(s, t + .10, x * (.46 + q)) + V((x * .03, 0, 0))], BL * .010, 4, col=R(118, 76, 46), smooth=False) for q in (-.20, .20)]
    s.stick((0, s.y(.01), -.02), (0, s.y(0) + BL * .12, -.10), BL * .02, R(118, 76, 46), .02); return s
@fish
def BananaBarb(n): return basic(Fish(n, .9, .40, .28, "slim", R(255, 224, 70), R(255, 198, 40), R(255, 246, 180), -.35, head=R(170, 200, 80), saddles=[(-.50, .80, .82, R(150, 104, 62))]), dict(t0=.34, t1=.62, h=.55, kind="sail"), dict(kind="fork", h=1.0, col=R(150, 104, 62)))
# ---------------------------------------------------------------- uncommon
@fish
def Piranha(n):
    s = Fish(n, .95, .66, .34, "carp", R(92, 116, 150), R(64, 84, 118), R(236, 78, 58), -.02, eye=1.0, eyecol=R(160, 24, 30)); dots(s, [(t, a, .022) for t, a in ((.40, .30), (.52, .22), (.60, .36), (.70, .26), (.48, .42))], R(196, 214, 236))
    for i in range(-3, 4): q = on(s, .055, 1 - i * .115); s.stick(q + V((0, .01, 0)), q + V((0, .05, BL * .06)), BL * .018, WHITE, .004, n=4)
    return basic(s, dict(t0=.38, t1=.70, h=.5), dict(kind="moon", h=.72), dict(col=R(236, 78, 58)), dict(col=R(236, 78, 58)))
@fish
def RainbowDiscus(n): b = R(38, 170, 214); return basic(Fish(n, .82, .90, .20, "disc", R(255, 138, 74), R(255, 96, 90), eye=.85, eyecol=R(150, 20, 40), stripes=[(-.56, -.44, b), (-.28, -.16, b), (.0, .12, b), (.28, .40, b), (.56, .66, b)]), dict(t0=.22, t1=.90, h=.26, kind="long", col=b), dict(kind="fan", h=.40, l=.22), dict(t0=.40, t1=.90, h=.26, kind="long", col=b), pel=False)
@fish
def Oscar(n): s = Fish(n, 1.05, .54, .34, "carp", R(58, 62, 80), R(46, 48, 66), saddles=[(-.50, -.34, -.9, R(255, 128, 48)), (-.10, .06, -.7, R(255, 128, 48)), (.30, .42, -.8, R(255, 128, 48))]); dots(s, [(.93, .5, .052)], R(255, 150, 60)); dots(s, [(.93, .5, .028)], BLK, th=.06); return basic(s, dict(t0=.28, t1=.86, h=.40, kind="long"), dict(kind="fan", h=.8), dict(t0=.56, t1=.88, h=.4, kind="long"))
@fish
def RamCichlid(n): s = Fish(n, .82, .54, .26, "carp", R(92, 170, 240), R(255, 196, 80), R(255, 190, 130), -.35, head=R(255, 206, 70), eye=1.15, stripes=[(-.62, -.52, BLK)], saddles=[(-.10, .10, .45, BLK)]); dots(s, [(.46, .46, .018), (.58, .36, .018), (.66, .52, .018), (.76, .42, .016), (.54, .6, .016)], R(190, 240, 255)); return basic(s, dict(t0=.26, t1=.84, h=.62, kind="spiny"), dict(kind="fan", h=.9), dict(kind="long", t0=.56, t1=.86, h=.45))
@fish
def BandedPleco(n):
    s = Fish(n, 1.1, .36, .46, "cod", R(66, 54, 66), R(66, 54, 66), R(236, 206, 150), -.5, stripes=[(-.66, -.54, R(255, 214, 120)), (-.34, -.22, R(255, 214, 120)), (.0, .12, R(255, 214, 120)), (.32, .42, R(255, 214, 120)), (.62, .70, R(255, 214, 120))]); s.whisk(.10, n=1); return basic(s, dict(t0=.30, t1=.56, h=1.2, kind="sail", col=R(255, 190, 86)), dict(kind="moon", h=1.1, col=R(255, 190, 86)), dict(t0=.7, t1=.84), dict(l=.32, w=.16, out=1.2, down=.15, col=R(255, 190, 86)))
# ---------------------------------------------------------------- rare
@fish
def SilverArowana(n):
    s = Fish(n, 1.6, .36, .24, "slim", R(186, 208, 216), R(150, 180, 200), R(240, 246, 250), -.55, lines=[(.55, 1, R(120, 160, 150))]); s.dorsal(.52, .97, .55, "long"); s.dorsal(.46, .97, .60, "long", below=True); s.tail("fan", .20, .75); s.side(.26, .60, .34, .10); s.pelvic(.42, .2, .05); dots(s, [(.30 + .1 * i, .36 + .13 * (i % 2), .034) for i in range(6)], R(222, 236, 240)); [s.stick((x * .05, s.y(.005), -s.h * .15), (x * .12, s.y(0) + BL * .15, -s.h * .02), BL * .014, R(150, 180, 200), .008) for x in (-1, 1)]; return s
@fish
def PeacockBass(n): k = R(56, 92, 58); s = Fish(n, 1.35, .46, .32, "carp", R(202, 206, 72), R(74, 176, 170), R(255, 154, 66), -.35, stripes=[(-.30, -.16, k), (.04, .18, k), (.36, .48, k)]); dots(s, [(.93, .5, .052)], GO); dots(s, [(.93, .5, .030)], BLK, th=.06); return basic(s, dict(t0=.28, t1=.80, h=.65, kind="spiny"), dict(kind="fan", h=1.0, col=R(255, 154, 66)), dict(col=R(255, 154, 66)))
@fish
def ElectricEel(n):
    y = R(255, 240, 110); s = Fish(n, 1.9, .24, .24, "slim", R(66, 82, 118), R(88, 112, 160), R(255, 158, 84), -.30, eye=1.4, stripes=[(-.40, -.35, y, 1), (-.02, .03, y, 1), (.34, .39, y, 1), (.66, .70, y, 1)]); s.dorsal(.30, .97, .75, "long", below=True); s.tail("fan", .14, .8); s.side(.20, .55, .16, .10)
    for t in (.42, .64): z = s.h; s.flat([(s.y(t), z * .8), (s.y(t) + .02, z + .34), (s.y(t) - .16, z + .30), (s.y(t) - .10, z + .62), (s.y(t) - .40, z + .18), (s.y(t) - .24, z + .20), (s.y(t) - .26, z * .8)], BL * .04, y, glow=True)
    return s
@fish
def RiverStingray(n):
    s = Fish(n, .95, .26, .60, "round", R(112, 88, 82), R(112, 88, 82), R(246, 230, 206), -.25, eye=1.2); o = [(math.sin(a) * 1.55 * (1 + .04 * math.cos(6 * a)), math.cos(a) * 1.25 + .02) for a in np.linspace(0, 2 * PI, 25)[:-1]]
    s.m.slab(o[::-1], .16, (0, 0, -.06), (0, 0, 0), col=R(124, 98, 90), bevel=.06, lo=R(236, 214, 190), hi=R(166, 134, 116)); rg = random.Random(4)
    for i in range(15): a, d = i * 2.4, .45 + .8 * math.sqrt((i + .5) / 15); x, y = math.sin(a) * d * 1.05, math.cos(a) * d * .85; z = .10 if d > .72 else .25; s.m.ball((.11, .11, .05), (x, y, z), sub=1, col=GO, smooth=False); s.m.ball((.06, .06, .06), (x, y, z + .012), sub=1, col=ORG, smooth=False)
    p = [(0, s.y(.9), 0), (0, s.y(1) - .5, .05), (.05, s.y(1) - 1.1, .10), (0, s.y(1) - 1.7, .04)]; s.m.on("Tail"); s.m.tube(p, [.13, .10, .07, .02], 6, col=R(100, 78, 76), smooth=False); s.m.slab([(-.10, 0), (.10, 0), (0, .4)], .05, (0, s.y(1) - .7, .12), (.5, 0, PI), col=GO, bevel=.01); s.m.on("Main"); s.tl = 1.7; return s
@fish
def Archerfish(n): return basic(Fish(n, 1.0, .50, .26, "carp", R(238, 232, 214), R(255, 206, 80), R(255, 250, 240), -.35, eye=1.15, saddles=[(-.56, -.42, -.1, BLK), (-.22, -.06, .0, BLK), (.14, .30, .0, BLK), (.50, .62, -.1, BLK)]), dict(t0=.56, t1=.84, h=.7, kind="spiny"), dict(kind="fork", h=.9), dict(t0=.56, t1=.84, h=.5, kind="tri"))
# ---------------------------------------------------------------- epic
@fish
def Arapaima(n):
    r_ = R(226, 66, 60); s = Fish(n, 1.9, .34, .32, "slim", R(96, 120, 118), R(74, 94, 104), R(206, 206, 180), -.45, head=R(74, 100, 92)); s.dorsal(.62, .97, .75, "long", r_); s.dorsal(.62, .97, .75, "long", r_, below=True); s.tail("fan", .20, 1.0, r_); s.side(.25, .62, .24, .11, col=r_); s.pelvic(.52, .16, .07, r_)
    for i in range(16): t = .36 + .037 * i; dots(s, [(t, .30 + .13 * (i % 3), .036)], r_ if t > .58 else R(140, 164, 150))
    return s
@fish
def OrchidBetta(n):
    a, b = R(214, 110, 232), R(255, 206, 246); s = Fish(n, .8, .42, .22, "carp", R(176, 84, 214), a, R(248, 190, 246), -.30, eye=1.15); s.dorsal(.28, .84, 1.05, "fan", a); s.tail("flow", .58, 1.75, R(232, 142, 240)); s.dorsal(.38, .92, 1.05, "fan", a, below=True); s.side(col=b); flower_(s, (0, s.y(.30), s.h * 1.02), (0, .3, 1), .36, b, YEL)
    dots(s, [(.50, .42, .026), (.62, .34, .022), (.60, .54, .022), (.73, .44, .02)], b); return s
@fish
def DartFrogfish(n):
    b = R(26, 128, 240); s = Fish(n, .82, .60, .56, "round", b, R(255, 214, 40), R(255, 222, 60), -.18, eye=1.3); dots(s, [(.30, .16, .05), (.42, .34, .06), (.55, .14, .05), (.66, .32, .05), (.78, .16, .035), (.52, .48, .035), (.34, .46, .03)], BLK, th=.05)
    for x in (-1, 1): s.m.ball((.20, .22, .22), tuple(on(s, .20, x * .22) + V((0, 0, .06))), sub=2, col=b, smooth=False)
    s.dorsal(.42, .80, .30, "fan"); s.tail("fan", .28, .55); s.side(.44, .62, .24, .20, 1.5, .5); s.pelvic(.62, .2, .16); return s
@fish
def MangoPuffer(n):
    s = Fish(n, .82, .74, .70, "round", R(255, 158, 40), R(255, 196, 60), R(255, 226, 110), -.25, head=R(255, 112, 60), eye=1.25, saddles=[(-.2, .5, .72, R(236, 88, 64))]); s.dorsal(.60, .82, .24, "fan"); s.tail("fan", .24, .46); s.dorsal(.66, .84, .18, "fan", below=True); s.side(.42, .5, .20, .13, 1.4, 0); p = (0, s.y(.42), s.h * .95); s.stick(p, (0, s.y(.42), s.h * 1.18), .07, R(120, 84, 56), .06); leaf_(s, (0, s.y(.42), s.h * 1.15), (.5, -.8, .35), .62, .32, LEAF); leaf_(s, (0, s.y(.42), s.h * 1.15), (-.7, .3, .35), .46, .26, LIME); return s
# ---------------------------------------------------------------- legendary
@fish
def JaguarCatfish(n):
    y = R(255, 186, 72); s = Fish(n, 1.45, .44, .42, "cod", y, R(238, 150, 52), R(255, 242, 214), -.25, eye=1.0, eyecol=R(60, 120, 50))
    for t, a, r in ((.34, .16, .05), (.34, .42, .045), (.46, .28, .055), (.47, .54, .04), (.58, .13, .05), (.59, .40, .05), (.70, .26, .045), (.71, .52, .035), (.81, .14, .035), (.82, .38, .035)): dots(s, [(t, a, r)], BLK, th=.04); dots(s, [(t, a, r * .52)], R(214, 118, 40), th=.06)
    for x in (-1, 1):
        at = on(s, .20, x * .19)
        with moved(s.m, Matrix.Translation(at - V((0, 0, .06))) @ Matrix.Rotation(x * .35, 4, "Y") @ Matrix.Rotation(PI / 2, 4, "X")): s.m.slab([(-.20, 0), (.20, 0), (.13, .28), (0, .36), (-.13, .28)], .16, (0, 0, -.08), col=y, bevel=.04); s.m.slab([(-.11, .04), (.11, .04), (0, .24)], .04, (0, 0, -.11), col=R(255, 160, 170), bevel=0)
    s.whisk(.44, WHITE, 3); return basic(s, dict(t0=.34, t1=.50, h=.75, kind="tri"), dict(kind="fan", h=.95, col=BLK), dict(t0=.56, t1=.88, h=.34, kind="long"))
@fish
def MacawFish(n):
    b, y = R(40, 120, 240), R(255, 214, 50); s = Fish(n, 1.1, .46, .30, "carp", R(236, 50, 56), b, R(255, 96, 70), -.45, eye=1.1, head=R(236, 50, 56), stripes=[(.10, .30, y), (.30, .70, b)]); dots(s, [(.155, .38, .075)], WHITE, th=.02); beak(s, BLK, R(30, 28, 44), .20, .24, .16)
    for i, (k, l) in enumerate(((R(236, 50, 56), 1.25), (y, 1.0), (b, 1.3))): s.flat([(s.y(1) + .12, (i - 1) * .10), (s.y(1) - .1, (i - 1) * .22 + .14), (s.y(1) - l, (i - 1) * .46 + .10), (s.y(1) - l - .22, (i - 1) * .52), (s.y(1) - l, (i - 1) * .46 - .10), (s.y(1) - .1, (i - 1) * .22 - .14)], BL * .045, k, layer="Tail", x=.02 * (i - 1))
    s.tl = 1.4; s.dorsal(.28, .84, .6, "flame", b)
    for a, l, k in ((.52, .42, R(236, 50, 56)), (.60, .36, y), (.68, .30, b)): s.side(.36, a, l, .13, .9, .1 + (a - .5), k)
    return s
@fish
def VineDragon(n):
    k = R(70, 158, 72); s = Fish(n, 1.7, .32, .28, "slim", k, LIME, R(214, 240, 150), -.30, saddles=[(-.45, -.33, .3, LEAFD), (-.05, .07, .3, LEAFD), (.35, .47, .3, LEAFD)])
    for i in range(8): t = .24 + .09 * i; p = V((0, s.y(t), s.h * s.prof(0, t) * .85)); leaf_(s, p, (0, -.75, .8), .62 - .03 * i, .30, LIME if i % 2 else LEAF, (1, 0, 0)); [leaf_(s, on(s, t, x * .42), (x * .85, -.7, .25), .42, .24, LEAF if i % 2 else LIME) for x in (-1, 1) if i % 2]
    for x in (-1, 1): p = on(s, .12, x * .2); s.m.tube([p, p + V((x * .10, -.26, .30)), p + V((x * .24, -.30, .52)), p + V((x * .20, -.16, .66))], [.06, .05, .04, .015], 5, col=R(150, 104, 62), smooth=False)
    flower_(s, (0, s.y(.20), s.h * .92), (0, .5, 1), .30, R(255, 116, 168)); s.whisk(.30, LIME, 1); s.tail("flame", .32, 1.4, LEAF); return s
# ---------------------------------------------------------------- mythic
@fish
def Toucanfish(n):
    s = Fish(n, 1.05, .56, .34, "carp", BLK, R(58, 52, 84), BLK, -.9, eye=1.15, head=YEL, stripes=[(-.5, -.36, R(255, 240, 150)), (.52, .64, WHITE), (.64, .82, RED)]); dots(s, [(.155, .37, .10)], R(110, 214, 60), th=.02); beak(s, R(150, 226, 60), RED, .52, .40, .24, ORG); s.flat([(s.y(-.10), .02), (s.y(-.18), .05), (s.y(-.24), -.05), (s.y(-.16), -.14), (s.y(-.08), -.10)], BL * .115, TEAL)
    s.dorsal(.34, .84, .55, "flame"); s.tail("flow", .40, 1.0); s.dorsal(.62, .86, .4, "fan", RED, below=True); s.side(.40, .58, .34, .17, .9, .1); s.pelvic(col=R(60, 150, 240)); return s
@fish
def TikiGrouper(n):
    w, k = R(170, 108, 66), R(112, 68, 48); s = Fish(n, 1.05, .66, .50, "cod", w, k, R(214, 160, 104), -.35, eye=.01, stripes=[(-.12, -.02, k), (.24, .34, k), (.58, .68, k)]); s.m.on("Glow", material="Neon"); e = R(120, 255, 190)
    for x in (-1, 1):
        p = on(s, .15, x * .32)
        with moved(s.m, Matrix.Translation(p) @ V((0, 0, 1)).rotation_difference(V((x, .45, .25)).normalized()).to_matrix().to_4x4()): s.m.on("Main"); s.m.ball((.30, .30, .09), (0, 0, 0), sub=1, col=R(255, 240, 210), smooth=False); s.m.on("Glow", material="Neon"); s.m.ball((.18, .18, .10), (0, 0, .05), sub=1, col=e, lo=e, hi=e, smooth=False)
    s.m.on("Main"); [s.stick(on(s, .10, x * .20) + V((x * .02, .06, .05)), on(s, .22, x * .20) + V((x * .10, 0, .22)), .075, RED, .05) for x in (-1, 1)]
    for i in range(-4, 5): q = on(s, .045, 1 - i * .085); s.m.box((.11, .08, .20), tuple(q + V((0, .02, -.02))), bevel=.02, col=WHITE)
    for i, t in enumerate((.22, .32, .42, .52, .62)): p = V((0, s.y(t), s.h * s.prof(0, t) * .85)); leaf_(s, p, (0, -.35 - .1 * i, 1), .85 - .06 * i, .30, (RED, YEL, TEAL, ORG, LEAF)[i], (1, 0, 0))
    s.tail("fan", .34, .8, R(236, 120, 60)); s.dorsal(.66, .84, .3, "fan", below=True); s.side(.42, .58, .30, .18, 1.1, .2, R(236, 120, 60)); return s
# ---------------------------------------------------------------- cosmic
@fish
def FireflyAngler(n):
    g = R(214, 255, 90); s = Fish(n, 1.1, .62, .50, "round", R(38, 72, 86), R(54, 112, 104), R(92, 140, 110), -.35, eye=1.0, stripes=[(.60, .72, g, 1)])
    for x, l, z in ((0, .40, .40), (-.16, .22, .30), (.16, .22, .30)):
        a = V((x, s.y(.22), s.h * .88)); p = [a, a + V((x * .8, BL * l * .2, BL * z * .7)), a + V((x * 1.6, BL * l * .7, BL * z)), a + V((x * 2, BL * l, BL * z * .8))]; s.m.tube(p, [BL * .022, BL * .016, BL * .012, BL * .010], 5, col=s.fin, smooth=False); s.m.on("Glow", material="Neon"); s.m.ball(BL * (.060 if x == 0 else .042), tuple(p[3]), sub=1, col=g, lo=g, hi=g, smooth=False); s.m.on("Main")
        [leaf_(s, tuple(p[3] + V((0, 0, .05))), (q, -.7, .5), .28, .16, R(200, 236, 240)) for q in (-.6, .6)]
    for i in range(-3, 4): q = on(s, .05, 1 - i * .10); s.stick(q + V((0, .02, 0)), q + V((0, .05, BL * .055)), BL * .015, WHITE, .004, n=4)
    s.gemst(16, g, .024); s.dorsal(.40, .82, .6, "fan"); s.tail("flow", .44, 1.05); s.dorsal(.64, .84, .35, "fan", below=True); s.side(.42, .58, .30, .18, 1.1, .1); return s
@fish
def ThunderRay(n):
    y = R(255, 240, 120); s = Fish(n, 1.1, .28, .5, "round", R(70, 66, 128), R(70, 66, 128), R(196, 190, 240), -.25, eye=1.2, eyecol=R(255, 240, 120))
    for x in (-1, 1):
        o = [(.2, .75), (1.1, .55), (2.15, -.15), (2.3, -.42), (1.7, -.30), (1.35, -.62), (.95, -.42), (.6, -.85), (.2, -.75)]; o = [(x * a, b) for a, b in o]; o = o if x < 0 else o[::-1]
        with moved(s.m, Matrix.Rotation(-x * .16, 4, "Y")): s.m.slab(o, .14, (0, 0, -.05), col=R(84, 80, 156), bevel=.05, lo=R(150, 146, 210), hi=R(122, 122, 206)); s.m.on("Glow", material="Neon"); z_ = [(.55, .32), (1.05, .20), (.95, .02), (1.75, -.12), (1.02, -.16), (1.12, -.02), (.55, .10)]; z_ = [(x * a, b) for a, b in z_]; s.m.slab(z_ if x < 0 else z_[::-1], .06, (0, 0, .07), col=y, bevel=0, lo=y, hi=y); s.m.on("Main")
        s.stick((x * .28, s.y(0) - .02, 0), (x * .34, s.y(0) + .42, -.06), .09, R(84, 80, 156), .05)
    for q in ((0, -.1), (.22, -.45), (-.2, -.4), (.18, .3), (-.2, .25)): s.m.ball((.15, .16, .11), (q[0], q[1], s.h * .72), sub=1, col=R(196, 200, 240), smooth=False)
    s.m.on("Tail"); s.m.tube([(0, s.y(.92), 0), (0, s.y(1) - .6, .04), (.05, s.y(1) - 1.3, .12)], [.12, .08, .05], 6, col=R(84, 80, 156), smooth=False); s.tl = 1.9; e = s.y(1) - 1.25; s.flat([(e + .05, .12), (e - .18, .34), (e - .20, .16), (e - .60, .22), (e - .30, -.04), (e - .28, .06), (e - .02, .02)], .07, y, layer="Tail", x=.05); return s
# ---------------------------------------------------------------- secret, eternal, divine
@fish
def ShadowPanther(n):
    v = R(150, 90, 255); g = R(120, 255, 150); s = Fish(n, 1.5, .44, .38, "cod", R(40, 34, 62), R(70, 48, 118), R(62, 52, 92), -.4, eye=1.25, eyecol=g)
    for t, a, r in ((.36, .18, .045), (.38, .44, .04), (.49, .30, .05), (.61, .16, .045), (.62, .44, .04), (.73, .28, .038), (.84, .16, .03)): dots(s, [(t, a, r)], v, True); dots(s, [(t, a, r * .55)], R(40, 34, 62), th=.06)
    for x in (-1, 1):
        with moved(s.m, Matrix.Translation(on(s, .20, x * .19) - V((0, 0, .06))) @ Matrix.Rotation(x * .35, 4, "Y") @ Matrix.Rotation(PI / 2, 4, "X")): s.m.slab([(-.22, 0), (.22, 0), (.05, .46), (-.05, .46)], .16, (0, 0, -.08), col=s.col, bevel=.04); s.m.slab([(-.12, .04), (.12, .04), (0, .30)], .04, (0, 0, -.11), col=v, bevel=0)
    for x in (-1, 1): q = on(s, .05, x * .80); s.stick(q + V((0, .02, .05)), q + V((0, .06, -.24)), .05, WHITE, .008)
    s.whisk(.40, R(200, 170, 255), 3); s.dorsal(.26, .84, .75, "flame"); s.tail("flame", .55, 1.45); s.dorsal(.56, .88, .5, "flame", below=True); s.side(l=.34, w=.16); s.pelvic(l=.2); return s
@fish
def EternalQuetzalfish(n):
    g, r_ = R(20, 190, 122), R(226, 44, 64); s = Fish(n, 1.15, .50, .34, "carp", g, R(40, 220, 160), r_, -.05, eye=1.25, stripes=[(.46, .54, GO, 1)]); beak(s, GO, R(236, 150, 40), .15, .20, .15)
    for i in range(6): t = .10 + .045 * i; leaf_(s, (0, s.y(t), s.h * s.prof(0, t) * .8), (0, -.5 + .12 * i - .3, 1), .52 + .10 * (3 - abs(i - 3)), .20, R(80, 240, 160) if i % 2 else g, (1, 0, 0))
    for i, (z, l, k) in enumerate(((.10, 2.5, g), (-.10, 2.3, R(40, 220, 160)), (.26, 1.5, TEAL), (-.26, 1.4, WHITE))): e = s.y(1); s.flat([(e + .15, z * .6 + .05), (e - .3, z + .14), (e - l * .6, z * 2.2 + .16), (e - l, z * 3.2 + .02), (e - l * .6, z * 2.2 - .10), (e - .3, z - .10), (e + .15, z * .6 - .05)], BL * .045, k, layer="Tail", x=.03 * (i - 1.5))
    s.tl = 2.6; s.dorsal(.40, .84, .6, "flame"); s.dorsal(.60, .88, .4, "fan", r_, below=True)
    for a, l, k in ((.50, .50, g), (.58, .44, R(80, 240, 160)), (.68, .34, TEAL)): s.side(.36, a, l, .15, 1.0, a - .6, k)
    s.pelvic(col=r_); s.gemst(10, R(255, 236, 150), .026); s.m.on("Glow", material="Neon"); z = s.h + BL * .28; s.m.tube([(BL * .17 * math.cos(a), s.y(.24) + BL * .17 * math.sin(a), z) for a in np.linspace(0, 2 * PI, 15)], BL * .020, 5, col=GO, lo=GO, hi=GO); s.m.on("Main"); return s
@fish
def DivineSunfeather(n):
    w = R(255, 250, 236); g = R(255, 232, 130); s = Fish(n, 1.35, .54, .38, "carp", w, R(255, 214, 90), R(255, 226, 170), -.35, eye=1.3, eyecol=R(230, 120, 20), head=R(255, 232, 160), stripes=[(-.12, -.04, g, 1), (.24, .32, g, 1), (.58, .65, g, 1)]); beak(s, R(255, 170, 60), R(255, 96, 90), .20, .22, .16, GO); RB = (R(255, 92, 100), R(255, 158, 60), R(255, 224, 80), R(110, 224, 120), R(80, 180, 255), R(186, 120, 255))
    s.m.on("Glow", material="Neon"); c0 = V((0, s.y(.26), s.h * .55)); s.m.tube([(BL * .42 * math.cos(a), c0.y - .1, c0.z + BL * .42 * math.sin(a)) for a in np.linspace(-.25, PI + .25, 17)], BL * .022, 5, col=GO, lo=GO, hi=GO)
    for i in range(9): a = PI * i / 8; q = V((math.cos(a), 0, math.sin(a))); s.m.tube([tuple(c0 + V((0, -.1, 0)) + q * BL * .47), tuple(c0 + V((0, -.1, 0)) + q * BL * (.62 if i % 2 == 0 else .55))], [.07, .01], 4, col=g, lo=g, hi=g, smooth=False)
    s.m.on("Main")
    for i, k in enumerate(RB):      # wings and tail of rainbow feathers
        f = i / 5
        for x in (-1, 1): p = on(s, .34 + .05 * i, x * .40); leaf_(s, p, (x * (1.25 - .5 * f), -.35 - .9 * f, .55 - .55 * f), 1.65 - .8 * f, .34, k, (0, .2, 1))
        z = (i - 2.5) * .11; l = 1.5 + .5 * math.sin(PI * f); e = s.y(1); s.flat([(e + .15, z * .5 + .06), (e - .3, z * 1.5 + .13), (e - l * .8, z * 4.2 + .15), (e - l, z * 5), (e - l * .8, z * 4.2 - .15), (e - .3, z * 1.5 - .13), (e + .15, z * .5 - .06)], BL * .045, k, layer="Tail", x=.02 * (i - 2.5))
    s.tl = 2.0; s.dorsal(.30, .86, .7, "flame", GO); s.dorsal(.58, .88, .45, "flame", GO, below=True); s.pelvic(col=GO); s.gemst(12, g, .026); return s
if __name__ == "__main__": main("fish2", F, cols=8, px=300, views=eval(os.environ.get("VIEWS", "((78, 10),)")))
