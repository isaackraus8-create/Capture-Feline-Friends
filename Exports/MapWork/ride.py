# The ferry ride's scenery (2026-12-22): the wave the boat leaps off and the cat-eared rock arch it sails through (client only, FishingController -> BoatRide).
# Water at z 0; the boat travels towards +Y (Roblox -Z). Wave: crest at y 0, about 7.6 high. Arch: opening 40 wide, 33 high.
# Run: blender -b -t 3 --factory-startup -P ride.py -- --sheet
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gear import *
def wave():
    m = Model("RideWave", 7); n = 25; W = 36
    prof = [(-34, -.7), (-27, .35), (-20, 1.5), (-13, 3.3), (-7, 5.3), (-2.8, 6.8), (.4, 7.6), (3.0, 7.55), (4.9, 6.6), (4.3, 5.9), (3.5, 4.6), (3.7, 2.9), (5.4, 1.3), (8.6, .3), (12, -.7)]
    cols = [hx(h) for h in ("2BB6EA", "2BB6EA", "27ACE6", "259FE0", "2A97DD", "4DB7EC", "9BE4FA", "FFFFFF", "EAFBFF", "A9E9FA", "5FCDEF", "2E9FDD", "2B9ADA", "38B6E8", "2BB6EA")]
    L = m.L.setdefault("Main", dict(v=[], f=[], c=[], s=[])); K = []
    for i in range(n):
        u = i / (n - 1) * 2 - 1; e = max(0, 1 - abs(u) ** 2.6) ** .8; wob = .35 * math.sin(i * 1.9) * e
        for j, (y, z) in enumerate(prof):
            zz = (z + wob * (z > 3)) * e if z > 0 else z; yy = y * (.45 + .55 * e) - 9 * u * u + (.5 * math.sin(i * 2.3) if 6 <= j <= 9 else 0) * e; L["v"].append((u * W, yy, zz)); K.append(cols[j] if e > .3 or j not in (7, 8) else mix(cols[5], cols[j], e / .3))
    q = len(prof)
    for i in range(n - 1):
        for j in range(q - 1): f = [i * q + j, (i + 1) * q + j, (i + 1) * q + j + 1, i * q + j + 1]; L["f"].append(f); L["c"].append([K[k] for k in f]); L["s"].append(j not in (6, 7, 8))
    r = random.Random(4)                                                                                         # foam: lumps along the lip and at the foot, streaks up the back
    FO = dict(col="F2FCFF", hi="FFFFFF", lo="BFE9F8")
    for i in range(23):
        u = (i + .5) / 23 * 2 - 1; e = max(0, 1 - abs(u) ** 2.6) ** .8
        if e < .15: continue
        m.ball((r.uniform(1.3, 1.9), r.uniform(1.0, 1.5), r.uniform(.8, 1.2) * (.5 + .5 * e)), (u * W, 3.4 * (.45 + .55 * e) - 9 * u * u + r.uniform(-.4, .5), 7.2 * e), sub=1, **FO)
        if i % 2: s = r.uniform(1.2, 2.2); m.ball((s * 1.5, s, s * .55), (u * W, 9.4 * (.45 + .55 * e) - 9 * u * u + r.uniform(-1, 1), .15), sub=1, **FO)
    for i in range(9):
        u = -.72 + i * .18; e = (1 - abs(u) ** 2.6) ** .8; y0 = r.uniform(-19, -13); P0 = []
        for t in np.linspace(0, 1, 5): y = y0 + (-1.5 - y0) * t; z = np.interp(y, [p[0] for p in prof[:7]], [p[1] for p in prof[:7]]) * e; P0.append((u * W + math.sin(t * 5 + i) * .7, y * (.45 + .55 * e) - 9 * u * u, z + .02))
        m.tube(P0, [.05, .3, .42, .36, .2], 5, **FO)
    return m
def arch():
    m = Model("CatArch", 21); RK = dict(col="rock", bevel=.06); r = random.Random(8)
    for s in (-1, 1):                                                                                            # the two legs, stacked blocks leaning in
        for k, (x, z, w, h) in enumerate(((27.5, -4, 17, 16), (26.5, 9, 14.5, 13), (24.5, 19, 13, 11), (20.0, 27, 13, 10))): m.rock((w, w * .92, h), (s * x, r.uniform(-.6, .6), z), (0, s * -.10 * k, r.uniform(-.3, .3)), cuts=6, taper=.9, seed=30 + k + (s > 0) * 9, **RK)
        for x, y, w, h in ((37, 3, 8, 8), (34, -8, 7, 6), (20, 8, 6, 4.5), (31, 9, 6, 7)): m.rock((w, w, h), (s * x, y, -2.4), (0, 0, r.uniform(0, 3)), seed=60 + int(x) + s, **RK)
        # an ear on each shoulder, pink inside
        with moved(m, mat((s * 13.5, 0, 41.2), (0, s * .20, 0))):
            block(m, [(-5.6, 0), (5.6, 0), (1.0 * s, 13)] if s > 0 else [(-5.6, 0), (5.6, 0), (-1.0, 13)], 6.4, (0, 3.2, 0), FRONT, bevel=.9, col="rock", hi="rock_hi", lo="rock_lo")
            for b in (-1, 1): block(m, ([(-3.2, 1.2), (3.2, 1.2), (.6 * s, 9.2)])[::1], 6.7 if b < 0 else .5, (0, 3.35 if b < 0 else 3.4, 0), FRONT, bevel=.2, col="pink", hi="pink_hi", lo="pink_lo")
    for k, (x, z, w, h, a) in enumerate(((-12.5, 33, 15, 10, -.18), (0, 34.5, 15, 10, 0), (12.5, 33, 15, 10, .18))): m.rock((w, 12.5, h), (x, 0, z), (0, a, 0), cuts=5, taper=.94, seed=90 + k, **RK)
    for x, z, w, d in ((0, 43.6, 11, 11), (-20.5, 37.2, 11, 11), (20.5, 37.2, 11, 11)):                                   # grass caps with drips
        m.ball((w * .62, d * .60, 1.7), (x, 0, z), sub=2, col="grass", hi="grass_hi", lo="grass_lo")
        for i in range(9): a = i * 2 * PI / 9; m.ball((1.5, 1.5, r.uniform(1.2, 2.3)), (x + math.cos(a) * w * .56, math.sin(a) * d * .54, z - .7), sub=1, col="grass", hi="grass_hi", lo="grass_lo")
    for s in (-1, 1): pawp(m, 3.0, (0, s * -6.4, 38.6), (PI / 2, 0, 0 if s > 0 else PI), h=.7, n=10, col="pink_hi", hi="white", lo="pink")
    for s in (-1, 1):                                                                                            # foam where the rock meets the sea
        for i in range(10): a = i * 2 * PI / 10; m.ball((2.6, 2.6, .5), (s * 28 + math.cos(a) * 11.5, math.sin(a) * 10.5, .05), sub=1, col="F2FCFF", hi="FFFFFF", lo="CDEFFA")
    return m
main("ride", dict(RideWave=wave, CatArch=arch), cols=4, px=560, views=((-28, 16), (150, 18)))
