# The white, tintable pictures behind the lively UI (owner request 2026-12-27): sun rays, sale burst, soft glow, halftone, stripes and patterns that drift.
# blender -b --factory-startup -P uifx.py  -> out/uifx1.png (rays 512, burst, glow, halftone, candy stripes), out/uifx_<Pattern>.png (every
# pattern repeats after 128 pixels, so UIFx moves the ImageRectOffset from 0 to 128 without a seam)
import sys, os, math, zlib, struct; import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
def save(path, a):
    im = np.full(a.shape + (4,), 255, np.uint8); im[..., 3] = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8); h, w = a.shape; raw = np.hstack([np.zeros((h, 1), np.uint8), im.reshape(h, -1)]).tobytes()
    ch = lambda t, b: struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b)); open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b""))
def grid(n, m=None): m = m or n; x, y = np.meshgrid(np.arange(n) + .5, np.arange(m) + .5); return x, y
aa = lambda d: np.clip(.5 - d, 0, 1)                             # signed distance in pixels -> cover
def ell(x, y, cx, cy, rx, ry, rot=0):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot)); u, v = (x - cx) * c + (y - cy) * s, -(x - cx) * s + (y - cy) * c; k = np.hypot(u / rx, v / ry); return (k - 1) * min(rx, ry)
def poly(x, y, P):
    P = np.array(P, float); d = np.full(x.shape, 1e9); ins = np.zeros(x.shape, bool)
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]; e = b - a; t = np.clip(((x - a[0]) * e[0] + (y - a[1]) * e[1]) / (e @ e + 1e-9), 0, 1); d = np.minimum(d, np.hypot(x - a[0] - t * e[0], y - a[1] - t * e[1])); ins ^= ((a[1] > y) != (b[1] > y)) & (x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1] + 1e-12) + a[0])
    return np.where(ins, -d, d)
def seg(x, y, a, b, r): return poly(x, y, [a, b]) - r
def star(n, R, r, cx, cy, rot=0): return [(cx + math.sin(math.pi * i / n + rot) * (R if i % 2 == 0 else r), cy - math.cos(math.pi * i / n + rot) * (R if i % 2 == 0 else r)) for i in range(2 * n)]
def turn(P, cx, cy, a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return [(cx + (p[0]) * c - p[1] * s, cy + p[0] * s + p[1] * c) for p in P]
def paw(x, y, cx, cy, k, a):
    o = lambda px, py: turn([(px * k, py * k)], cx, cy, a)[0]; d = 1e9
    for px, py, rx, ry, t in ((0, 9, 15, 12, 0), (-17, -5, 6.2, 8.4, -24), (-6.4, -15, 6.6, 9, -7), (6.4, -15, 6.6, 9, 7), (17, -5, 6.2, 8.4, 24)): p = o(px, py); d = np.minimum(d, ell(x, y, p[0], p[1], rx * k, ry * k, a + t))
    return d
def fish(x, y, cx, cy, k, a):
    b = turn([(-4 * k, 0)], cx, cy, a)[0]; d = ell(x, y, b[0], b[1], 19 * k, 11.5 * k, a); d = np.minimum(d, poly(x, y, turn([(9 * k, 0), (25 * k, -12 * k), (21 * k, 0), (25 * k, 12 * k)], cx, cy, a)) - 2 * k); e = turn([(-14 * k, -3 * k)], cx, cy, a)[0]; return np.maximum(d, -ell(x, y, e[0], e[1], 2.6 * k, 2.6 * k))
def flake(x, y, cx, cy, k, a):
    d = 1e9
    for i in range(6):
        t = math.radians(a + 60 * i); s, c = math.sin(t), math.cos(t); tip = (cx + s * 22 * k, cy - c * 22 * k); d = np.minimum(d, seg(x, y, (cx, cy), tip, 2.3 * k)); m = (cx + s * 13 * k, cy - c * 13 * k)
        for q in (-1, 1): u = t + q * .85; d = np.minimum(d, seg(x, y, m, (m[0] + math.sin(u) * 8 * k, m[1] - math.cos(u) * 8 * k), 2.0 * k))
    return d
def leaf(x, y, cx, cy, k, a):
    P = [(math.sin(t) * 11 * k * (1 - .25 * math.cos(t)), -math.cos(t) * 23 * k) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)]; P = [(px * (1 - max(0, (-py / k - 8) / 30) ** 1.0), py) for px, py in P]; d = poly(x, y, turn(P, cx, cy, a)); v = turn([(0, -14 * k), (0, 30 * k)], cx, cy, a); return np.minimum(np.maximum(d, -seg(x, y, turn([(0, -13 * k)], cx, cy, a)[0], turn([(0, 17 * k)], cx, cy, a)[0], 1.4 * k)), seg(x, y, turn([(0, 21 * k)], cx, cy, a)[0], v[1], 1.8 * k))
