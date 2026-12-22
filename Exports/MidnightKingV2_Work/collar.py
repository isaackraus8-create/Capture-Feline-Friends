import bpy, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath="MidnightKingV2.glb"); obs=[o for o in bpy.data.objects if o.type=="MESH" and "Fur" in o.name]; print("ALL",[o.name for o in bpy.data.objects if o.type=="MESH"][:30])
print("OBJ",[(o.name,len(o.data.vertices)) for o in obs])
o=obs[0]; mw=o.matrix_world
b=BVHTree.FromPolygons([mw@v.co for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
B=lambda v: Vector((v[0]*.1,v[2]*.1,v[1]*.1))
t=.55; c=Vector((0,9.9+2.4*t,-4.2-1.6*t)); th=math.atan2(-1.6,2.4)
def rot(v): # about x by th, y up
    x,y,z=v; return Vector((x,y*math.cos(th)-z*math.sin(th),y*math.sin(th)+z*math.cos(th)))
out=[]
for i in range(18):
    a=i/18*2*math.pi; best=0
    for dy in (-.45,0,.45):
        d=rot((-math.sin(a),0,-math.cos(a))); s=c+rot((0,dy,0))
        h=b.ray_cast(B(s),B(d).normalized(),1.5)
        if h[0]: best=max(best,h[3]*10)
    out.append(best)
print("RADII",",".join("%.2f"%r for r in out))
