# blender -b -P gemlook.py -- <out.png> <Id>... : each cat in Gold, Diamond and Rainbow (three hues), front and back
import bpy, sys, os, math, colorsys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); out, *ids = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
kinds = ["Gold", "Diamond", "Rainbow", "Rainbow"]
for r, c in enumerate(ids):
    for k, kind in enumerate(kinds):
        for back in (0, 1):
            before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath="%s/out/%s.glb" % (H, c)); new = [o for o in bpy.data.objects if o not in before]
            for o in new:
                if o.type == "MESH" and o.name.startswith("FurToy"):
                    im = bpy.data.images.load("%s/out/gem/%s_%s.png" % (H, c, kind), check_existing=False); m = o.active_material.copy(); o.data = o.data.copy(); o.data.materials[0] = m; o.active_material = m
                    n = next(x for x in m.node_tree.nodes if x.type == "TEX_IMAGE")
                    if kind == "Rainbow":
                        p = np.empty(512 * 512 * 4, np.float32); im.pixels.foreach_get(p); p = p.reshape(-1, 4); hue = np.array(colorsys.hsv_to_rgb([.93, .55][k == 3] + r * .15, .55, 1)); hue = np.where(hue < .04, hue / 12.92, hue ** 1); p[:, :3] = p[:, :3] * p[:, 3:] + hue * (1 - p[:, 3:]); p[:, 3] = 1; im.pixels.foreach_set(p.ravel()); im.update()
                    n.image = im
            root = bpy.data.objects.new("r", None); sc.collection.objects.link(root)
            for o in new:
                if o.parent is None: o.parent = root
            root.location = ((k * 2 + back) * 2.1, 0, -r * 2.5); root.rotation_euler = (0, 0, math.radians(200 if back else 30))
bpy.context.view_layer.update(); P = [o.matrix_world @ v.co for o in bpy.data.objects if o.type == "MESH" for v in list(o.data.vertices)[::50]]; a = np.array(P); lo, hi = a.min(0), a.max(0); print("BOX", lo, hi)
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = "ORTHO"; mid = (lo + hi) / 2; cam.location = (mid[0], lo[1] - 60, mid[2]); cam.rotation_euler = (math.pi / 2, 0, 0); w, h = hi[0] - lo[0] + 1, hi[2] - lo[2] + 1; cam.data.ortho_scale = max(w, h); cam.data.clip_end = 500
sc.render.resolution_x = 1700; sc.render.resolution_y = int(1700 * h / w); sc.render.engine = "BLENDER_WORKBENCH"; s = sc.display.shading; s.light = "STUDIO"; s.color_type = "TEXTURE"; sc.view_settings.view_transform = "Standard"; sc.render.film_transparent = False
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.color = (.45, .5, .55); sc.render.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True)
