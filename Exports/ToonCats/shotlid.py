# blender -b -P shotlid.py -- <Id> <LidAngry|LidHalf> : a close look at one face with its lids shown
import bpy, sys; from mathutils import Vector
c, l = sys.argv[-2:]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath="out/%s.glb" % c)
for o in bpy.data.objects:
    if o.type == "MESH": o.hide_render = not (o.name in ("FurToy", "Eye", "Acc") or o.name == l)
e = bpy.data.objects["Eye"]; v = [e.matrix_world @ Vector(b) for b in e.bound_box]; m = sum(v, Vector()) / 8; w = max((a - b).length for a in v for b in v); s = bpy.context.scene; ca = bpy.data.objects.new("c", bpy.data.cameras.new("c")); s.collection.objects.link(ca); s.camera = ca
f = Vector((0, 0, 0)); q = bpy.data.objects["FurToy"]; ctr = sum((q.matrix_world @ Vector(b) for b in q.bound_box), Vector()) / 8; d = Vector((0, m.y - ctr.y, 0)).normalized(); ca.location = m + (d + Vector((.45, 0, .1))) * w * 1.6; ca.rotation_euler = (m - ca.location).to_track_quat("-Z", "Y").to_euler()
s.render.engine = "BLENDER_WORKBENCH"; s.display.shading.light = "STUDIO"; s.display.shading.color_type = "TEXTURE"; s.render.resolution_x = 700; s.render.resolution_y = 460; s.render.filepath = "//renders/lid_%s_%s.png" % (c, l); import os; s.render.filepath = os.path.abspath("renders/lid_%s_%s.png" % (c, l)); bpy.ops.render.render(write_still=True)
