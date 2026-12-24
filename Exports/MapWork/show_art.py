# White sprites for the big shows (ShowKit tints them, 2026-12-23): python show_art.py -> out/sh_<name>.png, renders/show_art.png
import numpy as np, math, os, sys, zlib, struct
HERE = os.path.dirname(os.path.abspath(__file__)); PI = math.pi; rg = np.random.default_rng(7)
def grid(n): a = (np.arange(n) + .5) / n * 2 - 1; X, Y = np.meshgrid(a, -a); return X, Y
def down(A, k): n = A.shape[0] // k; return A[:n * k, :n * k].reshape(n, k, n, k).mean((1, 3))
def png(p, A):
    h, w = A.shape; I = np.full((h, w, 4), 255, np.uint8); I[..., 3] = np.clip(A * 255, 0, 255); raw = b"".join(b"\0" + I[y].tobytes() for y in range(h)); ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(p, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b""))
def seg(X, Y, a, b, w0, w1):                                        # a tapering stroke, 1 inside
    a, b = np.array(a), np.array(b); d = b - a; L = d @ d + 1e-9; t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1]) / L, 0, 1); return np.hypot(X - a[0] - t * d[0], Y - a[1] - t * d[1]) < w0 + (w1 - w0) * t
S = {}; X, Y = grid(2048); R = np.hypot(X, Y); T = np.arctan2(Y, X)
A = np.zeros_like(R)                                                # speed lines: wedges from outside that end before the middle
for i in range(110):
    a = rg.uniform(-PI, PI); w = rg.uniform(.004, .022); r0 = rg.uniform(.38, .72); d = np.abs((T - a + PI) % (2 * PI) - PI); A = np.maximum(A, (d < w * np.clip((R - r0) / .7, 0, 1)) * rg.uniform(.6, 1))
S["speed"] = down(A, 2)
k = 26; ph = (T / (2 * PI) * k) % 1; idx = np.floor(T / (2 * PI) * k).astype(int) % k; ln = rg.uniform(.55, .98, k)[idx]; tri = 1 - np.abs(ph * 2 - 1); S["impact"] = down((R < .34 + (ln - .34) * tri ** 1.5).astype(float), 4)
A = np.zeros_like(R, bool)                                          # cracks: a web from the middle
for i in range(11):
    a = i / 11 * 2 * PI + rg.uniform(-.2, .2); p = np.array([0., 0.]); w = .013; pts = [p]
    for j in range(7):
        a += rg.uniform(-.45, .45); q = p + np.array([math.cos(a), math.sin(a)]) * rg.uniform(.10, .19); w2 = w * .78; A |= seg(X, Y, p, q, w, w2)
        if rg.random() < .6: b = a + rg.choice((-1, 1)) * rg.uniform(.5, 1.1); q2 = q + np.array([math.cos(b), math.sin(b)]) * rg.uniform(.07, .2); A |= seg(X, Y, q, q2, w2 * .8, .001)
        p, w = q, w2; pts.append(p)
S["crack"] = down(A.astype(float), 2)
A = np.zeros_like(R, bool); p = np.array([.1, .98])                 # a lightning bolt from top to bottom
for j in range(9):
    q = np.array([(-1) ** j * rg.uniform(.05, .2), .98 - (j + 1) * 1.96 / 9]); A |= seg(X, Y, p, q, .035 * (1 - j / 11), .035 * (1 - (j + 1) / 11))
    if j in (2, 4, 6): A |= seg(X, Y, q, q + np.array([rg.choice((-1, 1)) * .38, -.3]), .016, .002)
    p = q
