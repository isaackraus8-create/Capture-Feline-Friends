# Wallpaper and floor pictures of the houses, 512 px, tileable. out/pat_<Name>.png  (python patterns.py)
# Masks: white with alpha, tinted in the game. Shades: white light and violet shadow over any colour.
import numpy as np, zlib, struct, sys
N, SS = 512, 2; M = N * SS; PI = np.pi
v, u = np.mgrid[0:M, 0:M] / M + .5 / M       # u right, v down, 0..1
rng = np.random.default_rng(5); clip = np.clip
def aa(d, w=1.5 / M): return clip(.5 - d / (2 * w), 0, 1)          # d < 0 inside
def loc(cx, cy, s, r=0):                                    # wrapped coordinates round a place, y up
    x = (u - cx + .5) % 1 - .5; y = -((v - cy + .5) % 1 - .5); c, k = np.cos(r), np.sin(r); return (x * c + y * k) / s, (-x * k + y * c) / s
def ell(x, y, a, b): return (np.hypot(x / a, y / b) - 1) * min(a, b)
def poly(x, y, P):
    P = np.asarray(P, float); d = np.full(x.shape, 9e9); s = np.zeros(x.shape, bool)
    for (ax, ay), (bx, by) in zip(P, np.roll(P, -1, 0)):
        ex, ey = bx - ax, by - ay; wx, wy = x - ax, y - ay; t = clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0, 1); d = np.minimum(d, (wx - ex * t) ** 2 + (wy - ey * t) ** 2)
        s ^= ((ay > y) != (by > y)) & (x < (bx - ax) * (y - ay) / ((by - ay) or 1e-9) + ax)
    d = np.sqrt(d); return np.where(s, -d, d)
def heart(x, y): t = np.linspace(0, 2 * PI, 40)[:-1]; return poly(x, y, np.c_[16 * np.sin(t) ** 3, 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)] / 16)
def star(x, y): a = PI / 2 + np.arange(10) * PI / 5; r = np.where(np.arange(10) % 2, .52, 1); return poly(x, y, np.c_[r * np.cos(a), r * np.sin(a)]) - .1
def fish(x, y): return np.minimum(ell(x + .2, y, .85, .5), poly(x, y, [(.45, 0), (1.05, .48), (.92, 0), (1.05, -.48)]) - .07)
def flower(x, y): a = [2 * PI * i / 5 + PI / 2 for i in range(5)]; d = np.min([ell(x - .55 * np.cos(t), y - .55 * np.sin(t), .42, .42) for t in a], 0); return np.maximum(d, -ell(x, y, .24, .24))
def cloud(x, y): return np.maximum(np.min([ell(x - a, y - b, r, r) for a, b, r in ((-.6, -.05, .38), (-.1, .18, .5), (.45, .02, .42), (.8, -.12, .26))], 0), -.36 - y) - .04
def spots(f, s, tilt=.15): d = np.full(u.shape, 9e9); [d.__setitem__(slice(None), np.minimum(d, f(*loc(cx, cy, s, r)) * s)) for cx, cy, r in ((.25, .25, tilt), (.75, .75, -tilt))]; return aa(d)
def noise(f0, seed, oct=3):                                  # periodic value noise, 0..1
    r = np.random.default_rng(seed); o = 0; a = 1; w = 0
    for k in range(oct):
        n = f0 * 2 ** k; g = r.random((n, n)); X, Y = u * n, v * n; i, j = X.astype(int) % n, Y.astype(int) % n; fx, fy = X % 1, Y % 1; fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
        o = o + a * ((g[j, i] * (1 - fx) + g[j, (i + 1) % n] * fx) * (1 - fy) + (g[(j + 1) % n, i] * (1 - fx) + g[(j + 1) % n, (i + 1) % n] * fx) * fy); w += a; a *= .5
    return o / w
