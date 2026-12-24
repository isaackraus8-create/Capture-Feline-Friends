"""Scene builder for the promo pictures (icon, thumbnails, video cats): puts the game's own models in a ray-traced Blender scene.
1 unit = 1 stud. Cats face -Y (towards a camera at -Y) at yaw 0; + yaw turns them to their left (counter-clockwise from above)."""
import bpy, bmesh, sys, os, math, random, glob, json, struct
import numpy as np
from mathutils import Matrix, Vector as V, Euler
HERE = os.path.dirname(os.path.abspath(__file__)); EX = os.path.dirname(HERE); CATS = os.path.join(EX, "ToonCats", "out"); MAP = os.path.join(EX, "MapWork", "out")
sys.path.insert(0, os.path.join(EX, "ToonCats"))
D = math.radians
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); LIB.clear(); MATS.clear(); CLIB.clear()
LIB, MATS, CLIB = {}, {}, {}
def hexc(h): return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1,)
def mat(kind, tint=(1, 1, 1, 1), attr="Color", emit=0, rough=.75, tex=None, sss=0, alpha=1):
    key = (kind, tint, attr, emit, rough, tex and tex.name, sss, alpha)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(kind); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = .25
    if tex: t = nt.nodes.new("ShaderNodeTexImage"); t.image = tex; src = t.outputs[0]
    elif attr: a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = attr; g = nt.nodes.new("ShaderNodeGamma"); g.inputs[1].default_value = 2.2; nt.links.new(a.outputs[0], g.inputs[0]); src = g.outputs[0]
    else: r = nt.nodes.new("ShaderNodeRGB"); r.outputs[0].default_value = (1, 1, 1, 1); src = r.outputs[0]
    x = nt.nodes.new("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = "MULTIPLY"; x.inputs[0].default_value = 1; x.inputs[7].default_value = tint; nt.links.new(src, x.inputs[6]); out = x.outputs[2]
    nt.links.new(out, b.inputs["Base Color"])
    if emit: nt.links.new(out, b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    if sss: b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (.6, .35, .25); b.inputs["Subsurface Scale"].default_value = .3
    if tex:      # the inside of the fur, seen through a small gap, glows softly in its own color instead of looking black
        gm = nt.nodes.new("ShaderNodeNewGeometry"); mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .75; nt.links.new(gm.outputs["Backfacing"], mu.inputs[0]); nt.links.new(out, b.inputs["Emission Color"]); nt.links.new(mu.outputs[0], b.inputs["Emission Strength"])
    if alpha < 1: b.inputs["Alpha"].default_value = alpha
    MATS[key] = m; return m
INDEX = {}
def index():
    for f in sorted(glob.glob(os.path.join(MAP, "*.glb"))):
        n = os.path.basename(f)[:-4]
        if n.endswith("_part"): continue
        b = open(f, "rb").read(); k = struct.unpack("<I", b[12:16])[0]
        for x in json.loads(b[20:20 + k])["nodes"]: INDEX.setdefault(x["name"].split("__")[0], n)
index()
FLAGS = {}
def _load(name):
    f = INDEX[name]
    if f not in LIB:
        old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(MAP, f + ".glb")); LIB[f] = {}
        js = json.load(open(os.path.join(MAP, f + ".json")))
        for o in set(bpy.data.objects) - old:
            if o.type == "MESH":
                n = o.name.split("__")[0]; LIB[f].setdefault(n, []).append((o.name.split("__")[-1].split(".")[0], o.data, o.matrix_world.copy()))
        for o in set(bpy.data.objects) - old: bpy.data.objects.remove(o)
    return LIB[f][name]
def prop(name, at=(0, 0, 0), yaw=0, scale=1, tint=None, rot=None, layers=None, glow=2.2, center=False):
    """one of the game's map/gear models; tint = {Layer: 'hex'}"""
    M = Matrix.Translation(V(at)) @ (Euler([D(q) for q in rot]) if rot else Euler((0, 0, D(yaw)))).to_matrix().to_4x4() @ (Matrix.Diagonal((*([scale] * 3 if np.isscalar(scale) else scale), 1))); out = []
    for layer, me, mw in _load(name):
        if layers and layer not in layers: continue
        ca = me.color_attributes[0].name if len(me.color_attributes) else None; t = hexc((tint or {}).get(layer, "ffffff"))
        me2 = me.copy(); me2.materials.clear()
        g = layer == "Glow"; w = layer == "Water"
        me2.materials.append(mat(layer, t, ca, glow if g else 0, .15 if w else .75)); o = bpy.data.objects.new(name + "__" + layer, me2); bpy.context.scene.collection.objects.link(o); o.matrix_world = M @ mw; out.append(o)
    if center: ps = [o.matrix_world @ V(c) for o in out if not o.name.split("__")[1].startswith("Body") for c in o.bound_box]; d = V(at) - sum(ps, V()) / len(ps); [setattr(o, "matrix_world", Matrix.Translation(d) @ o.matrix_world) for o in out]
    return out
# ---- cats ----
def R(p, y=0, r=0):
    cp, sp, cy, sy, cr, sr = math.cos(p), math.sin(p), math.cos(y), math.sin(y), math.cos(r), math.sin(r)
    return np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]])
