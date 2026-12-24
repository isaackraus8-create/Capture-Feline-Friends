# The second icon sheet (2026-12-23): 4 x 1 icons of 128 px -> out/ui/icons2.png. blender -b --factory-startup -P icons2.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons; from icons import *
import bats
def cog(m):
    o = []
    for i in range(8):
        for d, r in ((-.24, .92), (-.17, 1.28), (.17, 1.28), (.24, .92)): a = PI * 2 * i / 8 + d; o.append((r * math.cos(a), r * math.sin(a)))
    block(m, o, .55, (0, .28, 0), FRONT, bevel=.10, **G3("lilac")); disc(m, .62, .12, (0, -.24, 0), 24, .05, **CREAM); pawp(m, .42, (0, -.34, 0), h=.08, n=10, **PI_)
def baticon(m):
    q = bats.plain(); M = mat((-1.25, 0, -1.25), (0, 0, 0)) @ Matrix.Rotation(PI / 4, 4, "Y") @ Matrix.Rotation(PI / 2, 4, "X") @ Matrix.Rotation(.0, 4, "Y") @ Matrix.Scale(.95, 4)
    for n, L in q.L.items():
        D = m.L.setdefault(n, dict(v=[], f=[], c=[], s=[])); b = len(D["v"]); D["v"] += [tuple(M @ V(p)) for p in L["v"]]; D["f"] += [[i + b for i in x] for x in L["f"]]; D["c"] += L["c"]; D["s"] += L["s"]; m.flags.setdefault(n, {}).update(q.flags.get(n, {}))
icons.ORDER[:] = [("Gear", cog), ("Bat", baticon), ("CatOff", lambda m: catface(m, dict(col="blue", hi="blue_hi", lo="blue_lo")))]
if __name__ == "__main__": render(cols=4, out="icons2")
