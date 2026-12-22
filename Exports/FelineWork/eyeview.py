# blender -b -P eyeview.py -- out.png Id...: head close-ups of each out/<Id>.glb from the side, 3/4 and front
import bpy, sys, os, math, mathutils, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[sys.argv.index("--")+1:]; out,ids=a[0],a[1:]; V=mathutils.Vector; tiles=[]
src=os.environ.get("SRC","out")
for cid in ids:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.join(HERE,src,cid+".glb")); sc=bpy.context.scene
    for _m in bpy.data.materials:
        if _m.name.startswith(("Eye","Trim")) and _m.node_tree: _b=[n for n in _m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"][0]; _b.inputs["Roughness"].default_value=1; _b.inputs["Specular IOR Level"].default_value=0
    for _o in bpy.data.objects:                                   # the files hold the game's colours; Blender wants them linear
        if _o.type=="MESH" and _o.data.color_attributes and not _o.data.get("lin"):
            _o.data["lin"]=1; at=_o.data.color_attributes[0]; q=np.empty(len(at.data)*4,np.float32); at.data.foreach_get("color",q); q=q.reshape(-1,4); r=q[:,:3]; q[:,:3]=np.where(r<=.04045,r/12.92,((r+.055)/1.055)**2.4); at.data.foreach_set("color",q.ravel())
    for o in bpy.data.objects:
        if o.name.startswith("EyeClosed" if not os.environ.get("SHUT") else ("Eye_","Eye.")) or (os.environ.get("SHUT") and o.name=="Eye"): o.hide_render=True
    arm=[o for o in bpy.data.objects if o.type=="ARMATURE"][0]; eye=[o for o in bpy.data.objects if o.type=="MESH" and o.name.startswith("Eye_") or o.name=="Eye"][0]
    P=[eye.matrix_world@v.co for v in eye.data.vertices]; ys=[p.y for p in P]; zs=[p.z for p in P]; ez=(min(zs)+max(zs))/2; ey=(min(ys)+max(ys))/2; c=V((0,ey+float(os.environ.get("BACK",".12")),ez-.02))
    sc.render.engine="BLENDER_EEVEE"; w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.55,.6,.7,1); w.node_tree.nodes["Background"].inputs[1].default_value=.8
    L=bpy.data.lights.new("s","SUN"); L.energy=2.5; lo=bpy.data.objects.new("s",L); lo.rotation_euler=(.7,.3,.5); sc.collection.objects.link(lo); sc.view_settings.view_transform="Standard"
    cd=bpy.data.cameras.new("c"); cd.lens=60; cam=bpy.data.objects.new("c",cd); sc.collection.objects.link(cam); sc.camera=cam; sc.render.resolution_x=sc.render.resolution_y=360
    row=[]
    for ang in (90,60,30,0):
        r=math.radians(ang); d=V((math.sin(r),-math.cos(r),.12)); cam.location=c+d*float(os.environ.get("DIST","2.0")); cam.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler()
        f=os.path.join(HERE,"renders","_t%d_%d.png"%(os.getpid(),ang)); sc.render.filepath=f; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(f); row.append(np.array(im.pixels[:]).reshape(360,360,4)); os.remove(f)
    tiles.append(np.concatenate(row,1))
if len(tiles)%2: tiles.append(tiles[-1]*0)
A=np.concatenate([np.concatenate(tiles[i:i+2],1) for i in range(0,len(tiles),2)][::-1],0); im=bpy.data.images.new("o",A.shape[1],A.shape[0]); im.pixels=A.ravel().tolist(); im.filepath_raw=os.path.join(HERE,out); im.file_format="PNG"; im.save()