SW = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0.]])
def rest(cid, name):
    for q in open(os.path.join(CATS, "rest_%s.txt" % cid)).read().split("|"):
        h, *b = q.strip().split(";")
        if h.split("=")[0] == name: return {k: tuple(float(v) for v in x.split(",")) for k, x in (y.split(":") for y in b if ":" in y)}
    raise KeyError(name)
def both(d):
    o = {}
    for k, v in d.items():
        v = v if isinstance(v, tuple) else (v, 0, 0)
        if k.endswith("*"): o[k[:-1] + "L"] = v; o[k[:-1] + "R"] = (v[0], -v[1], -v[2])
        else: o[k] = v
    return o
STAND = {}
def part_legs(o):
    """fur weighted to a left and a right leg at once hangs like a web between them: give it to the nearer leg and cut the bridges"""
    g = {x.index: x.name for x in o.vertex_groups}; cut = set()
    for legs_ in (("Forearm", "PawF"), ("Shin", "Hock", "PawB")):
        side = {}
        for v in o.data.vertices:
            L = [(e.group, e.weight) for e in v.groups if g[e.group].startswith(legs_) and g[e.group].endswith("L")]; R_ = [(e.group, e.weight) for e in v.groups if g[e.group].startswith(legs_) and g[e.group].endswith("R")]; a, b = sum(w for _, w in L), sum(w for _, w in R_)
            if a > .02 and b > .02: [o.vertex_groups[i].remove([v.index]) for i, _ in (R_ if a >= b else L)]
            side[v.index] = 1 if a > b and a > .15 else -1 if b > a and b > .15 else 0
        cut |= {p.index for p in o.data.polygons if {1, -1} <= {side[i] for i in p.vertices}}
    if cut: bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[i] for i in cut], context="FACES_ONLY"); bm.to_mesh(o.data); bm.free()
TAILUP = both({"Tail1": .55, "Tail2": .25, "Tail3": .15, "Tail4": (-.2, .15, 0), "Tail5": (-.3, .2, 0)})
def legs(fl, fr, bl, br):
    """phases: each a (swing, fold); + swing = leg forward"""
    o = {}
    for s, (w, f) in (("L", fl), ("R", fr)): o.update({"UpperArm" + s: (w, 0, 0), "Forearm" + s: (f, 0, 0), "PawF" + s: (-f * .9, 0, 0)})
    for s, (w, f) in (("L", bl), ("R", br)): o.update({"Thigh" + s: (w, 0, 0), "Shin" + s: (-f, 0, 0), "Hock" + s: (f * .9, 0, 0), "PawB" + s: (-f * .5, 0, 0)})
    return o
