# Water for the catch shows (2026-12-23, owner request "typhoons should look more realistic"): run with Blender:
#   blender -b --factory-startup -P water_art.py   -> out/water_spout.glb, out/wa_<spout|whirl|foam>.png
# A real waterspout: a dark spot on the sea, light and dark bands spiralling into it, a wide ring of spray at its foot and a thin
# hollow funnel that opens toward the cloud; the middle turns much faster than the edge. So the spout has two shells (A inside,
# B outside), each on its own bones: CatchShow/ShowWorld (Controllers.WaterFx) spin them at different speeds and bend the column.
import bpy, os, math, zlib, struct, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); PI = math.pi; rg = np.random.default_rng(11)
def png(p, I):
    h, w, c = I.shape; I = np.clip(I * 255 + .5, 0, 255).astype(np.uint8); raw = b"".join(b"\0" + I[y].tobytes() for y in range(h)); ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(os.path.join(OUT, p), "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6 if c == 4 else 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b""))
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def waves(u, v, ks, kv, n, fall=.8):       # noise that tiles in u (whole numbers of waves), long along v
    f = 0; s = 0
    for _ in range(n): k = rg.integers(*ks); a = k ** -fall; f = f + a * np.cos(2 * PI * (k * u + rg.uniform(-kv, kv) * v + rg.random())); s += a * a / 2
    return f / math.sqrt(s)
# ---- the spout's skin: left half = inner shell, right half = outer; v = 0 at the foot
N = 1024; x = (np.arange(N // 2) + .5) / (N // 2); y = 1 - (np.arange(N) + .5) / N; U, V_ = np.meshgrid(x, y)
def shell(turns, lo, hi, seedk, thin):
    warp = .045 * waves(U + turns * V_, V_, (1, 5), 2.2, 8); w = U + turns * V_ + warp
    big = waves(w, V_, (2, 8), 1.6, 14); fine = waves(w + .02 * big, V_, seedk, 3.5, 36, .45); rid = 1 - np.abs(fine) / 1.5
    foam = ss(.62, .98, rid) * ss(-.9, .8, big); body = .5 + .25 * big + .18 * fine
    ends = ss(0, .05, V_) * (1 - ss(.72, .99, V_ + .05 * big)); torn = ss(-1.6, .5, big + .5 * fine)
    a = (lo + (hi - lo) * np.clip(body, 0, 1)) * (thin + (1 - thin) * torn); a = np.maximum(a, foam * .95) * ends
    deep, mid, white = np.array([.36, .62, .78]), np.array([.66, .87, .96]), np.ones(3); b = np.clip(body, 0, 1)[..., None]; c = deep * (1 - b) + mid * b; c = c * (1 - foam[..., None]) + white * foam[..., None]
    return np.concatenate([c, a[..., None]], 2)
png("wa_spout.png", np.concatenate([shell(1.1, .72, .98, (6, 26), .75), shell(1.7, .0, .42, (5, 22), .1)], 1))
# ---- the whirlpool: bands that spiral into the middle, foam torn along them (white, tinted by script)
a = (np.arange(N) + .5) / N * 2 - 1; X, Y = np.meshgrid(a, -a); R = np.hypot(X, Y); T = np.arctan2(Y, X) / (2 * PI); L = np.log(R + .03)
S = T + .62 * L; q = L * 1.3                 # (along a band S stays the same)
warp = .03 * waves(S, q, (1, 5), 1.5, 8); big = waves(S + warp, q, (3, 8), .9, 12); fine = waves(S + warp, q, (9, 40), 3, 40, .4); rid = 1 - np.abs(fine) / 1.5
A = ss(.55, .98, rid) * ss(-.7, 1.0, big) * .95 + .22 * ss(-.2, 1.5, big); A *= ss(.05, .16, R) * (1 - ss(.55, .98, R + .05 * big))
png("wa_whirl.png", np.dstack([np.ones_like(A)] * 3 + [A]))
# ---- foam that floats on the sea: a net of thin lines, tiles both ways
M = 512; b = (np.arange(M) + .5) / M; X, Y = np.meshgrid(b, b); X, Y = X + .02 * np.sin(2 * PI * (2 * Y + .1)) + .012 * np.sin(2 * PI * (5 * Y + .4)), Y + .02 * np.sin(2 * PI * (2 * X + .6)) + .012 * np.sin(2 * PI * (4 * X))
P = rg.random((46, 2)); D = []
for p in P: dx = np.abs((X - p[0] + .5) % 1 - .5); dy = np.abs((Y - p[1] + .5) % 1 - .5); D.append(np.hypot(dx, dy))
D = np.sort(np.array(D), 0); e = D[1] - D[0]; patch = .5 + .5 * np.cos(2 * PI * (X + .2)) * np.cos(2 * PI * (Y * 1 + .3)); A = (1 - ss(.0, .022, e)) * (.35 + .65 * patch) + .18 * (1 - ss(0, .07, e))
png("wa_foam.png", np.dstack([np.ones_like(A)] * 3 + [np.clip(A, 0, 1)]))
# ---- the mesh
bpy.ops.wm.read_factory_settings(use_empty=True); H = 24; B = 7; SEG = 28; ROW = 30
def rad(t, outer): r = .95 + .5 * t + 3.4 * t ** 3 + .9 * math.exp(-t / .05); return r * 1.3 + .35 + 1.1 * math.exp(-t / .07) if outer else r
vs, fs, uv, wt = [], [], [], []
for sh in (0, 1):
    base = len(vs)
    for j in range(ROW + 1):
        t = j / ROW; r = rad(t, sh)
        for i in range(SEG + 1): u = i / SEG; vs.append((r * math.cos(2 * PI * u), r * math.sin(2 * PI * u), H * t)); uv.append((sh * .5 + .002 + u * .496, t)); k = t * (B - 1); q = min(int(k), B - 2); f = k - q; f = f * f * (3 - 2 * f); wt.append(((sh, q, 1 - f), (sh, q + 1, f)))
    for j in range(ROW):
        for i in range(SEG): p = base + j * (SEG + 1) + i; fs.append((p, p + 1, p + SEG + 2, p + SEG + 1))
me = bpy.data.meshes.new("Spout"); me.from_pydata(vs, [], fs); l = me.uv_layers.new(name="UVMap")
for lp in me.loops: l.data[lp.index].uv = uv[lp.vertex_index]
for p in me.polygons: p.use_smooth = True
o = bpy.data.objects.new("Spout", me); bpy.context.scene.collection.objects.link(o); arm = bpy.data.armatures.new("Rig"); ao = bpy.data.objects.new("Rig", arm); bpy.context.scene.collection.objects.link(ao)
bpy.context.view_layer.objects.active = ao; bpy.ops.object.mode_set(mode="EDIT"); root = arm.edit_bones.new("Base"); root.head = (0, 0, 0); root.tail = (0, 0, 1)
for sh in (0, 1):
    for q in range(B): b = arm.edit_bones.new("AB"[sh] + str(q)); z = H * q / (B - 1); b.head = (0, 0, z); b.tail = (0, 0, z + 1); b.parent = root
bpy.ops.object.mode_set(mode="OBJECT"); [o.vertex_groups.new(name="AB"[s] + str(q)) for s in (0, 1) for q in range(B)]
for i, w in enumerate(wt):
    for s, q, f in w:
        if f > 0: o.vertex_groups["AB"[s] + str(q)].add([i], f, "REPLACE")
o.parent = ao; o.modifiers.new("Armature", "ARMATURE").object = ao
bpy.ops.object.select_all(action="SELECT"); bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "water_spout.glb"), export_format="GLB", export_skins=True, export_animations=False, export_yup=True, export_normals=True, export_materials="NONE")
print("DONE", len(vs), len(fs))
