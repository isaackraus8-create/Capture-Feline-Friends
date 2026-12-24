# The ferry ride's living wave (2026-12-24, owner request: "looks like a wave actually formed under you and carried you to the next island").
# A flat sheet of water, 84 wide (x) and 88 long (+y = the way the boat goes = Roblox -Z), on 3 x 19 bones: L / C / R by row. Controllers.BoatRide lifts
# and tilts the bones into a swell that grows, runs and sinks again. "Water" is the skin; "Foam" the white crest and the streaks, faded in when it breaks.
# Run: blender -b -t 3 --factory-startup -P swell.py
import bpy, math, os, random, numpy as np
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); bpy.ops.wm.read_factory_settings(use_empty=True)
W, Y0, Y1, N = 42, -54, 36, 19; STEP = (Y1 - Y0) / (N - 1); r = random.Random(5); sm = lambda f: f * f * (3 - 2 * f)
lin = lambda h: [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]                        # (Roblox reads the numbers as they are: no linear light here)
def weights(x, y):
    k = min(max((y - Y0) / STEP, 0), N - 1 - 1e-6); q = int(k); f = sm(k - q) * .5 + (k - q) * .5; u = min(max(x / W, -1), 1) * 2 + 2; c = min(int(u), 3); g = sm(u - c); o = {}
    for ci, a in ((c, 1 - g), (c + 1, g)):
        for ri, b in ((q, 1 - f), (q + 1, f)):
            n = {1: "L", 2: "C", 3: "R"}.get(ci); n = n + "%02d" % ri if n else "Base"; o[n] = o.get(n, 0) + a * b
    return {a: b for a, b in o.items() if b > .004}
SEA, MIDC, DEEP, FACE, LIGHT = map(lin, ("38D2F6", "33C6F2", "28ADE8", "45CFF5", "86E6F8"))
ramp = [(-54, SEA), (-34, SEA), (-18, MIDC), (-7, FACE), (-1, LIGHT), (3, LIGHT), (8, FACE), (16, DEEP), (26, MIDC), (33, SEA), (36, SEA)]
def colour(x, y):
    e = max(0, 1 - abs(x / W) ** 2.2); c = [np.interp(y + 1.1 * math.sin(x * .35) + .8 * math.sin(x * .83 + 2), [a for a, _ in ramp], [b[i] for _, b in ramp]) for i in range(3)]; g = max(0, math.sin(x * .9 + 1.3 * math.sin(y * .16) + .6 * math.sin(x * .37 + y * .1)) - .55) / .45 * math.exp(-((y - 6) / 15) ** 2) * .5   # pale streaks drawn up the face
    c = [v + (w - v) * g for v, w in zip(c, LIGHT)]; return [s + (v - s) * e for s, v in zip(SEA, c)] + [1]
def obj(name, vs, fs, cs):
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); a = me.color_attributes.new("Color", "BYTE_COLOR", "CORNER")
    for l in me.loops: a.data[l.index].color = cs[l.vertex_index]
    for p in me.polygons: p.use_smooth = True
    me.color_attributes.active_color = a; o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
arm = bpy.data.armatures.new("Rig"); ao = bpy.data.objects.new("Rig", arm); bpy.context.scene.collection.objects.link(ao); bpy.context.view_layer.objects.active = ao
bpy.ops.object.mode_set(mode="EDIT"); root = arm.edit_bones.new("Base"); root.head = (0, 0, 0); root.tail = (0, 0, 1)
for n, x in (("L", -W / 2), ("C", 0), ("R", W / 2)):
    for q in range(N): b = arm.edit_bones.new(n + "%02d" % q); b.head = (x, Y0 + STEP * q, 0); b.tail = (x, Y0 + STEP * q, 1); b.parent = root
bpy.ops.object.mode_set(mode="OBJECT")
def rig(o):
    for i, v in enumerate(o.data.vertices):
        for n, w in weights(v.co.x, v.co.y).items(): (o.vertex_groups.get(n) or o.vertex_groups.new(name=n)).add([i], w, "REPLACE")
    o.parent = ao; o.modifiers.new("Armature", "ARMATURE").object = ao
NX, NY = 64, 72; vs = []; cs = []
for j in range(NY + 1):
    for i in range(NX + 1): x = (i / NX * 2 - 1) * W; y = Y0 + (Y1 - Y0) * j / NY; vs.append((x, y, 0)); cs.append(colour(x, y))
fs = [(j * (NX + 1) + i, j * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i) for j in range(NY) for i in range(NX)]
rig(obj("Water", vs, fs, cs))
V, F, C = [], [], []; WH, SH = lin("FFFFFF"), lin("C4ECFA")
def lump(x, y, a, b, h, seg=12):                                                            # a round cushion of foam lying on the water, its rim a little under it
    s = len(V); ph = r.uniform(0, 6)
    for k, (rr, z) in enumerate(((1, -.3), (.95, .28), (.72, .72), (.38, .95))):
        for i in range(seg): t = 2 * math.pi * i / seg; w = rr * (1 + .08 * math.sin(3 * t + ph)); V.append((x + a * w * math.cos(t), y + b * w * math.sin(t), h * z)); C.append((SH if k == 0 else WH) + [1])
    V.append((x, y, h)); C.append(WH + [1])
    for k in range(3):
        for i in range(seg): j = (i + 1) % seg; F.append((s + k * seg + i, s + k * seg + j, s + (k + 1) * seg + j, s + (k + 1) * seg + i))
    for i in range(seg): F.append((s + 3 * seg + i, s + 3 * seg + (i + 1) % seg, s + 4 * seg))
crest = lambda x: .5 + .7 * math.sin(x * .31) + .4 * math.sin(x * .77 + 1)
for i in range(58): x = (i + .5) / 58 * 64 - 32 + r.uniform(-.3, .3); e = 1 - abs(x / 35) ** 2.4; q = r.uniform(.75, 1.25) * (.4 + .6 * e); lump(x, crest(x) + r.uniform(-.7, .7), 1.15 * q, 1.0 * q, .95 * q)
for i in range(26): x = r.uniform(-29, 29); q = r.uniform(.35, .7); lump(x, crest(x) + r.choice((-1, 1)) * r.uniform(1.3, 2.4), q, q, q * .7, 10)
for i in range(34): x = r.uniform(-27, 27); lump(x, crest(x) + r.uniform(2.4, 6.5) * (1 if i % 3 else -1.4), r.uniform(.14, .34), r.uniform(1.0, 2.6), .1, 10)   # thin runs of foam down the face and behind
rig(obj("Foam", V, F, C))
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "swell.glb"), export_format="GLB", use_selection=True, export_skins=True, export_animations=False, export_yup=True, export_vertex_color="ACTIVE", export_active_vertex_color_when_no_material=True, export_normals=True, export_materials="NONE")
print("DONE", len(vs), len(fs), len(V), len(F), "bones", len(arm.bones))
