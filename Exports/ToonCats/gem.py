# Gold, Diamond and Rainbow coats (owner request 2026-12-23): the fur as cut gems, in every cat's own UV layout.
#   python gem.py <Id>...|all [-j N]   -> out/gem/<Id>_{Gold,Diamond}.png (512, RGB) and <Id>_Rainbow.png (RGBA)
# The fur is split into facets that follow the body: a bright flat table in the middle of each, darker and lighter slopes round it
# and a thin polished edge. The old coat's markings stay as lighter and darker stone; nose, ears and toe beans keep their pink.
# Rainbow is see-through where the fur is plain: the MeshPart's Color shows there, and RainbowController fades it.
import sys, os, glob, struct, zlib, numpy as np
from beach import glb, noise, ss, mix, rgb, PINK, TEX, HERE
OUT = os.path.join(HERE, "out", "gem")
def save(path, im):
    h, w, c = im.shape; a = im.astype(np.int16); up = np.vstack([np.zeros((1, w, c), np.int16), a[:-1]]); d = ((a - up) & 255).astype(np.uint8).reshape(h, -1); raw = np.hstack([np.full((h, 1), 2, np.uint8), d]).tobytes()
    ch = lambda t, b: struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b))
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6 if c == 4 else 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b""))
def ramp(t, cols):
    x = np.clip(t, 0, 1) * (len(cols) - 1); i = np.minimum(x.astype(int), len(cols) - 2); f = (x - i)[:, None]; c = np.array(cols); return c[i] * (1 - f) + c[i + 1] * f
GOLD = [rgb(176, 104, 18), rgb(218, 146, 28), rgb(243, 182, 44), rgb(255, 214, 88), rgb(255, 243, 186)]
ICE = [rgb(80, 136, 198), rgb(118, 182, 228), rgb(156, 212, 243), rgb(196, 232, 251), rgb(242, 251, 255)]
def spread(P, n, rng):                                           # n points evenly over the surface (farthest first)
    S = P[rng.choice(len(P), min(len(P), 6000), False)]; got = [0]; d = ((S - S[0]) ** 2).sum(1)
    for _ in range(n - 1): k = int(d.argmax()); got.append(k); d = np.minimum(d, ((S - S[k]) ** 2).sum(1))
    return S[got]