VIO = np.array([92, 58, 120.])
def shade(light, dark):        # light and dark: alphas; -> RGBA
    a = clip(np.maximum(light, dark), 0, 1); w = (light > dark)[..., None]; return np.dstack([np.where(w, 255., VIO), a * 255])
def blocks(px, py, w, h, var, seam=.012, grain=None):   # px, py: place inside a block, w, h its size; var -1..1 its tone
    e = np.minimum(np.minimum(px, w - px), np.minimum(py, h - py)); dark = .42 * clip(1 - e / seam, 0, 1) ** .7 + clip(-var, 0, 1) * .14; hl = .3 * clip(1 - np.abs(np.minimum(px, py) - seam * 1.7) / seam, 0, 1) + clip(var, 0, 1) * .16
    if grain is not None: dark = dark + grain * .09
    return shade(hl, dark)
def planks(U, V, nb=4, seed=2):
    r = np.random.default_rng(seed); b = (V * nb).astype(int) % nb; off = np.array([0, .5, .22, .72])[b % 4]; X = (U + off) % 1; k = (X > .5).astype(int) if nb < 9 else 0; tone = r.uniform(-1, 1, (nb, 2))[b, k]; L = .5; px = X % L; py = V % (1 / nb)
    g = (np.sin((py * nb * 2.2 + .25 * np.sin(2 * PI * (U * 2 + b * .37)) + b * .3) * 2 * PI) > .93).astype(float) * (np.sin(2 * PI * (U * 3 + b * .41)) > -.2); return blocks(px, py, L, 1 / nb, tone, .009, g)
def herring():
    L = 4; n = 2 * L; X, Y = u * n, v * n; i, j = X.astype(int), Y.astype(int); m = (i - j) % n; hor = m < L; k = np.where(hor, m, n - 1 - m); lx = np.where(hor, k + X % 1, X % 1); ly = np.where(hor, Y % 1, k + Y % 1)
    idx = np.where(hor, ((i - k) % n) * 13 + j * 7, i * 5 + ((j - k) % n) * 11 + 3); tone = np.random.default_rng(8).uniform(-1, 1, 400)[idx % 400]; return blocks(lx, ly, np.where(hor, L, 1.), np.where(hor, 1., L), tone, .07)
def brick(): r = np.random.default_rng(4); b = (v * 4).astype(int); X = (u + .25 * (b % 2)) % 1; k = (X * 2).astype(int); return blocks(X % .5, v % .25, .5, .25, r.uniform(-1, 1, (4, 2))[b, k], .016)
def tiles2(): r = np.random.default_rng(6); a, b = (u * 2).astype(int), (v * 2).astype(int); return blocks(u % .5, v % .5, .5, .5, r.uniform(-.35, .35, (2, 2))[b, a], .012)
def scales():
    R = .25; best = np.full(u.shape, -1.); D = np.zeros(u.shape)
    for row in range(-1, 9):          # lower rows lie over the ones above
        cy = row * .125; cx0 = .125 * (row % 2); x = (u - cx0 + .125) % .25 - .125; d = np.hypot(x, v - cy); ins_ = (d < .1251 * 1.0) & (v >= cy); D = np.where(ins_, d / .125, D)
    return shade(.28 * clip(1 - abs(D - .78) / .1, 0, 1), .45 * clip((D - .86) / .12, 0, 1) + .1 * (1 - D) * (D > 0))
