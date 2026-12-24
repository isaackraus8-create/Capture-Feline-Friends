# blender -b -P look.py -- out.png "(az,el),(az,el)" Id... : finished cats from any side, lit softly (one row per cat). az 0 = face, 90 = its left side, 180 = behind
import bpy, sys, os, math, numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; V = eval("[" + a[1] + "]"); rows = []; S = 340
for c in a[2:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.abspath("out/%s.glb" % c)); sc = bpy.context.scene; pts = []
    for o in list(bpy.data.objects):
        if o.type == "MESH":
            n = o.name.split("_")[0].split(".")[0]
            if n in ("EyeClosed", "LidAngry", "LidHalf", "EyeHappy", "EyeWide", "MouthOpen", "MouthSnarl", "Icosphere"): o.hide_render = True; continue
            pts += [o.matrix_world @ Vector(b) for b in o.bound_box]
            for m in o.data.materials: m.use_backface_culling = True
            if n == "FurToy" and os.environ.get("COAT"):          # COAT=toucan|beach: with that mutation's coat
                f_ = os.path.abspath("out/%s/%s.npy" % (os.environ["COAT"], c))
                if os.path.exists(f_):
                    p_ = np.load(f_)[::-1].astype(np.float32) / 255; i_ = bpy.data.images.new("coat", 512, 512); i_.pixels.foreach_set(np.concatenate([p_, np.ones((512, 512, 1), np.float32)], 2).ravel()); i_.pack(); next(x for x in o.active_material.node_tree.nodes if x.type == "TEX_IMAGE").image = i_
            if n == "Glow" and o.data.color_attributes:
                m = bpy.data.materials.new("g"); m.use_nodes = True; m.use_backface_culling = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new("ShaderNodeEmission"); q = t.nodes.new("ShaderNodeVertexColor"); q.layer_name = o.data.color_attributes[0].name; u = t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(q.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], u.inputs[0]); o.data.materials.clear(); o.data.materials.append(m)
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)]); mid = (lo + hi) / 2; R = max(hi - lo) * .60; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; b = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); b.inputs[0].default_value = (.32, .36, .45, 1); b.inputs[1].default_value = 1.1
    l = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); l.data.energy = 3; l.rotation_euler = (.7, .3, .5); sc.collection.objects.link(l); cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); cam.data.type = "ORTHO"; cam.data.ortho_scale = R * 2; sc.collection.objects.link(cam); sc.camera = cam; sc.render.resolution_x = sc.render.resolution_y = S; sc.view_settings.view_transform = "Standard"
    try: sc.render.engine = "BLENDER_EEVEE"
    except TypeError: sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.eevee.taa_render_samples = 8; row = []
    for az, el in V:
        A_, E_ = math.radians(az), math.radians(el); d = Vector((math.sin(A_) * math.cos(E_), -math.cos(A_) * math.cos(E_), math.sin(E_))); cam.location = mid + d * 60; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); f = os.path.abspath("renders/_t%d.png" % os.getpid()); sc.render.filepath = f; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(f); p = np.empty(S * S * 4, np.float32); i.pixels.foreach_get(p); row.append(p.reshape(S, S, 4)[::-1]); bpy.data.images.remove(i)
    rows.append(np.concatenate(row, 1)); os.remove(f)
g = np.concatenate(rows, 0)[::-1]; o = bpy.data.images.new("o", g.shape[1], g.shape[0]); o.pixels.foreach_set(g.astype(np.float32).ravel()); o.filepath_raw = os.path.abspath(a[0]); o.file_format = "PNG"; o.save()
