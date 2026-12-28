# The manes' colour (owner request 2026-12-27): the paint only covered the locks themselves, so the crown and the seams between them kept the body's colour.
# blender -b --factory-startup -P manefix.py -- ids... (none: only lists the cats with a mane) -> out/fix/<Id>.png (the same UV layout: only the picture changes)
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); IDS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; sys.argv = ["toon", "--"]
import numpy as np, toon, beach, struct, json; from gem import save
nss, field = toon.nss, toon.field; TEX = beach.TEX
def normals(path):
    d = open(path, "rb").read(); n = struct.unpack("<I", d[12:16])[0]; j = json.loads(d[20:20 + n]); b = d[28 + n:]; p = next(m for m in j["meshes"] if m["name"].startswith("FurToy"))["primitives"][0]; a = j["accessors"][p["attributes"]["NORMAL"]]; v = j["bufferViews"][a["bufferView"]]
    return np.frombuffer(b, np.float32, a["count"] * 3, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, 3).astype(float)
def full(s, o, k):
    c = s.cat; p = o["p"]
    if c.a["mane"] < .3: return 0 * p[:, 0]
    if o["head"]:
        if c.a["mane"] < .8: return 0 * p[:, 0]
        q = o["q"]; ear = np.max([(p - c.EARS[i][0]) @ c.EARS[i][1] for i in (1, -1)], axis=0); near = np.min([sh.d(p) for sh, _ in c.headmane()], axis=0)      # (over the ears' feet only the locks between and behind them)
        return nss(-.1, .25, q[:, 2] + .25 * np.abs(q[:, 0])) * np.maximum(ear < .6, nss(.75, .5, near))
    return nss(.45, .2, field(c.maneshape(), p)) * (1 - o["tail"])
def spec(cid):
    s = dict(toon.cats.CATS[cid]); s.update(toon.TWEAK.get(cid, {}).get("spec", {})); return s
def fix(cid):
    path = os.path.join(HERE, "out", cid + ".glb"); V, uv, F, J, W, names, old = beach.glb(path); N = normals(path); f = np.array([1, 1, -1.]); V = V * 10 * f; N = N * f; px = uv * TEX; im = old[..., :3].astype(float).copy()
    if im.max() > 1.5: im /= 255
    _, same = np.unique(np.round(V * 500).astype(int), axis=0, return_inverse=True); same = same.ravel(); par = np.arange(same.max() + 1)
    G = same[F]
    while True:                                                             # (the head and the body are two separate pieces)
        m = par[G].min(1); new = par.copy(); [np.minimum.at(new, G[:, i], m) for i in range(3)]; new = new[new]
        if (new == par).all(): break
        par = new
    part = par[same]; big = [k for k in np.unique(part) if (part == k).sum() > 200]; hd = min(big, key=lambda k: V[part == k][:, 2].mean()) if len(big) > 1 else None
    head = part == hd; print("PARTS", cid, [(int((part == k).sum()), V[part == k].min(0).round(1).tolist(), V[part == k].max(0).round(1).tolist()) for k in big], flush=True)
    s = spec(cid); cat = toon.Toon(toon.design(cid)); cat.id = cid; coat = toon.ToonCoat(cat, s, V[head], V[~head])
    s1 = dict(s); cl = list(s.get("coat", [])); s1["coat"] = [x for x in cl if x[0] == "earback"] + [x for x in cl if x[0] != "earback"]; coat1 = toon.ToonCoat(cat, s1, V[head], V[~head])      # (the ears' own colour ran over the crown)
    P = np.zeros((TEX, TEX, 3)); Q = np.zeros((TEX, TEX, 3)); H = np.full((TEX, TEX), -1); own = np.zeros((TEX, TEX), bool)
    for t in F:
        a, b, c = q = px[t]; x0, y0 = np.maximum(np.floor(q.min(0) - 3).astype(int), 0); x1, y1 = np.minimum(np.ceil(q.max(0) + 3).astype(int), TEX); d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if x1 <= x0 or y1 <= y0 or abs(d) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); w1 = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; w2 = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d; w0 = 1 - w1 - w2
        lo = np.minimum(np.minimum(w0, w1), w2); L = max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)); o = own[y0:y1, x0:x1]; inn = lo >= -1e-6; ins = inn | ((lo > -2.5 * L / abs(d)) & ~o); w = np.stack([w0, w1, w2], -1)
        P[y0:y1, x0:x1][ins] = (w @ V[t])[ins]; Q[y0:y1, x0:x1][ins] = (w @ N[t])[ins]; H[y0:y1, x0:x1][ins] = head[t[0]]; o[inn] = True
    moved = 0
    for h in (0, 1):
        on = H == h; p, n = P[on], Q[on]; n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); ao = np.full(len(p), .9); was = toon.ToonCoat.m_mane
        c0 = coat.colour(p, n, bool(h), ao); toon.ToonCoat.m_mane = full; c1 = coat1.colour(p, n, bool(h), ao); toon.ToonCoat.m_mane = was
        err = np.abs(im[on] - c0).mean(); k = np.abs(c1 - c0).max(1) > .01; im[on] = np.where(k[:, None], np.clip(im[on] * np.clip((c1 + .01) / (c0 + .01), 0, 6), 0, 1) * .5 + .5 * np.clip(c1 * (im[on].mean(1) / np.maximum(c0.mean(1), .03)).clip(.7, 1.1)[:, None], 0, 1), im[on]); moved += k.sum(); print("PART", cid, h, "difference to the old paint %.3f" % err, "repainted", int(k.sum()), "of", len(p), flush=True)
    os.makedirs(os.path.join(HERE, "out", "fix"), exist_ok=True); save(os.path.join(HERE, "out", "fix", cid + ".png"), (im.clip(0, 1) * 255 + .5).astype(np.uint8)); print("FIXED", cid, int(moved), flush=True)
if not IDS:
    for c in sorted(toon.cats.CATS):
        try:
            a = toon.design(c)
            if a["mane"] >= .3: print("MANE", c, a["mane"], [x for x in spec(c).get("coat", []) if x[0] == "mane"], os.path.exists("out/%s.glb" % c))
        except Exception as e: print("ERR", c, repr(e))
for c in IDS:
    try: fix(c)
    except Exception: import traceback; print("FAILED", c); traceback.print_exc()
