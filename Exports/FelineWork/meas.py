import sys,os,math; sys.path.insert(0,os.getcwd())
import numpy as np, eyes
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from anatomy import *
import anatomy, cats
C=[v for v in vars(anatomy).values() if isinstance(v,type) and hasattr(v,"head_sculpt")][0]
for cid in ("CloverKitten","MirageCat","ShadowKnight"):
    sp=cats.CATS[cid]; c=C(sp["shape"]); c.EYES={}; v,q=c.head_sculpt(.085).mesh(); b=BVHTree.FromPolygons([Vector(x) for x in v],q.tolist())
    e=eyes.Eye(c,b,1); k=e.k; print(cid,"plane yaw",round(math.degrees(math.atan2(e.n[0],-e.n[2])),1))
    for t in (0,.5,-.5):
        r=[]
        for u in (-1.4,-1.2,-1,-.5,0,.5,1,1.2,1.4,1.7):
            h=b.ray_cast(Vector(e.P(u*e.W,t*e.HT,1.2*k)),Vector(-e.n),3*k); r.append("%+.2f"%((1.2*k-h[3])/k) if h[3] else "--")
        print("  v",t," skin above eye plane:",*r)
