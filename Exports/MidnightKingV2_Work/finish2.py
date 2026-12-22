# Midnight King v2: paint, accessories, rig, posable pieces, weights, fur bake, GLB export.
import os, bpy, random, time
HERE = os.path.dirname(bpy.data.filepath)
exec(open(os.path.join(HERE, "mk2lib.py")).read(), globals())
from mathutils import kdtree

HO = V((0, -0.35, 0.6))
BS = V((0, 0, -0.5))   # back legs moved forward
TAIL = [(0, 9.6, 5.6), (0, 8.8, 7.8), (0, 9.5, 10.1), (0, 12.0, 11.45), (0, 14.7, 11.25), (0, 16.4, 9.9)]
TIP = V((0, 17.0, 9.3))
EXPORT = os.path.join(HERE, "MidnightKingV2.glb")
SKIN = os.path.join(HERE, "MidnightKingV2_Skin.png")


def st(p):  # Blender -> studs
    return V((p.x / S, p.z / S, p.y / S))


def C(r, g, b): return lin((r, g, b))
FUR = C(46, 42, 188); DEEP = C(32, 28, 140); BIB = C(166, 156, 240); TIPC = C(214, 208, 250)
PINK = C(240, 160, 205); PINKD = C(215, 120, 175)


def mix(a, b, t):
    t = max(0.0, min(1.0, t)); return tuple(a[i] * (1 - t) + b[i] * t for i in range(4))


def ss(e0, e1, x):
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)


def shade(c, p):
    k = 0.84 + 0.24 * ss(3.0, 15.0, p.y)
    return (c[0] * k, c[1] * k, c[2] * k, 1)


def body_col(pb, nb):
    p = st(pb); n = V((nb.x, nb.z, nb.y))
    c = mix(FUR, DEEP, 0.35 * ss(9.5, 11.5, p.y) * ss(0.3, 0.9, n.y))     # a deeper back
    # lavender bib: the front of the chest and the throat, a soft edge, longer locks at the bottom
    bib = (1 - ss(-4.3, -3.6, p.z)) * (1 - ss(1.15, 1.75, abs(p.x) - 0.25 * max(0.0, p.y - 9.0))) * ss(7.2, 8.0, p.y)
    c = mix(c, BIB, bib)
    c = mix(c, mix(FUR, BIB, 0.25), (1 - ss(6.6, 7.4, p.y)) * 0.6)         # a slightly lighter belly
    return shade(c, p)


EARS = {}
for sx in (1, -1):
    base = V((1.42 * sx, 14.95, -7.5)) + HO
    axis = V((0.3 * sx, 1.0, 0.08)).normalized()
    f = V((-0.25 * sx, 0, -1))
    u = axis.cross(f).normalized(); w = u.cross(axis)
    EARS[sx] = (base, axis, u, w)


def ear_inner(p, n):
    for sx, (base, axis, u, w) in EARS.items():
        q = p - base
        a = q.dot(axis)
        if 0.15 < a < 3.3:
            hw = 1.3 * (1 - a / 3.4)
            side = abs(q.dot(u)) / max(hw, 1e-3)
            if q.dot(w) > -0.05 and n.dot(w) > 0.15:
                return (1 - ss(0.55, 0.8, side)) * ss(0.15, 0.45, a) * (1 - ss(2.9, 3.3, a))
    return 0.0


def head_col(pb, nb):
    p = st(pb); n = V((nb.x, nb.z, nb.y))
    c = FUR
    e = ear_inner(p, n)
    c = mix(c, mix(PINK, PINKD, 0.4 * ss(0.4, 1.0, e)), e)
    c = mix(c, mix(FUR, BIB, 0.45), (1 - ss(12.0, 12.4, p.y)) * (1 - ss(0.5, 0.9, abs(p.x))) * (1 - ss(-8.8, -8.0, p.z)))  # a paler chin
    return shade(c, p)


def leg_col(pb, nb):
    return shade(FUR, st(pb))


def tail_col(pb, nb):
    p = st(pb)
    d = (p - TIP).length
    return shade(mix(FUR, TIPC, 1 - ss(1.05, 1.55, d)), V((0, 14, 0)) if d < 1.6 else p)


def paint_all():
    paint(bpy.data.objects[P + "Body"], body_col)
    paint(bpy.data.objects[P + "Head"], head_col)
    paint(bpy.data.objects[P + "Tail"], tail_col)
    for n in ("LegFL", "LegFR", "LegBL", "LegBR"):
        paint(bpy.data.objects[P + n], leg_col)


