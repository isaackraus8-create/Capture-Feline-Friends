# blender -b -P faces.py views: every expression of one cat, close up

import bpy,sys,math,numpy as np
from mathutils import Vector as V
g,out=sys.argv[-2:]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=g); sc=bpy.context.scene
for m in bpy.data.materials:
    if m.node_tree:
        for b in m.node_tree.nodes:
            if b.type=="BSDF_PRINCIPLED": b.inputs["Specular IOR Level"].default_value=0
for o in bpy.data.objects:
    if o.type=="MESH" and o.data.color_attributes: at=o.data.color_attributes[0]; q=np.empty(len(at.data)*4,np.float32); at.data.foreach_get("color",q); q=q.reshape(-1,4); r=q[:,:3]; q[:,:3]=np.where(r<=.04045,r/12.92,((r+.055)/1.055)**2.4); at.data.foreach_set("color",q.ravel())
    if o.name.startswith(("EyeClosed","LidAngry","LidHalf","EyeHappy","EyeWide","MouthOpen","MouthSnarl")): o.hide_render=True
f=[o for o in bpy.data.objects if o.name.startswith("FurToy")][0]; P=np.array([(f.matrix_world@v.co)[:] for v in f.data.vertices]); mid=(P.min(0)+P.max(0))/2; size=max(np.ptp(P[:,1]),np.ptp(P[:,2]))*1.04
sc.render.engine="BLENDER_EEVEE"; sc.view_settings.view_transform="Standard"; w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"].inputs; b[0].default_value=(.44,.43,.45,1); b[1].default_value=1.0
L=bpy.data.lights.new("s","SUN"); L.energy=2.0; L.angle=.3; l=bpy.data.objects.new("s",L); sc.collection.objects.link(l); c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=size; o=bpy.data.objects.new("c",c); sc.collection.objects.link(o); sc.camera=o; N=400; sc.render.resolution_x=sc.render.resolution_y=N; T=[]
hd=[x for x in bpy.data.objects if x.type=="ARMATURE"][0]; b=hd.data.bones["Head"]; hp=hd.matrix_world@b.head_local
ey=[x for x in bpy.data.objects if x.name.startswith("Eye") and not x.name.startswith(("EyeClosed","EyeHappy","EyeWide"))][0]; E=np.array([(ey.matrix_world@v.co)[:] for v in ey.data.vertices]); w_=np.ptp(E[:,0]); mid=V((0,E[:,1].mean(),E[:,2].mean()-.18*w_)); c.ortho_scale=w_*1.75
G=lambda n:[x for x in bpy.data.objects if x.name.startswith(n)]
import os
for k,(sh,eye,a) in enumerate(((("EyeClosed",),0,14),(("EyeHappy","MouthOpen"),0,14),(("LidHalf",),1,14),(("LidAngry",),1,14),(("LidAngry","MouthSnarl" if G("MouthSnarl") else "MouthOpen"),1,14),(("EyeWide",),1,14),(("LidAngry","MouthSnarl" if G("MouthSnarl") else "MouthOpen"),1,75))):
    for n in ("EyeClosed","LidAngry","LidHalf","EyeHappy","EyeWide","MouthOpen","MouthSnarl"):
        for x in G(n): x.hide_render=n not in sh
    ey.hide_render=not eye
    d=V((math.sin(math.radians(a)),-math.cos(math.radians(a)),.03)).normalized(); o.location=mid+d*8; o.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler(); l.rotation_euler=(-(d+V((d.y*.5,-d.x*.5,1.0)))).to_track_quat("-Z","Y").to_euler(); p=out+"_f%d.png"%k; sc.render.filepath=p; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(p); T.append(np.array(i.pixels[:]).reshape(N,N,4)); os.remove(p)
A=np.concatenate(T,1); i=bpy.data.images.new("o",A.shape[1],A.shape[0]); i.pixels=A.ravel().tolist(); i.filepath_raw=out; i.file_format="PNG"; i.save()
