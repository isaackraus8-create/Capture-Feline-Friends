# The white patch on the Monarch Cat's tail (owner request 2026-12-24): its belly colour had run over one side of the tail.
# (Some tail and back-leg triangles share texels in the UV layout: the tail wins there, its leg side is hidden under the tail.)
# python monarchtail.py -> out/fix/MonarchCat.png, and the same picture inside out/MonarchCat.glb : pale tail texels become the orange beside them, the black rings stay.
import os, json, struct, numpy as np
from beach import glb, TEX, HERE
from gem import save
V, uv, F, J, W, names, old = glb(os.path.join(HERE, "out", "MonarchCat.glb")); px = uv * TEX; im = old.astype(float).copy()
tail = np.zeros(len(V))
for i, n in enumerate(names):
    if n.startswith("Tail"): tail += ((J == i) * W).sum(1)
idx = np.full((TEX, TEX), -1, int); T = np.zeros((TEX, TEX)); P3 = np.zeros((TEX, TEX, 3)); own = np.zeros((TEX, TEX), bool)
for t in np.argsort(tail[F].min(1) > .4, kind='stable'):                 # (tail triangles last, so they own shared texels)
    f = F[t]
    a, b, c = q = px[f]; istail = tail[f].min() > .4; x0, y0 = np.maximum(np.floor(q.min(0) - 3).astype(int), 0); x1, y1 = np.minimum(np.ceil(q.max(0) + 3).astype(int), TEX); d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
    if x1 <= x0 or y1 <= y0 or abs(d) < 1e-9: continue
    X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); w1 = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; w2 = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d; w0 = 1 - w1 - w2
    lo = np.minimum(np.minimum(w0, w1), w2); L = max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)); s = own[y0:y1, x0:x1]; inn = lo >= -1e-6; ins = inn | ((lo > -(1.6 if istail else 2.5) * L / abs(d)) & (~s | istail))
    w = np.stack([w0, w1, w2], -1); T[y0:y1, x0:x1][ins] = (w @ tail[f])[ins]; P3[y0:y1, x0:x1][ins] = (w @ V[f])[ins]; idx[y0:y1, x0:x1][ins] = t; s[inn] = True
on = (idx >= 0) & (T > .5); C = im[on]; mx, mn = C.max(1), C.min(1); sat = (mx - mn) / np.maximum(mx, 1e-6); print("tail texels", on.sum(), "z range", P3[on][:, 2].min(), P3[on][:, 2].max())
# how white: 0 orange or black, 1 cream. Cream = blue channel high beside red
white = np.clip((C[:, 2] / np.maximum(C[:, 0], .05) - .20) / .55, 0, 1) * np.clip((mx - .22) / .3, 0, 1)
good = (sat > .75) & (mx > .7); O = np.median(C[good], 0); print("orange", O, "white texels", (white > .3).sum(), "of", len(C)); p = P3[on][white > .3]; print("where", p.min(0), p.max(0))
C2 = C * (1 - white[:, None]) + O * (mx / max(O.max(), .01)).clip(0, 1.0)[:, None] * white[:, None]; im[on] = C2
os.makedirs(os.path.join(HERE, "out", "fix"), exist_ok=True); save(os.path.join(HERE, "out", "fix", "MonarchCat.png"), (im.clip(0, 1) * 255 + .5).astype(np.uint8))
def setimage(path, pic):                                                # swaps the first picture of a .glb; every other byte of its data stays
    d = open(path, "rb").read(); n = struct.unpack("<I", d[12:16])[0]; j = json.loads(d[20:20 + n]); b = d[28 + n:]; views = j["bufferViews"]; k = j["images"][0]["bufferView"]; out = b""
    for i, v in enumerate(views):
        part = pic if i == k else b[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]; out += b"\0" * (-len(out) % 4); v["byteOffset"], v["byteLength"] = len(out), len(part); out += part
    out += b"\0" * (-len(out) % 4); j["buffers"][0]["byteLength"] = len(out); h = json.dumps(j, separators=(",", ":")).encode(); h += b" " * (-len(h) % 4)
    open(path, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(out)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(out), b"BIN\0") + out)
setimage(os.path.join(HERE, "out", "MonarchCat.glb"), open(os.path.join(HERE, "out", "fix", "MonarchCat.png"), "rb").read())