# ---------------------------------------------------------------- accessories
def gmat(name, rgb, rough=0.3, emit=0.0, metal=0.0):
    m = flat_material(name, rgb, rough=rough, emit=emit)
    bs = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bs.inputs["Metallic"].default_value = metal
    m.diffuse_color = lin(rgb)
    return m


def sphere(name, c, r, m, sub=2):
    bm = bmesh.new()
    if sub == "diamond":   # an octahedron: a cut gem
        bmesh.ops.create_uvsphere(bm, u_segments=4, v_segments=2, radius=r, matrix=Matrix.Translation(c))
    else:
        bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r, matrix=Matrix.Translation(c))
    o = mesh_obj(name, bm); set_mat(o, m); return o


def join(name, objs):
    vl = bpy.context.view_layer
    for x in vl.objects:
        x.select_set(False)
    for o in objs:
        o.hide_set(False); o.select_set(True)
    vl.objects.active = objs[0]
    bpy.ops.object.join()
    out = vl.objects.active
    remove(name)
    out.name = name; out.data.name = name
    return out


def ring_radii(objs, center, fr, count=28, reach=0.6):
    out = []
    for i in range(count):
        a = i / count * math.tau
        d = (fr.col[0] * math.cos(a) + fr.col[1] * math.sin(a)).normalized()
        h = ray_hit(objs, center + d * reach, -d)
        out.append(reach - h[2] if h else 0.1)
    return out


def band(name, center, fr, radii, height, thick, m):
    bm = bmesh.new()
    n = len(radii)
    rows = []
    for (h, off) in ((-height / 2, 0.0), (height / 2, 0.0), (height / 2, thick), (-height / 2, thick)):
        row = []
        for i in range(n):
            a = i / n * math.tau
            d = fr.col[0] * math.cos(a) + fr.col[1] * math.sin(a)
            row.append(bm.verts.new(center + d * (radii[i] + off) + fr.col[2] * h))
        rows.append(row)
    for k in range(4):
        r0, r1 = rows[k], rows[(k + 1) % 4]
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((r0[i], r0[j], r1[j], r1[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm)
    s_ = o.modifiers.new("Sub", 'SUBSURF'); s_.levels = 1
    apply_mods(o)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    for p in o.data.polygons: p.use_smooth = True
    set_mat(o, m)
    return o


def frame_from(axis, forward=V((0, -1, 0))):
    z = axis.normalized(); x = forward.cross(z).normalized(); y = z.cross(x).normalized()
    return Matrix((x, y, z)).transposed()


SILVER = (214, 218, 232); GEMPINK = (255, 140, 215)


def crown():
    head = bpy.data.objects[P + "Head"]
    MS = gmat("MK2_Silver", SILVER, 0.25, metal=0.6)
    MG = gmat("MK2_Gem", GEMPINK, 0.2, emit=1.2)
    MV = gmat("MK2_Velvet", (190, 28, 70), 0.85)
    top = ray_hit([head], R(0, 22, -7.45), V((0, 0, -1)))[0]
    axis = V((0, 0.16, 1)).normalized()                  # tipped back a little
    cc = top + axis * 0.02
    fr = frame_from(axis)
    rad = 0.085
    parts = [band(P + "CrownBand", cc + axis * 0.02, fr, [rad] * 28, 0.055, 0.012, MS)]
    gems = []
    for i in range(6):
        a = -math.pi / 2 + i / 6 * math.tau             # the first spike at the front
        d = fr.col[0] * math.cos(a) + fr.col[1] * math.sin(a)
        front = max(0.0, -d.y)                            # front spikes are taller
        h = 0.06 + 0.035 * front
        b0 = cc + d * (rad + 0.004) + axis * 0.045
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=0.022, radius2=0.002, depth=h)
        for v in bm.verts: v.co.z += h / 2
        q = V((0, 0, 1)).rotation_difference(axis)
        bm.transform(Matrix.Translation(b0) @ q.to_matrix().to_4x4() @ Matrix.Rotation(a, 4, 'Z'))
        parts.append(mesh_obj(P + "cs%d" % i, bm))
        gems.append(sphere(P + "cg%d" % i, b0 + axis * (h + 0.012), 0.016 + 0.004 * front, MG))
    for k in (-1, 0, 1):                                   # pink jewels set in the front of the band
        a = -math.pi / 2 + k * 0.6
        d = fr.col[0] * math.cos(a) + fr.col[1] * math.sin(a)
        g = sphere(P + "cj%d" % k, cc + axis * 0.02 + d * (rad + 0.012), 0.014, MG, "diamond")
        g.scale = (1, 1, 1.3)
        gems.append(g)
    for o in parts:
        set_mat(o, MS)
    join(P + "Crown", parts)
    join(P + "CrownGem", gems)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=10, radius=1)
    q = V((0, 0, 1)).rotation_difference(axis)
    bm.transform(Matrix.Translation(cc + axis * 0.035) @ q.to_matrix().to_4x4() @ Matrix.Diagonal((0.078, 0.078, 0.05, 1)))
    vel = mesh_obj(P + "CrownVelvet", bm); set_mat(vel, MV)


