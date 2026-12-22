# blender -b -P profile.py -- out.png Id...: true side views (no perspective) next to the owner's reference side views
import bpy, sys, os, numpy as np
from mathutils import Vector as V
HERE=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[sys.argv.index("--")+1:]; out,ids=a[0],a[1:]; N=640; rows=[]
def fit(px,w,h):
    H0,W0=px.shape[:2]; yi=(np.arange(h)*H0/h).astype(int); xi=(np.arange(w)*W0/w).astype(int); return px[yi][:,xi]
ref={"CloverKitten":(525,20,330,300),"MirageCat":(535,345,330,320),"VoidGeodeCat":(530,680,345,325)}
for cid in ids:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.join(HERE,os.environ.get("SRC","out"),cid+".glb")); sc=bpy.context.scene
    for _m in bpy.data.materials:
        if _m.name.startswith(("Eye","Trim")) and _m.node_tree: _b=[n for n in _m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"][0]; _b.inputs["Roughness"].default_value=1; _b.inputs["Specular IOR Level"].default_value=0
    for _o in bpy.data.objects:                                   # the files hold the game's colours; Blender wants them linear
        if _o.type=="MESH" and _o.data.color_attributes and not _o.data.get("lin"):
            _o.data["lin"]=1; at=_o.data.color_attributes[0]; q=np.empty(len(at.data)*4,np.float32); at.data.foreach_get("color",q); q=q.reshape(-1,4); r=q[:,:3]; q[:,:3]=np.where(r<=.04045,r/12.92,((r+.055)/1.055)**2.4); at.data.foreach_set("color",q.ravel())
    ob=[o for o in bpy.data.objects if o.type=="MESH"]
    for o in ob:
        if o.name.startswith("EyeClosed"): o.hide_render=True
    fur=[o for o in ob if o.name.startswith("FurToy")][0]; P=np.array([(fur.matrix_world@v.co)[:] for v in fur.data.vertices]); lo,hi=P.min(0),P.max(0); mid=(lo+hi)/2; size=max(hi[1]-lo[1],hi[2]-lo[2])*1.06
    sc.render.engine="BLENDER_EEVEE"; w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"].inputs; b[0].default_value=(.35,.37,.45,1); b[1].default_value=.9; sc.view_settings.view_transform="Standard"
    L=bpy.data.lights.new("s","SUN"); L.energy=2.4; lob=bpy.data.objects.new("s",L); lob.rotation_euler=(.6,.7,.0); sc.collection.objects.link(lob)
    cd=bpy.data.cameras.new("c"); cd.type="ORTHO"; cd.ortho_scale=size; cam=bpy.data.objects.new("c",cd); sc.collection.objects.link(cam); sc.camera=cam; d=V((1,0,0)); cam.location=V(mid)+d*8; cam.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler()
    sc.render.resolution_x=sc.render.resolution_y=N; f=os.path.join(HERE,"renders","_p%d.png"%os.getpid()); sc.render.filepath=f; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(f); t=[np.array(im.pixels[:]).reshape(N,N,4)]; os.remove(f)
    if cid in ref and os.environ.get("REF"):
        r=bpy.data.images.load(os.environ["REF"]); W0,H0=r.size; px=np.array(r.pixels[:]).reshape(H0,W0,-1)[::-1]; x,y,wd,h=ref[cid]; s=W0/1536; c=px[int(y*s):int((y+h)*s),int(x*s):int((x+wd)*s)][::-1]; c=fit(c,N,int(N*h/wd)); pad=np.ones((N,N,4))*.35; pad[:c.shape[0]]=c[:N,:, :4] if c.shape[2]>=4 else np.concatenate([c[:N],np.ones(c.shape[:2]+(1,))],2); t.append(pad)
    rows.append(np.concatenate(t,1))
per=int(os.environ.get("PER","1")); 
while len(rows)%per: rows.append(rows[-1]*0)
A=np.concatenate([np.concatenate(rows[i:i+per],1) for i in range(0,len(rows),per)][::-1],0); im=bpy.data.images.new("o",A.shape[1],A.shape[0]); im.pixels=A.ravel().tolist(); im.filepath_raw=os.path.join(HERE,out); im.file_format="PNG"; im.save()
