# The night barrier (2026-12-22): a bank of sleepy clouds across the valley mouth, poles with star lanterns and hanging bulbs, and the moon sign.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
P.update(cl=hx("CBBEF6"), cl_hi=hx("F4EEFF"), cl_lo=hx("8F7FDB"), dusk=hx("5B4FA6"), dusk_hi=hx("8E80DA"), dusk_lo=hx("3C3379"), navy=hx("2E3372"))
CL = dict(col="cl", hi="cl_hi", lo="cl_lo"); DU = dict(col="dusk", hi="dusk_hi", lo="dusk_lo"); GO = dict(col="gold", hi="gold_hi", lo="gold_lo")
def cloud(name, L, face=None):
    def f():
        m = Model(name, 3)
        for x, y, z, r, q in L: m.ball((r, r * .78, r * q), (x, y, z), sub=2, **CL)
        if face:      # a sleeping face: closed eyes, small nose
            x, y, z = face
            for s in (-1, 1): m.tube([(x + s * 1.75, y + .10, z + .22), (x + s * 1.35, y - .12, z - .12), (x + s * .85, y - .12, z - .12), (x + s * .45, y - .02, z + .22)], .13, 5, **DU); m.ball((.55, .16, .34), (x + s * 2.35, y + .25, z - .75), sub=1, col="blossom", hi="blossom", lo="blossom")
            m.ball((.26, .2, .18), (x, y - .22, z - .5), sub=1, col="pink", hi="pink_hi")
        return m
    return f
A = cloud("NightCloudA", [(-7.2, .2, 1.7, 3.1, .85), (-2.6, -.2, 3.0, 4.6, .9), (2.8, .3, 2.5, 4.0, .88), (7.2, 0, 1.6, 3.0, .85), (.2, 1.4, 4.9, 3.2, .85)], (-2.4, -3.72, 3.5))
B = cloud("NightCloudB", [(-6.4, 0, 1.5, 2.9, .85), (-2.4, .4, 2.3, 3.7, .88), (2.4, -.2, 2.9, 4.3, .9), (6.8, .2, 1.8, 3.1, .85)])
def star(m, r, at, d=.5, rot=(0, 0, 0), **k):
    """a puffy five-pointed star standing up"""
    bm = bmesh.new(); ring = [bm.verts.new((r * (1 if i % 2 == 0 else .52) * math.sin(math.pi * i / 5), 0, r * (1 if i % 2 == 0 else .52) * math.cos(math.pi * i / 5))) for i in range(10)]; a, b = bm.verts.new((0, -d, 0)), bm.verts.new((0, d, 0))
    for i in range(10): bm.faces.new((ring[i], ring[(i + 1) % 10], a)); bm.faces.new((ring[(i + 1) % 10], ring[i], b))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return m.add(bm, k.pop("col", "gold"), M=mat(at, rot), **k)
def pole():
    m = Model("NightPole", 5); m.box((2.6, 2.6, 1.3), (0, 0, -.5), bevel=.22, col="stone", hi="stone_hi", lo="stone_lo"); m.box((1.25, 1.25, 16.6), (0, 0, .6), bevel=.2, taper=.8, wob=.05, **DU); m.box((1.7, 1.7, .6), (0, 0, 15.9), bevel=.18, **DU); m.lathe([(.95, 0), (.3, .9), (0, 1.1)], (0, 0, 16.52), n=8, **GO)
    m.tube([(0, -.4, 13.6), (0, -1.6, 14.3), (0, -2.5, 14.0)], .2, 6, **DU); m.tube([(0, -2.5, 14.0), (0, -2.5, 13.3)], .09, 5, **GO); m.on("Glow", material="Neon", ao=False); star(m, 1.25, (0, -2.5, 12.2), .55, hi="gold_hi", lo="gold"); return m
def rope():
    """30 wide, hung between two poles (z 0 = the height of its ends)"""
    m = Model("NightRope", 6); y = lambda x: -3.4 * (1 - (x / 15) ** 2); m.tube([(x, 0, y(x)) for x in np.linspace(-15, 15, 11)], .12, 5, **DU)
    m.on("Glow", material="Neon", ao=False)
    for i, x in enumerate(np.linspace(-12.5, 12.5, 6)): star(m, .72, (x, 0, y(x) - .75), .34, hi="gold_hi", lo="gold") if i % 2 else m.ball(.5, (x, 0, y(x) - .6), sub=1, col="glow", hi="white", lo="gold_hi")
    return m
def sign():
    m = Model("NightSign", 7)
    for s in (-1, 1):
        m.box((3.0, 3.0, 1.5), (s * 12.6, 0, -.6), bevel=.25, col="stone", hi="stone_hi", lo="stone_lo"); m.box((1.7, 1.7, 17.4), (s * 12.6, 0, .6), bevel=.24, taper=.9, wob=.05, **DU); m.box((2.3, 2.3, .8), (s * 12.6, 0, 17.6), bevel=.22, **DU); m.lathe([(1.15, 0), (1.05, .5), (.35, 1.2), (0, 1.35)], (s * 12.6, 0, 18.35), n=10, **GO)
        # cat ears on the frame
        for w, h, yy, k in ((4.4, 4.0, .75, DU), (2.5, 2.4, .92, dict(col="blossom", hi="blossom_hi", lo="pink_lo"))):
            bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p) for p in ((-w / 2, -yy, 0), (w / 2, -yy, 0), (s * .5, -yy, h))]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "y", yy) for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bevel_(bm, .16); m.add(bm, M=mat((s * 8.4, 0, 18.55 + (0 if w > 3 else .35)), (0, s * .16, 0)), **k)
    m.box((23.6, 1.5, 1.2), (0, 0, 17.6), bevel=.25, **DU); m.box((23.6, 1.5, 1.2), (0, 0, 6.9), bevel=.25, **DU); m.box((23.4, .5, 9.8), (0, .1, 7.95), bevel=0, col="navy", hi="navy", lo="navy")
    m.on("Glow", material="Neon", ao=False); bm = bmesh.new(); o = [(2.3 * math.cos(t), 2.3 * math.sin(t)) for t in np.linspace(math.pi * .42, math.pi * 1.58, 13)]; i_ = [(1.0 + 2.05 * math.cos(t), 2.05 * math.sin(t)) for t in np.linspace(math.pi * 1.42, math.pi * .58, 11)]
    f = bm.faces.new([bm.verts.new((x, -.5, z)) for x, z in o + i_]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "y", .5) for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); m.add(bm, "glow", M=mat((-.3, 0, 21.1), (0, -.35, 0)), hi="glow", lo="gold_hi"); star(m, .95, (3.3, 0, 19.55), .4, hi="gold_hi", lo="gold"); return m
main("night", dict(NightCloudA=A, NightCloudB=B, NightPole=pole, NightRope=rope, NightSign=sign), cols=3, px=480)