def heart(x, y, cx, cy, k, a):
    P = [(16 * math.sin(t) ** 3 * k * 1.25, -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * k * 1.25) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)]; return poly(x, y, turn(P, cx, cy, a)) - .6 * k
def spark(x, y, cx, cy, k, a):
    P = [];
    for i in range(48): t = 2 * math.pi * i / 48; r = 23 * k / (abs(math.cos(t)) ** .62 + abs(math.sin(t)) ** .62) ** (1 / .62) ; P.append((math.cos(t) * r * 1.0, math.sin(t) * r))
    return poly(x, y, turn(P, cx, cy, a)) - .8 * k
def cloud(x, y, cx, cy, k, a):
    d = 1e9
    for px, py, r in ((-15, 4, 8.5), (-5, -4, 11.5), (8, -1, 10), (18, 5, 7)): d = np.minimum(d, ell(x, y, cx + px * k, cy + py * k, r * k, r * k))
    return np.minimum(d, seg(x, y, (cx - 15 * k, cy + 7 * k), (cx + 18 * k, cy + 7 * k), 5.4 * k))
def flame(x, y, cx, cy, k, a):
    P = [(0, -24), (5, -15), (12, -7), (15, 4), (12, 14), (5, 20), (-5, 20), (-12, 14), (-15, 4), (-12, -4), (-7, 1), (-6, -10)]; P = [(p[0] * k, p[1] * k) for p in P]; return np.maximum(poly(x, y, turn(P, cx, cy, a)) - 1.5 * k, -ell(x, y, *turn([(1 * k, 11 * k)], cx, cy, a)[0], 5 * k, 7 * k))
def pattern(f, small):                                           # big ones in two rows, small ones between them; wraps round the 256 px
    x, y = grid(256); d = np.full(x.shape, 1e9)
    for cx, cy, k, a in ((58, 62, 1.12, -16), (186, 190, 1.12, 14), (186, 62, .74, 22), (58, 190, .74, -24)):
        for ox in (-256, 0, 256):
            for oy in (-256, 0, 256): d = np.minimum(d, f(x, y, cx + ox, cy + oy, k, a))
    for cx, cy in ((122, 126), (250, 126), (122, 254), (250, 254)):
        for ox in (-256, 0, 256):
            for oy in (-256, 0, 256): d = np.minimum(d, ell(x, y, cx + ox, cy + oy, small, small))
    return np.tile(aa(d), (2, 2))