S["bolt"] = down(A.astype(float), 4)
X, Y = grid(512); R = np.hypot(X, Y); T = np.arctan2(Y, X); edge = np.clip((1 - R) * 6, 0, 1)
S["soft"] = down(np.clip(np.exp(-(R * 2.1) ** 2) - .012, 0, 1) * edge, 2)
S["edge"] = np.clip(np.maximum(np.abs(X), np.abs(Y)) * .35 + R * .62 - .42, 0, 1) ** 1.6 * 1.5
S["flare"] = np.clip(np.exp(-np.abs(Y) * 60) * np.exp(-np.abs(X) * 2.4) + .8 * np.exp(-np.abs(X) * 60) * np.exp(-np.abs(Y) * 6) + np.exp(-(R * 7) ** 2) + .35 * np.exp(-((R - .42) / .02) ** 2) * (.5 + .5 * np.cos(T * 2)), 0, 1) * np.clip((1 - R) * 5, 0, 1)
S["shock"] = np.clip(np.where(R < .9, np.exp(-(.9 - R) * 9), np.exp(-((R - .9) / .03) ** 2)), 0, 1)
S["bubble"] = down(np.clip(.9 * np.exp(-((R - .82) / .05) ** 2) + .16 * (R < .85) + .9 * np.exp(-(((X + .38) / .16) ** 2 + ((Y - .42) / .1) ** 2)) + .4 * np.exp(-(((X - .4) / .07) ** 2 + ((Y + .45) / .07) ** 2)), 0, 1), 2)
A = np.zeros_like(R)                                                # a cartoon puff: round lobes, lighter on top
for x, y, r in ((0, 0, .5), (-.42, -.1, .36), (.42, -.08, .38), (-.2, .36, .36), (.26, .34, .34), (.05, -.38, .4), (-.35, -.35, .28), (.38, -.36, .28)): q = np.hypot(X - x, Y - y) / r; A = np.maximum(A, np.clip((1 - q) * 9, 0, 1) * (.72 + .28 * np.clip((Y - y) / r, -1, 1)))
S["puff"] = down(A, 2)
f = np.clip(1 - np.abs(X) / (.12 + .85 * (1 - Y) / 2), 0, 1); S["godray"] = np.clip(f ** .7 * (.55 + .45 * np.cos(np.arctan2(X, 1.35 - Y) * 34) * np.cos(np.arctan2(X, 1.35 - Y) * 13 + .6)) * ((1 + Y) / 2) ** .8, 0, 1)
n = 1024                                                            # tileable: clouds of light and stars
def fbm(n, base, octs, seed):
    r = np.random.default_rng(seed); o = np.zeros((n, n)); amp = 1; tot = 0
    for k in range(octs):
        c = base * 2 ** k; g = r.random((c, c)); u = np.arange(n) / n * c; i = u.astype(int); t = u - i; t = t * t * (3 - 2 * t); a, b = i % c, (i + 1) % c
        o += amp * ((g[np.ix_(a, a)] * (1 - t)[None] + g[np.ix_(a, b)] * t[None]) * (1 - t)[:, None] + (g[np.ix_(b, a)] * (1 - t)[None] + g[np.ix_(b, b)] * t[None]) * t[:, None]); tot += amp; amp *= .55
    return o / tot
F, G = fbm(n, 4, 6, 3), fbm(n, 3, 5, 9); S["nebula"] = np.clip((F - .42) * 3.4, 0, 1) * np.clip((G - .3) * 2.2, 0, 1)
A = np.zeros((n, n)); yy, xx = np.mgrid[0:n, 0:n]
for i in range(430):
    x, y = rg.integers(0, n, 2); big = i < 26; r = rg.uniform(5, 9) if big else rg.choice((1.1, 1.5, 2.2), p=(.55, .3, .15)); m = 60 if big else 8; ix, iy = np.arange(x - m, x + m + 1), np.arange(y - m, y + m + 1); dx, dy = np.meshgrid(ix - x, iy - y); d = np.hypot(dx, dy)
    v = np.clip(np.exp(-np.abs(dx) / 1.6 - np.abs(dy) / (r * 1.8)) + np.exp(-np.abs(dy) / 1.6 - np.abs(dx) / (r * 1.8)) + np.exp(-(d / r * 1.7) ** 2), 0, 1) if big else np.clip(r + .5 - d, 0, 1) * rg.uniform(.4, 1); J = np.ix_(iy % n, ix % n); A[J] = np.maximum(A[J], v)
S["stars"] = A
T_ = []
for k_, A in S.items():
    png(os.path.join(HERE, "out", "sh_%s.png" % k_), A); m = A.shape[0]; T_.append(A if m == 256 else down(A, m // 256))
while len(T_) % 5: T_.append(np.zeros((256, 256)))
J = np.concatenate([np.concatenate(T_[i:i + 5], 1) for i in range(0, len(T_), 5)], 0); I = np.zeros(J.shape + (4,), np.uint8); I[..., :3] = ((1 - J[..., None]) * np.array([60, 40, 110]) + 255 * J[..., None]).astype(np.uint8); I[..., 3] = 255; h, w = J.shape
raw = b"".join(b"\0" + I[y].tobytes() for y in range(h)); ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d)); open(os.path.join(HERE, "renders", "show_art.png"), "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 6)) + ch(b"IEND", b"")); print(list(S))
