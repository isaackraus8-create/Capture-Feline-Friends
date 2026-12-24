"""legs.py: separates a cat's left and right legs where the fur grew together (they would stretch like a web when the legs part).
Works on the finished GLB, so looks, texture and poses stay the same.  python legs.py look|fix [Id...]  (fix writes out/<Id>.glb, original kept in out/legs_before/)"""
import json, struct, glob, os, sys, shutil, numpy as np
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); T = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; K = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
class Glb:
    def __init__(s, f):
        b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; s.g = json.loads(b[20:20 + n]); s.B = bytearray(b[28 + n:28 + n + struct.unpack("<I", b[20 + n:24 + n])[0]])
    def get(s, i):
        a = s.g["accessors"][i]; v = s.g["bufferViews"][a["bufferView"]]; assert "byteStride" not in v; return np.frombuffer(bytes(s.B), T[a["componentType"]], a["count"] * K[a["type"]], v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, K[a["type"]]).copy()
    def put(s, i, d):
        a = s.g["accessors"][i]; d = d.astype(T[a["componentType"]]); s.B += b"\0" * (-len(s.B) % 4); v = dict(s.g["bufferViews"][a["bufferView"]], byteOffset=len(s.B), byteLength=d.nbytes); s.g["bufferViews"].append(v); s.B += d.tobytes(); a.update(bufferView=len(s.g["bufferViews"]) - 1, count=len(d)); a.pop("byteOffset", None)
        if "min" in a: a["min"], a["max"] = d.min(0).tolist(), d.max(0).tolist()
    def save(s, f):
        used = {}; B = bytearray()                                  # drop what is no longer used
        for x in s.g["accessors"] + s.g.get("images", []):
            i = x["bufferView"]
            if i not in used: v = s.g["bufferViews"][i]; o = v.get("byteOffset", 0); B += b"\0" * (-len(B) % 4); used[i] = (len(used), dict(v, byteOffset=len(B))); B += s.B[o:o + v["byteLength"]]
            x["bufferView"] = used[i][0]
        s.g["bufferViews"] = [v for _, v in sorted(used.values(), key=lambda q: q[0])]; B += b"\0" * (-len(B) % 4); s.g["buffers"] = [{"byteLength": len(B)}]; j = json.dumps(s.g, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
        open(f, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B))
def weld(P): return np.unique(np.round(P * 20000).astype(np.int64), axis=0, return_inverse=True)[1].ravel()
def load(f):
    G = Glb(f); g = G.g; J = [g["nodes"][j]["name"] for j in g["skins"][0]["joints"]]; p = next(g["meshes"][x["mesh"]] for x in g["nodes"] if x["name"].startswith("FurToy"))["primitives"][0]; at = p["attributes"]; return G, J, p, {k: G.get(i) for k, i in at.items()}, G.get(p["indices"]).reshape(-1, 3)
def sides(A, J, q):
    w = A["WEIGHTS_0"].astype(float); w = w / 255 if w.max() > 2 else w; j = A["JOINTS_0"]; m = lambda e: np.isin(j, [i for i, x in enumerate(J) if x.startswith(q) and x.endswith(e)]); return (w * m("L")).sum(1), (w * m("R")).sum(1), m("L"), m("R")
FRONT, BACK = ("Forearm", "PawF"), ("Shin", "Hock", "PawB")
if __name__ == "__main__" and sys.argv[1] == "look":
    ids = sys.argv[2:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob(HERE + "/out/*.glb"))]
    for c in ids:
        G, J, p, A, I = load(HERE + "/out/" + c + ".glb"); P = A["POSITION"]; u = weld(P); h = P[:, 1].max() - P[:, 1].min(); y0 = P[:, 1].min(); out = []
        for nm, q in (("F", FRONT), ("B", BACK)):
            L, R, _, _ = sides(A, J, q); s = np.where((L > R) & (L > .15), 1, np.where((R > L) & (R > .15), -1, 0)); t = s[I]; br = (t == 1).any(1) & (t == -1).any(1); mx = (L > .02) & (R > .02)
            if not br.any() and not mx.any(): continue
            e = defaultdict(int); keep = {}                         # edge loops around the cut
            for tri in u[I[br]]:
                for a, b in zip(tri, np.roll(tri, -1)): e[(a, b)] += 1
            E = [k for k in e if (k[1], k[0]) not in e]; su = {}; [su.setdefault(a, b) for a, b in zip(u, s)]; same = sum(su[a] == su[b] != 0 for a, b in E); mid = sum(su[a] == 0 or su[b] == 0 for a, b in E); cross = len(E) - same - mid
            f = lambda m: "%.2f-%.2f" % tuple((np.array([P[m, 1].min(), P[m, 1].max()]) - y0) / h) if m.any() else "-"
            out.append("%s cut %d at %s rim same/mid/cross %d/%d/%d mixed %d at %s maxmix %.2f" % (nm, br.sum(), f(np.isin(np.arange(len(P)), I[br])), same, mid, cross, mx.sum(), f(mx), np.minimum(L, R).max()))
        if out: print(c, " | ".join(out))
