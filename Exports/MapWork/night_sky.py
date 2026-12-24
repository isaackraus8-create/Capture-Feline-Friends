# The starry night sky (2026-12-22): six seamless 1024 px faces, painted in directions (no seams), for Lighting.NightSky.
# Faces as Roblox shows them: Bk = +Z, Ft = -Z, Lf = +X, Rt = -X (upright, seen from inside); Up: right = -Z, down = -X.
# The moon sits where the engine's light comes from at night (Config.DayNight.MoonClock / MoonLatitude): pass its direction as x,y,z.
# blender -b --factory-startup -P night_sky.py -- x,y,z [size] [Bk,Ft,...]
import bpy, numpy as np, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[sys.argv.index("--") + 1:]
MOON = np.array([float(x) for x in A[0].split(",")]); MOON /= np.linalg.norm(MOON); N = int(A[1]) if len(A) > 1 else 1024
rng = np.random.default_rng(7); G = rng.random((64, 64, 64)).astype(np.float32)
def noise(p):
    i = np.floor(p).astype(int); f = (p - i).astype(np.float32); f = f * f * (3 - 2 * f); o = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): o = o + G[(i[..., 0] + a) & 63, (i[..., 1] + b) & 63, (i[..., 2] + c) & 63] * np.abs(1 - a - f[..., 0]) * np.abs(1 - b - f[..., 1]) * np.abs(1 - c - f[..., 2])
    return o
