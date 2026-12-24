# Rods 8 to 13, for the rainforest island (2026-12-23), in the style of gear.py's seven. rodrig.py gives them their skeleton (python args: --tropics).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gear; from gear import *
P.update({k: hx(v) for k, v in dict(vine_="5FBF4A", vine__hi="B8F06E", vine__lo="2F7F4C", orch="D66BE0", orch_hi="FFC4F6", orch_lo="8E3FB0", frog="2E8CF0", frog_hi="9AD4FF", frog_lo="1C4FA8", tblk="3A3452", tblk_hi="726A96", tblk_lo="221E36", beakg="A6E24A", beakg_hi="E4FF9E", beakg_lo="5FA838", beako="FF9A3C", beako_hi="FFD08A", beako_lo="E0622C", beakr="EE4444", beakr_hi="FF9A8A", beakr_lo="A82838", tturq="34C4BE", tturq_hi="A6F4EC", tturq_lo="1E8290", jag="F4B04C", jag_hi="FFE2A0", jag_lo="B8722E", spir="2FBF9A", spir_hi="B0FFE2", spir_lo="15756E").items()})
R_ = lambda y, r, col, m, h=.07: m.lathe([(r - .02, -h), (r + .035, 0), (r - .02, h)], (0, y, 0), (-PI / 2, 0, 0), 8, smooth=False, **G3(col))
def fl(m, p, r, col, mid="gold", k=5, rot=(0, 0, 0)):
    with moved(m, mat(p, rot)): [m.ball((r * .55, r * .36, r * .16), (r * .55 * math.cos(a), r * .55 * math.sin(a), 0), (0, -.25, a), sub=1, **G3(col)) for a in (2 * PI * i / k for i in range(k))]; m.ball(r * .26, (0, 0, r * .12), sub=1, **G3(mid))
def r8():
    def x(m):
        m.tube([(.15 * math.cos(t * 1.9), 1.95 + .235 * t, .15 * math.sin(t * 1.9)) for t in np.linspace(0, 17, 44)], [.045] * 40 + [.035, .03, .02, .01], 4, **G3("vine_"))
        for y, a, s in ((2.2, .4, .30), (2.9, 2.6, .28), (3.6, -1.0, .26), (4.4, 1.3, .22), (5.3, -2.2, .18)): leafy(m, (.13 * math.sin(a), y, .13 * math.cos(a)), (-.8 * math.cos(a), .9 * math.sin(a), 0), s, **G3("vine_"))
    return rod("Rod8", G3("wood"), G3("vine_"), G3("wood"), G3("vine_"), extra=x)
def r9():
    def x(m): fl(m, (0, 2.05, .20), .30, "orch", rot=(-.5, 0, 0)); fl(m, (.17, 2.62, .06), .20, "pink", rot=(0, 1.2, 0)); fl(m, (-.15, 3.2, .06), .16, "orch", rot=(0, -1.2, 0)); fl(m, (-.33, 1.0, -.64), .26, "pink", rot=(0, -PI / 2, 0)); [leafy(m, p, r, s, **G3("vine_")) for p, r, s in (((.12, 1.85, .1), (-.4, 1.1, 0), .28), ((-.12, 1.85, .1), (-.4, -1.1, 0), .28), ((0, -1.05, .12), (.6, 0, 0), .24))]
    return rod("Rod9", G3("orch"), CREAM, dict(col="gold", hi="gold_hi", lo="gold_lo"), G3("orch"), extra=x)
def r10():
    def x(m):
        for y, a, s in ((2.0, .5, .07), (2.3, 2.5, .06), (2.7, -1.3, .065), (3.2, 1.2, .055), (3.9, -.4, .05), (4.5, 2.4, .045), (5.2, .8, .04)): m.ball((s, s * 1.2, s), (.115 * math.sin(a), y, .115 * math.cos(a)), sub=1, **G3("tblk"))
        m.ball((.27, .24, .22), (0, -1.12, -.02), sub=2, **G3("frog"))      # a little frog on the butt end
        for s in (-1, 1): m.ball(.11, (s * .15, -1.16, .20), sub=2, **G3("frog")); m.ball((.07, .05, .08), (s * .16, -1.25, .22), sub=1, **G3("tblk")); m.tube([(s * .2, -1.1, -.12), (s * .36, -1.05, .0), (s * .32, -1.2, -.14)], [.06, .055, .05], 5, **G3("sun"))
    return rod("Rod10", G3("frog"), G3("sun"), dict(col="tblk", hi="tblk_hi", lo="tblk_lo"), G3("frog"), extra=x)