GALLOP = {**legs((.95, .15), (.70, .35), (-.75, .15), (-.55, .1)), "Root": (.08, 0, 0), "Chest": (.10, 0, 0), "Neck": (-.05, 0, 0), "Head": (-.05, 0, 0), **both({"Tail1": .35, "Tail2": .15, "Tail3": .1, "Tail4": -.1, "Tail5": -.2})}
GATHER = {**legs((-.55, .5), (-.35, .9), (.85, .8), (.65, .6)), "Root": (-.05, 0, 0), "Chest": (-.2, 0, 0), "Spine": (-.15, 0, 0), "Neck": (.2, 0, 0), "Head": (.15, 0, 0), **TAILUP}
TROT = {**legs((.45, .1), (-.35, .5), (-.35, .15), (.35, .5)), "Head": (.05, .1, .05), **TAILUP}
POUNCE = {**legs((1.45, .3), (1.15, .5), (-.75, .1), (-.95, .1)), "Root": (.38, 0, 0), "Chest": (.05, 0, 0), "Neck": (-.25, 0, 0), "Head": (-.1, 0, 0), **TAILUP}
STANDUP = {"Root": (1.15, 0, 0), "Chest": (.1, 0, 0), "Neck": (-.65, 0, 0), "Head": (-.45, 0, 0), "ThighL": (-1.0, 0, 0), "ThighR": (-1.0, 0, 0), "UpperArmL": (.55, 0, -.25), "UpperArmR": (.2, 0, .25), "ForearmL": (.6, 0, 0), "ForearmR": (.9, 0, 0), **both({"Tail1": -.6, "Tail2": .1})}
FACES = {"open": ["Eye"], "happy": ["EyeHappy"], "wide": ["EyeWide"], "closed": ["EyeClosed"], "half": ["Eye", "LidHalf"], "angry": ["Eye", "LidAngry"]}
def cat(cid, at=(0, 0, 0), yaw=0, h=4, pose="Stand", eyes="open", mouth=None, turn=None, roll=0, pitch=0, ground=True, **extra):
    """h = height in studs standing (floor to ear tips). pose = a resting pose name or a dict of bone -> (pitch, yaw, roll). turn = (pitch, yaw, roll) added to the head"""
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(CATS, cid + ".glb")); new = [o for o in bpy.data.objects if o not in old]
    arm = next(o for o in new if o.type == "ARMATURE"); show = set(FACES[eyes]) | {"FurToy", "Acc", "Glow"} | ({mouth} if mouth else set()); ms = []
    for o in new:
        if o.type != "MESH": continue
        n = o.name.split(".")[0].split("_")[0]
        if n not in show: bpy.data.objects.remove(o); continue
        ca = o.data.color_attributes[0].name if len(o.data.color_attributes) else None; tex = None
        for m in o.data.materials:
            for q in (m.node_tree.nodes if m and m.node_tree else []):
                if q.type == "TEX_IMAGE": tex = q.image
        o.data.materials.clear(); o.data.materials.append(mat("Cat" + n, (1, 1, 1, 1), None if tex else ca, 2.0 if n == "Glow" else 0, .25 if n == "Eye" else .5 if n == "Acc" else .85, tex, .12 if n == "FurToy" else 0)); ms.append(o)
    bpy.context.view_layer.update()
    fur = next(o for o in ms if o.name.startswith("FurToy")); zs = [(fur.matrix_world @ v.co).z for v in fur.data.vertices]; k = h / (max(zs) - min(zs))
    p = dict(STAND if pose == "Stand" else rest(cid, pose) if isinstance(pose, str) else pose)
    for b, q in both(extra.get("bones", {})).items(): p[b] = q
    if turn: a = p.get("Head", (0, 0, 0)); p["Head"] = tuple(a[i] + turn[i] for i in range(3))
    A = np.array(arm.matrix_world.to_3x3().normalized())
    for b, q in p.items():
        pb = arm.pose.bones.get(b)
        if not pb: continue
        r = A.T @ (SW @ R(*q) @ SW) @ A; B = np.array(arm.data.bones[b].matrix_local.to_3x3()); pb.rotation_mode = "QUATERNION"; pb.rotation_quaternion = Matrix(B.T @ r @ B).to_quaternion()
    bpy.context.view_layer.update()
    hold = bpy.data.objects.new("Cat_" + cid, None); bpy.context.scene.collection.objects.link(hold)
    for o in new:
        try:
            if o.parent is None: o.parent = hold
        except ReferenceError: pass
    base = Matrix.Diagonal((k, k, k, 1)); hold.matrix_world = Euler((D(pitch), D(roll), D(yaw)), "XYZ").to_matrix().to_4x4() @ base; low = 0
    if ground:
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); e = fur.evaluated_get(dg); me = e.to_mesh(); z = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", z); z = z.reshape(-1, 3); mw = np.array(e.matrix_world); low = np.sort((z @ mw[:3, :3].T + mw[:3, 3])[:, 2])[14]; e.to_mesh_clear()
    hold.matrix_world = Matrix.Translation(V(at) - V((0, 0, low))) @ hold.matrix_world; hold["arm"] = arm.name; return hold
