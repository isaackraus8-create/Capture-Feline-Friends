# python tris.py : triangles of every new cat (all pieces / what shows with open eyes)
import sys; sys.path.insert(0, "."); ids = open("ids.txt").read().split(); a = sys.argv; sys.argv = ["x"]; from lids import load; r = []
for c in ids:
    o = load("out/%s.glb" % c); r.append((sum(len(f) for _, f in o.values()), sum(len(f) for n, (_, f) in o.items() if n in ("FurToy", "Eye", "Acc", "Glow")), c))
r.sort(); n = len(r); print("mean all %.0f shown %.0f" % (sum(x[0] for x in r) / n, sum(x[1] for x in r) / n), "min", r[0], "max", r[-3:])