def marble(): n = noise(2, 11, 2); m = noise(2, 15, 2); w = np.abs(np.sin(PI * 2 * (u + v) + 3.2 * (n - .5))); w2 = np.abs(np.sin(PI * 2 * (u - v) + 3.4 * (m - .5) + 1)); return shade(.3 * clip(m * 1.8 - .9, 0, 1), .13 * (1 - w) ** 3 + .07 * (1 - w2) ** 4 + .07 * clip(1 - w / .05, 0, 1))  # wide soft bands, one faint vein (thin dark ones looked like cracks)
def carpet(): n = noise(64, 21, 2); m = noise(5, 22, 2); return shade(.32 * clip((n - .55) * 3, 0, 1), .24 * clip((.45 - n) * 3, 0, 1) + .05 * m)
def grass():
    L = np.zeros(u.shape); Dk = np.zeros(u.shape)
    for i in range(70): cx, cy = rng.random(2); x, y = loc(cx, cy, .03, rng.uniform(-.5, .5)); d = np.maximum(np.abs(x) - .22 * (1 - y), np.abs(y) - 1); a = aa(d * .03); (L if i % 2 else Dk)[:] = np.maximum(L if i % 2 else Dk, a * (.3 if i % 2 else .2))
    o = shade(L, Dk)
    for cx, cy in ((.2, .3), (.7, .16), (.55, .72), (.1, .85)):
        x, y = loc(cx, cy, .034, cx * 9); f = aa(np.min([ell(x - .6 * np.cos(t), y - .6 * np.sin(t), .36, .36) for t in np.arange(5) * 2 * PI / 5], 0) * .034)[..., None]; o = o * (1 - f) + f * np.array([255, 255, 255, 250.]); c = aa(ell(x, y, .34, .34) * .034)[..., None]; o = o * (1 - c) + c * np.array([255, 214, 104, 255.])
    return o
mask = lambda a: np.dstack([np.full((M, M, 3), 255.), a * 255])
P = dict(Stripes=lambda: mask(aa(np.abs((u % .5) - .25) - .125)), Hearts=lambda: mask(spots(heart, .1)), Fish=lambda: mask(spots(fish, .15, .3)), Stars=lambda: mask(np.maximum(spots(star, .095), .8 * aa(np.minimum(ell(*loc(.75, .25, .02), 1, 1), ell(*loc(.25, .75, .02), 1, 1)) * .02))), Flowers=lambda: mask(np.maximum(spots(flower, .12), .8 * aa(np.minimum(ell(*loc(.75, .25, .025), 1, 1), ell(*loc(.25, .75, .025), 1, 1)) * .025))),
    Clouds=lambda: mask(spots(cloud, .16, 0)), Waves=lambda: mask(clip(aa(np.abs((v * 4 + .16 * np.cos(2 * PI * u * 4)) % 1 - .5) / 4 - .03), 0, 1)), Gingham=lambda: mask(.5 * aa(np.abs((u % .5) - .25) - .125) + .5 * aa(np.abs((v % .5) - .25) - .125)), Check=lambda: mask(((u > .5) ^ (v > .5)).astype(float)),
    Planks=lambda: planks(u, v), Boards=lambda: planks(v, u), Herring=herring, Brick=brick, Tiles=tiles2, Scales=scales, Marble=marble, Carpet=carpet, Grass=grass)
def save(fn, a):
    h, w, c = a.shape; raw = b"".join(b"\0" + a[y].tobytes() for y in range(h)); ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(fn, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6 if c == 4 else 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 6)) + ch(b"IEND", b""))
sheet = []
for k, f in P.items():
    a = f().astype(float); al = a[..., 3:]; rgb = a[..., :3] * al; s = lambda q: q.reshape(N, SS, N, SS, -1).mean((1, 3)); A = s(al); C = np.where(A > 1e-3, s(rgb) / np.maximum(A, 1e-3), a[..., :3].reshape(N, SS, N, SS, 3).mean((1, 3))); im = np.dstack([C, A]).round().clip(0, 255).astype(np.uint8); save(f"out/pat_{k}.png", im)
    base = np.array([222, 178, 132.] if k in ("Planks", "Herring", "Boards") else [152, 224, 122.] if k == "Grass" else [246, 176, 196.]); t = im[::3, ::3].astype(float); t = np.tile(t, (2, 2, 1))[:320, :320]; sheet.append((base * (1 - t[..., 3:] / 255) + t[..., :3] * t[..., 3:] / 255).astype(np.uint8))
save("renders/home_patterns.png", np.vstack([np.hstack(sheet[i:i + 6]) for i in range(0, 18, 6)])); print("ok", len(sheet))
