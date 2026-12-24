# python lids.py <Id>... : how far each eye pokes through the half-closed and angry lids (model units / head size; 0 = clean)
import sys, json, struct, numpy as np
CT = {5120: "i1", 5121: "u1", 5122: "i2", 5123: "u2", 5125: "u4", 5126: "f4"}; NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
def load(p):
    b = open(p, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); d = b[28 + n:]; o = {}
    def acc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; return np.frombuffer(d, "<" + CT[a["componentType"]], a["count"] * NC[a["type"]], v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(a["count"], -1)
    for m in j["nodes"]:
        if "mesh" in m:
            for q in j["meshes"][m["mesh"]]["primitives"]: o[m["name"].split("_")[0]] = (acc(q["attributes"]["POSITION"]).astype(float), acc(q["indices"]).reshape(-1, 3).astype(int))
    return o
def poke(eye, lid):
    V, F = eye; L, G = lid; g = [(i, j) for i in range(7) for j in range(7 - i)]; w = np.array([[i / 6, j / 6, 1 - (i + j) / 6] for i, j in g]); worst = 0; hit = tot = 0
    for sx in (1, -1):
        f = F[(V[F].mean(1)[:, 0] * sx) > 0]; h = G[(L[G].mean(1)[:, 0] * sx) > 0]; T = L[h]; fn = np.cross(V[f][:, 1] - V[f][:, 0], V[f][:, 2] - V[f][:, 0]).sum(0); n = fn / np.linalg.norm(fn)
        if n @ V[f].mean((0, 1)) * 1 and n[2] * np.sign(V[f].mean((0, 1))[2]) < 0: n = -n
        P = np.einsum("kc,tcx->tkx", w, V[f]).reshape(-1, 3); a, b, c = T[:, 0], T[:, 1], T[:, 2]; best = np.full(len(P), -np.inf)
        for A_, B, C in zip(a, b, c):
            N = np.cross(B - A_, C - A_); dn = N @ n
            if abs(dn) < 1e-12: continue
            t = ((A_ - P) @ N) / dn; Q = P + t[:, None] * n; s = [np.cross(y - x, Q - x) @ N for x, y in ((A_, B), (B, C), (C, A_))]; ok = np.all(np.array(s) >= -1e-12, 0); best = np.where(ok, np.maximum(best, t), best)
        m = np.isfinite(best); tot += m.sum(); bad = m & (best < 0); hit += bad.sum(); worst = max(worst, float(-(best[m].min())) if m.any() else 0)
    return worst, hit / max(tot, 1)
for c in sys.argv[1:]:
    o = load("out/%s.glb" % c); k = np.ptp(o["Eye"][0][:, 1]); r = [poke(o["Eye"], o[x]) for x in ("LidHalf", "LidAngry")]; print("%-18s half %.3f %3.0f%%  angry %.3f %3.0f%%" % (c, r[0][0] / k, r[0][1] * 100, r[1][0] / k, r[1][1] * 100))