if __name__ == "__main__":
    A = np.zeros((1024, 1024))
    x, y = grid(512); u, v = x - 256, y - 256; r = np.hypot(u, v); t = np.arctan2(v, u); n = 14; w = (np.abs(np.mod(t * n / (2 * np.pi), 1) - .5) - .25) * 2 * np.pi / n * np.maximum(r, 1); A[:512, :512] = aa(w) * np.clip((252 - r) / 150, 0, 1) ** 1.2
    # a sale burst with 16 round points
    x, y = grid(256); u, v = x - 128, y - 128; r = np.hypot(u, v); t = np.arctan2(v, u); A[0:256, 512:768] = aa(r - (112 + 11 * np.cos(16 * t)))
    A[0:256, 768:1024] = np.clip(1 - r / 126, 0, 1) ** 1.7
    # a ring that spreads when something is claimed
    A[256:512, 512:768] = np.clip(1 - np.abs(r - 104) / 20, 0, 1) ** 1.4
    # a four-pointed twinkle
    A[256:512, 768:1024] = aa(spark(x, y, 128, 128, 5.0, 0))
    # halftone: dots that get smaller downwards, 512 x 256 (repeats sideways every 32 px)
    x, y = grid(512, 256); d = np.full(x.shape, 1e9)
    for row in range(17):
        q = 15.0 * (1 - row / 16) ** .8; ox = 16 * (row % 2); cx = np.round((x - ox) / 32) * 32 + ox
        if q > .8: d = np.minimum(d, np.hypot(x - cx, y - row * 16) - q)
    A[512:768, :512] = aa(d)
    # candy cane stripes, 256 px that repeat every 64
    x, y = grid(512, 256); s = np.abs(np.mod((x + y) / 64, 1) - .5) - .25; A[512:768, 512:1024] = aa(s * 64 / math.sqrt(2))
    # a scalloped trim (a row of half rounds, repeats every 64) and a ribbon tail
    x, y = grid(512, 64); cx = np.floor(x / 64) * 64 + 32; A[768:832, :512] = np.maximum(aa(np.hypot(x - cx, (y - 26)) - 32), aa(y - 26))
    x, y = grid(256, 128); A[832:960, :256] = aa(poly(x, y, [(4, 10), (252, 10), (206, 64), (252, 118), (4, 118)]) - 2)
    # a paw stamp
    x, y = grid(256); A[768:1024, 512:768] = aa(paw(x, y, 128, 122, 4.6, 0)); A[768:1024, 768:1024] = aa(heart(x, y, 128, 124, 4.6, 0))
    save(os.path.join(OUT, "uifx1.png"), A)
    # one picture for each pattern: it repeats every 128 px, 8 times across, so a window of any shape up to 896 px can slide over it (a tiled
    # ImageLabel with an ImageRect is stretched over the whole frame, so UIFx.Pattern cuts a window of the frame's own shape instead)
    for name, f, s in (("Paw", paw, 5), ("Fish", fish, 5), ("Snow", flake, 4), ("Leaf", leaf, 4), ("Heart", heart, 5), ("Star", spark, 4), ("Cloud", cloud, 5), ("Flame", flame, 4)):
        P = pattern(f, s)[:256, :256]; P = (P[::2, ::2] + P[1::2, ::2] + P[::2, 1::2] + P[1::2, 1::2]) / 4; save(os.path.join(OUT, "uifx_%s.png" % name), np.tile(P, (8, 8)))
    x, y = grid(1024); st = np.abs(np.mod((x + y) / 128, 1) - .5) - .25; save(os.path.join(OUT, "uifx_Candy.png"), aa(st * 128 / math.sqrt(2)))
    S = np.concatenate([1 - .85 * np.pad(a, 4) for a in (A, )], 1); print("DONE")
    # a sheet to look at (white on purple)
    from numpy import stack
    L = []
    import bpy
    for f in ("uifx1", "uifx_Paw", "uifx_Candy"):
        i = bpy.data.images.load(os.path.join(OUT, f + ".png")); a = np.array(i.pixels[:]).reshape(1024, 1024, 4)[::2, ::2, 3]; L.append(a)
    W = np.concatenate(L, 1); o = np.ones(W.shape + (4,), np.float32); o[..., :3] = np.array([.35, .2, .45]) + W[..., None] * np.array([.65, .7, .5]); i = bpy.data.images.new("s", W.shape[1], W.shape[0]); i.pixels.foreach_set(o.ravel()); i.filepath_raw = os.path.join(OUT, "uifx_look.png"); i.file_format = "PNG"; i.save()
    # the paw prints that lead to the tutorial's goal (a Beam's texture: one left and one right print in every repeat, walking to the right)
    x, y = grid(512, 256); d = np.minimum(paw(-(y - 128), x - 0, 52, 128, 2.0, 0), paw(-(y - 128), x - 0, -52, 384, 2.0, 0)); save(os.path.join(OUT, "uifx_Trail.png"), aa(d)[::-1, ::-1])
