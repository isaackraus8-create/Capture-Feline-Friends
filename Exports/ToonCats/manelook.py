# blender -b --factory-startup -P manelook.py -- ids... -> renders/manes.png: old and new picture, from behind, the side and the front
import bpy, sys, os, math, numpy as np; from mathutils import Vector
IDS = sys.argv[sys.argv.index("--") + 1:]; R = []; S = 230
for c in IDS:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; bpy.ops.import_scene.gltf(filepath="out/%s.glb" % c); fur = next(o for o in bpy.data.objects if o.name.startswith("FurToy"))
    for o in bpy.data.objects:
        if o.type == "MESH" and o is not fur: o.hide_render = not o.name.startswith("Eye") or o.name != "Eye"
    sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "TEXTURE"; sc.render.resolution_x = sc.render.resolution_y = S; sc.view_settings.view_transform = "Standard"
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); cam.data.type = "ORTHO"; cam.data.ortho_scale = 1.9; sc.collection.objects.link(cam); sc.camera = cam; row = []
    nt = fur.data.materials[0].node_tree; tex = next(n for n in nt.nodes if n.type == "TEX_IMAGE"); nt.nodes.active = tex; mid = Vector((0, .1, .95))
    for pic in (None, "out/fix/%s.png" % c):
        if pic: tex.image = bpy.data.images.load(os.path.abspath(pic))
        for a, e in ((155, 35), (90, 10), (25, 10)):
            d = Vector((math.sin(math.radians(a)) * math.cos(math.radians(e)), -math.cos(math.radians(a)) * math.cos(math.radians(e)), math.sin(math.radians(e)))); cam.location = mid + d * 6; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
            p = os.path.join(os.environ["TEMP"], "ml.png"); sc.render.filepath = p; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(p); row.append(np.array(i.pixels[:]).reshape(S, S, 4)); bpy.data.images.remove(i)
    R.append(np.concatenate(row, 1))
A = np.concatenate(R[::-1], 0).astype(np.float32); A[..., 3] = 1; i = bpy.data.images.new("o", A.shape[1], A.shape[0]); i.pixels.foreach_set(A.ravel()); i.filepath_raw = os.path.abspath("renders/manes.png"); i.file_format = "PNG"; i.save()
