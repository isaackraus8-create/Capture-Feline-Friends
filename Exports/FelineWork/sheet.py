# blender -b -P sheet.py : before / now / the owner's sheet, stacked with labels -> Screenshots/face_progress.png
import bpy, os, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); N=600
def load(p): im=bpy.data.images.load(p); w,h=im.size; return np.array(im.pixels[:]).reshape(h,w,-1)[::-1,:,:3]
def fit(a,h,w): i=((np.arange(h)+.5)*a.shape[0]/h).astype(int); j=((np.arange(w)+.5)*a.shape[1]/w).astype(int); return a[i][:,j]
r=load(H+"/renders/ref_faces.png"); s=r.shape[0]; ref=np.concatenate([fit(r[:,k*s:(k+1)*s],N,N) for k in (0,1,3)],1)
def label(t):
    p=H+"/renders/_l.png"; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; c=bpy.data.curves.new("t","FONT"); c.body=t; c.size=1; c.align_y="CENTER"; o=bpy.data.objects.new("t",c); sc.collection.objects.link(o); m=bpy.data.materials.new("m"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new("ShaderNodeEmission"); q=nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0],q.inputs[0]); c.materials.append(m)
    k=bpy.data.cameras.new("c"); k.type="ORTHO"; k.ortho_scale=30; o=bpy.data.objects.new("c",k); o.location=(14.4,0,5); sc.collection.objects.link(o); sc.camera=o; w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.02,.02,.03,1)
    sc.render.engine="BLENDER_EEVEE"; sc.render.resolution_x=3*N; sc.render.resolution_y=90; sc.view_settings.view_transform="Standard"; sc.render.filepath=p; bpy.ops.render.render(write_still=True); a=load(p); os.remove(p); return a
rows=[]
A=[("BEFORE",load(H+"/renders/cmp_a.png")),("NOW",load(H+"/renders/cmp_b.png")),("YOUR SHEET (the target)",ref)]
for t,a in A: rows+= [label(t),a]
a=np.concatenate(rows,0)[::-1]; a=np.concatenate([a,np.ones(a.shape[:2]+(1,))],2); im=bpy.data.images.new("o",a.shape[1],a.shape[0]); im.pixels=a.ravel().tolist(); im.filepath_raw=os.path.abspath(H+"/../../Screenshots/face_progress.png"); im.file_format="PNG"; im.save()
