# The Kitty Pet Store: free-standing, front face around y = 0 (front = -Y), body back to +y 50 (wings 42; deepened 2026-12-22, owner request). No lettering: the sign text is added in Studio.
# Run: blender -b -t 2 --factory-startup -P store.py -- --sheet
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from props import *
PK = dict(col="pink", hi="pink_hi", lo=mix(P["pink"], P["pink_lo"], .6)); CR = dict(col="cream", hi="white", lo="cream_lo"); WL = dict(col="blue", hi=mix(P["blue"], P["blue_hi"], .7), lo=mix(P["blue"], P["blue_lo"], .55))
WC = dict(col=mix(P["blue_hi"], P["lilac_hi"], .45), hi=mix(P["blue_hi"], [1, 1, 1], .45), lo=mix(P["blue"], P["lilac"], .35)); RT = dict(col=mix(P["pink"], P["pink_lo"], .55), hi="pink", lo=mix(P["pink_lo"], P["lilac_lo"], .35))
CW, WW, WF, WB, CB, WH, CH = 16.0, 50.0, 2.0, 42.0, 50.0, 27.0, 35.0      # half widths, wing front/back, centre back, wall heights
def side(ang, x, y): return Matrix.Translation((x, y, 0)) @ Matrix.Rotation(ang, 4, "Z")      # a wall frame: build facing the front with the wall face at y = 0, then turn
def wall(m, w, d, z0, z1, at, rows, K):
    """a plain block with extra levels, so the painted gradient and corner shading stay soft"""
    bm = bmesh.new(); R = []; X = [-w / 2 + w * i / max(1, round(w / 9)) for i in range(max(1, round(w / 9)) + 1)]; Y = [-d / 2, 0, d / 2]; o = [(x, -d / 2) for x in X] + [(w / 2, 0), (w / 2, d / 2)] + [(x, d / 2) for x in X[::-1][1:]] + [(-w / 2, 0)]
    for z in [z0] + rows + [z1]: R.append([bm.verts.new((x, y, z)) for x, y in o])
    for a, b in zip(R, R[1:]): [bm.faces.new([a[i], a[(i + 1) % len(o)], b[(i + 1) % len(o)], b[i]]) for i in range(len(o))]
    f = bm.faces.new(R[-1]); bmesh.ops.triangulate(bm, faces=[f]); m.add(bm, M=mat(at), **K)
def scallops(m, x0, x1, z, r=1.36, y=0.0, drop=1.0):
    """the pink and white scalloped trim, hanging from a pink rail"""
    n = max(1, round((x1 - x0) / (2 * r))); w = (x1 - x0) / n
    for i in range(n):
        K = PK if i % 2 else CR; x = x0 + w * (i + .5); a = [(w * .5 * math.cos(t), r * 1.15 * drop * math.sin(t)) for t in np.linspace(PI, 2 * PI, 6)]; bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); C = (0, 0); F = [bm.verts.new((p * .84, -.42, q * .86)) for p, q in a]; B = [bm.verts.new((p * (1.0 if i % 2 else .97), .1, q)) for p, q in a]
        bm.faces.new(F)
        for j in range(5): f = bm.faces.new([B[j], B[j + 1], F[j + 1], F[j]]); f[T] = 1
        m.add(bm, M=mat((x, y, z)), **K)
    m.box((x1 - x0, .85, .62), ((x0 + x1) / 2, y - .12, z - .12), bevel=.14, **PK)
def tiles(m, w, z0, z1, run, rows=3, tw=3.0, trap=0.0):
    """a sloping roof side made of round tiles; foot of the slope at y = 0, rising to z1 at y = run; trap: how much each side gets shorter at the top"""
    ln = math.hypot(z1 - z0, run); ang = math.atan2(z1 - z0, run); sl = ln / rows
    for r in range(rows):
        half = w / 2 - trap * r / rows; n = max(2, round(2 * half / tw)); tx = 2 * half / n
        for i in range(n):
            x = -half + tx * (i + .5); t = m.rng.uniform(-.05, .05); q0 = .5 - .55 / tx; o = [(-.5, 1.18), (-.5, .22), (-q0, 0), (q0, 0), (.5, .22), (.5, 1.18)]; bm = bmesh.new(); T = bm.faces.layers.int.new("edge")
            F = [bm.verts.new((p * tx * .97, q * sl, .46 - .36 * q / 1.18)) for p, q in o]; B = [bm.verts.new((p * tx * .97, q * sl - .02, -.05)) for p, q in o]; bm.faces.new(F); [bm.faces.new([B[j], B[j + 1], F[j + 1], F[j]]) for j in range(1, 4)];
            K = {**RT, "col": np.clip(RT["col"] * (1 + t), 0, 1)}; m.add(bm, M=Matrix.Translation((x, 0, z0)) @ Matrix.Rotation(ang, 4, "X") @ Matrix.Translation((0, sl * r, 0)), **K)
