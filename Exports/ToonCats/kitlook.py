# blender -b -P kitlook.py -- <Id>... : draws every resting pose of out/rest_<Id>.txt (side, behind, front) into renders/rest_<Id>.png and measures
# how much the skin of the hind legs is stretched or crushed: share of edges longer than x1.8 / shorter than x0.4, and the worst
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rest as r
def read(m, f):
    m.last = {}
    for t in open(f).read().split("|"):
        n, b = t.split("="); a = {}
        for x in b.strip().split(";")[1:]: k, v = x.split(":"); a[k] = tuple(map(float, v.split(",")))
        q, _, _ = m.bend(a, m.v, None, m.w); m.last[n] = (a, np.sort(q[:, 1])[12])
def edges(m):
    import bpy; o = [o for o in bpy.data.objects if o.name.startswith("FurToy")][0]; e = np.array([x.vertices[:] for x in o.data.edges]); L = np.linalg.norm(m.V[e[:, 0]] - m.V[e[:, 1]], axis=1); hs = [m.ix[k + s] for k in ("Thigh", "Shin", "Hock", "PawB") for s in "LR"]; return e, L, (m.W[e][:, :, hs].sum(2).max(1) > .3) & (L > .05)
if __name__ == "__main__":
    r.VIEWS = ((90, .12), (145, .3), (35, .4))
    for c in r.IDS:
        m = r.Mesh(c); read(m, os.path.join(r.HERE, "out", "rest_%s.txt" % c)); e, L, k = edges(m)
        for n, (a, low) in m.last.items():
            q, _, _ = m.bend(a, m.V, None, m.W); s = (np.linalg.norm(q[e[:, 0]] - q[e[:, 1]], axis=1) / np.maximum(L, 1e-6))[k]; print("SKIN %s %-5s long %.1f%% short %.1f%% worst %.1f" % (c, n, 100 * (s > 1.8).mean(), 100 * (s < .4).mean(), s.max()), flush=True)
        r.sheet(c, m)
