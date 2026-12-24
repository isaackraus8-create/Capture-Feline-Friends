# Beach coats for the fishing island's mutation (2026-12-22): repaints the FurToy texture of every cat, in its own UV layout.
#   python beach.py <Id>...|all        -> out/beach/<Id>.npy (512x512x3, top row first)
# sand on the head and back, a wavy shoreline with foam, then clear water down the legs and at the tail tip. The old coat's
# markings stay as softer or deeper sand and water, pinks (nose, ears, toe beans) and accessories keep their colours.
import sys, os, json, struct, zlib, glob, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TEX = 512
def png(d):
    i = 8; idat = b""
    while i < len(d):
        n = struct.unpack(">I", d[i:i + 4])[0]; t = d[i + 4:i + 8]; b = d[i + 8:i + 8 + n]; i += 12 + n
        if t == b"IHDR": w, h, bit, ct = struct.unpack(">IIBB", b[:10])
        if t == b"IDAT": idat += b
    c = {2: 3, 6: 4, 0: 1}[ct]; assert bit == 8; r = np.frombuffer(zlib.decompress(idat), np.uint8).reshape(h, 1 + w * c); o = np.zeros((h, w * c), np.uint8)
    for y in range(h):
        f = r[y, 0]; l = r[y, 1:].astype(np.int32); u = o[y - 1].astype(np.int32) if y else np.zeros(w * c, np.int32)
        if f == 0: o[y] = l
        elif f == 2: o[y] = (l + u) & 255
        elif f == 1: o[y] = (np.cumsum(l.reshape(w, c), 0) & 255).ravel()
        else:
            p = [0] * c; q = [0] * c; ll = l.tolist(); ul = u.tolist(); out = [0] * (w * c)
            for x in range(w * c):
                a = out[x - c] if x >= c else 0; b_ = ul[x]
                if f == 3: v = ll[x] + ((a + b_) >> 1)
                else:
                    e = ul[x - c] if x >= c else 0; k = a + b_ - e; pa, pb, pc = abs(k - a), abs(k - b_), abs(k - e); v = ll[x] + (a if pa <= pb and pa <= pc else b_ if pb <= pc else e)
                out[x] = v & 255
            o[y] = out
    return o.reshape(h, w, c)[:, :, :3].astype(np.float32) / 255