def hem_y(z, x):
    # the cape's lower edge: low along the flanks, rising toward the shoulders (clear of the front legs) and
    # the hips, scalloped
    y = 7.95 + 0.16 * math.cos(z * 2.4)
    y += 1.5 * ss(-2.0, -3.8, z)
    y += 1.0 * ss(3.4, 4.8, z)
    return y


def in_cape(p):
    return -4.3 < p.z < 5.0 and p.y > hem_y(p.z, p.x) and not (p.z < -3.6 and p.y < 10.6)


def cape():
    body = bpy.data.objects[P + "Body"]
    MC = gmat("MK2_Cape", (30, 26, 78), 0.8)
    MSTAR = gmat("MK2_Star", (240, 238, 255), 0.3, emit=1.4)
    MP = gmat("MK2_Pearl", (244, 240, 252), 0.2)
    MS = bpy.data.materials["MK2_Silver"]
    bm = bmesh.new(); bm.from_mesh(body.data)
    drop = [f for f in bm.faces if not all(in_cape(st(v.co)) for v in f.verts)]
    bmesh.ops.delete(bm, geom=drop, context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    # keep the biggest piece only
    bm.verts.ensure_lookup_table()
    bm.normal_update()
    for v in bm.verts:
        v.co += v.normal * 0.014
    remove(P + "Cape")
    me = bpy.data.meshes.new(P + "Cape"); bm.to_mesh(me); bm.free()
    cp = bpy.data.objects.new(P + "Cape", me); coll().objects.link(cp)
    d = cp.modifiers.new("Dec", 'DECIMATE'); d.ratio = 0.06
    s_ = cp.modifiers.new("Sol", 'SOLIDIFY'); s_.thickness = 0.01; s_.offset = 1
    apply_mods(cp)
    for p in cp.data.polygons: p.use_smooth = True
    set_mat(cp, MC)
    # pearls along the hem: walk round the cape's open edge at the hem height
    pearls = bmesh.new()
    pts = []
    for sx in (1, -1):
        z = -3.9
        while z < 4.9:
            y = hem_y(z, 0)
            h = ray_hit([body], R(sx * 6, y, z), V((-sx, 0, 0)))
            if h:
                pts.append(h[0] + h[1] * 0.028)
            z += 0.3
    # the front and back edges across the top
    for zz in (-4.25, 4.95):
        x = -2.4
        while x <= 2.4:
            h = ray_hit([body], R(x, 14, zz), V((0, 0, -1)))
            if h and st(h[0]).y > hem_y(zz, x) - 0.05:
                pts.append(h[0] + h[1] * 0.028)
            x += 0.3
    # a pearl strand draped across the chest, shoulder to shoulder
    for i in range(17):
        t = -1 + 2 * i / 16
        x = 1.75 * t
        y = 8.45 + 1.7 * t * t
        h = ray_hit([body], R(x, y, -12), V((0, 1, 0)))
        if h:
            pts.append(h[0] + h[1] * 0.03)
    kept = []
    for p in pts:
        if all((p - q).length > 0.024 for q in kept):
            kept.append(p)
    for p in kept:
        bmesh.ops.create_icosphere(pearls, subdivisions=1, radius=0.016, matrix=Matrix.Translation(p))
    o = mesh_obj(P + "Pearls", pearls); set_mat(o, MP)
    # the silver strap across the chest at the cape's front edge
    sp = []
    for i in range(15):
        t = -1 + 2 * i / 14
        x = 2.05 * t
        y = 10.9 - 0.9 * (1 - t * t) - 0.2
        h = ray_hit([body], R(x, y, -12), V((0, 1, 0)))
        if h:
            sp.append(h[0] + h[1] * 0.018)
    strap = tube(P + "Strap", sp, 0.016, None, res=2)
    sc_ = strap.scale
    set_mat(strap, MS)
    # stars on the cape
    rnd = random.Random(3)
    stars = bmesh.new()
    cbm = bmesh.new(); cbm.from_mesh(cp.data)
    placed = []
    for f in cbm.faces:
        c = f.calc_center_median()
        if f.normal.length < 0.5:
            continue
        if all((c - q).length > 0.075 for q in placed) and rnd.random() < 0.35:
            n = f.normal.copy()
            # only the outside of the cape
            if (st(c) - V((0, 7.5, st(c).z))).dot(V((n.x, n.z, n.y))) < 0:
                continue
            placed.append(c.copy())
            rot = V((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4()
            size = rnd.choice((0.022, 0.03, 0.04))
            sv = []
            for k in range(10):
                a = k * math.pi / 5 + rnd.uniform(0, 0.3)
                r = size if k % 2 == 0 else size * 0.42
                sv.append(stars.verts.new(c + n * 0.003 + (rot @ V((math.cos(a) * r, math.sin(a) * r, 0)).to_4d()).to_3d()))
            ctr = stars.verts.new(c + n * 0.005)
            for k in range(10):
                stars.faces.new((ctr, sv[k], sv[(k + 1) % 10]))
    cbm.free()
    o = mesh_obj(P + "CapeStars", stars); set_mat(o, MSTAR)


def anklets():
    MS = bpy.data.materials["MK2_Silver"]
    MG = bpy.data.materials["MK2_Gem"]
    rings, gems = [], []
    for nm, y in (("LegFL", 1.85), ("LegFR", 1.85), ("LegBL", 1.95), ("LegBR", 1.95)):
        leg = bpy.data.objects[P + nm]
        ys = [leg.matrix_world @ v.co for v in leg.data.vertices if abs((leg.matrix_world @ v.co).z - y * S) < 0.006]
        cx = sum(v.x for v in ys) / len(ys); cy = (min(v.y for v in ys) + max(v.y for v in ys)) / 2
        c = V((cx, cy, y * S))
        fr = Matrix.Identity(3)
        rr = ring_radii([leg], c, fr, reach=0.25)
        rings.append(band(P + "ank" + nm, c, fr, [r + 0.006 for r in rr], 0.032, 0.012, MS))
        front = min(ys, key=lambda v: v.y)
        g = sphere(P + "ag" + nm, V((cx, front.y - 0.016, y * S)), 0.016, MG, "diamond")
        g.scale = (1, 0.7, 1.25)
        gems.append(g)
    join(P + "Anklets", rings)
    join(P + "AnkletGem", gems)


# ---------------------------------------------------------------- rig
def B(x, y, z): return tuple(R(x, y, z))


def bones():
    b = {
        "Root": ((0, 0, 0.8), (0, 2, 0.8), None),
        "Hips": ((0, 9.4, 4.6), (0, 9.4, 1.6), "Root"),
        "Spine": ((0, 9.4, 1.6), (0, 9.3, -1.2), "Hips"),
        "Chest": ((0, 9.3, -1.2), (0, 9.6, -4.0), "Spine"),
        "Neck": ((0, 10.1, -4.7), (0, 12.35, -6.6), "Chest"),
        "Head": ((0, 12.35, -6.6), (0, 15.6, -7.2), "Neck"),
    }
    for s, sx in (("L", 1), ("R", -1)):
        base, axis, u, w = EARS[sx]
        b["Ear" + s] = (tuple(base + axis * 0.3), tuple(base + axis * 3.3), "Head")
        x = 1.5 * sx
        b["Shoulder" + s] = ((1.0 * sx, 10.2, -3.2), (x, 8.9, -4.1), "Chest")
        b["UpperArm" + s] = ((x, 8.9, -4.1), (x, 6.0, -3.45), "Shoulder" + s)
        b["Forearm" + s] = ((x, 6.0, -3.45), (x, 1.5, -4.05), "UpperArm" + s)
        b["PawF" + s] = ((x, 1.5, -4.05), (x, 0.4, -5.3), "Forearm" + s)
        x = 1.55 * sx
        b["Thigh" + s] = ((1.1 * sx, 9.4, 3.9), (x, 5.2, 2.75), "Hips")
        b["Shin" + s] = ((x, 5.2, 2.75), (x, 2.4, 5.25), "Thigh" + s)
        b["Hock" + s] = ((x, 2.4, 5.25), (x, 0.65, 4.9), "Shin" + s)
        b["PawB" + s] = ((x, 0.65, 4.9), (x, 0.3, 3.9), "Hock" + s)
    for i in range(5):
        b["Tail%d" % (i + 1)] = (TAIL[i], TAIL[i + 1], "Hips" if i == 0 else "Tail%d" % i)
    return b


def build_rig():
    name = P + "Rig"
    remove(name)
    arm = bpy.data.armatures.get(name)
    if arm: bpy.data.armatures.remove(arm)
    arm = bpy.data.armatures.new(name)
    ob = bpy.data.objects.new(name, arm); coll().objects.link(ob)
    vl = bpy.context.view_layer
    for o in vl.objects: o.select_set(False)
    vl.objects.active = ob; ob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.edit_bones
    bs = bones()
    for bn, (h, t, par) in bs.items():
        e = eb.new(bn); e.head = R(*h); e.tail = R(*t); e.roll = 0
    for bn, (h, t, par) in bs.items():
        if par: eb[bn].parent = eb[par]; eb[bn].use_connect = False
    bpy.ops.object.mode_set(mode='OBJECT')
    arm.display_type = 'STICK'
    return ob


PIECES = {
    "Body": (4600, ["Hips", "Spine", "Chest", "Neck"]),
    "Head": (6400, ["Head"]),
    "LegFL": (1250, ["ShoulderL", "UpperArmL", "ForearmL", "PawFL"]),
    "LegFR": (1250, ["ShoulderR", "UpperArmR", "ForearmR", "PawFR"]),
    "LegBL": (1450, ["ThighL", "ShinL", "HockL", "PawBL"]),
    "LegBR": (1450, ["ThighR", "ShinR", "HockR", "PawBR"]),
    "Tail": (1900, ["Tail1", "Tail2", "Tail3", "Tail4", "Tail5"]),
}


def seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (p - (a + ab * t)).length


def weight_by_distance(o, rig, allowed, power=5):
    o.vertex_groups.clear()
    gs = {bn: o.vertex_groups.new(name=bn) for bn in allowed}
    segs = {bn: (rig.data.bones[bn].head_local.copy(), rig.data.bones[bn].tail_local.copy()) for bn in allowed}
    mw = o.matrix_world
    for v in o.data.vertices:
        p = mw @ v.co
        ws = {}
        for bn, (a, b) in segs.items():
            ws[bn] = 1.0 / (seg_dist(p, a, b) ** power + 1e-9)
        top = sorted(ws.items(), key=lambda kv: -kv[1])[:2]
        tot = sum(w for _, w in top)
        for bn, w in top:
            if w / tot > 0.01:
                gs[bn].add([v.index], w / tot, 'REPLACE')


def arm_mod(o, rig):
    mw = o.matrix_world.copy(); o.parent = rig; o.matrix_world = mw
    for m in list(o.modifiers):
        if m.type == 'ARMATURE': o.modifiers.remove(m)
    am = o.modifiers.new('Armature', 'ARMATURE'); am.object = rig


def rigid(o, rig, weights):
    o.vertex_groups.clear()
    idx = list(range(len(o.data.vertices)))
    for bn, w in weights.items():
        g = o.vertex_groups.new(name=bn); g.add(idx, w, 'REPLACE')
    arm_mod(o, rig)


def copy_weights(o, src, rig):
    kd = kdtree.KDTree(len(src.data.vertices))
    for v in src.data.vertices: kd.insert(src.matrix_world @ v.co, v.index)
    kd.balance()
    names = {g.index: g.name for g in src.vertex_groups}
    o.vertex_groups.clear()
    groups = {}
    for v in o.data.vertices:
        co, i, d = kd.find(o.matrix_world @ v.co)
        for g in src.data.vertices[i].groups:
            n = names[g.group]
            if n not in groups: groups[n] = o.vertex_groups.new(name=n)
            groups[n].add([v.index], g.weight, 'REPLACE')
    arm_mod(o, rig)


def make_toys(rig):
    toys = []
    for name, (tris, allowed) in PIECES.items():
        src = bpy.data.objects[P + name]
        remove(P + "Toy" + name)
        me = src.data.copy()
        o = bpy.data.objects.new(P + "Toy" + name, me); coll().objects.link(o)
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces); n = len(bm.faces); bm.to_mesh(me); bm.free()
        d = o.modifiers.new('dec', 'DECIMATE'); d.ratio = min(1.0, tris / n)
        apply_mods(o)
        weight_by_distance(o, rig, allowed)
        if name == "Head":
            gH = o.vertex_groups["Head"]
            for s, sx in (("L", 1), ("R", -1)):
                g = o.vertex_groups.new(name="Ear" + s)
                base, axis, u, w = EARS[sx]
                for v in o.data.vertices:
                    p = st(o.matrix_world @ v.co)
                    q = p - base
                    a = q.dot(axis)
                    if a > 0 and abs(q.dot(u)) < 1.6 and p.x * sx > 0.3:
                        e = ss(0.25, 0.9, a)
                        if e > 0:
                            g.add([v.index], e, 'REPLACE'); gH.add([v.index], 1 - e, 'REPLACE')
        arm_mod(o, rig)
        print("TOY", name, len(o.data.polygons))
        toys.append(o)
    return toys


def finish(rig):
    body_toy = bpy.data.objects[P + "ToyBody"]
    for n in ("Cape", "CapeStars", "Pearls", "Strap"):
        copy_weights(bpy.data.objects[P + n], body_toy, rig)
    for n in ("Crown", "CrownGem", "CrownVelvet", "IrisL", "IrisR", "PupilL", "PupilR", "GlintL", "GlintR",
              "LinerL", "LinerR", "EyeClosedL", "EyeClosedR", "Nose", "Mouth", "WhiskersL", "WhiskersR"):
        rigid(bpy.data.objects[P + n], rig, {"Head": 1})
    for n in ("Anklets", "AnkletGem"):
        o = bpy.data.objects[P + n]
        o.vertex_groups.clear()
        gs = {}
        for v in o.data.vertices:
            p = st(o.matrix_world @ v.co)
            bn = ("Forearm" if p.z < 0 else "Hock") + ("L" if p.x > 0 else "R")
            if bn not in gs: gs[bn] = o.vertex_groups.new(name=bn)
            gs[bn].add([v.index], 1.0, 'REPLACE')
        arm_mod(o, rig)
    # join the posable pieces into one fur mesh, unwrap it
    vl = bpy.context.view_layer
    toys = [bpy.data.objects[P + "Toy" + n] for n in PIECES]
    for x in vl.objects: x.select_set(False)
    for o in toys:
        o.hide_set(False); o.select_set(True)
        for m in list(o.modifiers): o.modifiers.remove(m)
    vl.objects.active = toys[0]
    bpy.ops.object.join()
    fur = vl.objects.active
    remove(P + "Fur")
    fur.name = P + "Fur"; fur.data.name = "FurToy"
    arm_mod(fur, rig)
    for x in vl.objects: x.select_set(False)
    fur.select_set(True); vl.objects.active = fur
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.004)
    bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=0.003, rotate=True)
    bpy.ops.object.mode_set(mode='OBJECT')
    return fur


