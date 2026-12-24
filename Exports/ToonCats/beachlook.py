# blender -b -P beachlook.py -- out.png Id... : each cat in its beach coat, front and side
import bpy, sys, os, math, numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; H = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
for k, c in enumerate(a[1:]):
    for v in (0, 1):
        old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(H, "out", c + ".glb")); new = [o for o in bpy.data.objects if o not in old]
        for o in new:
            if o.type == "MESH" and o.name.split(".")[0].split("_")[0] in ("EyeClosed", "EyeHappy", "EyeWide", "LidAngry", "LidHalf", "MouthOpen", "MouthSnarl", "Icosphere"): o.hide_render = True
            if o.type == "MESH" and o.name.startswith("FurToy"):
                p = np.load(os.path.join(H, "out", "beach", c + ".npy"))[::-1].astype(np.float32) / 255; i = bpy.data.images.new(c, 512, 512); i.pixels.foreach_set(np.concatenate([p, np.ones((512, 512, 1), np.float32)], 2).ravel())
                for n in o.data.materials[0].node_tree.nodes:
                    if n.type == "TEX_IMAGE": n.image = i
            if o.type == "MESH":
                for m in o.data.materials:
                    for n in m.node_tree.nodes:
                        if n.type == "BSDF_PRINCIPLED": n.inputs["Roughness"].default_value = .8
        r = [o for o in new if o.parent is None]
        for o in r: o.rotation_mode = "XYZ"; o.rotation_euler.z += math.radians((-35, -95)[v]); o.location = ((k * 2 + v) % 8 * 2.6, 0, -((k * 2 + v) // 8) * 2.7)
n = len(a) - 1; cols = min(8, n * 2); rows = math.ceil(n * 2 / 8); w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.75, .82, .95, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .75
s = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); s.data.energy = 2.6; s.rotation_euler = (.75, .2, .5); sc.collection.objects.link(s)
c = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(c); c.data.type = "ORTHO"; c.data.ortho_scale = max(cols * 2.6, rows * 2.7); c.location = ((cols - 1) * 1.3, -30, 1.0 - (rows - 1) * 1.35 + 2.5); c.rotation_euler = (math.pi / 2 - .083, 0, 0); sc.camera = c
sc.view_settings.view_transform = "Standard"; sc.render.resolution_x = cols * 220; sc.render.resolution_y = rows * 230; sc.render.filepath = os.path.abspath(a[0])
for e in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try: sc.render.engine = e; break
    except TypeError: pass
bpy.ops.render.render(write_still=True)
