# Looks at the zones as they are placed in Studio, rendered here (when Studio's window can't draw). Input: places.txt = Name,x,y,z,yaw,scale;...
# Run: blender -b -t 6 --factory-startup -P zone_look.py -- places.txt "((x,y,z),(tx,ty,tz)),..." out.png    (Roblox coordinates)
import bpy, sys, os, glob, math
from mathutils import Matrix, Vector as V
H = os.path.dirname(os.path.abspath(__file__)); src, views, out = sys.argv[sys.argv.index("--") + 1:][:3]; views = eval("[" + views + "]")
pl = [p.split(",") for p in open(src).read().split(";") if p.count(",") == 5]; need = {p[0] for p in pl}; lib = {}; when = {}
for f in sorted((g for g in glob.glob(H + "/out/*.glb") if "_part" not in g), key=os.path.getmtime):
    head = open(f, "rb").read(400000).decode("latin1")
    if not any('"%s__' % n in head for n in need): continue
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); got = {}
    for o in set(bpy.data.objects) - old:
        if o.type == "MESH" and "__" in o.name: got.setdefault(o.name.split("__")[0], []).append((o.name.split("__")[1].split(".")[0], o.data, o.matrix_world.copy()))
        o.hide_render = True
    lib.update({k: v for k, v in got.items() if k in need})
print("missing", need - set(lib))
sc = bpy.context.scene
def mat(kind):
    m = bpy.data.materials.new(kind); m.use_nodes = True; m.use_backface_culling = kind == "Main"; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); a = nt.nodes.new("ShaderNodeVertexColor"); g = nt.nodes.new("ShaderNodeGamma"); g.inputs[1].default_value = 1.0; nt.links.new(a.outputs[0], g.inputs[0]); nt.links.new(g.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .8
    if kind == "Glow": nt.links.new(g.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = .8
    if kind == "Glass": b.inputs["Alpha"].default_value = .4
    return m
M = {k: mat(k) for k in ("Main", "Glow", "Leaves", "Glass")}
for v in lib.values():
    for ly, me, _ in v: me.materials.clear(); me.materials.append(M.get(ly, M["Main"]))
for n, x, y, z, yaw, s in pl:
    T = Matrix.Translation((float(x), -float(z), float(y))) @ Matrix.Rotation(float(yaw), 4, "Z") @ Matrix.Scale(float(s) if "Ground" not in n else 1, 4)
    for ly, me, mw in lib.get(n, ()): o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); o.matrix_world = T @ mw
try: sc.render.engine = "BLENDER_EEVEE"
except TypeError: sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.view_settings.view_transform = "Standard"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs; bg[0].default_value = (.62, .72, .95, 1); bg[1].default_value = .8
su = bpy.data.lights.new("s", "SUN"); su.energy = 2.4; su.color = (1, .94, .84); so = bpy.data.objects.new("s", su); so.rotation_euler = (.75, .25, -.6); sc.collection.objects.link(so); cd = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam; cd.sensor_fit = "VERTICAL"; cd.angle = math.radians(60); cd.clip_end = 700; sc.render.resolution_x, sc.render.resolution_y = 1300, 760; sc.eevee.taa_render_samples = 8
for i, (a, b) in enumerate(views): A, B_ = V((a[0], -a[2], a[1])), V((b[0], -b[2], b[1])); cam.location = A; cam.rotation_euler = (B_ - A).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = os.path.join(H, "renders", out.replace(".png", "_%d.png" % i)); bpy.ops.render.render(write_still=True)