def fbm(p, n=5):
    o = 0; a = .5
    for k in range(n): o = o + a * noise(p + k * 17.3); p = p * 2.03; a *= .5
    return o
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
H = lambda s: np.array([int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)
def ramp(t, stops): return np.stack([np.interp(t, [s[0] for s in stops], [H(s[1])[k] for s in stops]) for k in range(3)], -1).astype(np.float32)
AX = np.array([.62, .42, -.66]); AX /= np.linalg.norm(AX)                                      # the milky way runs around this axis, across the valley
u, v = np.meshgrid((np.arange(N) + .5) / N * 2 - 1, 1 - (np.arange(N) + .5) / N * 2); one = np.ones_like(u)
FACES = dict(Bk=(-u, v, one), Ft=(u, v, -one), Lf=(one, v, u), Rt=(-one, v, -u), Up=(v, one, -u), Dn=(v, -one, u))
def norm(p): return p / np.linalg.norm(p, axis=-1, keepdims=True)
# stars: directions, sizes, colours
def rand_dirs(n): return norm(rng.normal(size=(n, 3)))
S = rand_dirs(17000); S = S[S[:, 1] > -.12]; keep = rng.random(len(S)) < .35 + .65 * np.exp(-((S @ AX) / .22) ** 2); S = S[keep]
size = rng.pareto(2.6, len(S)) * .5 + .55; size = np.minimum(size, 3.2); big = rand_dirs(150); big = big[big[:, 1] > .08]
COL = np.array([H(c) for c in ("FFFFFF", "D8E6FF", "BFD4FF", "FFE9C4", "FFC9E6", "C9FFF4")]); sc = COL[rng.integers(0, 6, len(S))]; bc = COL[rng.integers(0, 6, len(big))]
MR = np.cross(MOON, (0, 1, 0)); MR /= np.linalg.norm(MR); MU = np.cross(MR, MOON); R0 = .098                                # right and up on the moon, its radius
def cat_lines():
    """a small constellation in the shape of a cat's head"""
    c = norm(np.array([.55, .62, .75])); r = np.cross(c, (0, 1, 0)); r /= np.linalg.norm(r); up = np.cross(r, c); P = [(-1, -.1), (-.95, 1.1), (-.4, .62), (.4, .62), (.95, 1.1), (1, -.1), (.55, -.8), (-.55, -.8)]
    return [norm(c + (r * x + up * y) * .15) for x, y in P], [norm(c + (r * x + up * y) * .15) for x, y in ((-.38, 0), (.38, 0))]
CP, CE = cat_lines(); px = 2 / N
for name, f in [k for k in FACES.items() if len(A) < 3 or k[0] in A[2]]:
    d = norm(np.stack(f, -1).astype(np.float32)); y = d[..., 1]; el = np.degrees(np.arcsin(np.clip(y, -1, 1)))
    c = ramp(el, [(-90, "2A2458"), (-12, "4A3580"), (-2, "9A5FAE"), (5, "B06CB8"), (13, "7A55B4"), (28, "4246A0"), (50, "28307F"), (90, "1B2166")])
    w = fbm(d * 2.2 + 5); q = d + .35 * np.stack([w, fbm(d * 2.2 + 31), fbm(d * 2.2 + 57)], -1); b = np.exp(-(((d @ AX) + (w - .5) * .35) / .2) ** 2) * sm(-2, 16, el)
    n1, n2, n3 = fbm(q * 3.1 + 11, 6), fbm(q * 2.4 + 71, 5), fbm(q * 5 + 40, 5)
    cloud = b * sm(.36, .72, n1); c = c + cloud[..., None] * (H("E46FD0") * sm(.38, .62, n2)[..., None] + H("4FA8FF") * (1 - sm(.38, .62, n2))[..., None]) * .92
    core = np.exp(-(((d @ AX) + (w - .5) * .3) / .075) ** 2) * sm(.4, .75, n1) * sm(4, 20, el); c = c + core[..., None] * H("FFD9F2") * .45
    dust = b * sm(.52, .72, n3) * .5; c = c * (1 - dust[..., None] * .55); far = (1 - b) * sm(.5, .8, fbm(d * 2.6 + 90)) * sm(6, 30, el); c = c + far[..., None] * H("2FA7B8") * .30
    vis = sm(-3, 9, el)
    # the stars: only pixels near each one are touched
    M = np.array([[f[k][0, 0], 0, 0] for k in range(3)]); L = np.zeros((N, N, 3), np.float32)
    def pix(s):
        """direction -> pixel on this face, or None"""
        t = dict(Bk=(s[2], -s[0], s[1]), Ft=(-s[2], s[0], s[1]), Lf=(s[0], s[2], s[1]), Rt=(-s[0], -s[2], s[1]), Up=(s[1], -s[2], s[0]), Dn=(-s[1], s[2], s[0]))[name]
        if t[0] <= .3: return None
        return (t[1] / t[0] + 1) / 2 * N - .5, (1 - t[2] / t[0]) / 2 * N - .5
    def put(s, r, col, a, glint=0):
        q_ = pix(s)
        if q_ is None: return
        k = int(r * 5 + glint * 1.2 + 2); x0, y0 = int(round(q_[0])), int(round(q_[1])); xa, xb, ya, yb = max(0, x0 - k), min(N, x0 + k + 1), max(0, y0 - k), min(N, y0 + k + 1)
        if xa >= xb or ya >= yb: return
        X, Y = np.meshgrid(np.arange(xa, xb) - q_[0], np.arange(ya, yb) - q_[1]); D = X * X + Y * Y; g = np.exp(-D / (r * r * .55)) + .16 * np.exp(-D / (r * r * 6))
        if glint: g = g + .8 * (np.exp(-np.abs(X) / (glint * .28) - (Y / (r * .38)) ** 2) + np.exp(-np.abs(Y) / (glint * .28) - (X / (r * .38)) ** 2)) + .16 * np.exp(-D / (glint * glint * .22))
        L[ya:yb, xa:xb] += (g * a)[..., None] * col
    K = N / 1024
    for s, z, k in zip(S, size, sc): put(s, max(.75, z * .8 * K), k, min(1, .35 + z * .4))
    for s, k in zip(big, bc): put(s, 2.0 * K, k, 1, rng.uniform(12, 26) * K)
    for s in CP: put(s, 2.4 * K, H("FFE9C4"), 1.1, 16 * K)
    for s in CE: put(s, 2.0 * K, H("FFC9E6"), 1, 10 * K)
    for a, e in zip(CP, CP[1:] + CP[:1]):
        for t in np.linspace(.07, .93, 60): put(norm(a * (1 - t) + e * t), 1.0 * K, H("BFD4FF"), .16)
    ang = np.arccos(np.clip(d @ MOON, -1, 1)); mx, my = (d @ MR) / R0, (d @ MU) / R0; edge = sm(R0 + px * .7, R0 - px * .7, ang)
    c = c * (1 - edge[..., None]) + L * (vis * (1 - edge) * sm(R0, R0 * 1.8, ang))[..., None]
    c = c + (np.exp(-np.maximum(ang - R0, 0) / .05) * .30 * (1 - edge))[..., None] * H("FFE3C8") + (np.exp(-np.maximum(ang - R0, 0) / .28) * .30 * (1 - edge))[..., None] * H("C9A2FF")
    rr = np.sqrt(mx * mx + my * my); m = ramp(np.clip(my * .45 - mx * .3 + .5 + (fbm(d * 40, 4) - .5) * .35, 0, 1), [(0, "FFE6EE"), (.35, "FFF6E4"), (1, "FFFFFF")])
    def spot(x, y_, a, b_, k=1): return sm(1.06, .9, np.sqrt(((mx - x) / a) ** 2 + ((my - y_) / b_) ** 2)) * k
    paw = np.maximum.reduce([spot(0, -.22, .36, .29), spot(-.44, .12, .13, .18), spot(-.17, .38, .135, .19), spot(.17, .38, .135, .19), spot(.44, .12, .13, .18)]); cr = np.maximum.reduce([spot(.62, -.45, .13, .12), spot(-.68, -.38, .10, .10), spot(-.55, .62, .09, .08), spot(.70, .48, .10, .09)])
    m = m * (1 - .20 * paw[..., None] * (1 - H("E9A6C9"))[None, None] * 2.2) * (1 - .10 * cr[..., None]); m = m * (1 - .14 * sm(.75, 1, rr))[..., None]; c = c + edge[..., None] * m
    c = c + (rng.random((N, N, 1)) - .5) / 200; c = np.clip(c, 0, 1); c = c * (1 - .0) 
    a = np.dstack([c, one]).astype(np.float32)[::-1]; i = bpy.data.images.new(name, N, N); i.pixels.foreach_set(a.ravel()); i.filepath_raw = os.path.join(HERE, "out", "ui", "night_" + name + ".png"); i.file_format = "PNG"; i.save(); print("SKY", name, flush=True)
def prev():
    T = {n: np.array(bpy.data.images[n].pixels[:], np.float32).reshape(N, N, 4)[::4, ::4] for n in FACES}; Z = np.zeros_like(T["Bk"]); a = np.concatenate([np.concatenate([T["Dn"], T["Up"], Z, Z], 1), np.concatenate([T["Lf"], T["Bk"], T["Rt"], T["Ft"]], 1)], 0).astype(np.float32); i = bpy.data.images.new("p", a.shape[1], a.shape[0]); i.pixels.foreach_set(a.ravel()); i.filepath_raw = os.path.join(HERE, "renders", "night_sky.png"); i.file_format = "PNG"; i.save()
if len(A) < 3: prev()