def bone_at(hold, bone, off=(0, 0, 0)):
    bpy.context.view_layer.update(); arm = bpy.data.objects[hold["arm"]]; return arm.matrix_world @ arm.pose.bones[bone].head + V(off)
# ---- shapes ----
def solid(bm, name, m, at=(0, 0, 0), rot=(0, 0, 0), sc=1, smooth=True, parent=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set("use_smooth", [smooth] * len(me.polygons)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; o.location = at; o.rotation_euler = [D(r) for r in rot]; o.scale = (sc,) * 3 if np.isscalar(sc) else sc; return o
def flat(h, rough=.6, emit=0, alpha=1): return mat("Flat" + h, hexc(h), None, emit, rough, alpha=alpha)
def box(size, r=.12, seg=4):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=r, segments=seg, affect="EDGES", profile=.5); return bm
def ball(r=1, sub=4): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r); return bm
def cyl(r, h, seg=32, bev=0):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .8], offset=bev, segments=4, affect="EDGES", profile=.5)
    return bm
def tube(pts, r, m, taper=False):
    cu = bpy.data.curves.new("t", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.use_fill_caps = True; s = cu.splines.new("NURBS"); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 3
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = 1 - .8 * i / (len(pts) - 1) if taper else 1
    cu.materials.append(m); o = bpy.data.objects.new("t", cu); bpy.context.scene.collection.objects.link(o); return o
def star(at, r, col="fff3a0", emit=3, rot=(90, 0, 0), pts=5, inner=.45, depth=.25):
    bm = bmesh.new(); n = pts * 2; vs = [bm.verts.new((r * (1 if i % 2 == 0 else inner) * math.sin(i * math.pi / pts), r * (1 if i % 2 == 0 else inner) * math.cos(i * math.pi / pts), 0)) for i in range(n)]; f = bm.faces.new(vs); e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "z", r * depth) for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=r * .06, segments=2, affect="EDGES"); return solid(bm, "star", flat(col, .3, emit), at, rot)
def heart(at, r, col="ff5f9a", rot=(90, 0, 0), emit=.4):
    bm = bmesh.new(); vs = [bm.verts.new((r * 16 * math.sin(t) ** 3 / 16, r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16, 0)) for t in np.linspace(0, 2 * math.pi, 41)[:-1]]; f = bm.faces.new(vs); e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "z", r * .5) for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .8], offset=r * .18, segments=4, affect="EDGES"); return solid(bm, "heart", flat(col, .3, emit), at, rot)
def confetti(center, spread, n, seed=1, size=.22, cols=("ff7fb5", "ffd84f", "6fd3ff", "a98bff", "7be39a", "ffffff")):
    rng = random.Random(seed)
    for i in range(n): solid(box((size, size * 1.7, size * .15), size * .03, 1), "c", flat(cols[i % len(cols)], .4, .25), [center[k] + rng.uniform(-spread[k], spread[k]) for k in range(3)], [rng.uniform(0, 360) for _ in range(3)])
def puff(at, r, n=9, seed=1, col="ffffff", spread=(1, 1, .6), alpha=1):
    rng = random.Random(seed); bm = bmesh.new()
    for i in range(n): q = r * rng.uniform(.4, .8); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=q, matrix=Matrix.Translation(V([rng.uniform(-1, 1) * r * spread[k] for k in range(3)])))
    return solid(bm, "puff", mat("Puff", hexc(col), None, .15, .9, alpha=alpha), at)
