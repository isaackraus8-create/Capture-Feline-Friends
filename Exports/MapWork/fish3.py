# The Divine fish of Purrfect Cove (2026-12-23), built with the kit of fish2.py. blender -b --factory-startup -P fish3.py -- --sheet   -> out/fish3.glb
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "fish2.py"), encoding="utf-8").read(); exec(compile(_t[:_t.rindex("\nif __name__")], "fish2.py", "exec"))
F.clear()
@fish
def DivinePearlfin(n):
    """a pearl of a fish: white with pastel rainbow fins, a golden scallop with a big pearl on its brow and a shining ring"""
    w = R(255, 247, 250); g = R(255, 236, 170); PB = (R(255, 128, 168), R(255, 172, 120), R(255, 222, 110), R(132, 232, 176), R(110, 206, 255), R(180, 146, 255))
    s = Fish(n, 1.3, .56, .40, "carp", w, R(255, 206, 226), R(206, 238, 255), -.30, eye=1.4, eyecol=R(60, 110, 200), head=R(255, 226, 236), stripes=[(-.10, -.02, g, 1), (.26, .34, g, 1), (.60, .67, g, 1)])
    s.m.on("Glow", material="Neon"); c0 = V((0, s.y(.30), s.h * .62)); s.m.tube([(BL * .40 * math.cos(a), c0.y, c0.z + BL * .40 * math.sin(a)) for a in np.linspace(-.3, PI + .3, 19)], BL * .022, 5, col=GO, lo=GO, hi=GO); s.m.on("Main")
    # the scallop on its brow: ribs like a fan, with a pearl in the middle
    b = V(s.at(.20, 0)); up = V((0, .30, 1)).normalized(); r = V((1, 0, 0))
    M = Matrix((r, up, r.cross(up))).transposed().to_4x4()
    with moved(s.m, Matrix.Translation(b - up * .08) @ M): s.m.slab([(BL * .29 * math.sin(a), BL * .29 * math.cos(a)) for a in np.linspace(1.25, -1.25, 13)] + [(-BL * .05, 0), (BL * .05, 0)], BL * .05, (0, 0, -BL * .025), col=R(255, 226, 150), bevel=.02, lo=R(226, 160, 60), hi=WHITE)
    for i in range(7):
        a = (i - 3) * .36; d = up * math.cos(a) + r * math.sin(a); l = BL * (.27 if i % 2 else .30); s.m.tube([tuple(b - up * .06), tuple(b + d * l * .55), tuple(b + d * l)], [BL * .022, BL * .038, BL * .030], 6, col=GO if i % 2 else R(255, 244, 214), hi=WHITE, lo=R(226, 160, 60), smooth=False)
    s.m.ball(BL * .062, tuple(b + V((0, BL * .05, BL * .065))), sub=2, col=R(255, 236, 246), hi=WHITE, lo=R(206, 196, 240))
    s.whisk(.34, WHITE, 3)
    for i, k in enumerate(PB):     # flowing pastel wings and tail
        f = i / 5
        for x in (-1, 1): p = on(s, .36 + .05 * i, x * .42); leaf_(s, p, (x * (1.15 - .4 * f), -.45 - .8 * f, .30 - .45 * f), 1.75 - .75 * f, .62, k, (0, .2, 1))
        z = (i - 2.5) * .12; l = 1.6 + .55 * math.sin(PI * f); e = s.y(1); s.flat([(e + .15, z * .5 + .07), (e - .3, z * 1.6 + .15), (e - l * .75, z * 4.2 + .30), (e - l, z * 5 + .10), (e - l * .92, z * 5 - .10), (e - l * .7, z * 4.0 - .28), (e - .3, z * 1.6 - .14), (e + .15, z * .5 - .07)], BL * .045, k, layer="Tail", x=.02 * (i - 2.5))
    s.tl = 2.1; s.dorsal(.36, .86, .75, "fan", R(255, 190, 214)); s.dorsal(.58, .88, .5, "fan", R(176, 224, 255), below=True); s.pelvic(col=R(190, 170, 255)); s.gemst(12, g, .026); return s
if __name__ == "__main__": main("fish3", F, cols=1, px=620, views=((78, 10), (40, 20)))
