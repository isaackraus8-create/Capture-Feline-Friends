# The bat every player carries, and its two island looks (2026-12-23). A bat lies along Y: the hand at y = 0, the thick end at + y (Roblox -Z).
# blender -b --factory-startup -P bats.py -- --sheet   -> out/bats.glb
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gear; from gear import *
P.update({k: hx(v) for k, v in dict(bw="F2C489", bw_hi="FFE7C2", bw_lo="C98E55", tblk="3A3452", tblk_hi="726A96", tblk_lo="221E36", beakg="A6E24A", beakg_hi="E4FF9E", beakg_lo="5FA838", beako="FF9A3C", beako_hi="FFD08A", beako_lo="E0622C", beakr="EE4444", beakr_hi="FF9A8A", beakr_lo="A82838", tturq="34C4BE", tturq_hi="A6F4EC", tturq_lo="1E8290", sea="38BEE0", sea_hi="B2F2FF", sea_lo="1D7FB8", sandy="FFE0A6", sandy_hi="FFF4D6", sandy_lo="E2B06E", foam="FFFFFF", foam_hi="FFFFFF", foam_lo="CDEBFA").items()})
# (y, radius) of the whole bat; pieces of it are lathed in different colours
PROF = [(-.62, .0), (-.60, .22), (-.52, .30), (-.42, .29), (-.34, .20), (-.2, .165), (.5, .165), (1.1, .20), (1.8, .31), (2.5, .42), (3.1, .475), (3.6, .47), (3.9, .40), (4.05, .24), (4.1, 0)]
def rad(y): return float(np.interp(y, [p[0] for p in PROF], [p[1] for p in PROF]))
def part(m, a, b, n=14, grow=0, **k):
    pr = [(rad(a) + grow, a)] + [(r + grow, y) for y, r in PROF if a < y < b] + [(rad(b) + grow, b)]; m.lathe(pr if not grow else [(pr[0][0] - grow, a)] + pr + [(pr[-1][0] - grow, b)], (0, 0, 0), (-PI / 2, 0, 0), n, smooth=False, **k)
def wrap(m, k, k2, a=-.30, b=.95, turns=5):     # the grip: soft tape wound round the handle
    part(m, a, b, grow=.035, **k); m.tube([((rad(y) + .045) * math.cos(t), y, (rad(y) + .045) * math.sin(t)) for y, t in ((a + .06 + (b - a - .12) * i / 60, i / 60 * turns * 2 * PI) for i in range(61))], .032, 4, **k2)
def onbat(y, a, out=0.0): r = rad(y) + out; return mat((r * math.sin(a), y, r * math.cos(a)), (0, a, 0))     # a spot on the bat, +z away from it
def plain():
    m = Model("Bat", 3); K = G3("bw"); part(m, -.62, 4.1, 16, **K); wrap(m, G3("pink"), CREAM)
    part(m, 1.55, 1.72, grow=.03, **G3("pink")); part(m, 1.80, 1.88, grow=.03, **CREAM); part(m, 3.55, 3.72, grow=.02, **G3("pink"))
    for a in (0, 2 * PI / 3, -2 * PI / 3):
        for dy, dx, rx, ry in ((-.10, 0, .21, .17), (.10, -.27, .075, .10), (.24, -.10, .08, .11), (.24, .10, .08, .11), (.10, .27, .075, .10)):      # a flat paw print, bent round the wood
            with moved(m, onbat(2.72 + dy, a + dx / rad(2.72 + dy))): m.ball((rx, ry, .035), (0, 0, 0), sub=2, **G3("pink"))
    return m
def wavy(m, y, k, amp=.16, n=6, th=.07, ph=0): m.tube([((rad(y + d) + .015) * math.cos(t), y + d, (rad(y + d) + .015) * math.sin(t)) for t, d in ((t, amp * math.sin(n * t + ph)) for t in np.linspace(0, 2 * PI, 61))], th, 5, **k)
def beach():
    m = Model("BatBeach", 4); part(m, -.62, 1.55, 14, **G3("sandy")); part(m, 1.55, 4.1, 16, **G3("sea")); wrap(m, dict(col="F4B87C", hi="FFE0B4", lo="C9834A"), CREAM)
    part(m, 1.25, 1.62, 14, grow=.03, **G3("sandy")); wavy(m, 1.72, G3("foam"), .07, 6, .085); wavy(m, 2.35, G3("foam"), .10, 5, .05, 1); wavy(m, 3.35, G3("foam"), .11, 5, .055, 2.4); part(m, 3.78, 4.12, 14, grow=.025, **G3("foam"))
    for a, c_ in ((0, "coral" if "coral" in P else "rose"), (PI, "sun")):
        with moved(m, onbat(2.85, a, -.05)): block(m, star(.33, 5, .5), .16, (0, 0, 0), (0, 0, 0), bevel=.05, **G3(c_)); m.ball(.05, (0, 0, .16), sub=1, **CREAM)
    for a in (PI / 2, -PI / 2):
        with moved(m, onbat(2.85, a, -.02)): [m.tube([(0, -.20, .05), (.16 * math.sin(q), -.20 + .24 * math.cos(q), .10), (.27 * math.sin(q), -.20 + .42 * math.cos(q), .05)], [.03, .055, .045], 5, **(G3("pink") if i % 2 else CREAM)) for i, q in enumerate((-.9, -.45, 0, .45, .9))]
    return m
def toucan():
    m = Model("BatToucan", 5); part(m, -.62, 2.7, 14, **G3("tblk")); part(m, 2.15, 2.75, 16, grow=.03, **G3("sun")); part(m, 2.7, 4.1, 16, **G3("beakg")); part(m, 3.25, 3.62, 16, grow=.012, **G3("beako")); part(m, 3.6, 4.12, 16, grow=.014, **G3("beakr")); part(m, 2.72, 2.80, 16, grow=.035, **G3("tblk"))
    wrap(m, G3("beako"), G3("tblk")); part(m, 1.1, 1.22, grow=.03, **G3("beakr")); part(m, 1.28, 1.36, grow=.03, **G3("sun"))
    for a in (PI / 2, -PI / 2):      # its eyes, on both sides
        with moved(m, onbat(2.45, a, .0)): m.cyl(.19, .08, (0, 0, 0), n=12, bevel=.02, **G3("tturq")); m.ball((.115, .115, .08), (0, 0, .07), sub=2, **G3("tblk")); m.ball(.035, (.03, .05, .145), sub=1, **CREAM)
    for i, c_ in enumerate(("beakr", "beako", "sun", "beakg", "tturq")): a = (i - 2) * .55; leafy(m, (rad(1.95) * math.sin(a), 1.98, rad(1.95) * math.cos(a)), (.95, .55 * math.sin(a), 0), .42, **G3(c_))
    return m
if __name__ == "__main__": main("bats", dict(Bat=plain, BatBeach=beach, BatToucan=toucan), cols=3, px=560, views=((60, 25),))