# ---- the player: a chunky toy figure in the shape of a Roblox avatar ----
def kid(at, yaw=0, k=1, pose=None, face="scared", shirt="2f7df0", pants="34406b", skin="f2b98f", hair="5a3420", shoes="f4f4fa", lean=0, tilt=0, cap=None, head=(0, 0, 0)):
    """pose: ArmL/ArmR/LegL/LegR = (swing forward deg, out deg, bend deg). About 5.2 studs tall. Faces -Y."""
    P = dict(ArmL=(0, 6, 5), ArmR=(0, 6, 5), LegL=(0, 0, 0), LegR=(0, 0, 0)); P.update(pose or {}); S, SH, PA, HA, SO = flat(skin, .55), flat(shirt, .7), flat(pants, .7), flat(hair, .6), flat(shoes, .5)
    root = bpy.data.objects.new("Kid", None); bpy.context.scene.collection.objects.link(root); root.location = at; root.rotation_euler = (D(lean), D(tilt), D(yaw)); root.scale = (k,) * 3
    def grp(par, loc, rot=(0, 0, 0)): o = bpy.data.objects.new("j", None); bpy.context.scene.collection.objects.link(o); o.parent = par; o.location = loc; o.rotation_euler = [D(r) for r in rot]; return o
    hip = grp(root, (0, 0, 2.05)); solid(box((1.95, 1.0, 1.95), .2), "torso", SH, (0, 0, .98), parent=hip); solid(box((2.0, 1.05, .32), .13), "belt", PA, (0, 0, .1), parent=hip)
    pb = flat("ffffff", .5)
    for x, z, r in ((0, .92, .25), (-.32, 1.24, .12), (-.11, 1.38, .13), (.11, 1.38, .13), (.32, 1.24, .12)): solid(cyl(r, .06, 24, .02), "paw", pb, (x, -.51, z), (90, 0, 0), parent=hip)
    for s, x in (("L", 1), ("R", -1)):
        sw, out, bend = P["Arm" + s]; a = grp(hip, (x * 1.42, 0, 1.72), (sw, -x * out, 0)); solid(box((.88, .92, .95), .2), "ua", SH, (0, 0, -.35), parent=a); b = grp(a, (0, 0, -.78), (bend, 0, 0)); solid(box((.8, .84, .85), .18), "fa", S, (0, 0, -.22), parent=b); solid(box((.84, .88, .5), .2), "hand", S, (0, 0, -.72), parent=b)
        sw, out, bend = P["Leg" + s]; a = grp(hip, (x * .5, 0, .05), (sw, -x * out, 0)); solid(box((.92, .96, 1.1), .16), "ul", PA, (0, 0, -.45), parent=a); b = grp(a, (0, 0, -.95), (-bend, 0, 0)); solid(box((.88, .92, .85), .15), "ll", PA, (0, 0, -.3), parent=b); solid(box((.95, 1.2, .42), .16), "shoe", SO, (0, -.12, -.88), parent=b)
    H = grp(hip, (0, 0, 1.95), head); solid(cyl(.82, 1.42, 40, .28), "head", S, (0, 0, .74), parent=H); W, K, M = flat("ffffff", .2), flat("20182e", .2), flat("7a2238", .5)
    ey = .28; big = face == "scared"
    for x in (-1, 1):
        a = x * .36; y = -math.sqrt(.82 ** 2 - a * a)
        if big or face == "wow": solid(ball(.235), "ew", W, (a, y + .05, .88), sc=(1, .35, 1.15), parent=H); solid(ball(.10), "ep", K, (a, y - .035, .88), sc=(1, .35, 1.15), parent=H); solid(ball(.035), "eh", W, (a + .035, y - .07, .93), parent=H)
        else: solid(ball(.13), "ep", K, (a, y + .01, .86), sc=(1, .4, 1.55), parent=H); solid(ball(.045), "eh", W, (a + .035, y - .045, .97), parent=H)
        solid(box((.3, .1, .075), .03), "br", HA, (a, y - .01, 1.25), (0, x * (16 if big else -8), x * 14), parent=H)
        solid(ball(.12), "bl", flat("ff8f8f", .7), (x * .56, -.57, .6), sc=(1, .3, .6), parent=H)
    if big or face == "wow": solid(ball(.2), "mo", M, (0, -.79, .47), sc=(1, .3, 1.0 if big else 1.2), parent=H); solid(ball(.12), "to", flat("ff7d92"), (0, -.825, .39), sc=(1, .28, .6), parent=H)
    else:
        bm = ball(.27); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_outer=True); bmesh.ops.holes_fill(bm, edges=bm.edges); solid(bm, "mo", M, (0, -.775, .6), sc=(1, .3, .9), parent=H); solid(ball(.13), "to", flat("ff7d92"), (0, -.80, .44), sc=(1, .28, .55), parent=H)
    bm = bmesh.new(); rng = random.Random(4)
    for i in range(46):
        t, f = rng.uniform(0, 2 * math.pi), rng.uniform(0, 1); q = V((.80 * math.cos(t) * math.sin(f * 1.75), .80 * math.sin(t) * math.sin(f * 1.75), 1.02 + .58 * math.cos(f * 1.75)))
        if q.y < -.25 and q.z < 1.32: continue
        d = V((q.x, q.y, .25 + rng.uniform(-.1, .25))).normalized(); bmesh.ops.create_cone(bm, segments=7, radius1=.33, radius2=.05, depth=.6, matrix=Matrix.Translation(q + d * .12) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4())
    bmesh.ops.create_icosphere(bm, subdivisions=3, radius=.86, matrix=Matrix.Translation((0, .06, 1.2)) @ Matrix.Diagonal((1, 1, .55, 1))); solid(bm, "hair", HA, smooth=False, parent=H)
    if cap: solid(ball(.93), "cap", flat(cap), (0, .02, 1.28), sc=(1, 1, .6), parent=H); solid(box((1.3, .9, .14), .06), "brim", flat(cap), (0, -1.0, 1.32), (6, 0, 0), parent=H)
    root["hip"] = hip.name; return root
