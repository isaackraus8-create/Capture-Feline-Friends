# Shared by zone_d.py and zone_e.py (the five zones of the 2026-12-22 expansion): all builders of zone_b and nature plus arches, lamps, rivers, clouds, stars.
import sys, os; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
import kit; REALMAIN = kit.main; kit.main = lambda *a, **k: None
_s = open(os.path.join(HERE_, "zone_b.py"), encoding="utf-8").read(); exec(compile(_s, os.path.join(HERE_, "zone_b.py"), "exec"))
import nature as N; kit.main = REALMAIN; main = REALMAIN
from contextlib import contextmanager
P.update({k: hx(v) for k, v in dict(
    jleaf="2F9A50", jleaf_hi="9BE060", jleaf_lo="14593E", jteal="2FA083", jteal_hi="93E8B0", jteal_lo="145A58", jlime="7CC944", jlime_hi="D8F57A", jlime_lo="2F8A48", jstone="99A394", jstone_hi="D6DEBE", jstone_lo="6C7F6E", jbark="7E563C", jbark_hi="B88A5A", jbark_lo="48323A",
    tred="F2506E", tred_hi="FFA0A0", tred_lo="B0285E", torange="FF9A3C", torange_hi="FFDA80", torange_lo="DD5A3A", tpink="FF7FC0", tpink_hi="FFCDE6", tpink_lo="C84A9A", tyel="FFD340", tyel_hi="FFF2A0", tyel_lo="EA9A30",
    crock="806A5C", crock_hi="C4A98C", crock_lo="463A42", cyanx="35D4EA", cyanx_hi="DFFFFF", cyanx_lo="1C62BE", violx="A45CF5", violx_hi="F8E4FF", violx_lo="4E24B0", cmoss="6A9A62", cmoss_hi="B8D88A", cmoss_lo="35584E", bone="EBDDC0", bone_hi="FFF8E2", bone_lo="A8917F",
    basalt="5B4E66", basalt_hi="95869E", basalt_lo="352A42", obs="44365E", obs_hi="B09AE0", obs_lo="1F1734", lava="FF7A1E", lava_hi="FFE060", lava_lo="DE3410", ash="9A909E", ash_hi="CDC4CE", ash_lo="665C70", char="54424A", char_hi="86707A", char_lo="2E2230", ember="F0542C", ember_hi="FFC04E", ember_lo="962A2A",
    cloud="F6F1FF", cloud_hi="FFFFFF", cloud_lo="C6BFF0", cloudp="FFE3F0", cloudp_hi="FFFAFF", cloudp_lo="E0B0DC", marble="F5EEF8", marble_hi="FFFFFF", marble_lo="C4B6DE", sgrs="93E0B4", sgrs_hi="DAFBC8", sgrs_lo="4FA8A2", sbark="C9AFC0", sbark_hi="F2E2EA", sbark_lo="8A6C98",
    grock="8C92B0", grock_hi="DCE1F2", grock_lo="4D5178", gpink="FF74CC", gpink_hi="FFD8F4", gpink_lo="B0349C", gblue="5AA4FF", gblue_hi="DCF2FF", gblue_lo="2C4EC8", gviol="9A68FF", gviol_hi="E6D4FF", gviol_lo="5030B8", alien="58D98A", alien_hi="D6FFB8", alien_lo="17807A", alteal="2FC4C0", alteal_hi="B4FFEE", alteal_lo="176A92", amber="FFB347", amber_hi="FFF0B0", amber_lo="C8682E", ghost="7FE8D0", ghost_hi="E8FFF4", ghost_lo="2F8F98", storm="8F8CC0", storm_hi="C9C8EA", storm_lo="5A5690", hull="C9D2E6", hull_hi="FFFFFF", hull_lo="7D88AE", bat="5A4468", bat_hi="94789E", bat_lo="33263F", star="FFE98A", star_hi="FFFBE0", star_lo="F0A83C").items()})
@contextmanager
def tint(**k):
    """builds with other colours: tint(vrock="crock") paints everything that is vrock like crock (with its lights and shades)"""
    old = {}
    for a, b in k.items():
        for s in ("", "_hi", "_lo"):
            if a + s in P and b + s in P: old[a + s] = P[a + s]; P[a + s] = P[b + s]
    yield
    P.update(old)