def bake(cid):
    V, uv, F, J, W, names, old = glb(os.path.join(HERE, "out", cid + ".glb")); px = uv * TEX; idx = np.full((TEX, TEX), -1, np.int32); bc = np.zeros((TEX, TEX, 3), np.float32)
    for t, f in enumerate(F):                                    # (each texel: its triangle and place in it, with a rim against seams)
        a, b, c = px[f]; q = px[f]; x0, y0 = np.maximum(np.floor(q.min(0) - 2).astype(int), 0); x1, y1 = np.minimum(np.ceil(q.max(0) + 2).astype(int), TEX)
        d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if x1 <= x0 or y1 <= y0 or abs(d) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); w1 = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; w2 = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d; w0 = 1 - w1 - w2
        lo = np.minimum(np.minimum(w0, w1), w2); L = max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)); s = idx[y0:y1, x0:x1]; ins = (lo >= -1e-6) | ((lo > -1.8 * L / abs(d)) & (s < 0)); s[ins] = t; bc[y0:y1, x0:x1][ins] = np.stack([w0, w1, w2], -1)[ins]
    got = idx >= 0; t = idx[got]; w = bc[got].astype(float); P = np.einsum("ij,ijk->ik", w, V[F[t]]); C = old[got].astype(float)
    hv = np.zeros(len(V))
    for i, n in enumerate(names):
        if n == "Head" or n.startswith("Ear"): hv += ((J == i) * W).sum(1)
    er = np.zeros(len(V))
    for i, n in enumerate(names):
        if n.startswith('Ear'): er += ((J == i) * W).sum(1)
    er = np.einsum('ij,ij->i', w, er[F[t]]); hd = np.clip(np.einsum("ij,ij->i", w, hv[F[t]]), 0, 1)
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); vn = np.zeros_like(V)
    for k in range(3): np.add.at(vn, F[:, k], fn)
    vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-9; N = np.einsum("ij,ijk->ik", w, vn[F[t]]); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9
    rng = np.random.default_rng(sum(map(ord, cid))); S = spread(P, 170, rng); d1 = np.full(len(P), 9e9); d2 = d1.copy(); i1 = np.zeros(len(P), int); i2 = i1.copy()
    for k, s in enumerate(S):
        d = ((P - s) ** 2).sum(1); a = d < d1; b = ~a & (d < d2); d2 = np.where(a, d1, np.where(b, d, d2)); i2 = np.where(a, i1, np.where(b, k, i2)); d1 = np.where(a, d, d1); i1 = np.where(a, k, i1)
    gap = np.linalg.norm(S[i1] - S[i2], axis=1) + 1e-9; edge = (d2 - d1) / (2 * gap); half = gap / 2; rim = edge / half   # 0 on a facet's edge, 1 in its middle
    # each slope of a facet faces its neighbour, so it is one flat plane with one brightness, as on a cut stone
    away = S[i2] - S[i1]; away /= np.linalg.norm(away, axis=1)[:, None] + 1e-9; light = np.array([.35, .8, .48]); slope = .5 + .5 * (away @ light); cell = rng.random(len(S))[i1]; tw = np.modf(np.sin(i1 * 12.9898 + i2 * 78.233) * 43758.5)[0]
    table = ss(.70, .73, rim) * (cell > .55); t0 = .34 + .42 * slope + .13 * (np.abs(tw) - .5) + .10 * (cell - .5); tab = .74 + .2 * (cell - .77); g = t0 * (1 - table) + tab * table
    line = np.maximum(.8 * ss(.085, .02, rim), .5 * ss(.03, .006, np.abs(rim - .715)) * (cell > .55))
    glint = (cell > .72) * table * ss(.12, .0, np.abs(((P - S[i1]) @ np.array([.6, .6, .5])) / half + .12))
    calm = 1 - .45 * hd                                          # (the face stays soft)
    lum = C @ (.3, .59, .11); m = np.median(lum); mark = np.clip((lum - m) * .55, -.2, .1)
    v = .5 + (g - .5) * calm * 1.15 + mark
    R, G, B = C.T; pink = ss(.10, .20, R - G) * ss(.02, .09, B - G) * ss(.45, .6, R) * ss(.36, .46, G) * (cid not in PINK) * ((er > .5) | (hd > .5) & (np.abs(P[:, 0]) < .09 * np.ptp(V[:, 1])) & (P[:, 1] < np.median(V[hv > .9, 1])) & (P[:, 2] * np.sign(V[hv > .9, 2].mean()) > np.quantile(V[hv > .9, 2] * np.sign(V[hv > .9, 2].mean()), .8)) | (P[:, 1] < .05 * V[:, 1].max()) & (N[:, 1] < -.6))
    pink = np.maximum(pink, ss(.05, .10, R - G) * ss(-.01, .03, B - G) * ss(.45, .6, R) * (er > .5) * (cid not in PINK))   # (pale pink ears stay whole)
    pink = pink * ss(-.01, .05, R - B)                            # (violet is a marking, not skin)
    def put(name, c, a=None):
        im = np.zeros((TEX, TEX, 3 if a is None else 4), np.float32); im[got] = c if a is None else np.concatenate([c, a[:, None]], 1); im[~got] = np.append(c.mean(0), [] if a is None else a.mean()); save(os.path.join(OUT, cid + "_" + name + ".png"), (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8))
    hi = np.clip(.62 * line * calm + .85 * glint, 0, 1)
    put("Gold", mix(mix(ramp(v, GOLD), rgb(255, 246, 204), hi), C, pink))
    ice = ramp(v, ICE); ice = mix(ice, rgb(226, 206, 255), .42 * (np.abs(tw) > .78) * (1 - table)); ice = mix(ice, rgb(196, 255, 244), .34 * (np.abs(tw) < .16) * (1 - table))
    put("Diamond", mix(mix(ice, np.ones(3), np.clip(hi * 1.15, 0, 1)), C, pink))
    # rainbow: white light and violet shade laid over the changing colour
    up = np.clip((v - .52) * 1.25, 0, .5); dn = np.clip((.52 - v) * 1.25, 0, .5); up = np.maximum(up, hi * .85); c = np.where((up >= dn)[:, None], np.ones(3), rgb(58, 26, 104)); a = np.maximum(up, dn)
    put("Rainbow", mix(c, C, pink), np.maximum(a, pink)); print(cid, flush=True)
if __name__ == "__main__":
    A = sys.argv[1:]; n = 1; os.makedirs(OUT, exist_ok=True)
    if "-j" in A: i = A.index("-j"); n = int(A[i + 1]); del A[i:i + 2]
    ids = [os.path.basename(p)[:-4] for p in sorted(glob.glob(os.path.join(HERE, "out", "*.glb")))] if A == ["all"] else A
    if n > 1:
        from multiprocessing import Pool
        with Pool(n) as p: p.map(bake, ids, 1)
    else:
        for c in ids: bake(c)