# ---- light, sky, camera ----
def sky(top=(.10, .42, .95), low=(.62, .86, 1.0), strength=1.0, light=None, clouds=.55, seed=0, haze=None):
    """painted gradient sky with soft clouds for the camera; light = color of the ambient light"""
    s = bpy.context.scene; w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; nt = w.node_tree; N = nt.nodes; L = nt.links; bg = next(n for n in N if n.type == "BACKGROUND"); tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sp.inputs[0]); r = N.new("ShaderNodeValToRGB"); L.new(sp.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].position = 0.0; e[0].color = (*low, 1); e[1].position = .55; e[1].color = (*top, 1)
    n = N.new("ShaderNodeTexNoise"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.6, 1.6, 5); mp.inputs["Location"].default_value = (seed, seed * .7, 0); L.new(tc.outputs["Generated"], mp.inputs[0]); L.new(mp.outputs[0], n.inputs["Vector"]); n.inputs["Scale"].default_value = 1.7; n.inputs["Detail"].default_value = 5; n.inputs["Roughness"].default_value = .5; c = N.new("ShaderNodeValToRGB"); L.new(n.outputs[0], c.inputs[0]); c.color_ramp.elements[0].position = .50; c.color_ramp.elements[0].color = (0, 0, 0, 1); c.color_ramp.elements[1].position = .62; c.color_ramp.elements[1].color = (clouds,) * 3 + (1,)
    m = N.new("ShaderNodeMix"); m.data_type = "RGBA"; L.new(c.outputs[0], m.inputs[0]); L.new(r.outputs[0], m.inputs[6]); m.inputs[7].default_value = (1, 1, 1, 1); L.new(m.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = strength
    if light:
        b2 = N.new("ShaderNodeBackground"); b2.inputs[0].default_value = (*light[:3], 1); b2.inputs[1].default_value = light[3]; lp = N.new("ShaderNodeLightPath"); mx = N.new("ShaderNodeMixShader"); L.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); L.new(b2.outputs[0], mx.inputs[1]); L.new(bg.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], next(q for q in N if q.type == "OUTPUT_WORLD").inputs[0])
def stars(n, seed=3, dist=900, zmin=.05, size=(.8, 2.2), cam=(0, 0, 0), ahead=(0, 1)):
    rng = random.Random(seed); bm = bmesh.new()
    for i in range(n):
        a = math.atan2(ahead[0], ahead[1]) + rng.uniform(-1.1, 1.1); z = rng.uniform(zmin, 1); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rng.uniform(*size), matrix=Matrix.Translation(V(cam) + V((math.sin(a), math.cos(a), z)).normalized() * dist))
    solid(bm, "stars", flat("fff7e0", .5, 6))