def flowerbox(m, x, y, z, w):
    m.box((w, 1.3, 1.0), (x, y - .62, z), bevel=.16, taper=1.08, **PK); n = 3
    for i in range(n): p = x - w / 2 + w * (i + .5) / n; m.ball((1.02, .66, .74), (p, y - .66, z + 1.15), sub=1, col="leaf", hi="leaf_hi", lo="leaf_lo")
    for i in range(n + 1): p = x - w * .42 + w * .84 * i / n; q = ("petal_white", "pink_hi", "petal_yellow", "petal_violet")[(i + int(abs(x))) % 4]; m.ball(.36, (p, y - 1.10 - .12 * (i % 2), z + 1.38 + .28 * (i % 2)), sub=1, col=q, hi=q, lo=c(q) * .9)
def awning(m, x, y, z, w, out=3.0, h=2.0, n=7):
    """striped cloth roof over a shop window: z = top"""
    s = w / n
    for i in range(n):
        K = PK if i % 2 == 0 else CR; a = x - w / 2 + s * i; g = .0; bm = bmesh.new(); L = [[bm.verts.new((px, y + py, z + pz)) for px in (a + g, a + s - g)] for py, pz in ((.05, 0), (-out * .55, -h * .42), (-out, -h))]
        for A, B in zip(L, L[1:]): bm.faces.new([A[0], B[0], B[1], A[1]])
        v = [bm.verts.new((a + s * .5 + s * .5 * math.cos(t), y - out - .02, z - h + s * .62 * math.sin(t))) for t in np.linspace(PI, 2 * PI, 6)]; bm.faces.new([L[2][0]] + v[1:-1] + [L[2][1]]); U = [[bm.verts.new((p.co.x, p.co.y + (.05 if j else 0), p.co.z - .3)) for p in l] for j, l in enumerate(L)]
        for A, B in zip(U, U[1:]): bm.faces.new([A[0], A[1], B[1], B[0]])
        for e, k in ((0, 0), (n - 1, 1)):
            if i == e: q = [L[0][k], L[1][k], L[2][k], U[2][k], U[1][k], U[0][k]]; w0 = bm.verts.new((L[0][k].co.x, y + .05, z - h - .1)); bm.faces.new(([L[0][k], w0, L[2][k], L[1][k]])[::1 if k else 1])
        bm.normal_update(); m.add(bm, **K)
    m.box((w + .3, .5, .5), (x, y - .1, z - .12), bevel=.12, **PK); m.tube([(x - w / 2, y - out + .12, z - h - .05), (x + w / 2, y - out + .12, z - h - .05)], .14, 5, **PK)
def glass(m, outline, y, col="FFE9AE", hi="FFF5CF", lo="FFD28C"):
    m.on("Glow", material="Neon", ao=False); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((a, y, b)) for a, b in outline]); bm.normal_update()
    if f.normal.y > 0: f.normal_flip()
    bmesh.ops.triangulate(bm, faces=[f]); m.add(bm, col, hi=hi, lo=lo); m.on("Main")
def shopwindow(m, x, y, z, w, h):
    o = lambda a, b: [(x - a, z + b), (x - a, z + h - b), (x + a, z + h - b), (x + a, z + b)]; strip(m, o(w / 2, 0), o(w / 2 - .6, .6), .6, (0, y, 0), bevel=.14, closed=True, **CR); glass(m, o(w / 2 - .55, .55), y - .1)
    for q in (-1, 1): m.box((.26, .3, h - 1), (x + q * w / 6, y - .14, z + .5), bevel=0, **CR)
    m.box((w + 1.0, 1.0, .5), (x, y - .4, z - .35), bevel=.14, **PK)
