# blender -b -P posesim.py -- cat.glb out.png Pose[,Pose...] : a cat in its sleeping poses, as the game bends it (three views each)
import bpy, sys, os, json, math, numpy as np
from mathutils import Vector as V3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import poses
g, out, names = sys.argv[-3:]; S = lambda v: np.array([v[0], v[2], v[1]]) * 10; j = json.load(open(g[:-3] + "json")); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=g); sc = bpy.context.scene
HID = ("EyeClosed", "LidAngry", "LidHalf", "EyeHappy", "EyeWide", "MouthOpen", "MouthSnarl"); arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
P = {b.name: S(arm.matrix_world @ b.head_local) for b in arm.data.bones}; par = {b.name: b.parent.name if b.parent else None for b in arm.data.bones}
def dep(n): return 0 if par[n] is None else 1 + dep(par[n])
order = sorted(P, key=dep)
for m in bpy.data.materials:
    if m.node_tree:
        for b in m.node_tree.nodes:
            if b.type == "BSDF_PRINCIPLED": b.inputs["Specular IOR Level"].default_value = 0
ms = []
for o in list(bpy.data.objects):
    if o.type != "MESH": continue
    if o.name.startswith("Eye_") or o.name.split(".")[0] == "Eye": o.hide_render = True
    elif o.name.startswith(HID) and not o.name.startswith("EyeClosed"): o.hide_render = True
    if o.hide_render: continue
    if o.data.color_attributes: at = o.data.color_attributes[0]; q = np.empty(len(at.data) * 4, np.float32); at.data.foreach_get("color", q); q = q.reshape(-1, 4); r = q[:, :3]; q[:, :3] = np.where(r <= .04045, r / 12.92, ((r + .055) / 1.055) ** 2.4); at.data.foreach_set("color", q.ravel())
    vg = [x.name for x in o.vertex_groups]; X = np.array([S(o.matrix_world @ v.co) for v in o.data.vertices]); W = np.zeros((len(X), len(order))); ix = {n: i for i, n in enumerate(order)}
    for i, v in enumerate(o.data.vertices):
        for e in v.groups:
            if vg[e.group] in ix: W[i, ix[vg[e.group]]] = e.weight
    W /= np.maximum(W.sum(1), 1e-9)[:, None]; o.modifiers.clear(); o.parent = None; o.matrix_world.identity(); ms.append((o, X, W))
sc.render.engine = "BLENDER_EEVEE"; sc.view_settings.view_transform = "Standard"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"].inputs; b[0].default_value = (.44, .43, .45, 1); b[1].default_value = 1.0
L = bpy.data.lights.new("s", "SUN"); L.energy = 2; L.angle = .3; l = bpy.data.objects.new("s", L); sc.collection.objects.link(l); c = bpy.data.cameras.new("c"); c.type = "ORTHO"; o_ = bpy.data.objects.new("c", c); sc.collection.objects.link(o_); sc.camera = o_; N = 300; sc.render.resolution_x = sc.render.resolution_y = N
gm = bpy.data.meshes.new("g"); gm.from_pydata([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [], [(0, 1, 2, 3)]); go = bpy.data.objects.new("g", gm); sc.collection.objects.link(go); mt = bpy.data.materials.new("g"); mt.use_nodes = True; mt.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.30, .42, .30, 1); gm.materials.append(mt)
rl, nk = [float(x) for x in j["pose"].split(",")][1:] if "pose" in j else (.08, -1.0); rows = []
for nm in names.split(","):
    a = poses.pose(nm, rl, nk, P, j["tailtip"], j.get("side", -.30)); M = {}
    for n in order: r = poses.R(*a.get(n, (0, 0, 0))); t = P[n] - r @ P[n]; p = M.get(par[n]); M[n] = (r, t) if p is None else (p[0] @ r, p[0] @ t + p[1])
    Y = []
    for o, X, W in ms:
        q = np.zeros_like(X)
        for i, n in enumerate(order):
            u = W[:, i] > .001
            if u.any(): q[u] += W[u, i][:, None] * (X[u] @ M[n][0].T + M[n][1])
        Y.append(q)
    fur = [k for k, m in enumerate(ms) if m[0].name.startswith("FurToy")][0]; low = np.sort(Y[fur][:, 1])[20]; allp = Y[fur]; mid = (allp.min(0) + allp.max(0)) / 2; mid[1] -= low; size = np.ptp(allp, axis=0).max() * .105 * 1.05; dm = np.array(order)[ms[fur][2].argmax(1)]; reg = lambda *k: np.sort(allp[np.array([d.startswith(k) for d in dm]), 1])[8] - low; print("POSE", nm, "low %.2f head %.2f chest %.2f hips %.2f tail %.2f arms %.2f legs %.2f" % (low, reg("Head"), reg("Chest", "Spine"), reg("Hips"), reg("Tail"), reg("Forearm", "PawF"), reg("Thigh", "Shin", "Hock", "PawB"))); T = []
    for (o, X, W), q in zip(ms, Y):
        q = q - np.array([0, low, 0]); o.data.vertices.foreach_set("co", (q[:, [0, 2, 1]] / 10).astype(np.float32).ravel()); o.data.normals_split_custom_set_from_vertices([(0, 0, 0)] * len(X)) if False else None
        if o.data.has_custom_normals: bpy.context.view_layer.objects.active = o; bpy.ops.mesh.customdata_custom_splitnormals_clear() if not o.data.is_editmode else None
        o.data.update()
    c.ortho_scale = size * 1.05
    for az, el in ((30, .45), (120, .45), (-60, .45), (0, 3.5)):
        d = V3((math.sin(math.radians(az)), -math.cos(math.radians(az)), el)).normalized(); o_.location = V3((mid[0] / 10, mid[2] / 10, mid[1] / 10)) + d * 6; o_.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); l.rotation_euler = (-(d + V3((d.y * .5, -d.x * .5, 1.0)))).to_track_quat("-Z", "Y").to_euler(); p = out + "_p.png"; sc.render.filepath = p; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(p); T.append(np.array(i.pixels[:]).reshape(N, N, 4)); bpy.data.images.remove(i); os.remove(p)
    rows.append(np.concatenate(T, 1))
A = np.concatenate(rows[::-1], 0); i = bpy.data.images.new("o", A.shape[1], A.shape[0]); i.pixels = A.ravel().tolist(); i.filepath_raw = out; i.file_format = "PNG"; i.save()
