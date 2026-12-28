# Icons of the house's wheel (2026-12-26): 4 x 4 icons of 128 px -> out/ui/icons4.png. blender -b --factory-startup -P icons4.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons, icons3; from icons import *; from icons3 import chair, stroke
import homekit as H
from homekit import soft, up, rr, heart, star5, oval, rim, PINK, ROSE, BLUE, SKYB, MINTK, LILA, BUT, OAK, OAKL, CREAM as CR, WHITE as WH, GOLD, INK, CORAL as CO, K, fish
SK = K("FFD9BE"); SKD = K("F2B893")
def finger(m):
    """the pointing hand everybody knows from the mouse: white glove, every finger with its own dark line round it"""
    LN = K("6B4A7D"); GL = K("FFF6EE")
    def cap(a, b, r, y, k=GL, line=.1):
        (x0, z0), (x1, z1) = a, b; t = math.atan2(z1 - z0, x1 - x0); o = lambda R: [(x1 + R * math.cos(t + q), z1 + R * math.sin(t + q)) for q in np.linspace(-PI / 2, PI / 2, 12)] + [(x0 + R * math.cos(t + q), z0 + R * math.sin(t + q)) for q in np.linspace(PI / 2, PI * 1.5, 12)]
        up(m, o(r + line), .1, (0, y + .1, 0), bevel=0, **LN); up(m, o(r), .24, (0, y, 0), bevel=.07, **k)
    cap((-.86, .02), (-.42, -.62), .27, .12); cap((-.2, -.5), (-.2, 1.25), .3, 0)
    for i, (x, z) in enumerate(((.36, .34), (.87, .22), (1.32, .02))): cap((x, -.5), (x, z), .26 - .02 * i, -.02 - .06 * i)
    palm = [(-.52, -.35), (-.62, -.7), (-.3, -1.2), (1.2, -1.2), (1.5, -.75), (1.52, -.25), (.62, -.12), (.62, -.12)][:7]; up(m, [(x, z) for x, z in palm][::1], .1, (0, -.02, 0), bevel=0, **GL)
    up(m, [(-.46, -1.62), (1.36, -1.62), (1.36, -1.08), (-.46, -1.08)], .1, (0, -.12, 0), bevel=0, **LN); up(m, [(-.36, -1.52), (1.26, -1.52), (1.26, -1.18), (-.36, -1.18)], .24, (0, -.22, 0), bevel=.07, **PINK)
    [m.tube([(-.2 + .56 * math.cos(a), -.1, 1.25 + .56 * math.sin(a)), (-.2 + .86 * math.cos(a), -.1, 1.25 + .86 * math.sin(a))], .08, 6, **GOLD) for a in (.35, 1.1, PI - 1.1, PI - .35)]
def rot(q):
    def f(m):
        a = [PI * .5 + q * (PI * .25 - t) for t in np.linspace(-PI * 1.05, PI * .32, 22)]; p = [(1.0 * math.cos(x), 0, 1.0 * math.sin(x) - .05) for x in a]; m.tube(p, .24, 10, **BLUE)
        x, z = p[0][0], p[0][2]; dx, dz = p[0][0] - p[2][0], p[0][2] - p[2][2]; n = math.hypot(dx, dz); dx /= n; dz /= n
        up(m, [(x - dz * .62, z + dx * .62), (x + dx * .85, z + dz * .85), (x + dz * .62, z - dx * .62)][::(1 if q > 0 else -1)], .46, (0, .23, 0), bevel=.08, **BLUE); m.box((.9, .4, .62), (0, -.05, -.1), bevel=.12, **LILA); m.cyl(.23, .2, (0, -.3, -.1), FRONT, n=16, bevel=.04, **WH); m.cyl(.14, .1, (0, -.42, -.1), FRONT, n=14, bevel=.02, **INK)
    return f
def sit(i):
    def f(m):
        soft(m, (3.0, .7, 1.3), (0, .5, .15), e=.4, **K("D9D3EC")); soft(m, (3.1, 1.3, .5), (0, -.2, -.6), e=.4, **K("C9C1E4")); [soft(m, (.42, 1.4, .9), (q * 1.5, -.2, -.5), e=.5, **K("D9D3EC")) for q in (-1, 1)]
        soft(m, (.92, 1.0, .4), (i * .95, -.55, -.22), e=.5, **ROSE); up(m, [(i * .95 + a * .8, b * .8 + .9) for a, b in [(-.5, .55), (-.2, .55), (-.2, 1.0), (.2, 1.0), (.2, .55), (.5, .55), (0, 0)][::-1]], .3, (0, -.6, 0), bevel=.06, **GOLD)
    return f
def mini(m, k=.62, at=(0, 0, 0), rot=0):
    n = len(m.L["Main"]["v"]) if "Main" in m.L else 0; catface(m, dict(col="FFC98A", hi="FFE9C8", lo="E8964E")); c, s = math.cos(rot), math.sin(rot); v = m.L["Main"]["v"]
    m.L["Main"]["v"] = v[:n] + [(x * k * c - z * k * s + at[0], y * k + at[1], x * k * s + z * k * c + at[2]) for x, y, z in v[n:]]
def arc(m, r, a0, a1, w, k, head=True):
    p = [(r * math.cos(a), -.3, r * math.sin(a)) for a in np.linspace(a0, a1, 16)]; m.tube(p, w, 8, **k); x, _, z = p[-1]; dx, dz = p[-1][0] - p[-2][0], p[-1][2] - p[-2][2]; n = math.hypot(dx, dz); dx /= n; dz /= n; q = [(x - dz * .34, z + dx * .34), (x + dx * .5, z + dz * .5), (x + dz * .34, z - dx * .34)]; ar = sum(q[i][0] * q[(i + 1) % 3][1] - q[(i + 1) % 3][0] * q[i][1] for i in range(3)); up(m, q if ar > 0 else q[::-1], .24, (0, -.18, 0), bevel=.05, **k)
