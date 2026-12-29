# The Sleepy Box (owner request 2026-12-29): a box that is a sleeping cat, tucked in under a starry blanket, with a nightcap between its ears.
# Same size and front (-Y) as the boxes of gear.py. Run: blender -b -t 3 --factory-startup -P sleepybox.py ; out/sleepybox.glb
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gear import *
NB = dict(col="4C6BE6", hi="86A4FF", lo="2E409F"); LB = dict(col="B3C2FF", hi="E2E9FF", lo="8493E6"); CR = dict(col="FFF3DC", hi="FFFFFF", lo="E6D3C4"); ST = dict(col="FFD04A", hi="FFF0A0", lo="E8A62E"); IK = dict(col="26306E", hi="3A4690", lo="1C2454")
def facing(n, at, twist=0):
    """a frame that lies flat on a surface: +z = its normal"""
    z = V(n).normalized(); x = V((0, 0, 1)).cross(z); x = x.normalized() if x.length > 1e-3 else V((1, 0, 0)); y = z.cross(x); M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = V(at); return M @ Matrix.Rotation(twist, 4, "Z")
def patch(m, pts, n, at, th=.07, twist=0, **k):
    with moved(m, facing(n, at, twist)): block(m, pts, th, (0, 0, -th * .35), (0, 0, 0), bevel=.02, **k)
def crescent(r, n=11):
    a = [2.2 * (i / (n - 1) * 2 - 1) for i in range(n)]; o = [(-r * math.cos(t), r * math.sin(t)) for t in a]; return o + [(-r * .62 * math.cos(t * .80) + r * .34, r * .80 * math.sin(t * .80) / math.sin(1.76) * math.sin(2.2) / .81 * .98) for t in a[::-1][1:-1]]
def sleepybox():
    m = Model("SleepyBox", 611)
    m.box((3.26, 3.26, 2.25), (0, 0, .02), bevel=.2, taper=1.02, **NB)
    m.box((3.62, 3.62, .62), (0, 0, 2.14), bevel=.17, **NB); m.box((3.70, 3.70, .2), (0, 0, 2.17), bevel=.07, **CR)      # lid and its hem
    # the blanket, tucked in all round, with a fat folded edge
    m.box((3.50, 3.50, .86), (0, 0, 0), bevel=.16, **LB); m.box((3.68, 3.68, .30), (0, 0, .74), bevel=.13, **CR)
    for sd in range(4):
        with moved(m, Matrix.Rotation(sd * PI / 2, 4, "Z")):
            for x, z, r, tw in ((-1.12, .42, .20, .2), (-.38, .33, .14, -.2), (.36, .46, .20, .1), (1.08, .34, .15, .4)): patch(m, star(r), (0, -1, 0), (x, -1.755, z), .06, tw, **ST)
            if sd % 2: patch(m, crescent(.40), (0, -1, 0), (.42, -1.655, 1.60), .08, .3, **ST); patch(m, star(.20), (0, -1, 0), (-.42, -1.655, 1.72), .06, .2, **ST); patch(m, star(.12), (0, -1, 0), (-.95, -1.655, 1.42), .05, -.2, **ST)
            if sd == 2: patch(m, crescent(.46), (0, -1, 0), (.1, -1.655, 1.60), .08, .3, **ST); patch(m, star(.15), (0, -1, 0), (-.62, -1.655, 1.85), .06, .2, **ST)
    # the sleeping face
    y = -1.655
    for a in (-1, 1):
        m.tube([(a * .74 + .34 * t, y - .015, 1.62 - .17 * (1 - t * t)) for t in np.linspace(-1, 1, 9)], [.03] + [.062] * 7 + [.03], 6, smooth=False, **IK)
        for t, l in ((.62, .15), (1.0, .15)): p = (a * (.74 + .34 * t), y - .015, 1.62 - .17 * (1 - t * t)); m.tube([p, (p[0] + a * l * .8, p[1], p[2] - l * .75)], [.05, .02], 5, smooth=False, **IK)
        patch(m, [(.21 * math.cos(t), .125 * math.sin(t)) for t in np.linspace(0, 2 * PI, 13)[:-1]], (0, -1, 0), (a * 1.18, y, 1.30), .05, col="FF9EC0", hi="FFC4D8", lo="F07FA8")
        m.tube([(a * .20 * t, y - .015, 1.27 - .075 * math.sin(PI * t)) for t in np.linspace(0, 1, 6)], [.04] * 5 + [.025], 5, smooth=False, **IK)
    patch(m, [(-.13, .07), (.13, .07), (.09, -.03), (0, -.09), (-.09, -.03)], (0, -1, 0), (0, y, 1.38), .08, col="FF8FB4", hi="FFC0D4", lo="E86C98")
    # ears, and between them the nightcap: a plump rolled brim that sits on the lid, a soft cone that flops over the front corner, a pompom lying on the lid
    for a in (-1, 1): ear(m, (a * 1.27, .22, 2.66), 1.06, 1.22, .62, (0, a * .17, 0), inner="FFB4D0", **NB)
    R = .80; Z = 2.95; K = 22
    m.tube([(R * math.cos(t), R * math.sin(t), Z) for t in np.linspace(0, 2 * PI, K + 1)], .25, 9, **CR)
    C = [V(p) for p in ((0, 0, 2.92), (.0, .02, 3.22), (.05, .02, 3.55), (.20, -.04, 3.86), (.46, -.20, 4.06), (.78, -.46, 4.04), (1.04, -.76, 3.80), (1.18, -1.05, 3.24))]; W = (.84, .83, .75, .63, .51, .39, .28, .19)
    def soft(L, k=3):                                        # a smooth curve through the points
        out = []
        for i in range(len(L) - 1):
            p0, p1, p2, p3 = L[max(i - 1, 0)], L[i], L[i + 1], L[min(i + 2, len(L) - 1)]
            for q in range(k): t = q / k; out.append(((p1 * 2) + (p2 - p0) * t + (p0 * 2 - p1 * 5 + p2 * 4 - p3) * t * t + (p1 * 3 - p0 - p2 * 3 + p3) * t ** 3) * .5)
        return out + [L[-1]]
    m.tube([tuple(p) for p in soft(C)], [float(w) for w in soft([np.array([w]) for w in W])], 18, **NB)
    m.ball((.36, .36, .34), (1.20, -1.10, 3.09), sub=2, **CR)
    for i, a, r, tw in ((1.35, -PI / 2 - .75, .19, .2), (1.6, -PI / 2 + .30, .22, -.2), (1.3, .35, .18, .3), (1.5, PI / 2 + .55, .20, 0), (1.4, PI - .15, .19, .3), (3.1, -PI / 2 - .35, .16, .1)):
        j = int(i); f = i - j; p = C[j].lerp(C[j + 1], f); d = (C[j + 1] - C[j]).normalized(); w = W[j] + (W[j + 1] - W[j]) * f; n = V((math.cos(a), math.sin(a), 0)); n = (n - d * n.dot(d)).normalized(); patch(m, star(r), n + d * .22, p + n * w * .985, .08, tw, **ST)
    return cull(m, ground=False)
if __name__ == "__main__": main("sleepybox", dict(SleepyBox=sleepybox), px=560, cols=2, views=((-28, 20), (24, 12), (150, 20), (0, 70)))