def glow(m): return m.on("Glow", material="Neon", ao=False)
GLOWSPOTS = [False]; _spot = spot
def spot(m, *a, **k):
    if not GLOWSPOTS[0]: return _spot(m, *a, **k)
    l = m.layer; glow(m); _spot(m, *a, **k); m.on(l)
globals()["spot"] = spot
tr = lambda n: (P[n + "_lo"], P[n], P[n + "_hi"])
def xp(n): return (P[n + "_lo"], mix(P[n + "_lo"], P[n], .6), P[n], mix(P[n], P[n + "_hi"], .55), P[n + "_hi"])
def fin(m, a, r, H, reach, th=1.0, col="jbark", cx=0, cy=0):
    """a buttress root: a tall wing from the trunk to the ground"""
    o = [(r * .3, -.6), (r * reach, -.6), (r * reach * .93, .35), (r * reach * .52, H * .24), (r * 1.02, H * .62), (r * .72, H), (r * .3, H)]; q = V((cx, cy, 0)) + V((sin(a), -cos(a), 0)) * th * .5
    m.slab(o, th, (*q[:2], 0), (PI / 2, 0, a), col, bevel=.22, hi=col + "_hi", lo=col + "_lo")
def hang(m, p, L, n=6, col="jlime", w=.95, yaw=0):
    """a hanging liana with leaves"""
    x, y, z = p; s = m.rng.uniform(-.5, .5); at = lambda t: V((x + s * sin(t * 3), y + .2 * sin(t * 5), z - L * t)); l = m.layer; m.on("Leaves"); limb(m, [(*at(t), .13) for t in (0, .5, 1)], (col + "_lo", col, col), 3, end="point")
    for i in range(n): t = (i + .6) / n; e = 1 if i % 2 else -1; a = yaw + (.4 if i % 4 < 2 else -.6); d = V((cos(a) * e, sin(a) * e, -.9)); N.spade(m, tuple(at(t)), (-sin(a) * .6, -cos(a), .5), tuple(d), w * m.rng.uniform(.85, 1.2) * (1.1 - .3 * t), .75 - .4 * t, .2, tuple(col + s for s in ("_lo", "", "_hi")))
    m.on(l)
def palmleaf(m, p, a, L, W, up=.7, col="jleaf", droop=.9, seg=5):
    """an arching feather leaf: a midrib with cut edges, two-sided"""
    d = V((cos(a), sin(a), 0)); s = V((-sin(a), cos(a), 0)); vs, cs, fs = [], [], []; p = V(p)
    for i in range(seg + 1):
        t = i / seg; q = p + d * L * (t - .12 * t * t) + V((0, 0, L * (up * t - droop * t * t))); w = W * sin(PI * min(1, .12 + .88 * t)) ** .7 * (1 - .15 * t) if i < seg else .02; f = d * L * .05
        vs += [q - s * w - f * .4 - V((0, 0, w * .38)), q + V((0, 0, w * .10)), q + s * w - f * .4 - V((0, 0, w * .38)), q - s * w * .55 + f - V((0, 0, w * .16)), q + s * w * .55 + f - V((0, 0, w * .16))]; k = ramp(tr(col), .25 + .65 * t); cs += [mix(k, P[col + "_hi"], .35), k * .92, mix(k, P[col + "_hi"], .22), k * .82, k * .86]
    for i in range(seg): b = 5 * i; n = b + 5; fs += [[b, b + 1, n + 1, b + 3], [b + 1, b + 2, b + 4, n + 1], [b + 3, n + 1, n], [b + 4, n + 2, n + 1]]
    raw(m, [tuple(v) for v in vs], fs, cs)
def bloom(m, p, n, r, col, petals=5, mid="petal_yellow"): N.head(m, p, n, r, col, petals, mid=mid, inner=col + "_lo", point=.75, w=1.05)
def starout(r, k=.5, n=5): return [(r * (1 if i % 2 == 0 else k) * -sin(PI * i / n), r * (1 if i % 2 == 0 else k) * cos(PI * i / n)) for i in range(2 * n)]
def star(m, at, r, h=.5, col="star", yaw=0, tl=0, k=.52, bevel=.14):
    """a thick star standing up, looking to the front"""
    M = mat(at, (PI / 2, tl, yaw)); q = M @ V((0, 0, -h / 2)); m.slab(starout(r, k), h, tuple(q), (PI / 2, tl, yaw), col, bevel=bevel, hi=col + "_hi", lo=col + "_lo")
