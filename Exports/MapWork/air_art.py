# Sprites that drift through the zones' air and stand in their sky (2026-12-23): python air_art.py -> out/air_<name>.png, renders/air.png
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "fx_art.py"), encoding="utf-8").read(); exec(compile(_t[:_t.index("\nN = 1024")], "fx_art.py", "exec")); _u = _t[_t.index("def png("):_t.index("\nT = []")]; exec(compile(_u, "fx_png", "exec"))
def rgba(p, I):
    I = (np.clip(I, 0, 1) * 255).astype(np.uint8); h, w = I.shape[:2]; raw = b"".join(b"\0" + I[y].tobytes() for y in range(h)); ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d)); open(p, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b""))
N = 512; X, Y = grid(N); r = np.hypot(X, Y); th = np.arctan2(Y, X); S = {}; ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
g = ss(.55, .92, r) * (1 - ss(.92, .955, r)); b = .16 * (r < .94) + g * .85; hl = np.exp(-(((X + .42) / .16) ** 2 + ((Y - .48) / .10) ** 2)) + .6 * np.exp(-(((X - .46) / .07) ** 2 + ((Y + .5) / .07) ** 2)); S["bubble"] = np.clip(b + hl, 0, 1) * (1 - ss(.94, .97, r))
f = np.zeros((1024, 1024))
for i in range(6):
    a = i * PI / 3; f = U(f, poly(1024, turn([(-.045, 0), (.045, 0), (.035, .88), (0, .95), (-.035, .88)], a)))
    for y, l in ((.42, .30), (.64, .22)):
        for s in (-1, 1): f = U(f, poly(1024, turn([(0, y - .05), (s * l * .8, y + l * .7), (s * l * .72, y + l * .7 + .08), (0, y + .05)], a)))
S["flake"] = down(U(f, disc(1024, 0, 0, .13)), 4)
f = U(poly(1024, line([(0, -.62), (.01, .15)], lambda t: .016)), disc(1024, 0, -.74, .055, .16)); 
for i in range(13): a = (i - 6) * .20; f = U(f, poly(1024, line([(0.01, .15), (.01 + .72 * math.sin(a), .15 + .72 * math.cos(a))], lambda t: .012)), disc(1024, .01 + .74 * math.sin(a), .15 + .74 * math.cos(a), .045))
S["seed"] = down(f, 4)
rg = np.random.default_rng(4); x = np.arange(N) / N; st = sum(np.sin(2 * PI * (k * x + p)) * w for k, p, w in zip((2, 5, 9, 14, 23, 31), rg.random(6), (.5, .5, .45, .4, .3, .25))); st = .5 + st / 3.4; v = np.linspace(1, 0, N)[:, None]        # v: 0 bottom .. 1 top; the texture tiles sideways
top = .45 + .5 * np.clip(st, 0, 1)[None, :]; S["aurora"] = np.clip(ss(0, .10, v) * np.clip(1 - v / top, 0, 1) ** 1.25 * (.35 + .8 * np.clip(st, 0, 1)[None, :]), 0, 1).T      # (a beam runs along the texture's height)
for k, A in S.items(): png(os.path.join(_H, "out", "air_%s.png" % k), A)
bands = np.array([[255, 122, 140], [255, 184, 112], [255, 238, 140], [150, 240, 160], [130, 214, 255], [160, 150, 255], [226, 150, 255]]) / 255; t = np.linspace(0, 6.999, N); i = np.minimum(t.astype(int), 6); fr = np.clip((t - i - .5) * 1.4, 0, 1); j = np.minimum(i + 1, 6); c_ = bands[i] * (1 - fr[:, None]) + bands[j] * fr[:, None]; al = ss(0, .8, t) * ss(0, .8, 7 - t) * .8
I = np.zeros((64, N, 4)); I[..., :3] = c_[None]; I[..., 3] = al[None]; rgba(os.path.join(_H, "out", "air_rainbow.png"), I)
T = [down(A, A.shape[0] // 256) for A in S.values()]; J = np.concatenate(T, 1); h, w = J.shape; G = np.zeros((h, w, 4)); G[..., :3] = np.array([60, 50, 90]) / 255 * (1 - J[..., None]) + J[..., None]; G[..., 3] = 1; rgba(os.path.join(_H, "renders", "air.png"), G); print(list(S))
