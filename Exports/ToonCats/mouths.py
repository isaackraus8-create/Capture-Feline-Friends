# python mouths.py <Id>... : how much of the open mouth (and the snarl) is buried under the muzzle, seen from the front (percent)
import sys, numpy as np; ids = sys.argv[1:]; sys.argv = ["x"]; sys.path.insert(0, "."); from lids import load
def hid(o, name):
    V, F = o[name]; S, G = o["FurToy"]; e = o["Eye"][0].mean(0); f = np.array([0, 0, np.sign(e[2])]); lo, hi = V.min(0) - .02, V.max(0) + .02; T = S[G]; T = T[np.all(T.max(1)[:, :2] > lo[:2], 1) & np.all(T.min(1)[:, :2] < hi[:2], 1)]
    w = np.array([[i / 6, j / 6, 1 - (i + j) / 6] for i in range(7) for j in range(7 - i)]); P = np.einsum("kc,tcx->tkx", w, V[F]).reshape(-1, 3); a = np.linalg.norm(np.cross(V[F][:, 1] - V[F][:, 0], V[F][:, 2] - V[F][:, 0])[:, 2:], axis=1); W = np.repeat(a, len(w)); best = np.full(len(P), -np.inf)
    for A, B, C in T:
        N = np.cross(B - A, C - A); d = N[2] * f[2]
        if abs(d) < 1e-14: continue
        t = ((A - P) @ N) / d; Q = P + t[:, None] * f; ok = np.all([np.cross(y - x, Q - x) @ N >= -1e-14 for x, y in ((A, B), (B, C), (C, A))], 0); best = np.where(ok, np.maximum(best, t), best)
    return 100 * W[best > 0].sum() / W.sum()
if __name__ == "__main__":
    for c in ids:
        o = load("out/%s.glb" % c); print("%-20s open %3.0f%%%s" % (c, hid(o, "MouthOpen"), "  snarl %3.0f%%" % hid(o, "MouthSnarl") if "MouthSnarl" in o else ""))