def archring(m, at, r0, r1, d, n, stone, a0=0, a1=PI, yaw=0, **k):
    """standing arch stones"""
    with moved(m, mat(at, (PI / 2, 0, yaw))): ringstones(m, r0, r1, -d / 2, d, n, a0=a0, a1=a1, col=stone, hi=mix(P[stone], P[stone + "_hi"], .6), lo=mix(P[stone + "_lo"], P[stone], .72), **k)
def gate(m, W, H, stone, t=3.4, ears=True, wob=.14, n=9):
    """the zone arch: two stacked pillars and an arch with cat ears"""
    R = W / 2; K = dict(col=stone, hi=stone + "_hi", lo=stone + "_lo")
    for s in (-1, 1):
        m.box((t * 1.55, t * 1.45, 1.3), (s * (R + t / 2), 0, -.4), bevel=.26, wob=wob, **K); z = .8; hs = (H - .8) / 3
        for i in range(3): m.box((t * (1.06 - .03 * i), t * (1.0 - .03 * i), hs - .06), (s * (R + t / 2), 0, z), (0, 0, m.rng.uniform(-.05, .05)), bevel=.3, wob=wob, **K); z += hs
        m.box((t * 1.35, t * 1.25, .9), (s * (R + t / 2), 0, H - .1), bevel=.22, wob=wob * .6, **K)
    archring(m, (0, 0, H + .75), R - .1, R + t * .92, t * .86, n, stone, bevel=.28, wob=.10)
    if ears:
        for s in (-1, 1): a = PI / 2 - s * .62; q = (cos(a) * (R + t * .78), 0, H + .75 + sin(a) * (R + t * .78)); ear(m, q, t * 1.25, t * 1.35, t * .7, (0, s * .42, 0), stone, inner=None)
def lampost(m, stone, light, H=9.5, ears=True, wood=None):
    """a stone post with a cat-eared lantern; the light is a Glow layer"""
    K = dict(col=stone, hi=stone + "_hi", lo=stone + "_lo"); m.box((2.6, 2.6, .9), (0, 0, -.3), bevel=.2, wob=.05, **K); m.box((1.5, 1.5, H * .5), (0, 0, .55), bevel=.18, taper=.8, wob=.05, **K); m.box((1.9, 1.9, .55), (0, 0, H * .5 + .5), bevel=.14, wob=.03, **K); z = H * .5 + 1.0
    m.box((2.5, 2.5, .5), (0, 0, z + .4), bevel=.15, wob=.03, **K)
    for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): m.box((.42, .42, 2.3), (x * .92, y * .92, z + .85), bevel=.08, **K)
    m.box((2.9, 2.9, .55), (0, 0, z + 3.1), bevel=.18, taper=.86, wob=.03, **K); m.box((1.9, 1.9, .6), (0, 0, z + 3.6), bevel=.18, taper=.7, wob=.03, **K)
    if ears:
        for s in (-1, 1): ear(m, (s * .95, 0, z + 3.5), 1.1, 1.35, .7, (0, s * .22, 0), stone)
    glow(m); m.ball((.86, .86, 1.05), (0, 0, z + 1.95), sub=2, col=light, hi=light + "_hi", lo=light); m.on("Main")
def river(name, seed, w, col, layer="Water", bank="jstone", L=184, plate=None):
    """a shallow stream right across the valley (along x) with stones on both banks"""
    m = Model(name, seed); f = lambda x: 3.2 * sin(x * .045 + seed) + 1.4 * sin(x * .11); hw = lambda x: w / 2 * (1 + .16 * sin(x * .09 + 1)); xs = [-L / 2 + L * i / 46 for i in range(47)]; m.on(layer, **({"material": "Neon"} if layer == "Glow" else {}), ao=False); vs, cs, fs = [], [], []; C = tr(col)
    for i, x in enumerate(xs):
        for j, (q, t) in enumerate(((-1, .85), (-.72, .45), (-.1 + .25 * sin(x * .2), .12), (.6, .35), (1, .9))): vs.append((x, f(x) + q * hw(x), .13)); cs.append(mix(ramp(C, .28 + .5 * t), P[col + "_hi"], .22 * (1 if (i + j) % 5 == 0 else 0)))
    for i in range(46):
        for j in range(4): b = 5 * i + j; fs.append([b, b + 5, b + 6, b + 1])
    raw(m, vs, fs, cs); m.on("Main")
    for s in (-1, 1):
        x = -L / 2 + 2
        while x < L / 2 - 2:
            if abs(x) > 11.5: k = m.rng.uniform(1.3, 3.0); m.rock((k * 1.25, k, k * .52), (x, f(x) + s * (hw(x) + .3), -.35), (0, 0, m.rng.uniform(-.5, .5)), col=bank, cuts=2, seed=int(x * 7 + s) % 997 + 1)
            x += m.rng.uniform(2.6, 6.0)
    return m