LOW = .13                                                          # share of the height below which legs must be apart (above it they join the belly, as they should)
def fix(c):
    f = HERE + "/out/" + c + ".glb"; bk = HERE + "/out/legs_before/"; os.makedirs(bk, exist_ok=True); src = bk + c + ".glb"
    if not os.path.exists(src): shutil.copy2(f, src)
    G, J, p, A, I = load(src); P = A["POSITION"]; y0 = P[:, 1].min(); h = P[:, 1].max() - y0; low = (P[:, 1] - y0) / h < LOW; W = A["WEIGHTS_0"]; assert W.dtype == np.float32; info = []
    for q in (FRONT, BACK):
        L, R, mL, mR = sides(A, J, q); u = weld(P); n0 = len(I); mid = (P[L > .9, 0].mean() + P[R > .9, 0].mean()) / 2; sg = np.sign(P[L > .9, 0].mean() - mid); leg = L + R > .15
        d = L - R; near = np.where(np.abs(d) > .1, d, (P[:, 0] - mid) * sg); near = (np.bincount(u, near) / np.bincount(u))[u]; s = np.where(leg & low, np.where(near >= 0, 1, -1), 0)
        W[(s == 1)[:, None] & mR] = 0; W[(s == -1)[:, None] & mL] = 0; t = s[I]; br = (t == 1).any(1) & (t == -1).any(1); W /= np.maximum(W.sum(1, keepdims=True), 1e-9)
        if not br.any(): continue
        I = I[~br]; e = defaultdict(int); rim = {}
        for t_ in u[I]:
            for a, b in zip(t_, np.roll(t_, -1)): e[(a, b)] += a != b
        for (a, b), k in list(e.items()): [rim.setdefault(b, []).append(a) for _ in range(k - e.get((b, a), 0))]   # open edges, turned round so the patches face outward
        first = {}; [first.setdefault(x, i) for i, x in enumerate(u)]; loops = []
        while rim:
            a = next(iter(rim)); lp = [a]
            while True:
                b = rim[lp[-1]].pop(); rim[lp[-1]] or rim.pop(lp[-1])
                if b in lp: k = lp.index(b); loops.append(lp[k:]); lp = lp[:k + 1]
                else: lp.append(b)
                if lp[-1] not in rim: break
        for lp in loops:
            if len(lp) < 3: continue
            i = np.array([first[x] for x in lp]); Q = P[i]; cen = Q.mean(0); nn = np.cross(Q - cen, np.roll(Q, -1, 0) - cen).sum(0); nn /= np.linalg.norm(nn) + 1e-12; m = len(P); j = i[np.argmin(np.abs(P[i, 1] - cen[1]))]
            for k in A: A[k] = np.concatenate([A[k], A[k][i], A[k][j:j + 1]])
            P = A["POSITION"]; W = A["WEIGHTS_0"]; P[-1] = cen; A["TEXCOORD_0"][m:] = A["TEXCOORD_0"][j]
            if "NORMAL" in A: e = P[m:m + len(i)] - cen; e /= np.linalg.norm(e, axis=1, keepdims=True) + 1e-9; e = nn + .35 * e; A["NORMAL"][m:-1] = e / np.linalg.norm(e, axis=1, keepdims=True); A["NORMAL"][-1] = nn
            I = np.concatenate([I, [[m + k, m + (k + 1) % len(i), m + len(i)] for k in range(len(i))]]); low = np.concatenate([low, np.ones(len(i) + 1, bool)])
        info.append("%s cut %d, patches %s" % (q[0], n0 - len(I) + sum(map(len, loops)), [len(x) for x in loops]))
        L, R, mL, mR = sides(A, J, q); assert not ((L > .01) & (R > .01) & low).any()
        u = weld(P); e = defaultdict(int)
        for t_ in u[I]:
            for a, b in zip(t_, np.roll(t_, -1)): e[(a, b)] += a != b
        info.append("open edges %d" % sum((b, a) not in e for a, b in e))
    for k, v in A.items(): G.put(p["attributes"][k], v)
    G.put(p["indices"], I.reshape(-1, 1)); G.save(f); print(c, "tris", len(I), *info, flush=True)
if __name__ == "__main__" and sys.argv[1] == "fix":
    for c in sys.argv[2:]: fix(c)
