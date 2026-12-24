# blender -b -P shotface.py -- <Id> <piece,piece> : a close, colored look at one face with some face pieces shown
import bpy, sys, os; from mathutils import Vector
c, l = sys.argv[-2:]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath="out/%s.glb" % c); on = ["FurToy", "Eye", "Acc"] + l.split(",")
for o in bpy.data.objects:
    if o.type == "MESH": o.hide_render = o.name not in on
e = bpy.data.objects["Eye"]; v = [e.matrix_world @ Vector(b) for b in e.bound_box]; m = sum(v, Vector()) / 8; w = max((a - b).length for a in v for b in v); q = bpy.data.objects["FurToy"]; ctr = sum((q.matrix_world @ Vector(b) for b in q.bound_box), Vector()) / 8; d = Vector((0, m.y - ctr.y, 0)).normalized(); m = m - Vector((0, 0, .18 * w)); s = bpy.context.scene; ca = bpy.data.objects.new("c", bpy.data.cameras.new("c")); s.collection.objects.link(ca); s.camera = ca; ca.location = m + (d + Vector((.4, 0, .05))) * w * 1.7; ca.rotation_euler = (m - ca.location).to_track_quat("-Z", "Y").to_euler()
wd = bpy.data.worlds.new("w"); s.world = wd; wd.use_nodes = True; next(n for n in wd.node_tree.nodes if n.type == "BACKGROUND").inputs[0].default_value = (.8, .8, .85, 1)
s.render.engine = "CYCLES"; s.cycles.samples = 12; s.render.resolution_x = 640; s.render.resolution_y = 480; s.render.filepath = os.path.abspath("renders/face_%s.png" % c); bpy.ops.render.render(write_still=True)