def puff(m, at, r, sq=.82, col="cloud", sub=2): m.ball((r, r * .92, r * sq), at, (0, 0, m.rng.uniform(0, 6)), sub=sub, col=col, hi=col + "_hi", lo=col + "_lo")
def poolpts(r, n=14, q=0, k=.16): return [(r * (1 + k * sin(3 * a + q) + k * .5 * sin(5 * a + 2 * q)) * cos(a), r * (1 + k * sin(3 * a + q) + k * .5 * sin(5 * a + 2 * q)) * sin(a) * .8) for a in (TAU * i / n for i in range(n))]
def pool(m, r, col, layer, bank, q=0, stones=11, glowin=True):
    o = poolpts(r, 20, q); m.on(layer, **({"material": "Neon"} if layer == "Glow" else {}), ao=False); vs = [(0, 0, .16)] + [(x * .62, y * .62, .15) for x, y in o] + [(x, y, .13) for x, y in o]; n = len(o); C = tr(col); cs = [ramp(C, .30)] + [ramp(C, .45 + .12 * (i % 3)) for i in range(n)] + [ramp(C, .92)] * n; raw(m, vs, [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + i, 1 + n + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n] for i in range(n)], cs); m.on("Main")
    for i in range(stones): a = TAU * i / stones + m.rng.uniform(-.15, .15); j = int(a / TAU * n) % n; k = r * m.rng.uniform(.24, .42); m.rock((k * 1.2, k, k * .6), (o[j][0] * 1.06, o[j][1] * 1.06, -.35), (0, 0, a + PI / 2), col=bank, cuts=2, seed=i + 3)
def plinth(m, R, stone, steps=2, h=.8, n=12):
    for i in range(steps): r = R - i * 1.5; m.lathe([(0, -.4 if i == 0 else i * h), (r - .2, -.4 if i == 0 else i * h), (r, (i + 1) * h - .55), (r, (i + 1) * h - .22), (r - .25, (i + 1) * h), (0, (i + 1) * h)], n=n, col=stone, hi=stone + "_hi", lo=stone + "_lo", smooth=False)
    return steps * h
def catball(m, at, R, col, face="glow", ears=True, n=16):
    """a round cat head: ball, ears, happy closed eyes, nose"""
    x, y, z = at; m.ball((R, R * .92, R * .90), at, sub=3, col=col, hi=col + "_hi", lo=col + "_lo")
    if ears:
        for s in (-1, 1): ear(m, (x + s * R * .58, y, z + R * .58), R * .72, R * .82, R * .40, (0, s * .36, 0), col, inner=None)
    l = m.layer; glow(m) if face == "glow" else None; fc = "star_hi" if face == "glow" else face
    for s in (-1, 1): m.tube([(x + s * R * (.40 + .20 * cos(a)), y - R * .92 * math.sqrt(max(.05, 1 - (.40 + .20 * cos(a)) ** 2 - (.10 + .16 * sin(a)) ** 2)) - .03, z + R * (.08 + .16 * sin(a))) for a in (PI * k / 5 for k in range(6))], R * .045, 5, fc, hi=fc, lo=fc)
    m.ball((R * .10, R * .07, R * .07), (x, y - R * .95, z - R * .10), sub=1, col=fc, hi=fc, lo=fc)
    for s in (-1, 1): m.tube([(x + s * R * .30 * t, y - R * (.93 - .05 * t), z - R * (.17 + .11 * sin(PI * t))) for t in (0, .35, .7, 1)], R * .032, 4, fc, hi=fc, lo=fc)
    m.on(l)
