# White sprites for the box openings (Controllers.BoxShow tints them). Plain Python + numpy: python fx_art.py  -> out/fx_<name>.png, renders/fx.png
import numpy as np, zlib, struct, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); PI = math.pi
def grid(n): a = (np.arange(n) + .5) / n * 2 - 1; X, Y = np.meshgrid(a, -a); return X, Y
def poly(n, P):
    X, Y = grid(n); ins = np.zeros((n, n), bool); P = np.asarray(P, float)
    for (x0, y0), (x1, y1) in zip(P, np.roll(P, -1, 0)):
        if y0 == y1: continue
        ins ^= ((y0 > Y) != (y1 > Y)) & (X < (x1 - x0) * (Y - y0) / (y1 - y0) + x0)
    return ins.astype(float)
def disc(n, x, y, r, ry=None, rot=0):
    X, Y = grid(n); X, Y = X - x, Y - y; c, s = math.cos(rot), math.sin(rot); X, Y = X * c + Y * s, Y * c - X * s; return ((X / r) ** 2 + (Y / (ry or r)) ** 2 <= 1).astype(float)
def ring(n, r, w, x=0, y=0): return np.clip(disc(n, x, y, r) - disc(n, x, y, r - w), 0, 1)
def down(A, k=4): n = A.shape[0] // k; return A.reshape(n, k, n, k).mean((1, 3))
def turn(P, a, x=0, y=0, s=1): c, q = math.cos(a), math.sin(a); return [(x + s * (p[0] * c - p[1] * q), y + s * (p[0] * q + p[1] * c)) for p in P]
def star(k, r0, r1, r=0): return [((r0 if i % 2 == 0 else r1) * math.sin(i * PI / k + r), (r0 if i % 2 == 0 else r1) * math.cos(i * PI / k + r)) for i in range(2 * k)]
def U(*a): return np.clip(sum(a), 0, 1)
def pawm(n, x=0, y=0, s=1.0, a=0.0):
    f = lambda px, py, r, ry, ro=0: disc(n, *turn([(px, py)], a, x, y, s)[0], r * s, ry * s, ro + a); return U(f(0, -.28, .44, .36), f(-.24, -.38, .24, .2), f(.24, -.38, .24, .2), f(-.62, .10, .17, .25, .35), f(-.23, .45, .18, .27, .1), f(.23, .45, .18, .27, -.1), f(.62, .10, .17, .25, -.35))
def line(P, w): P = np.array(P); o, i = [], []; [(o.append(p + q), i.append(p - q)) for p, q in ((P[k], (lambda d, ww: np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9) * ww)(P[min(k + 1, len(P) - 1)] - P[max(k - 1, 0)], w(k / (len(P) - 1)))) for k in range(len(P)))]; return o + i[::-1]
def soft(A, inner=.72):                                             # a lighter middle and slightly see-through rim make flat sprites look painted
    return A
