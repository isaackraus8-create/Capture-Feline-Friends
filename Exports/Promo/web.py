# finds fur that hangs on a left and a right leg at once (it would stretch like a web when the legs part)
import json, struct, glob, os, numpy as np
for f in sorted(glob.glob("../ToonCats/out/*.glb")):
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; g = json.loads(b[20:20 + n]); B = b[28 + n:]
    def acc(i):
        a = g["accessors"][i]; v = g["bufferViews"][a["bufferView"]]; t = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}[a["componentType"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); return np.frombuffer(B, t, a["count"] * k, o).reshape(-1, k)
    J = [g["nodes"][j]["name"] for j in g["skins"][0]["joints"]]; r = []
    m = next(g["meshes"][x["mesh"]] for x in g["nodes"] if x["name"].startswith("FurToy")); p = m["primitives"][0]; j, w, idx = acc(p["attributes"]["JOINTS_0"]), acc(p["attributes"]["WEIGHTS_0"]).astype(float), acc(p["indices"]).reshape(-1, 3)
    if w.max() > 2: w /= w.max()
    side = np.zeros((len(j), len(J))); [np.add.at(side, (np.arange(len(j)), j[:, k]), w[:, k]) for k in range(4)]
    for q in (("Forearm", "PawF"), ("Shin", "Hock", "PawB")):
        L = side[:, [i for i, x in enumerate(J) if x.startswith(q) and x.endswith("L")]].sum(1); R = side[:, [i for i, x in enumerate(J) if x.startswith(q) and x.endswith("R")]].sum(1); r += [int(((L > .05) & (R > .05)).sum()), int((((L[idx] > .5).any(1)) & ((R[idx] > .5).any(1))).sum())]
    if sum(r): print(os.path.basename(f)[:-4], "front mixed verts %d, bridging tris %d | back %d, %d" % tuple(r))
