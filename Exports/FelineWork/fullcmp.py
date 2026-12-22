# full body: front, three-quarter, side, back three-quarter, on the sheet's grey-blue
import bpy,sys,math,numpy as np
from mathutils import Vector as V
g,out,R=sys.argv[-3:]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=g); sc=bpy.context.scene
for m in bpy.data.materials:
    if m.node_tree:
        for b in m.node_tree.nodes:
            if b.type=="BSDF_PRINCIPLED": b.inputs["Specular IOR Level"].default_value=0
for o in bpy.data.objects:
    if o.type=="MESH" and o.data.color_attributes: at=o.data.color_attributes[0]; q=np.empty(len(at.data)*4,np.float32); at.data.foreach_get("color",q); q=q.reshape(-1,4); r=q[:,:3]; q[:,:3]=np.where(r<=.04045,r/12.92,((r+.055)/1.055)**2.4); at.data.foreach_set("color",q.ravel())
    if o.name.startswith("EyeClosed"): o.hide_render=True
f=[o for o in bpy.data.objects if o.name.startswith("FurToy")][0]; P=np.array([(f.matrix_world@v.co)[:] for v in f.data.vertices]); mid=(P.min(0)+P.max(0))/2; size=max(np.ptp(P[:,1]),np.ptp(P[:,2]))*1.04
sc.render.engine="BLENDER_EEVEE"; sc.view_settings.view_transform="Standard"; w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"].inputs; b[0].default_value=(.44,.43,.45,1); b[1].default_value=1.0
L=bpy.data.lights.new("s","SUN"); L.energy=2.0; L.angle=.3; l=bpy.data.objects.new("s",L); sc.collection.objects.link(l); c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=size; o=bpy.data.objects.new("c",c); sc.collection.objects.link(o); sc.camera=o; N=700; sc.render.resolution_x=sc.render.resolution_y=N; T=[]
for a in (0,40,90):
    d=V((math.sin(math.radians(a)),-math.cos(math.radians(a)),.06)).normalized(); o.location=V(mid)+d*8; o.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler(); l.rotation_euler=(-(d+V((d.y*.5,-d.x*.5,1.0)))).to_track_quat("-Z","Y").to_euler(); p=out+"_t%d.png"%a; sc.render.filepath=p; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(p); T.append(np.array(i.pixels[:]).reshape(N,N,4))
import os
for a in (0,40,90): os.remove(out+"_t%d.png"%a)
r=bpy.data.images.load(R); w0,h0=r.size; ref=np.array(r.pixels[:]).reshape(h0,w0,-1)[::-1,:,:3]; S=545*size/np.ptp(P[:,2])
def crop(cx,cy):
    x=np.round(cx-S/2+(np.arange(N)+.5)*S/N-.5).astype(int); y=np.round(cy-S/2+(np.arange(N)+.5)*S/N-.5).astype(int); o=ref[np.clip(y,0,592)][:,np.clip(x,0,w0-1)].copy(); o[:,(x<0)|(x>=w0)]=.42; o[(y<0)|(y>592)]=.42; return o
A=np.concatenate([np.concatenate([t[::-1,:,:3] for t in T],1),np.concatenate([crop(180,297),crop(600,297),crop(1022,297)],1)],0)[::-1]; A=np.concatenate([A,np.ones(A.shape[:2]+(1,))],2); i=bpy.data.images.new("o",A.shape[1],A.shape[0]); i.pixels=A.ravel().tolist(); i.filepath_raw=out; i.file_format="PNG"; i.save()