def strand_material(name, scale):
    """The painted colour with soft fur strands: a stretched noise darkens and lightens it a little."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bs = nt.nodes.new('ShaderNodeBsdfPrincipled')
    ca = nt.nodes.new('ShaderNodeVertexColor'); ca.layer_name = "Col"
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = scale
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0
    nz.inputs['Detail'].default_value = 6.0; nz.inputs['Roughness'].default_value = 0.65
    mr = nt.nodes.new('ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = 0.3; mr.inputs['From Max'].default_value = 0.7
    mr.inputs['To Min'].default_value = 0.62; mr.inputs['To Max'].default_value = 1.3
    mul = nt.nodes.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
    mul.inputs['Factor'].default_value = 1.0
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
    nt.links.new(nz.outputs['Fac'], mr.inputs['Value'])
    nt.links.new(ca.outputs['Color'], mul.inputs[6])
    nt.links.new(mr.outputs['Result'], mul.inputs[7])
    nt.links.new(mul.outputs[2], bs.inputs['Base Color'])
    nt.links.new(bs.outputs[0], out.inputs['Surface'])
    return m


def bake(fur):
    vl = bpy.context.view_layer
    scales = {"Body": (120, 30, 120), "Head": (110, 70, 110), "Tail": (110, 110, 40),
              "LegFL": (120, 120, 30), "LegFR": (120, 120, 30), "LegBL": (120, 120, 30), "LegBR": (120, 120, 30)}
    for n, sc_ in scales.items():
        o = bpy.data.objects[P + n]
        set_mat(o, strand_material("MK2Strands" + n, sc_))
    img = bpy.data.images.get("MidnightKingV2_Skin") or bpy.data.images.new("MidnightKingV2_Skin", 2048, 2048, alpha=False)
    tmp = bpy.data.materials.new("MK2BakeTmp"); tmp.use_nodes = True
    nt = tmp.node_tree
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; nt.nodes.active = tex
    fur.data.materials.clear(); fur.data.materials.append(tmp)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 4
    for x in vl.objects: x.select_set(False)
    for n in scales:
        o = bpy.data.objects[P + n]; o.hide_set(False); o.hide_render = False; o.select_set(True)
    fur.hide_set(False); fur.select_set(True); vl.objects.active = fur
    t0 = time.time()
    bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, use_selected_to_active=True, cage_extrusion=0.03,
                        max_ray_distance=0.08, margin=8, use_clear=True)
    img.filepath_raw = SKIN; img.file_format = 'PNG'; img.save()
    fm = bpy.data.materials.get("MidnightKingV2_Skin") or bpy.data.materials.new("MidnightKingV2_Skin")
    fnt = fm.node_tree
    b2 = next(n for n in fnt.nodes if n.type == 'BSDF_PRINCIPLED')
    t2 = next((n for n in fnt.nodes if n.type == 'TEX_IMAGE'), None) or fnt.nodes.new('ShaderNodeTexImage')
    t2.image = img
    fnt.links.new(t2.outputs['Color'], b2.inputs['Base Color']); b2.inputs['Roughness'].default_value = 0.7
    fur.data.materials.clear(); fur.data.materials.append(fm)
    bpy.data.materials.remove(tmp)
    for n in scales:
        bpy.data.objects[P + n].hide_render = True
        bpy.data.objects[P + n].hide_set(True)
    print("BAKE", round(time.time() - t0, 1))


EXPORTED = ["Rig", "Fur", "IrisL", "IrisR", "PupilL", "PupilR", "GlintL", "GlintR", "LinerL", "LinerR", "EyeClosedL",
            "EyeClosedR", "Nose", "Mouth", "WhiskersL", "WhiskersR", "Crown", "CrownGem", "CrownVelvet", "Cape",
            "CapeStars", "Pearls", "Strap", "Anklets", "AnkletGem"]


def export():
    vl = bpy.context.view_layer
    for x in vl.objects: x.select_set(False)
    for n in EXPORTED:
        o = bpy.data.objects[P + n]
        o.hide_set(False); o.hide_render = False; o.select_set(True)
    vl.objects.active = bpy.data.objects[P + "Rig"]
    bpy.ops.export_scene.gltf(filepath=EXPORT, export_format='GLB', use_selection=True, export_skins=True,
                              export_animations=False, export_apply=False, export_yup=True, export_vertex_color='NONE')
    print("EXPORT", EXPORT, os.path.getsize(EXPORT))


def tris_report():
    tot = 0
    for n in EXPORTED[1:]:
        o = bpy.data.objects[P + n]
        t = sum(len(p.vertices) - 2 for p in o.data.polygons)
        tot += t
        print("TRIS", n, t)
    print("TRIS total", tot)


STEP = os.environ.get("MK2_STEP", "all")
if STEP in ("all", "dress"):
    for n in ("Crown", "CrownGem", "CrownVelvet", "Cape", "CapeStars", "Pearls", "Strap", "Anklets", "AnkletGem", "Rig", "Fur"):
        remove(P + n)
    paint_all()
    crown(); cape(); anklets()
    for n in ("Body", "Head", "Tail", "LegFL", "LegFR", "LegBL", "LegBR"):
        set_mat(bpy.data.objects[P + n], fur_material("MK2Fur"))
    bpy.ops.wm.save_mainfile()
    print("RENDERED", render("dressed", color='VERTEX'))
if STEP in ("all", "rig"):
    rig = build_rig()
    make_toys(rig)
    fur = finish(rig)
    bake(fur)
    tris_report()
    bpy.ops.wm.save_mainfile()
    export()