def walllamp(m, x, y, z, s=.72):
    m.box((.9, .3, 1.7), (x, y - .12, z), bevel=.1, **IRON); m.tube([(x, y - .1, z + 1.3), (x, y - .9, z + 1.75), (x, y - 1.35, z + 1.45), (x, y - 1.35, z + .9)], .12, 5, **IRON); lantern(m, (x, y - 1.35, z + .95 - 3.5 * s), s, plain=True)
def cateargable(m, x, z, s):
    """s = +1 / -1: right or left ear on the roofline, leaning out"""
    O = [(-4.9, -1.5), (-4.0, 3.0), (-2.0, 7.0), (.7, 10.2), (1.9, 10.2), (3.4, 7.0), (4.6, 3.0), (5.0, -1.5)]; I = [(-3.4, -1.5), (-2.75, 2.5), (-1.1, 5.7), (1.02, 8.2), (1.45, 8.2), (2.35, 5.7), (3.2, 2.5), (3.5, -1.5)]; f = lambda L: [(x + s * a, z + b) for a, b in L]
    strip(m, f(O), f(I), 3.4, (0, 3.75, 0), bevel=.38, back=True, **PK); q = f(I); q = [(a, b) for a, b in q]; m.on("Face", ao=False); m.slab(q if s < 0 else q[::-1], 2.4, (0, 3.4, 0), FRONT, bevel=0, col="pink_hi", hi="blossom_hi", lo="blossom"); m.on("Trim")
