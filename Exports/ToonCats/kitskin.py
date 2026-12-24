"""kitskin.py: evens out how a kitten's skin follows its legs, so fur tips and the haunch move with the fur around them instead of being pulled out.
Works on the finished GLB (looks, texture, triangles stay the same).  python kitskin.py Id...   (original kept in out/kit_new/)"""
import sys, os, shutil, numpy as np, legs
O = os.path.join(legs.HERE, "out"); ROUNDS, HIND = 20, ("Thigh", "Shin", "Hock", "UpperArm", "Forearm")
for c in sys.argv[1:]:
    src = O + "/kit_new/" + c + ".glb"; os.path.exists(src) or shutil.copy2(O + "/" + c + ".glb", src)
    G, J, p, A, I = legs.load(src); P = A["POSITION"]; W = A["WEIGHTS_0"].astype(float); W = W / 255 if W.max() > 2 else W; u = legs.weld(P); n = u.max() + 1
    D = np.zeros((n, len(J))); cnt = np.bincount(u); [np.add.at(D, (u, A["JOINTS_0"][:, k]), W[:, k]) for k in range(4)]; D /= cnt[:, None]; D /= D.sum(1, keepdims=True); D0 = D.copy()
    e = np.concatenate([u[I][:, [0, 1]], u[I][:, [1, 2]], u[I][:, [2, 0]]]); e = np.unique(np.sort(np.concatenate([e, e[:, ::-1]]), axis=1), axis=0); e = e[e[:, 0] != e[:, 1]]; e = np.concatenate([e, e[:, ::-1]]); deg = np.maximum(np.bincount(e[:, 0], minlength=n), 1)[:, None]
    def avg(X): S = np.zeros_like(X); np.add.at(S, e[:, 0], X[e[:, 1]]); return S / deg
    h = np.clip(D[:, [i for i, x in enumerate(J) if x.startswith(HIND)]].sum(1) * 2, 0, 1)[:, None]      # how much this skin belongs to a leg
    for _ in range(6): h = np.maximum(h, avg(h))
    h *= np.clip(1.3 - 1.3 * D[:, [i for i, x in enumerate(J) if x.startswith("Paw")]].sum(1), 0, 1)[:, None]      # paws stay firm
    for _ in range(ROUNDS): D += .6 * h * (avg(D) - D)
    od = np.argsort(-D, axis=1)[:, :4]; w = np.take_along_axis(D, od, 1); w[w < .01] = 0; w /= w.sum(1, keepdims=True); A["JOINTS_0"] = od[u]; A["WEIGHTS_0"] = (np.round(w[u] * 255) if G.g["accessors"][p["attributes"]["WEIGHTS_0"]]["componentType"] == 5121 else w[u])
    for k in ("JOINTS_0", "WEIGHTS_0"): G.put(p["attributes"][k], A[k])
    G.save(O + "/" + c + ".glb"); print("KITSKIN", c, "changed %.0f%% of the skin" % (100 * (np.abs(D - D0).max(1) > .05).mean()))
