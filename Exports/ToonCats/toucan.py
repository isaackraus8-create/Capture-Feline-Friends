# Toucan coats for the rainforest island's mutation (owner request 2026-12-23), after the owner's photo of a keel-billed toucan, in every cat's own UV layout.
#   python toucan.py <Id>...|all [-j N]   -> out/toucan/<Id>.npy (512x512x3, top row first); packed by coatpack.py
# black velvet feathers on back, legs and head; a bright yellow face and chest with a red hem; lime rings round the eyes;
# the tail is the beak: lime with an orange flame and turquoise dashes, then a red tip; sky-blue feet; ears lime to orange to red.
import sys, os, glob, json, struct, numpy as np
from beach import glb, noise, ss, mix, rgb, PINK, TEX, HERE
OUT = os.path.join(HERE, "out", "toucan")
INK, INK2, SHEEN = rgb(30, 26, 40), rgb(50, 44, 70), rgb(44, 86, 112)
YEL, YEL2, LIME, LIME2, ORA, RED, TURQ, BLUE = rgb(255, 224, 44), rgb(255, 246, 128), rgb(150, 222, 50), rgb(206, 244, 84), rgb(255, 140, 26), rgb(228, 38, 46), rgb(40, 200, 220), rgb(74, 176, 236)
def eyes(cid):
    d = open(os.path.join(HERE, "out", cid + ".glb"), "rb").read(); n = struct.unpack("<I", d[12:16])[0]; j = json.loads(d[20:20 + n]); b = d[28 + n:]; m = next(m for m in j["meshes"] if m["name"] == "Eye" or m["name"].startswith("Eye.")); a = j["accessors"][m["primitives"][0]["attributes"]["POSITION"]]; v = j["bufferViews"][a["bufferView"]]
    P = np.frombuffer(b, np.float32, a["count"] * 3, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, 3).astype(float); return [((q.max(0) + q.min(0)) / 2, np.ptp(q[:, 1]) / 2) for q in (P[P[:, 0] > 0], P[P[:, 0] < 0])]
