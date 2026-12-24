# blender -b -P pose.py -- <Id> ... : puts each out/<Id>.glb in the game's sitting and lying poses (Config.CatMotion.Long),
# finds the body pitch that puts front and back on the ground together for this cat's own proportions, how low its head
# goes when it sleeps, and the exact points that touch the ground. Adds "contacts" and "pose" to out/<Id>.json.
import bpy, sys, os, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import poses; ids = sys.argv[sys.argv.index("--") + 1:]
S = lambda v: np.array([v[0], v[2], v[1]]) * 10      # Blender -> studs (x side, y up, z back)
def R(p, y=0, r=0):
    cp, sp, cy, sy, cr, sr = math.cos(p), math.sin(p), math.cos(y), math.sin(y), math.cos(r), math.sin(r)
    return np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]])
def load(cid):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, "out", cid + ".glb"))
    arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]; fur = [o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith("FurToy")][0]
    P = {b.name: S(arm.matrix_world @ b.head_local) for b in arm.data.bones}; par = {b.name: b.parent.name if b.parent else None for b in arm.data.bones}; order = [b.name for b in arm.data.bones]
    order.sort(key=lambda n: len(list(iter(chain(par, n)))))
    V = np.array([S(fur.matrix_world @ v.co) for v in fur.data.vertices]); g = [x.name for x in fur.vertex_groups]; W = np.zeros((len(V), len(order))); ix = {n: i for i, n in enumerate(order)}
    for i, v in enumerate(fur.data.vertices):
        for e in v.groups:
            if g[e.group] in ix: W[i, ix[g[e.group]]] = e.weight
    W /= np.maximum(W.sum(1), 1e-9)[:, None]; return P, par, order, V, W
def chain(par, n):
    while n: yield n; n = par[n]
def fk(P, par, order, a):
    M = {}
    for n in order:
        r = R(*a.get(n, (0,))); t = P[n] - r @ P[n]; p = M.get(par[n]); M[n] = (r, t) if p is None else (p[0] @ r, p[0] @ t + p[1])
    return M
def both(d):
    o = {}
    for k, v in d.items():
        if k.endswith("*"): o[k[:-1] + "L"] = (v,); o[k[:-1] + "R"] = (v,)
        else: o[k] = v if isinstance(v, tuple) else (v,)
    return o
sit = lambda r: both({"Root": r, "UpperArm*": -r - .1, "PawF*": .1, "Thigh*": 1.545 - r, "Shin*": -1.61, "Hock*": 1.72, "PawB*": -1.655})
lie = lambda r, nk=None: both({"Root": r, "UpperArm*": -1.19 - r, "Forearm*": 2.82, "PawF*": -1.63, "Thigh*": 1.15 - r, "Shin*": -1.92, "Hock*": 2.425, "PawB*": -1.655, **({} if nk is None else {"Neck": (nk, .12, 0), "Head": (.6, .15, .12)})})
def run(cid):
    P, par, order, V, W = load(cid); dom = np.array(order)[W.argmax(1)]
    is_ = lambda *k: np.array([any(d.startswith(q) for q in k) for d in dom]); FR, RE, HD = is_("Forearm", "PawF"), is_("Hips", "Thigh", "Shin", "Hock", "PawB"), is_("Head")
    FL = is_("Forearm", "PawF", "UpperArm", "Shoulder", "Chest")
    def posed(a, k=None):
        M = fk(P, par, order, a); v, w = (V, W) if k is None else (V[k], W[k]); o = np.zeros_like(v)
        for i, n in enumerate(order):
            u = w[:, i] > .001
            if u.any(): o[u] += w[u, i][:, None] * (v[u] @ M[n][0].T + M[n][1])
        return o, M
    low = lambda y: np.sort(y)[min(14, len(y) - 1)]                      # (a few soft fur tips may dip into the grass)
    def solve(f, a, b):
        fa, fb = f(a), f(b)
        if (fa > 0) == (fb > 0): return a if abs(fa) < abs(fb) else b
        for _ in range(16):
            m = (a + b) / 2; fm = f(m)
            if (fm > 0) == (fa > 0): a = m
            else: b = m
        return (a + b) / 2
    ds = lambda r: low(posed(sit(r), FR)[0][:, 1]) - low(posed(sit(r), RE)[0][:, 1]); dl = lambda r: low(posed(lie(r), FL)[0][:, 1]) - low(posed(lie(r), RE)[0][:, 1])
    rs, rl = solve(ds, .5, 1.25), solve(dl, -.2, .3); con = []; ln = np.linalg.norm(P["Head"] - P["Tail1"]); G = {}
    for nm, a, front in (("sit", sit(rs), FR), ("lie", lie(rl), FL)):
        o, M = posed(a)
        for k in (front, RE):
            i = np.nonzero(k)[0]; i = i[np.argsort(o[i, 1])[min(14, len(i) - 1)]]; r, t = M[dom[i]]; q = r.T @ (o[i] - t); q[1] = max(q[1], .02); con.append((dom[i], q))
        G[nm] = min(low(o[front | RE][:, 1]), 1e9)
    nk = solve(lambda n: low(posed(lie(rl, n), HD)[0][:, 1]) - (G["lie"] + .15), -1.35, 0)
    for b in ("PawFL", "PawBL"): con.append((b, np.array([P[b][0], 0, P[b][2]])))
    err = {}
    for nm, a in (("sit", sit(rs)), ("lie", lie(rl))): M = fk(P, par, order, a); err[nm] = round(float(min((M[b][0] @ q + M[b][1])[1] for b, q in con) - G[nm]), 2)
    # the other sleeping poses (poses.py): how far the head comes up off the shoulder on its side, and how high the root sits in each
    p = os.path.join(HERE, "out", cid + ".json"); j = json.load(open(p)); BD = is_("Chest", "Spine", "Hips"); side = lambda y: posed(poses.pose("Side", rl, nk, P, j["tailtip"], y))[0][:, 1]
    sy = solve(lambda y: low(side(y)[HD]) - low(side(y)[BD]), -.75, .1); hs = [-low(posed(poses.pose("Curl", rl, nk, P, j["tailtip"]))[0][:, 1]) / ln, -low(side(sy)) / ln]; j["side"] = round(sy, 3); j["sleep"] = "%.3f,%.3f,%.3f" % (hs[0], hs[1], sy)
    j["contacts"] = ";".join("%s:%.3f,%.3f,%.3f" % (b, *(q / ln)) for b, q in con[:4]); j["pose"] = "%.3f,%.3f,%.3f" % (rs, rl, nk); json.dump(j, open(p, "w"))
    print("POSE %s sit %.2f gap %.2f | lie %.2f gap %.2f | neck %.2f | sleep %s | contact error %s" % (cid, rs, ds(rs), rl, dl(rl), nk, j["sleep"], err))
for c in ids:
    try: run(c)
    except Exception as e: import traceback; print("POSEFAIL", c, e); traceback.print_exc()
