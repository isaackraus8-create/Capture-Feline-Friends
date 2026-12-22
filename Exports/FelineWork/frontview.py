# blender -b -P frontview.py -- out.png Id...: the faces from straight ahead, side by side (PER in a row), to compare them with each other
import bpy, sys, os, math, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[sys.argv.index("--")+1:]; out,ids=a[0],a[1:]; T=[]; N=int(os.environ.get("N","360")); per=int(os.environ.get("PER","6"))
for cid in ids:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.join(HERE,os.environ.get("SRC","out"),cid+".glb")); sc=bpy.context.scene
    for _m in bpy.data.materials:
        if _m.name.startswith(("Eye","Trim")) and _m.node_tree: _b=[n for n in _m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"][0]; _b.inputs["Roughness"].default_value=1; _b.inputs["Specular IOR Level"].default_value=0
    for o in bpy.data.objects:
        if o.type=="MESH" and o.data.color_attributes: at=o.data.color_attributes[0]; q=np.empty(len(at.data)*4,np.float32); at.data.foreach_get("color",q); q=q.reshape(-1,4); r=q[:,:3]; q[:,:3]=np.where(r<=.04045,r/12.92,((r+.055)/1.055)**2.4); at.data.foreach_set("color",q.ravel())
        if o.name.startswith("EyeClosed"): o.hide_render=True
    eye=[o for o in bpy.data.objects if o.type=="MESH" and (o.name.startswith("Eye_") or o.name=="Eye")][0]; P=[eye.matrix_world@v.co for v in eye.data.vertices]; ez=sum(p.z for p in P)/len(P); ey=sum(p.y for p in P)/len(P); s=1 if ey<0 else -1
    sc.render.engine="BLENDER_EEVEE"; w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"].inputs; b[0].default_value=(.55,.6,.7,1); b[1].default_value=.8
    L=bpy.data.lights.new("s","SUN"); L.energy=2.4; l=bpy.data.objects.new("s",L); l.rotation_euler=(math.radians(50)*s,0,math.radians(20)); sc.collection.objects.link(l)
    c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=.92; o=bpy.data.objects.new("c",c); sc.collection.objects.link(o); o.location=(0,ey-5*s,ez+.05); o.rotation_euler=(math.pi/2,0,0 if s>0 else math.pi); sc.camera=o
    sc.render.resolution_x=sc.render.resolution_y=N; sc.view_settings.view_transform="Standard"; p=os.path.join(HERE,"out","_f_%d.png"%os.getpid()); sc.render.filepath=p; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(p); T.append(np.array(im.pixels[:]).reshape(N,N,-1)[:,:,:3])
while len(T)%per: T.append(np.zeros((N,N,3)))
A=np.concatenate([np.concatenate(T[i:i+per],1) for i in range(0,len(T),per)][::-1],0); A=np.concatenate([A,np.ones(A.shape[:2]+(1,))],2); im=bpy.data.images.new("o",A.shape[1],A.shape[0]); im.pixels=A.ravel().tolist(); im.filepath_raw=os.path.join(HERE,out); im.file_format="PNG"; im.save(); os.remove(p)