def bake(cid):
    V, uv, F, J, W, names, old = glb(os.path.join(HERE, "out", cid + ".glb")); px = uv * TEX; idx = np.full((TEX, TEX), -1, np.int32); bc = np.zeros((TEX, TEX, 3), np.float32)
    for t, f in enumerate(F):
        a, b, c = q = px[f]; x0, y0 = np.maximum(np.floor(q.min(0) - 2).astype(int), 0); x1, y1 = np.minimum(np.ceil(q.max(0) + 2).astype(int), TEX); d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if x1 <= x0 or y1 <= y0 or abs(d) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); w1 = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; w2 = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d; w0 = 1 - w1 - w2
        lo = np.minimum(np.minimum(w0, w1), w2); L = max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)); s = idx[y0:y1, x0:x1]; ins = (lo >= -1e-6) | ((lo > -1.8 * L / abs(d)) & (s < 0)); s[ins] = t; bc[y0:y1, x0:x1][ins] = np.stack([w0, w1, w2], -1)[ins]
    got = idx >= 0; t = idx[got]; w = bc[got].astype(float); P = np.einsum("ij,ijk->ik", w, V[F[t]]); C = old[got].astype(float); put = lambda v: np.einsum("ij,ij->i", w, v[F[t]])
    tail = np.zeros(len(V)); order = sorted((i for i, n in enumerate(names) if n.startswith("Tail")), key=lambda i: names[i]); hv = np.zeros(len(V)); ev = np.zeros(len(V))
    for r, i in enumerate(order): tail += ((J == i) * W).sum(1) * (r + 1) / len(order)
    for i, n in enumerate(names):
        if n == "Head" or n.startswith("Ear"): hv += ((J == i) * W).sum(1)
        if n.startswith("Ear"): ev += ((J == i) * W).sum(1)
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); vn = np.zeros_like(V)
    for k in range(3): np.add.at(vn, F[:, k], fn)
    vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-9; N = np.einsum("ij,ijk->ik", w, vn[F[t]])
    tl, hd, er = put(tail), np.clip(put(hv), 0, 1), np.clip(put(ev), 0, 1); hp = V[hv > .9]; H = np.quantile(V[:, 1], .99); sz = np.sign(hp[:, 2].mean()); y = P[:, 1] / H; z = P[:, 2] * sz; E = eyes(cid); eyy = (E[0][0][1] + E[1][0][1]) / 2; er_ = (E[0][1] + E[1][1]) / 2; ez = E[0][0][2] * sz
    wob = noise(P, 3.2, 1) - .5; fine = noise(P, 14, 2) - .5; edge = .5 * wob + .22 * fine
    # feathers: soft overlapping rows, a blue-green sheen where the light would catch
    row = np.sin(P[:, 1] * 30 + 2.6 * np.sin(P[:, 2] * 13 + P[:, 0] * 9) + 3 * noise(P, 4, 3)); ink = mix(np.tile(INK, (len(P), 1)), INK2, ss(-.2, 1, row) * .8); ink = mix(ink, SHEEN, .42 * ss(.3, .9, N[:, 1]) * ss(.35, .7, noise(P, 5, 4)))
    # yellow: the whole face below the brow, the throat and the chest down to between the legs
    hb = hp[:, 1].min(); hh = np.ptp(hp[:, 1]); bodyf = 1 - ss(.02, .2, tl); front = N[:, 2] * sz
    face = hd * (1 - er) * ss(-.05, .16, front + .35 * ss(eyy, hb, P[:, 1]) - .12 + .35 * edge) * ss(eyy + 1.55 * er_, eyy + 1.0 * er_, P[:, 1] + er_ * .8 * edge)
    zb = V[hv < .1]; zf = np.quantile(zb[tail[hv < .1] < .05][:, 2] * sz, .97); rch = np.ptp(zb[tail[hv < .1] < .05][:, 2]); chest = (1 - hd) * bodyf * ss(-.02, .22, front + .22 * edge) * ss(zf - .42 * rch, zf - .30 * rch, z) * ss(.36, .42, y + .06 * edge)
    neck = ss(.05, .5, hd) * (1 - ss(.9, 1, hd)) * ss(-.05, .2, front + .2 * edge); ym = np.clip(np.maximum(np.maximum(face, chest), neck), 0, 1); out = mix(ink, mix(np.tile(YEL, (len(P), 1)), YEL2, ss(.4, .8, noise(P, 6, 5)) * .7), ss(.35, .55, ym))
    hem = (1 - hd) * bodyf * ss(.10, .26, ym) * ss(.46, .32, ym); lowhem = (1 - hd) * bodyf * ss(-.02, .22, front) * ss(zf - .42 * rch, zf - .30 * rch, z) * ss(.335, .355, y + .06 * edge) * ss(.40, .375, y + .06 * edge); out = mix(out, RED, np.clip(np.maximum(hem, lowhem), 0, 1))
    # lime rings round the eyes with a turquoise edge
    for c, r in E:
        d = np.linalg.norm((P - c) * (1, 1, .55), axis=1) / r; k = hd * (z > ez - 1.6 * r); out = mix(out, LIME, ss(1.62, 1.50, d + .10 * edge) * k); out = mix(out, TURQ, ss(1.78, 1.70, d + .10 * edge) * ss(1.50, 1.56, d + .10 * edge) * k * .9)
    # ears: lime to orange, red tips
    if (ev > .5).any(): ey0, ey1 = np.quantile(V[ev > .5][:, 1], (.05, .995)); u = (P[:, 1] - ey0) / (ey1 - ey0) + .10 * edge; e = mix(np.tile(LIME, (len(P), 1)), ORA, ss(.38, .50, u)); e = mix(e, RED, ss(.70, .80, u)); out = mix(out, e, ss(.35, .6, er) * ss(.10, .22, u))
    # tail: the beak
    q = tl + .06 * edge; beak = mix(np.tile(LIME, (len(P), 1)), LIME2, ss(.3, .7, noise(P, 5, 6))); beak = mix(beak, ORA, ss(.05, .35, np.sin(P[:, 1] * 9 + P[:, 2] * 11 + 4 * wob)) * ss(.36, .46, q)); beak = mix(beak, TURQ, ss(.62, .72, noise(P, 10, 7)) * ss(.42, .5, q) * ss(.80, .70, q)); beak = mix(beak, RED, ss(.80, .84, q)); out = mix(out, beak, ss(.30, .34, q)); out = mix(out, RED, ss(.24, .27, q) * ss(.32, .29, q))
    out = mix(out, RED, bodyf * (1 - hd) * ss(-.35, -.7, front) * ss(.40, .46, y) * ss(.62, .56, y) * ss(.55, .3, np.abs(P[:, 0]) / (np.abs(zb[:, 0]).max() + 1e-6)))      # under the tail
    # feet
    leg = (1 - hd) * (tl < .02); fy = y + .02 * edge; out = mix(out, BLUE, leg * ss(.115, .095, fy)); out = mix(out, LIME, leg * ss(.135, .125, fy) * ss(.095, .11, fy)); out = mix(out, TURQ, leg * ss(.05, .02, fy) * .6)
    # the old markings stay as soft light and shade; nose, inner ears and toe beans keep their pink
    lum = C @ (.3, .59, .11); r = np.clip((lum + .16) / (np.median(lum) + .16), .4, 1.7); out *= np.where(r > 1, 1 + (r - 1) * .12, r ** .30)[:, None]
    R, G, B = C.T; pink = ss(.10, .20, R - G) * ss(.02, .09, B - G) * ss(.45, .6, R) * ss(.36, .46, G) * (cid not in PINK) * ((er > .5) | (hd > .5) & (np.abs(P[:, 0]) < .5 * er_) & (P[:, 1] < eyy) & (z > ez) | (P[:, 1] < .05 * V[:, 1].max()) & (N[:, 1] < -.6)); out = mix(np.clip(out, 0, 1), C, pink)
    im = np.zeros((TEX, TEX, 3), np.float32); im[got] = out; im[~got] = INK2; np.save(os.path.join(OUT, cid + ".npy"), (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8))
if __name__ == "__main__":
    A = sys.argv[1:]; n = 1; os.makedirs(OUT, exist_ok=True)
    if "-j" in A: i = A.index("-j"); n = int(A[i + 1]); del A[i:i + 2]
    ids = [os.path.basename(p)[:-4] for p in sorted(glob.glob(os.path.join(HERE, "out", "*.glb")))] if A == ["all"] else A
    ids = [c for c in ids if not c.startswith("beach_")]
    if n > 1:
        from multiprocessing import Pool
        with Pool(n) as p: p.map(bake, ids, 1)
    else:
        for c in ids: bake(c)
    print("toucan coats", len(ids))