top = lambda x: CH + 5.6 * max(0.0, math.cos(min(1, abs(x) / 11.0) * PI / 2)) ** 1.35      # the roofline over the centre: a soft hump for the paw emblem
SB = dict(w=25.0, z=16.2, h=5.0, rise=1.7, y=-1.55)      # sign board: half circle-ish arch; flat face at y
def petstore():
    m = Model("PetStore", 40)
    # ---- walls ----
    for s in (-1, 1): wall(m, WW - CW + 1, WB - WF, -.8, WH + .5, (s * (CW + WW - 1) / 2, (WF + WB) / 2, 0), [4, 9, 14.5, 17.5, 23], WL)
    wall(m, 2 * CW, CB, -.8, CH, (0, CB / 2, 0), [4, 10, 15, 22.6, 29], WC)
    X = np.linspace(-15.4, 15.4, 23); m.slab([(x, top(x)) for x in X[::-1]] + [(-15.4, 22.7), (15.4, 22.7)], 1.8, (0, 1.72, 0), FRONT, bevel=0, col=mix(WC["col"], WC["hi"], .4), hi=WC["hi"], lo=WC["col"])      # raised front
    # ---- cream base, corner posts, mouldings ----
    m.on("Trim")
    for s in (-1, 1):
        cx = s * (CW + WW) / 2; m.on("Face", ao=False); m.box((WW - CW + .2, WB - WF + .9, 2.2), (cx + s * .25, (WF + WB) / 2, -.8), bevel=.16, col=mix(P["cream"], P["cream_lo"], .5), hi="cream", lo="cream_lo"); m.on("Trim"); m.box((1.9, 1.9, WH + .6), (s * (WW - .55), WF + .45, -.6), bevel=.22, **PK); m.box((1.9, 1.9, WH + .6), (s * (WW - .55), WB - .45, -.6), bevel=0, **PK)
        m.box((2.3, 2.3, 2.3), (s * (WW - .55), WF + .45, -.7), bevel=.2, **CR); m.box((2.3, 2.3, 2.3), (s * (WW - .55), WB - .45, -.7), bevel=0, **CR); m.box((2.6, 2.4, CH + .4), (s * (CW - .9), .35, -.6), bevel=.26, **PK); m.box((3.1, 2.9, 2.6), (s * (CW - .9), .35, -.7), bevel=.22, **CR); m.box((2.2, 2.2, CH + .4), (s * (CW - .7), CB - .4, -.6), bevel=0, **PK)
        m.box((3.1, 2.9, .8), (s * (CW - .9), .35, 14.6), bevel=.2, **CR)
        # wing cornice and roof
        m.box((WW - CW + 1.1, WB - WF + 2.2, .9), (cx + s * .6, (WF + WB) / 2, WH - .1), bevel=.22, **PK); m.box((WW - CW + .7, WB - WF + 1.2, .5), (cx + s * .4, (WF + WB) / 2, WH + .75), bevel=0, **CR); y0, y1 = WF - .4, WB + .4; xo = s * (WW + .4)
        m.box((WW - CW - 2.6, WB - WF - 5.6, 3.5), (cx - s * 1.0, (WF + WB) / 2, WH + 1.1), bevel=.2, col=RT["col"], hi=RT["col"], lo=RT["lo"]); m.box((WW - CW - 1.9, WB - WF - 4.9, .6), (cx - s * 1.25, (WF + WB) / 2, WH + 4.35), bevel=.18, **PK)
        wr = WW + .4 - CW
        with moved(m, side(0, s * (CW + wr / 2), y0)): tiles_(m, wr, s, 2.8)
        with moved(m, side(PI, s * (CW + wr / 2), y1)): tiles_(m, wr, -s, 4.2, 2)
        with moved(m, side(s * PI / 2, xo, (y0 + y1) / 2)): tiles(m, y1 - y0, WH + 1.15, WH + 4.55, 2.9, 3, 3.0, trap=2.9)
        for a, b in (((xo, y0), (xo - s * 2.9, y0 + 2.9)), ((xo, y1), (xo - s * 2.9, y1 - 2.9))): m.tube([(*a, WH + 1.45), (*b, WH + 4.95)], .36, 6, **PK); m.ball(.62, (*b, WH + 5.2), sub=2 if b[1] < 9 else 1, **PK)
        # a glass skylight on the flat roof
        sx, sy, sz = cx - s * 1.2, (WF + WB) / 2, WH + 4.9; m.box((14.6, 22.6, 1.1), (sx, sy, sz), bevel=.2, **CR); m.on("Glow", material="Neon", ao=False); m.box((13, 21, 3.0), (sx, sy, sz + 1.0), bevel=0, taper=.5, col="FFE9AE", hi="FFF5CF", lo="FFD28C"); m.on("Trim")
        for q in (-1, 1):
            for e in (-1, 1): m.tube([(sx + q * 6.5, sy + e * 10.5, sz + 1.1), (sx + q * 3.25, sy + e * 5.25, sz + 4.05)], .3, 5, **PK)
            for e in (-3.5, 3.5): m.tube([(sx + q * 6.5, sy + e, sz + 1.1), (sx + q * 3.25, sy + e, sz + 4.05)], .22, 5, **CR)
        m.box((7.2, 11.2, .5), (sx, sy, sz + 3.85), bevel=.14, **PK)
        # scallops: middle band and under the cornice
        scallops(m, *sorted((s * (CW + .2), s * (WW - 1.5))), 16.6, y=WF); scallops(m, *sorted((s * (CW + .2), s * (WW - 1.5))), WH - .35, y=WF)
        with moved(m, side(s * PI / 2, s * WW, (WF + WB) / 2)): scallops(m, 1.5 - (WB - WF) / 2, (WB - WF) / 2 - 1.5, WH - .35); m.box((WB - WF - 2.8, .8, .7), (0, -.1, 16.4), bevel=.14, **PK)
        with moved(m, side(PI, cx, WB)): m.box((WW - CW - 1.5, .8, .7), (0, -.1, 16.4), bevel=0, **PK); m.box((WW - CW - 1.5, .7, 1.0), (0, -.1, WH - 1.1), bevel=0, **CR)
        # centre block: side cornices above the wings
        m.box((1.0, CB + .6, 1.0), (s * CW, CB / 2 + .2, CH - .6), bevel=.22, **PK); m.box((.7, CB + .2, .5), (s * (CW - .1), CB / 2 + .2, CH - 1.05), bevel=0, **CR)
    m.box((2 * CW + 1, 1.0, 1.0), (0, CB, CH - .6), bevel=.22, **PK); m.box((2 * CW - 1, CB - 2.5, .5), (0, CB / 2 + .8, CH - .25), bevel=0, col=RT["col"], hi=RT["col"], lo=RT["lo"]); m.box((22, CB - 11, 2.6), (0, CB / 2 + 2.2, CH + .2), bevel=.4, taper=.74, **RT); m.box((16.9, (CB - 11) * .77, .5), (0, CB / 2 + 2.2, CH + 2.7), bevel=.15, **PK)
    m.on("Face"); m.box((2 * CW - 3, .8, 2.2), (0, -.1, -.8), bevel=.16, col=mix(P["cream"], P["cream_lo"], .5), hi="cream", lo="cream_lo"); m.box((2 * CW - .8, .9, 2.2), (0, CB, -.8), bevel=.16, **CR); m.on("Trim"); m.box((2 * CW - 4.4, .75, .75), (0, -.1, 22.4), bevel=.16, **PK); m.box((2 * CW - 4.4, .5, .4), (0, -.05, 22.05), bevel=0, **CR); m.box((2 * CW - 3, .75, .75), (0, CB + .1, 16.4), bevel=0, **PK)
    # roofline moulding, ears, emblem
    X = np.linspace(-16.7, 16.7, 19); strip(m, [(x, top(x) + .75) for x in X], [(x, top(x) - .55) for x in X], 2.9, (0, 2.0, 0), bevel=.26, back=True, **PK); strip(m, [(x, top(x) - .5) for x in X[2:-2]], [(x, top(x) - 1.0) for x in X[2:-2]], .7, (0, .15, 0), bevel=.10, **CR)
    for s in (-1, 1): cateargable(m, s * 10.7, 36.0, s)
    ez = 32.6; m.on("Face"); m.cyl(4.75, .7, (0, .1, ez), FRONT, n=20, bevel=0, **CR); m.on("Trim"); A, B = [arcpts(r, 0, 2 * PI, 24)[:-1] for r in (5.25, 4.35)]; strip(m, A, B, 1.15, (0, .1, ez), bevel=.24, closed=True, **PK); pawp(m, 3.45, (0, -.55, ez - .35), h=.42, n=14, **PK)
    m.on("Main")
    # ---- windows ----
    for s in (-1, 1):
        arch_window(m, s * 10.1, 0, 24.6, 4.7, 8.2, d=.6, t=.62, sill=None, n=6); flowerbox(m, s * 10.1, -.05, 23.5, 5.4)
        for x in (22.4, 32.4, 42.4): arch_window(m, s * x, WF, 18.9, 4.5, 6.4, d=.6, t=.6, sill=None, n=6); flowerbox(m, s * x, WF - .05, 17.7, 5.2)
        for x in (27.4, 37.4): pawp(m, 1.05, (s * x, WF, 21.6), h=.12, n=9, col="blue_hi", hi="white", lo="blue_hi")
        # shop window under a striped awning at the outer end
        shopwindow(m, s * 42.6, WF, 3.6, 9.0, 6.6); awning(m, s * 42.6, WF, 13.0, 10.8)
        with moved(m, side(s * PI / 2, s * WW, (WF + WB) / 2)):
            for x in (-13.2, -4.4, 4.4, 13.2): arch_window(m, x, 0, 18.4, 4.2, 6.2, d=.5, t=.55, lite=True); arch_window(m, x, 0, 4.4, 4.6, 7.4, d=.5, t=.55, lite=True)
        with moved(m, side(PI, s * 33, WB)):
            for x in (-6.5, 6.5): arch_window(m, x, 0, 18.4, 4.2, 6.2, d=.5, t=.55, lite=True)
    with moved(m, side(PI, 0, CB)):
        for x in (-8.5, 0, 8.5): arch_window(m, x, 0, 23.4, 4.4, 7.4, d=.5, t=.55, lite=True)
        strip(m, *[[(a, b) for a, b in archline(w, 0, 6.0, 8)] for w in (8.4, 6.6)], .8, (0, .1, 0), bevel=.16, **CR); m.slab(archline(6.7, 0, 6.0, 8), .4, (0, .1, 0), FRONT, bevel=0, col="lilac", hi="lilac_hi", lo="lilac_lo"); m.box((.16, .12, 9.0), (0, -.34, 0), bevel=0, col="lilac_lo"); [m.ball(.24, (x, -.42, 4), sub=1, col="gold", hi="gold_hi", lo="gold_lo") for x in (-.7, .7)]
    # ---- the closed double door ----
    zf = .55; W, zs = 11.0, 6.1; n = 9
    for i in range(n): a, b = PI * i / n + .008, PI * (i + 1) / n - .008; k = i == n // 2; block(m, arcpts(7.35 + (.5 if k else 0), a, b, 2, 0, zs + zf) + arcpts(5.45, b, a, 2, 0, zs + zf), 1.5 + (.35 if k else 0), (0, .2, 0), FRONT, bevel=.17, **(PK if k else CR))
    pawp(m, .62, (0, -1.63, zs + zf + 6.55), h=.16, n=9, **CR)
    for s in (-1, 1): m.box((1.9, 1.5, zs + zf + .1), (s * 6.4, -.55, 0), bevel=.17, **CR); m.box((2.4, 1.95, 1.7), (s * 6.4, -.6, 0), bevel=.18, **PK)
    DR = dict(col=mix(P["pink_lo"], P["pink"], .25), hi="pink", lo=mix(P["pink_lo"], P["lilac_lo"], .3))
    for s in (-1, 1):
        leaf = [(s * a, b + zf) for a, b in [(.07, 0), (W / 2, 0)] + arcpts(W / 2, 0, PI / 2 - .013, 6, 0, zs)]; leaf = leaf if s > 0 else leaf[::-1]; m.slab(leaf, .5, (0, .15, 0), FRONT, bevel=.10, **DR)
        P0 = [(s * a, b + zf) for a, b in [(.85, 4.6), (4.45, 4.6)] + arcpts(4.45, .0, 1.38, 5, 0, zs)]; cx = sum(a for a, b in P0) / len(P0); cz = sum(b for a, b in P0) / len(P0); P1 = [(cx + (a - cx) * .80, cz + (b - cz) * .84) for a, b in P0]; strip(m, P0, P1, .28, (0, -.33, 0), bevel=.08, closed=True, **CR); glass(m, P1, -.42); m.box((.2, .2, 4.6), (s * 2.55, -.44, zf + 5.0), bevel=0, **CR); m.box((3.4, .2, .2), (s * 2.55, -.44, zf + 6.55), bevel=0, **CR)
        m.box((3.5, .26, 2.9), (s * 2.7, -.40, zf + .75), bevel=.10, col="pink", hi="pink_hi", lo="pink_lo"); m.cyl(.62, .22, (s * 1.0, -.34, zf + 4.05), FRONT, n=10, bevel=.06, col="gold_lo", hi="gold", lo="gold_lo"); pawp(m, .52, (s * 1.0, -.54, zf + 4.05), h=.18, n=9, col="gold", hi="gold_hi", lo="gold")
        walllamp(m, s * 10.6, 0, 10.6)
    for r, z, h in ((10.4, -.4, .68), (8.9, 0, .55)): m.slab([(r, -.2), (-r, -.2)] + arcpts(r, PI, 2 * PI, 14, 0, -.2, r * .62)[1:-1], h, (0, .3, 0), bevel=.14, **CR)
    # ---- sign board ----
    w, z, h, rise, y = [SB[k] for k in ("w", "z", "h", "rise", "y")]; X = np.linspace(-w / 2, w / 2, 13); f = lambda x: rise * (1 - (2 * x / w) ** 2); TP = [(x, z + h + f(x) - rise) for x in X]; BT = [(x, z + f(x) - rise) for x in X]
    outer = TP[::-1] + BT; m.on("Face"); m.slab(outer, 1.45, (0, y + 1.5, 0), FRONT, bevel=0, col=mix(P["pink"], P["pink_lo"], .55), hi="pink", lo="pink_lo"); m.on("Main"); inn = lambda L, dz: [(x * (1 - .5 / (w / 2)), b + dz) for x, b in L]
    loop = TP + BT[::-1]; loopi = inn(TP, -.55) + inn(BT, .55)[::-1]; strip(m, loop, loopi, .45, (0, y + .1, 0), bevel=.14, closed=True, col="pink_hi", hi="blossom_hi", lo="pink"); [m.ball(.42, (s * (w / 2 - .1), y - .1, q), sub=1, **CR) for s in (-1, 1) for q in (TP[0][1], BT[0][1])]
    return cull(m)
def tiles_(m, wr, s, tw, rows=3):
    """front/back wing roof side: only the outer end gets shorter (the inner end runs into the centre block)"""
    z0, z1, run = WH + 1.15, WH + 4.55, 2.9; ln = math.hypot(z1 - z0, run); sl = ln / rows
    for r in range(rows):
        cut = 2.9 * r / rows
        with moved(m, Matrix.Translation((-s * cut / 2, run * r / rows, (z1 - z0) * r / rows))): tiles(m, wr - cut, z0, z0 + (z1 - z0) / rows, run / rows, 1, tw)
if __name__ == "__main__": main("store", dict(PetStore=petstore), cols=2, px=950, views=eval(os.environ.get("VIEWS", "((-20, 12),)")))
