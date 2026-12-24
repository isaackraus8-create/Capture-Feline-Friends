# close pictures of the sailboat's bow (and the whole boat): blender -b -P boatlook.py -- out.png [zoom|whole]
import bpy, sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); A = sys.argv[sys.argv.index("--") + 1:]; sys.argv = sys.argv[:sys.argv.index("--")]
from mathutils import Vector as V
import gear
bpy.ops.wm.read_factory_settings(use_empty=True); obs = gear.sailboat().objects(); sc = bpy.context.scene
mt = bpy.data.materials.new("vc"); mt.use_nodes = True; nt = mt.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Color"; g = nt.nodes.new("ShaderNodeGamma"); g.inputs[1].default_value = 2.2; nt.links.new(a.outputs[0], g.inputs[0]); nt.links.new(g.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .9
for o in obs: o.data.materials.clear(); o.data.materials.append(mt)
try: sc.render.engine = "BLENDER_EEVEE"
except TypeError: sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.eevee.taa_render_samples = 16; sc.view_settings.view_transform = "Standard"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs; bg[0].default_value = (.62, .72, .95, 1); bg[1].default_value = .85
su = bpy.data.lights.new("s", "SUN"); su.energy = 2.6; so = bpy.data.objects.new("s", su); so.rotation_euler = (.75, .25, 2.6); sc.collection.objects.link(so)
cd = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam; sc.render.resolution_x = sc.render.resolution_y = 560; T = []
whole = "whole" in A; mid = V((0, 0, 7)) if whole else V((0, 9.6, 4.4)); R = 52 if whole else 14
for az, el in ((180, 5), (215, 15), (270, 5), (140, -12), (235, 50), (20, 35)):
    d = V((math.sin(math.radians(az)) * math.cos(math.radians(el)), -math.cos(math.radians(az)) * math.cos(math.radians(el)), math.sin(math.radians(el)))); cam.location = mid + d * R; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cd.lens = 50
    p = A[0] + "_t.png"; sc.render.filepath = p; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(p); T.append(np.array(i.pixels[:], np.float32).reshape(560, 560, 4)); bpy.data.images.remove(i)
im = np.concatenate([np.concatenate(T[3:], 1), np.concatenate(T[:3], 1)], 0); o = bpy.data.images.new("o", 1680, 1120); o.pixels.foreach_set(im.ravel()); o.filepath_raw = A[0]; o.file_format = "PNG"; o.save()