def sun(az=-40, el=48, energy=4.2, color=(1, .93, .80), soft=3):
    l = bpy.data.lights.new("sun", "SUN"); l.energy = energy; l.color = color; l.angle = D(soft); o = bpy.data.objects.new("sun", l); bpy.context.scene.collection.objects.link(o); d = V((math.sin(D(az)) * math.cos(D(el)), -math.cos(D(az)) * math.cos(D(el)), math.sin(D(el)))); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return o
def lamp(at, power, color=(1, 1, 1), size=2, to=None):
    l = bpy.data.lights.new("a", "AREA" if to else "POINT"); l.energy = power; l.color = color
    if to: l.size = size
    else: l.shadow_soft_size = size
    o = bpy.data.objects.new("a", l); bpy.context.scene.collection.objects.link(o); o.location = at
    if to: o.rotation_euler = (V(at) - V(to)).to_track_quat("Z", "Y").to_euler()
    return o
def camera(at, to, lens=35, roll=0, fstop=None, focus=None):
    c = bpy.data.cameras.new("cam"); c.lens = lens; c.clip_end = 5000; o = bpy.data.objects.new("cam", c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; o.location = at; o.rotation_euler = ((V(to) - V(at)).to_track_quat("-Z", "Y") @ Euler((0, 0, D(roll))).to_quaternion()).to_euler()
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = (V(focus or to) - V(at)).length
    return o
def haze(density, color=(.7, .85, 1), size=(1500, 1500, 260), at=(0, 500, 100)):
    m = bpy.data.materials.new("haze"); m.use_nodes = True; nt = m.node_tree; [nt.nodes.remove(n) for n in list(nt.nodes) if n.type == "BSDF_PRINCIPLED"]; v = nt.nodes.new("ShaderNodeVolumeScatter"); v.inputs[0].default_value = (*color, 1); v.inputs["Density"].default_value = density; nt.links.new(v.outputs[0], next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL").inputs["Volume"]); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); solid(bm, "haze", m, at, sc=size)
def ground(col="6cc24a", col2="8ddb5c", size=900, z=0, bumps=.0, seed=1, rough=.9, scale=.05):
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=size); o = solid(bm, "ground", None or bpy.data.materials.new("gr"), (0, 0, z)); m = o.data.materials[0]; m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = .15; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 2; g = nt.nodes.new("ShaderNodeNewGeometry"); nt.links.new(g.outputs[0], n.inputs["Vector"]); r = nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(n.outputs[0], r.inputs[0]); r.color_ramp.elements[0].position = .42; r.color_ramp.elements[0].color = hexc(col); r.color_ramp.elements[1].position = .58; r.color_ramp.elements[1].color = hexc(col2); nt.links.new(r.outputs[0], b.inputs["Base Color"]); return o
def patch(pts, col, z=.03, r=.0):
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in pts]); return solid(bm, "patch", flat(col, .9), (0, 0, z))
def scatter(names, n, area, seed=1, scale=(.8, 1.3), avoid=(), tint=None):
    """area = (x0, x1, y0, y1); avoid = [(x, y, radius)]"""
    rng = random.Random(seed)
    for i in range(n):
        for _ in range(20):
            x, y = rng.uniform(area[0], area[1]), rng.uniform(area[2], area[3])
            if all((x - a) ** 2 + (y - b) ** 2 > r * r for a, b, r in avoid): prop(rng.choice(names), (x, y, 0), rng.uniform(0, 360), rng.uniform(*scale), tint); break
def render(path, w, h, samples=128, exposure=0, look=None):
    s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.samples = samples; s.cycles.use_adaptive_sampling = True; s.cycles.use_denoising = True; s.cycles.max_bounces = 6
    try:
        p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "OPTIX"; p.get_devices(); [setattr(d, "use", d.type == "OPTIX") for d in p.devices]; s.cycles.device = "GPU"; s.cycles.denoiser = "OPTIX"
    except Exception as e: print("CPU", e)
    s.view_settings.view_transform = "Standard"; s.view_settings.exposure = exposure
    try: s.view_settings.look = look or "Medium High Contrast"
    except TypeError as e: print("LOOK", e)
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.filepath = path; s.render.image_settings.file_format = "PNG"; bpy.ops.render.render(write_still=True); print("RENDERED", path)
