# blender -b -P headcmp.py -- out.png Id : head from the front, 3/4 and side in orthographic view, above the same views of the owner's Clover Kitten sheet (scaled to the same head height)
import bpy, sys, os, math, numpy as np
from mathutils import Vector as V
H=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[sys.argv.index("--")+1:]; out,cid=a[0],a[1]; N=600
R=os.path.abspath(H+"/../../Screenshots/clover_target_sheet.webp")
def load(p): im=bpy.data.images.load(p); w,h=im.size; return np.array(im.pixels[:]).reshape(h,w,-1)[::-1,:,:3]
def crop(im,x,y,w,h):                                             # smooth upscale of a crop to N x N
    yy=y+(np.arange(N)+.5)*h/N-.5; xx=x+(np.arange(N)+.5)*w/N-.5; i=np.clip(np.floor(yy).astype(int),0,im.shape[0]-2); j=np.clip(np.floor(xx).astype(int),0,im.shape[1]-2); f=np.clip(yy-i,0,1)[:,None,None]; g=np.clip(xx-j,0,1)[None,:,None]
    p=lambda q,r: im[q][:,r]; return (p(i,j)*(1-g)+p(i,j+1)*g)*(1-f)+(p(i+1,j)*(1-g)+p(i+1,j+1)*g)*f
ref=load(R); refs=[crop(ref,7,642,460,460),crop(ref,363,15,313,313),crop(ref,437,620,470,470)]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.join(H,os.environ.get("SRC","out"),cid+".glb")); sc=bpy.context.scene
for m in bpy.data.materials:
    if m.node_tree:
        for b in m.node_tree.nodes:
            if b.type=="BSDF_PRINCIPLED": b.inputs["Specular IOR Level"].default_value=0; b.inputs["Emission Strength"].default_value=0 if m.name.startswith("Eye") else b.inputs["Emission Strength"].default_value
for o in bpy.data.objects:
    if o.type=="MESH" and o.data.color_attributes: at=o.data.color_attributes[0]; q=np.empty(len(at.data)*4,np.float32); at.data.foreach_get("color",q); q=q.reshape(-1,4); r=q[:,:3]; q[:,:3]=np.where(r<=.04045,r/12.92,((r+.055)/1.055)**2.4); at.data.foreach_set("color",q.ravel())
    if o.name.startswith("EyeClosed"): o.hide_render=not os.environ.get("SHUT")
    if os.environ.get("SHUT") and o.type=="MESH" and (o.name=="Eye" or o.name.startswith("Eye_")): o.hide_render=True
arm=[o for o in bpy.data.objects if o.type=="ARMATURE"][0]; eye=[o for o in bpy.data.objects if o.type=="MESH" and (o.name.startswith("Eye_") or o.name=="Eye")][0]; P=np.array([eye.matrix_world@v.co for v in eye.data.vertices]); ez=P[:,2].mean(); ey=P[:,1].mean()
S=.92; c0=V((0,ey+.20,ez+.05))
sc.render.engine="BLENDER_EEVEE"; w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"].inputs; b[0].default_value=(.66,.64,.64,1); b[1].default_value=.72
L=bpy.data.lights.new("s","SUN"); L.energy=1.55; l=bpy.data.objects.new("s",L); sc.collection.objects.link(l); c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=S; o=bpy.data.objects.new("c",c); sc.collection.objects.link(o); sc.camera=o; sc.render.resolution_x=sc.render.resolution_y=N; sc.view_settings.view_transform="Standard"; T=[]
for ang in (0,40,90):
    d=V((math.sin(math.radians(ang)),-math.cos(math.radians(ang)),0)); o.location=c0+d*6; o.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler(); l.rotation_euler=(-(d+V((d.y*.5,-d.x*.5,1.0)))).to_track_quat("-Z","Y").to_euler()
    p=os.path.join(H,"out","_h_%d.png"%os.getpid()); sc.render.filepath=p; bpy.ops.render.render(write_still=True); T.append(load(p)); bpy.data.images.remove(bpy.data.images[-1]) if False else None
    im=[i for i in bpy.data.images if i.filepath.endswith(os.path.basename(p))]; [bpy.data.images.remove(i) for i in im]
os.remove(p); A=np.concatenate([np.concatenate(T,1),np.concatenate(refs,1)],0)[::-1]; A=np.concatenate([A,np.ones(A.shape[:2]+(1,))],2); im=bpy.data.images.new("o",A.shape[1],A.shape[0]); im.pixels=A.ravel().tolist(); im.filepath_raw=os.path.join(H,out); im.file_format="PNG"; im.save()
