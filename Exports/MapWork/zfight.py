# Finds flickering faces: two pieces of a model whose faces lie in one plane, look the same way, overlap and can be seen.
# Run: blender -b --factory-startup -P zfight.py -- home_a [Names]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
A_ = sys.argv[sys.argv.index("--") + 1:]; sys.argv = sys.argv[:sys.argv.index("--") + 1]
import importlib, math, numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
mod = importlib.import_module(A_[0]); MK = {**getattr(mod, "OUT", {}), **getattr(mod, "SETS", {}), **getattr(mod, "C", {})} if A_[0] in ("home_c", "home_out") else mod.MK
GAP, AREA = .012, .03
def clip(p, q):
    def ar(a): return sum(a[i][0] * a[(i + 1) % len(a)][1] - a[(i + 1) % len(a)][0] * a[i][1] for i in range(len(a))) / 2
    if ar(q) < 0: q = q[::-1]
    for i in range(len(q)):
        a, b = q[i], q[(i + 1) % len(q)]; f = lambda t: (b[0] - a[0]) * (t[1] - a[1]) - (b[1] - a[1]) * (t[0] - a[0]); o = []
        for j in range(len(p)):
            s, e = p[j], p[(j + 1) % len(p)]; fs, fe = f(s), f(e)
            if fs >= 0: o.append(s)
            if (fs >= 0) != (fe >= 0): t = fs / (fs - fe); o.append((s[0] + t * (e[0] - s[0]), s[1] + t * (e[1] - s[1])))
        p = o
        if len(p) < 3: return 0, None
    return abs(ar(p)), (sum(x for x, _ in p) / len(p), sum(y for _, y in p) / len(p))
RAYS = [V((math.sqrt(1 - z * z) * math.cos(i * 2.4), math.sqrt(1 - z * z) * math.sin(i * 2.4), z)) for i in range(30) for z in (1 - (i + .5) / 32,)]
def check(m):
    F = []; vs = []; fs = []
    for n, L in m.L.items():
        par = list(range(len(L["v"])))
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        for f in L["f"]:
            for v in f[1:]: par[find(v)] = find(f[0])
        b = len(vs); vs += [V(v) for v in L["v"]]
        for f, c in zip(L["f"], L["c"]):
            fs.append([b + i for i in f]); P = np.array([L["v"][i] for i in f]); nn = np.zeros(3)
            for i in range(1, len(P) - 1): nn += np.cross(P[i] - P[0], P[i + 1] - P[0])
            a = np.linalg.norm(nn) / 2
            if a > AREA and len(f) < 5: F.append((nn / (2 * a), P, b + find(f[0]), np.mean([np.asarray(k, float) for k in c], 0), n))
    if not F: return
    N = np.array([f[0] for f in F]); D = np.array([f[0] @ f[1][0] for f in F]); lo = np.array([f[1].min(0) for f in F]); hi = np.array([f[1].max(0) for f in F]); C = np.array([f[2] for f in F]); K = np.array([f[3] for f in F]); tree = BVHTree.FromPolygons(vs, fs); out = {}
    for i in range(len(F)):
        j = np.nonzero((N[i + 1:] @ N[i] > .9996) & (abs(D[i + 1:] - D[i]) < GAP) & (C[i + 1:] != C[i]) & (lo[i + 1:] < hi[i] + .001).all(1) & (hi[i + 1:] > lo[i] - .001).all(1) & (abs(K[i + 1:] - K[i]).max(1) > .035))[0] + i + 1
        if not len(j): continue
        n = V(N[i]); u = n.orthogonal().normalized(); w = n.cross(u); pr = lambda P: [(u.dot(V(p)), w.dot(V(p))) for p in P]; q = n.to_track_quat("Z", "Y")
        for k in j:
            a, c = clip(pr(F[i][1]), pr(F[k][1]))
            if a < AREA: continue
            o = u * c[0] + w * c[1] + n * (max(D[i], D[k]) + .02)
            if any(tree.ray_cast(o, q @ d, 60)[0] is None for d in RAYS): key = tuple(round(x, 1) for x in o) if 0 else (int(C[i]), int(C[k])); r = out.setdefault(key, [0, o, F[i][0], F[i][4], F[k][4]]); r[0] += a
    r = sorted(out.values(), key=lambda r: -r[0])
    if r: print("ZF", m.name, len(r), " | ".join("%.2f at %s n %s %s/%s" % (x[0], tuple(round(v, 2) for v in x[1]), tuple(round(float(v), 1) for v in x[2]), x[3], x[4]) for x in r[:6]), flush=True)
for n in A_[1:] or list(MK): check(MK[n]())
print("ZF done", A_[0])