N = 1024; S = {}
S["paw"] = pawm(N, 0, 0, 1.15)
S["heart"] = poly(N, [(16 * math.sin(t) ** 3 / 18, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 18 + .1) for t in np.linspace(0, 2 * PI, 80)])
X, Y = grid(256); r = np.hypot(X, Y)
S["glint"] = np.clip(np.exp(-np.abs(X) * 26 - np.abs(Y) * 3.4) + np.exp(-np.abs(Y) * 26 - np.abs(X) * 3.4) + np.exp(-(r * 5.5) ** 2), 0, 1) * np.clip((1 - r) * 4, 0, 1)
S["star"] = poly(N, star(5, .95, .50))
leafp = [(.42 * math.sin(PI * t) ** .8 * (1 - .35 * t), -.8 + 1.65 * t) for t in np.linspace(0, 1, 30)]; S["leaf"] = np.clip(U(poly(N, leafp + [(-x, y) for x, y in leafp[::-1]]), poly(N, line([(0, -.75), (-.02, -.95)], lambda t: .05))) - poly(N, line([(0, -.8), (0, .55)], lambda t: .035 * (1 - .6 * t))) * .65, 0, 1)
petp = [(.52 * math.sin(PI * t ** .8) ** .8, -.8 + 1.5 * t) for t in np.linspace(0, 1, 30)]; S["petal"] = np.clip(poly(N, petp + [(-x, y) for x, y in petp[::-1]]) - poly(N, [(-.13, .78), (0, .42), (.13, .78)]), 0, 1)
f = poly(N, [(x * .8 + .16 * math.sin(y * 1.6), y) for x, y in [(.36 * math.sin(PI * min(1, t * .92 + .08)) ** .55 * (1 - .25 * t), -.62 + 1.5 * t) for t in np.linspace(0, 1, 30)] + [(-.36 * math.sin(PI * min(1, t * .92 + .08)) ** .55 * (1 - .25 * t), -.62 + 1.5 * t) for t in np.linspace(1, 0, 30)]])
for y0, sx in ((-.2, 1), (.25, 1), (.0, -1), (.42, -1)): f = np.clip(f - poly(N, [(sx * .08 + .16 * math.sin(y0 * 1.6), y0), (sx * .6, y0 + .22), (sx * .6, y0 + .30)]), 0, 1)
S["feather"] = np.clip(U(f, poly(N, line([(.16 * math.sin(y * 1.6), y) for y in np.linspace(-.95, -.5, 8)], lambda t: .03))) - .5 * poly(N, line([(.16 * math.sin(y * 1.6), y) for y in np.linspace(-.6, .6, 20)], lambda t: .025)), 0, 1)
S["bell"] = np.clip(U(disc(N, 0, .05, .66), poly(N, [(-.76, -.06), (.76, -.06), (.76, -.2), (-.76, -.2)]), ring(N, .2, .09, 0, .74)) - .75 * poly(N, [(-.42, -.40), (.42, -.40), (.42, -.47), (-.42, -.47)]) - .75 * disc(N, 0, -.36, .1), 0, 1)
M = 2048                                                            # big ones: magic circle, clock, galaxy, sunburst, claw marks
rune = U(ring(M, .98, .03), ring(M, .92, .012), ring(M, .66, .022), *[poly(M, line([(.655 * math.sin(a), .655 * math.cos(a)), (.655 * math.sin(a + 2 * PI * 3 / 8), .655 * math.cos(a + 2 * PI * 3 / 8))], lambda t: .010)) for a in np.arange(8) * PI / 4], *[pawm(M, .79 * math.sin(a), .79 * math.cos(a), .085, -a) for a in np.arange(8) * PI / 4], *[poly(M, turn(star(4, .05, .017), 0, .79 * math.sin(a), .79 * math.cos(a))) for a in (np.arange(8) + .5) * PI / 4])
rune = np.clip(rune * (1 - disc(M, 0, 0, .36)), 0, 1); cat = [(-.21, -.02), (-.23, .25), (-.10, .14), (.10, .14), (.23, .25), (.21, -.02), (.13, -.15), (0, -.19), (-.13, -.15)]
S["rune"] = U(rune, ring(M, .37, .02), np.clip(poly(M, cat) - disc(M, -.09, 0, .035, .055) - disc(M, .09, 0, .035, .055), 0, 1))
S["clock"] = U(ring(M, .98, .035), ring(M, .90, .012), ring(M, .56, .014), *[poly(M, turn([(-.018, .70), (.018, .70), (.030, .87), (-.030, .87)], -i * PI / 6)) for i in range(12) if i % 3], *[pawm(M, .76 * math.sin(i * PI / 2), .76 * math.cos(i * PI / 2), .10, -i * PI / 2) for i in range(4)], *[poly(M, turn([(-.005, .60), (.005, .60), (.005, .65), (-.005, .65)], -i * PI / 30)) for i in range(60)], disc(M, 0, 0, .05))
X, Y = grid(512); r = np.hypot(X, Y); th = np.arctan2(Y, X)
S["galaxy"] = np.clip((np.clip(np.cos(2 * th - 7.5 * r ** .7 + .25 * np.sin(5 * th)), 0, 1) ** 1.8 * .85 + .12) * np.clip(1 - r, 0, 1) ** .8 + np.exp(-(r * 5) ** 2), 0, 1)
S["rays"] = np.clip(np.clip(np.cos(th * 14) * .8 + .35 * np.cos(th * 6 + 1), 0, 1) ** .8 * np.clip(1 - r, 0, 1) ** 1.3 + .8 * np.exp(-(r * 3.6) ** 2), 0, 1)
S["slash"] = U(*[poly(M, line([(x + .55 * (t - .5) + .05 * math.sin(3 * t), .9 * L - 1.8 * L * t) for t in np.linspace(0, 1, 40)], lambda t: .065 * math.sin(PI * t) ** .7 * (1.15 - .4 * t))) for x, L in ((-.42, .82), (0, 1.0), (.42, .84))])
def png(p, A, bg=None):
    h, w = A.shape; I = np.full((h, w, 4), 255, np.uint8); I[..., 3] = np.clip(A * 255, 0, 255)
    raw = b"".join(b"\0" + I[y].tobytes() for y in range(h)); ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d)); open(p, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b""))
T = []
for k, A in S.items():
    A = down(A) if A.shape[0] > 512 else A; png(os.path.join(HERE, "out", "fx_%s.png" % k), A); n = A.shape[0]; T.append(A if n == 256 else down(A, n // 256))
while len(T) % 7: T.append(np.zeros((256, 256)))
J = np.concatenate([np.concatenate(T[i:i + 7], 1) for i in range(0, len(T), 7)], 0); h, w = J.shape; G = np.zeros((h, w, 3), np.uint8); G[...] = (60, 50, 90); G = (G * (1 - J[..., None]) + 255 * J[..., None]).astype(np.uint8); raw = b"".join(b"\0" + G[y].tobytes() for y in range(h)); ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d)); open(os.path.join(HERE, "renders", "fx.png"), "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 6)) + ch(b"IEND", b"")); print(list(S))