def glb(path):
    d = open(path, "rb").read(); n = struct.unpack("<I", d[12:16])[0]; j = json.loads(d[20:20 + n]); b = d[28 + n:]
    def acc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; t = {5126: np.float32, 5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[a["componentType"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]
        return np.frombuffer(b, t, a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
    p = next(m for m in j["meshes"] if m["name"].startswith("FurToy"))["primitives"][0]; A = p["attributes"]; im = j["bufferViews"][j["images"][0]["bufferView"]]; names = [j["nodes"][q].get("name", "") for q in j["skins"][0]["joints"]]
    return acc(A["POSITION"]).astype(float), acc(A["TEXCOORD_0"]).astype(float), acc(p["indices"]).reshape(-1, 3).astype(int), acc(A["JOINTS_0"]), acc(A["WEIGHTS_0"]).astype(float), names, png(b[im.get("byteOffset", 0):im.get("byteOffset", 0) + im["byteLength"]])
def noise(P, s, seed=0):
    P = P * s + seed * 17.31; i = np.floor(P).astype(np.int64); f = P - i; f = f * f * (3 - 2 * f); r = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                q = i + (dx, dy, dz); h = (q[:, 0] * 73856093 ^ q[:, 1] * 19349663 ^ q[:, 2] * 83492791 ^ seed * 961748927) & 0x7fffffff; h = (h * 1103515245 + 12345) & 0x7fffffff; h = ((h >> 13) ^ h) * 1274126177 & 0x7fffffff
                r = r + (h / 0x7fffffff) * np.where(dx, f[:, 0], 1 - f[:, 0]) * np.where(dy, f[:, 1], 1 - f[:, 1]) * np.where(dz, f[:, 2], 1 - f[:, 2])
    return r
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
mix = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]
rgb = lambda *c: np.array(c, float) / 255
SAND, SAND2, WET, FOAM, SHALLOW, DEEP = rgb(247, 219, 162), rgb(238, 196, 128), rgb(205, 156, 100), rgb(253, 254, 252), rgb(158, 230, 238), rgb(84, 184, 226)
def bake(cid):
    V, uv, F, J, W, names, old = glb(os.path.join(HERE, "out", cid + ".glb")); px = uv * TEX; idx = np.full((TEX, TEX), -1, np.int32); bc = np.zeros((TEX, TEX, 3), np.float32)
    for t, f in enumerate(F):                                    # (each texel: its triangle and place in it, with a rim against seams)
        a, b, c = px[f]; q = px[f]; x0, y0 = np.maximum(np.floor(q.min(0) - 2).astype(int), 0); x1, y1 = np.minimum(np.ceil(q.max(0) + 2).astype(int), TEX)
        d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if x1 <= x0 or y1 <= y0 or abs(d) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); w1 = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; w2 = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d; w0 = 1 - w1 - w2
        lo = np.minimum(np.minimum(w0, w1), w2); L = max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)); s = idx[y0:y1, x0:x1]; ins = (lo >= -1e-6) | ((lo > -1.8 * L / abs(d)) & (s < 0)); s[ins] = t; bc[y0:y1, x0:x1][ins] = np.stack([w0, w1, w2], -1)[ins]
    got = idx >= 0; t = idx[got]; w = bc[got].astype(float); P = np.einsum("ij,ijk->ik", w, V[F[t]]); C = old[got].astype(float)
    tail = np.zeros((len(V), 1)); order = [i for i, n in enumerate(names) if n.startswith("Tail")]; k = len(order)
    for r, i in enumerate(sorted(order, key=lambda i: names[i])): tail[:, 0] += ((J == i) * W).sum(1) * (r + 1) / k
    head = np.zeros((len(V), 1))
    for i, n in enumerate(names):
        if n in ("Head", "Neck") or n.startswith("Ear"): head[:, 0] += ((J == i) * W).sum(1)
    tl = np.einsum("ij,ij->i", w, tail[F[t], 0]); hd = np.einsum("ij,ij->i", w, head[F[t], 0]); H = np.quantile(V[:, 1], .999); y = P[:, 1] / H
    # how deep in the water: 0 dry sand, 1 deep. The shoreline runs round the middle of the body; the tail dips in at its tip
    depth = (.40 - y) / .40 + .055 * np.sin(P[:, 2] * 7.5 + P[:, 0] * 4) + .16 * (noise(P, 2.6, 1) - .5) + .05 * (noise(P, 9, 2) - .5)
    depth = np.where(tl > .02, (tl - .56) / .44 + .22 * (noise(P, 3.5, 3) - .5), depth); depth = depth - .5 * hd * (tl < .02)
    g1, g2, g3 = noise(P, 46, 4), noise(P, 21, 5), noise(P, 4.5, 6)
    sand = mix(np.tile(SAND, (len(P), 1)), SAND2, ss(.75, .25, y) * .75 + .25 * g3 * 0 + .18 * (g3 > .6)); sand *= (1 + .16 * (g1 - .5) + .10 * (g2 - .5))[:, None]
    grain = noise(P, 60, 7); sand = mix(sand, WET, .55 * (grain > .84)); sand = mix(sand, FOAM, .75 * (grain < .13))
    sand *= (1 + .05 * np.sin(P[:, 1] * 34 + 3.5 * noise(P, 3, 8) + P[:, 2] * 5))[:, None]          # wind ripples
    sand = mix(sand, WET, .72 * ss(-.20, -.02, depth))                                              # wet sand by the water
    sea = mix(np.tile(SHALLOW, (len(P), 1)), DEEP, ss(.12, .95, depth)); net = np.abs(noise(P, 6.5, 9) - .5) + .6 * np.abs(noise(P, 11, 10) - .5); sea = mix(sea, FOAM, .62 * ss(.085, .03, net)) # light on the water
    bub = noise(P, 24, 11); edge = np.abs(depth - .045); lace = ss(.11, .035, edge + .07 * (bub - .5)); wave2 = np.abs(depth - .36 - .05 * (bub - .5)); wave = np.maximum(lace, .85 * ss(.035, .012, wave2))
    out = mix(sand, sea, ss(-.01, .03, depth)); out = mix(out, FOAM, wave); out = mix(out, SHALLOW, .55 * lace * (bub > .73))
    # the old coat's markings and soft shadows, as lighter and darker sand and water
    lum = C @ (.3, .59, .11); m = np.median(lum); r = np.clip((lum + .16) / (m + .16), .4, 1.7); r = np.where(r > 1, 1 + (r - 1) * .16, r ** .42); out *= (r * (1 - .35 * wave) + .35 * wave)[:, None]
    R, G, B = C.T; pink = ss(.10, .20, R - G) * ss(.02, .09, B - G) * ss(.45, .6, R) * ss(.36, .46, G); pink *= cid not in PINK; out = mix(np.clip(out, 0, 1), C, pink)
    im = np.zeros((TEX, TEX, 3), np.float32); im[got] = out; im[~got] = np.array(SAND2); np.save(os.path.join(HERE, "out", "beach", cid + ".npy"), (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)); print(cid, "pink %.3f" % pink.mean(), flush=True)
PINK = set("AmethystCat AuroraCat CosmicCrystalCat EverprismCat JellyfishCat MermaidAngel ObsidianCat OceanOpalCat OpalCat PetalSpirit PrismSpirit RoyalRoseCat RubyCat ShadowKnight".split())          # cats whose coat itself is pink or violet: nothing of it is kept
if __name__ == "__main__":
    ids = sys.argv[1:]; ids = [os.path.basename(p)[:-4] for p in sorted(glob.glob(os.path.join(HERE, "out", "*.glb")))] if ids == ["all"] else ids
    for c in ids: bake(c)
