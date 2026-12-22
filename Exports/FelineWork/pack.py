# blender -b -P pack.py -- out/pack1.glb Id Id ... : several finished cats in one upload file
import bpy, sys, os
a = sys.argv[sys.argv.index("--") + 1:]; H = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True)
for i, c in enumerate(a[1:]):
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(H, "out", c + ".glb"), bone_heuristic="TEMPERANCE"); new = [o for o in bpy.data.objects if o not in old]
    for o in new:
        if o.type == "ARMATURE": o.name = c; o.location.x += (i % 4) * 4; o.location.y += (i // 4) * 4
        elif o.type == "MESH": o.name = c + "__" + o.name.split(".")[0]
        else: o.name = "x"
for o in bpy.data.objects: o.select_set(o.type in ("ARMATURE", "MESH") and not o.name.startswith("Icosphere"))
bpy.ops.export_scene.gltf(filepath=os.path.join(H, a[0]), export_format="GLB", use_selection=True, export_skins=True, export_animations=False, export_yup=True, export_vertex_color="MATERIAL"); print("PACK", os.path.getsize(os.path.join(H, a[0])))