def cavemouth(name, rock, inside, seed=29, moss_="jlime", eyes=None):
    m = Model(name, seed)
    for i, (x, y, z, w, d, h) in enumerate(((-7.7, .9, -.9, 5.8, 7.2, 5.4), (7.7, .9, -.9, 5.8, 7.2, 5.0), (-7.5, .7, 3.7, 5.2, 6.8, 4.8), (7.4, .8, 3.4, 5.4, 6.8, 5.0), (-4.5, .5, 6.7, 5.8, 7.0, 4.4), (4.4, .6, 6.8, 5.8, 7.0, 4.2), (0, .3, 7.4, 6.0, 7.4, 4.6), (-10.2, 2.6, -.8, 3.6, 5.0, 3.4), (10.3, 2.2, -.8, 3.4, 4.6, 2.8))): m.rock((w, d, h), (x, y, z), (0, 0, m.rng.uniform(-.14, .14)), col=rock, cuts=3, seed=seed + i, taper=.88, skew=.05)
    # a real hollow behind the mouth: the walls run back and get darker (owner 2026-12-23: a flat dark sheet looked filled in)
    [m.rock((kx, 5.0, kz), (x, 12.2, z), col=rock, cuts=3, seed=seed + 20 + j) for j, (x, z, kx, kz) in enumerate(((-4.6, -.8, 9, 7.5), (4.6, -.8, 9, 7.5), (0, 3.6, 10, 6.5), (0, -.8, 5.5, 5.5)))]; [m.rock((5.0, 9.0, 6.6), (sx * 8.4, 6.6, z), (0, 0, 0), col=rock, cuts=3, seed=seed + 30 + int(sx + z)) for sx in (-1, 1) for z in (-.9, 3.4)]; m.rock((13.5, 10.0, 4.4), (0, 7.0, 7.3), col=rock, cuts=3, seed=seed + 40)
    rows = [(-1.4, 5.9, 8.0), (1.6, 5.4, 7.4), (4.6, 4.8, 6.6), (7.4, 4.1, 5.6), (9.4, 3.1, 4.4)]; N_ = 11; ins = c(inside); base = P[rock + "_lo"]; vs, cs = [], []
    for j, (y, w, h) in enumerate(rows):
        t = j / 4; jag = lambda i: 1 + (.07 * sin(i * 2.3 + j * 1.9 + seed) if 0 < j < 4 else 0)
        for i in range(N_ + 1): a = PI * i / N_; vs.append((w * cos(a) * jag(i), y, max(-.05, h * max(0, sin(a)) ** .8 * jag(i)))); cs.append(mix(mix(base, P[rock], .25), ins, min(1, t * 1.25)) * (1 - .30 * t))
    M_ = N_ + 1; fs = [[j * M_ + i, j * M_ + i + 1, (j + 1) * M_ + i + 1, (j + 1) * M_ + i] for j in range(4) for i in range(N_)]; k0 = len(vs); vs.append((0, 9.7, 1.8)); cs.append(ins * .55); fs += [[k0, 4 * M_ + i, 4 * M_ + i + 1] for i in range(N_)] + [[k0, 4 * M_ + N_, 4 * M_]]
    raw(m, vs, fs + [f[::-1] for f in fs], cs); vs = [(sx * w, y, .07) for y, w, h in rows for sx in (-1, 1)]; raw(m, vs, [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(4)], [mix(P[rock], ins, .25 + .7 * (i // 2) / 4) for i in range(10)])
    [m.rock((r, r * .9, r * .7), (x, y, -.25), col=rock, cuts=2, seed=seed + 50 + int(r * 10)) for x, y, r in ((-4.2, .6, 1.9), (4.4, 1.8, 2.2), (-3.4, 4.2, 1.5))]
    if moss_: moss(m, (0, .4, 11.3), 5.4, 3.0, .9, 1.4, 14, 1, moss_); moss(m, (-6.6, .4, 7.0), 2.4, 2.6, .7, 1.0, 10, 2, moss_)
    if eyes: glow(m); [m.ball((.46, .16, .62), (x, 8.4, z), sub=1, col=eyes, hi=eyes, lo=eyes) for x, z in ((-.8, 2.2), (.8, 2.2))]
    return m