def r11():
    def x(m):
        R_(2.3, .13, "beako", m, .16); R_(2.75, .125, "beakr", m, .10); R_(4.0, .10, "tturq", m, .14); R_(5.3, .08, "beakg", m, .12)
        n = 9; pr = [(0, 1, 0, "sun"), (.10, 1.0, 0, "beakg"), (.42, .95, .01, "beakg"), (.72, .66, -.05, "beakr"), (.92, .30, -.16, "beakr"), (.98, .03, -.22, "beakr")]      # a toucan's head on the butt end
        m.ball((.25, .24, .26), (0, -1.10, 0), sub=2, **G3("tblk")); m.ball((.22, .16, .21), (0, -1.22, -.02), sub=2, **G3("sun"))
        m.tube([(0, -1.25 - .55 * t, dz) for t, _, dz, _ in pr], [.15 * k + .004 for _, k, _, _ in pr], n, **G3("beakg")); m.tube([(0, -1.29 - .36 * t, .115 - .11 * t * t) for t in (0, .35, .7, 1)], [.05, .055, .045, .02], 5, **G3("beako")); m.ball((.09, .13, .09), (0, -1.72, -.09), (.5, 0, 0), sub=1, **G3("beakr"))
        [(m.ball((.05, .09, .09), (s * .20, -1.20, .09), sub=1, **G3("tturq")), m.ball((.05, .055, .055), (s * .235, -1.21, .10), sub=1, **G3("tblk"))) for s in (-1, 1)]
    return rod("Rod11", G3("tblk"), G3("sun"), dict(col="beakg", hi="beakg_hi", lo="beakg_lo"), dict(col="beakr", hi="beakr_hi", lo="beakr_lo"), extra=x)
def r12():
    def x(m):
        for i in range(16):
            y = 1.98 + .27 * i; a = i * 2.4; r = .125 - .0045 * i; s = .062 - .0018 * i; m.ball((s, s * 1.25, s), (r * math.sin(a), y, r * math.cos(a)), sub=1, **G3("tblk"))
        m.tube([(0, -1.05, 0), (.05, -1.3, -.10), (.20, -1.48, -.05), (.24, -1.62, .10)], [.07, .065, .06, .05], 6, **G3("jag")); m.ball((.075, .10, .08), (.24, -1.65, .13), sub=1, **G3("tblk"))
        for s in (-1, 1): ear(m, (s * .16, 1.0, -.36), .22, .24, .14, (0, s * .3, 0), **G3("jag"))
        pawp(m, .22, (-.33, 1.0, -.64), (PI / 2, 0, -PI / 2), h=.08, n=7, **G3("tblk"))
    return rod("Rod12", G3("jag"), G3("tblk"), dict(col="gold", hi="white", lo="gold_lo"), G3("jag"), extra=x)
def r13():
    def x(m):
        m.on("Glow", material="Neon", ao=False); K = dict(col="C8FF8A", hi="FFFFFF", lo="7CF0B0"); m.tube([(.15 * math.cos(t * 1.7), 1.95 + .26 * t, .15 * math.sin(t * 1.7)) for t in np.linspace(0, 16, 40)], .026, 4, **K); [m.ball(.055, (.2 * math.sin(a), y, .2 * math.cos(a)), sub=1, **K) for y, a in ((2.4, .3), (3.1, 2), (3.7, -1.2), (4.6, .9), (5.6, -.4))]; m.ball((.13, .17, .13), (0, -1.2, 0), sub=1, **K)
        m.on("Main")
        for i, c_ in enumerate(("beakr", "beako", "sun", "beakg", "tturq", "orch")): a = (i - 2.5) * .5; leafy(m, (.1 * math.sin(a), 1.95, .1 * math.cos(a)), (-1.15, 0, 0) if abs(a) < .1 else (-1.05 * math.cos(a), 1.0 * math.sin(a), 0), .36, **G3(c_))
        for i in range(5): a = 2 * PI * i / 5; m.tube([(.2 * math.cos(a), -.95, .2 * math.sin(a)), (.24 * math.cos(a), -1.2, .24 * math.sin(a)), (.05 * math.cos(a), -1.42, .05 * math.sin(a))], [.05, .045, .03], 5, **GD)
    return rod("Rod13", G3("spir"), G3("wood"), GD, G3("spir"), extra=x)
MAKERS2 = dict(Rod8=r8, Rod9=r9, Rod10=r10, Rod11=r11, Rod12=r12, Rod13=r13)
if __name__ == "__main__": main("rods2", MAKERS2, cols=3, px=620, views=((60, 35),))
