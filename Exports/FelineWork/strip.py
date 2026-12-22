# blender -b -P strip.py -- cat.glb out.png : front, three-quarter, side and back in one row
# full body: front, three-quarter, side, back three-quarter, on the sheet's grey-blue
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
L=bpy.data.lights.new("s","SUN"); L.energy=2.0; L.angle=.3; l=bpy.data.objects.new("s",L); sc.collection.objects.link(l); c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=size; o=bpy.data.objects.new("c",c); sc.collection.objects.link(o); sc.camera=o; N=440; sc.render.resolution_x=sc.render.resolution_y=N; T=[]
for a in (0,40,90,215):
    d=V((math.sin(math.radians(a)),-math.cos(math.radians(a)),.06)).normalized(); o.location=V(mid)+d*8; o.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler(); l.rotation_euler=(-(d+V((d.y*.5,-d.x*.5,1.0)))).to_track_quat("-Z","Y").to_euler(); p=out+"_t%d.png"%a; sc.render.filepath=p; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(p); T.append(np.array(i.pixels[:]).reshape(N,N,4))
import os
for a in (0,40,90,215): os.remove(out+"_t%d.png"%a)
full=np.concatenate([t[::-1,:,:3] for t in T],1)
A=full[::-1]; A=np.concatenate([A,np.ones(A.shape[:2]+(1,))],2); i=bpy.data.images.new("o",A.shape[1],A.shape[0]); i.pixels=A.ravel().tolist(); i.filepath_raw=out; i.file_format="PNG"; i.save()