def roll(m): mini(m, .58, (0, 0, 0), PI); arc(m, 1.35, PI * .95, PI * .1, .11, BLUE)
def spin(m): mini(m, .58); m.tube([(1.35 * math.cos(a), -.3 - .5 * abs(math.sin(a)), -.85 + .35 * math.sin(a)) for a in np.linspace(PI * 1.02, PI * 1.9, 14)], .12, 8, **LILA); up(m, [(1.05, -1.1), (1.62, -.72), (1.0, -.5)], .24, (0, -.4, 0), bevel=.05, **LILA)
def jump(m): mini(m, .56, (0, 0, .5)); [m.tube([(x, -.2, -.55 - .1 * (x == 0)), (x, -.2, -1.0 - .25 * (x == 0))], .1, 7, **MINTK) for x in (-.55, 0, .55)]; m.lathe([(.9, 0), (.85, .12), (0, .14)], (0, 0, -1.5), n=20, **MINTK)
def shake(m): pawp(m, .95, (-.25, 0, .35), rot=(PI / 2, .3, 0), h=.4, **K("FFC98A")); soft(m, (1.4, .5, .55), (.55, -.3, -.95), (0, -.35, 0), e=.6, **SK); [m.tube([(.0, -.45 - .1 * i, -.6 - .15 * i), (-.55, -.5 - .1 * i, -.35 - .17 * i)], .14, 8, **SK) for i in range(3)]; m.box((.5, .6, .65), (1.2, -.3, -1.2), (0, -.35, 0), bevel=.12, **BLUE)
def stand(m): mini(m, .5, (0, 0, .72)); soft(m, (.95, .7, 1.5), (0, .2, -.6), e=.7, **K("FFC98A")); soft(m, (.6, .4, 1.0), (0, -.12, -.55), e=.7, **K("FFE9C8")); [m.ball((.2, .22, .26), (q * .42, -.25, -.1), sub=2, **K("FFE9C8")) for q in (-1, 1)]; [m.ball((.3, .34, .2), (q * .36, -.15, -1.32), sub=2, **K("FFE9C8")) for q in (-1, 1)]
def flop(m): mini(m, .55, (-.5, 0, -.35), PI * .42); soft(m, (1.5, .7, .85), (.65, .3, -.7), e=.7, **K("FFC98A")); [m.tube([(.9 + .3 * i - a, -.1, .5 + .5 * i + b) for a, b in ((.16, .16), (-.16, .16), (.16, -.16), (-.16, -.16))], .07, 6, **BLUE) for i in range(2)]
def wave(m): soft(m, (1.1, .5, 1.1), (0, 0, -.35), e=.5, **SK); [(m.tube([(x * .8, 0, -.1), (x * 1.25, 0, z)], .19, 10, **SK), m.ball(.19, (x * 1.25, 0, z), sub=2, **SK)) for x, z in ((-.5, .85), (-.17, 1.1), (.17, 1.1), (.5, .85))]; m.tube([(.4, 0, -.6), (1.0, 0, -.1)], .2, 10, **SK); m.ball(.2, (1.0, 0, -.1), sub=2, **SK); m.box((.95, .6, .45), (0, 0, -1.1), bevel=.14, **PINK); arc2 = lambda q: m.tube([(q * (1.15 + .1 * math.cos(a)), -.1, .95 + .35 * math.sin(a)) for a in np.linspace(-1, 1, 7)], .08, 6, **BLUE); arc2(1); arc2(-1)
def person(m, arms, hat=None):
    m.ball(.52, (0, 0, .62), sub=3, **SK); m.lathe([(.56, 0), (.5, .35), (.3, .55), (0, .6)], (0, .08, .68), n=22, **K("8A5A3C")); [m.ball((.07, .05, .1), (q * .19, -.5, .6), sub=1, **INK) for q in (-1, 1)]; [m.ball((.09, .04, .06), (q * .32, -.44, .45), sub=1, **K("FFA3B5")) for q in (-1, 1)]; soft(m, (.95, .6, 1.2), (0, 0, -.65), e=.6, **LILA)
    for a in arms: m.tube(a, .15, 9, **SK); m.ball(.18, a[-1], sub=2, **SK)
def cheer(m): person(m, [[(q * .4, -.05, -.3), (q * 1.0, -.1, .25), (q * 1.05, -.1, 1.05)] for q in (-1, 1)]); [up(m, [(x + a, z + b) for a, b in star5(.28, .5)], .2, (0, -.1, 0), bevel=.05, **BUT) for x, z in ((-1.45, .3), (1.45, .3))]
def love(m): person(m, [[(q * .4, -.05, -.3), (q * .95, -.1, .5), (q * .5, -.15, 1.25)] for q in (-1, 1)]); up(m, [(a, b + 1.35) for a, b in heart(.42)], .3, (0, -.1, 0), bevel=.07, **K("FF7FA8"))
icons.ORDER[:] = [("Finger", finger), ("TurnLeft", rot(1)), ("TurnRight", rot(-1)), ("Wave", wave), ("SitLeft", sit(-1)), ("SitMiddle", sit(0)), ("SitRight", sit(1)), ("Cheer", cheer), ("Roll", roll), ("Spin", spin), ("Jump", jump), ("Shake", shake), ("Stand", stand), ("Flop", flop), ("Love", love), ("Stroke", stroke)]
if __name__ == "__main__": render(cols=4, out="icons4")
