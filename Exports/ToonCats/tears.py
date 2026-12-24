# python tears.py [Id...]: finds accessories whose pieces touch in the rest pose but hang on different bones (they come apart when the cat sits).
# For every finished cat: how many touching points of Acc / Glow / Metal / Gem would drift apart, and how strongly (1 = completely other bones).
import sys, os, glob, numpy as np
ids = sys.argv[1:]; sys.argv = ["x", "none"]
from legs import Glb, HERE
from collections import defaultdict
def one(f):
    G = Glb(f); g = G.g; out = []
    for n in g["nodes"]:
        if "mesh" not in n or not n["name"].split(".")[0] in ("Acc", "Glow", "Metal", "Gem"): continue
        J = len(g["skins"][n.get("skin", 0)]["joints"])
        for p in g["meshes"][n["mesh"]]["primitives"]:
            a = p["attributes"]
            if "JOINTS_0" not in a: continue
            P = G.get(a["POSITION"]).reshape(-1, 3); j = G.get(a["JOINTS_0"]).reshape(-1, 4).astype(int); w = G.get(a["WEIGHTS_0"]).reshape(-1, 4).astype(float); w /= np.maximum(w.sum(1, keepdims=True), 1e-9)
            W = np.zeros((len(P), J)); [np.add.at(W, (np.arange(len(P)), j[:, k]), w[:, k]) for k in range(4)]; d = defaultdict(list)
            for i, k in enumerate(map(tuple, np.round(P * 2000).astype(int))): d[k].append(i)
            t = [np.abs(W[v] - W[v[0]]).sum(1).max() / 2 for v in d.values() if len(v) > 1]; t = [x for x in t if x > .12]
            if t: out.append("%s %d points, worst %.2f" % (n["name"], len(t), max(t)))
    return out
for f in ([os.path.join(HERE, "out", i + ".glb") for i in ids] or sorted(glob.glob(HERE + "/out/*.glb"))):
    r = one(f)
    if r: print(os.path.basename(f)[:-4], "|", "; ".join(r))
