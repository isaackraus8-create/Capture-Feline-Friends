# Midnight King v2: the anatomy (studs; x = side, y = up, z = back; the cat faces -z)
# Exact-size ellipsoids and tapered limbs, fused by a voxel remesh and smoothed at the joins
# (metaballs inflated every form).
import sys, os, bpy, random
exec(open(os.path.join(os.path.dirname(bpy.data.filepath), "mk2lib.py")).read(), globals())

N = [0]


def ell(c, size, rot=(0, 0, 0), segs=24):
    """Ellipsoid: centre (studs), full size (width, height, length in studs), rotation (pitch, yaw, roll degrees:
    pitch + tips the front end up)."""
    N[0] += 1
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=segs // 2, radius=0.5)
    w, h, l = size
    rx, ry, rz = rot
    m = (Matrix.Translation(R(*c))
         @ Euler((math.radians(-rx), math.radians(rz), math.radians(ry)), 'XYZ').to_matrix().to_4x4()
         @ Matrix.Diagonal((w * S, l * S, h * S, 1)))
    bm.transform(m)
    return mesh_obj(P + "e%d" % N[0], bm)


def limb(a, b, da, db, segs=16):
    """Tapered round limb from a to b (studs), diameters da -> db."""
    a, b = V(a), V(b)
    L = (b - a).length
    n = max(2, int(L / (min(da, db) * 0.18)) + 1)
    out = []
    for i in range(n):
        t = i / (n - 1)
        p = a.lerp(b, t)
        d = da + (db - da) * t
        out.append(ell(p, (d, d, d), segs=segs))
    return out


def lock(c, d, w, L, segs=12):
    """A rounded fur lock: an ellipsoid centred at c (studs), its long axis L along stud direction d."""
    N[0] += 1
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=segs // 2, radius=0.5)
    bd = V((d[0], d[2], d[1])).normalized()          # studs (x, up, back) -> Blender (x, back, up)
    q = V((0, 0, 1)).rotation_difference(bd)
    bm.transform(Matrix.Translation(R(*c)) @ q.to_matrix().to_4x4() @ Matrix.Diagonal((w * S, w * S, L * S, 1)))
    return mesh_obj(P + "l%d" % N[0], bm)


def body():
    parts = [
        ell((0, 8.7, -3.3), (4.0, 4.6, 5.0)),            # deep chest
        ell((0, 8.1, -5.0), (2.6, 3.4, 2.4), (10, 0, 0)),  # breastbone
        ell((1.4, 9.9, -3.3), (1.5, 3.0, 3.2), (-20, 0, 8)),   # shoulder blades
        ell((-1.4, 9.9, -3.3), (1.5, 3.0, 3.2), (-20, 0, -8)),
        ell((0, 9.0, -0.3), (3.8, 4.0, 4.8)),            # ribs
        ell((0, 9.35, 2.2), (3.1, 3.0, 3.4)),            # waist, tucked up
        ell((0, 9.45, 4.4), (3.8, 3.6, 4.2)),            # pelvis
        ell((0, 9.75, 5.9), (3.2, 2.8, 2.6)),            # rump
        ell((1.5, 8.4, 4.9), (2.7, 4.4, 4.4)),           # haunches
        ell((-1.5, 8.4, 4.9), (2.7, 4.4, 4.4)),
    ]
    parts += limb((0, 9.9, -4.6), (0, 12.6, -7.1), 3.3, 2.4)   # neck, rising and slimming
    # the soft chest ruff: rounded locks hanging down the front of the neck and chest
    rnd = random.Random(11)
    for row, (y, z, w, n) in enumerate(((11.3, -6.4, 1.0, 3), (10.5, -6.1, 1.4, 4), (9.7, -5.95, 1.7, 5), (8.9, -5.9, 1.8, 5), (8.1, -5.7, 1.5, 4))):
        for i in range(n):
            x = (-1 + 2 * (i + 0.5) / n) * w + rnd.uniform(-0.12, 0.12)
            parts.append(ell((x, y - 0.35, z - 0.25), (0.75, 1.5, 0.75), (-25, 0, rnd.uniform(-12, 12)), segs=12))
    return union(P + "Body", parts, voxel=0.008, smooth=14)


def paw(x, y, z, front):
    parts = [ell((x, y + 0.08, z), (1.55, 1.0, 1.9))]
    for ox, oz in ((-0.6, 0.12), (-0.21, -0.12), (0.21, -0.12), (0.6, 0.12)):
        parts.append(ell((x + ox, y - 0.06, z - 0.82 + oz), (0.62, 0.72, 0.78), segs=16))
    return parts


def front_leg(sx):
    x = 1.55 * sx
    parts = []
    parts += [ell((x, 7.6, -3.7), (1.9, 3.4, 2.4), (-10, 0, 0))]   # upper arm muscle
    parts += limb((x, 8.8, -4.1), (x, 6.0, -3.4), 1.9, 1.5)
    parts += [ell((x, 5.0, -3.75), (1.35, 2.4, 1.6))]             # forearm muscle below the elbow
    parts += limb((x, 5.6, -3.6), (x, 1.5, -4.1), 1.25, 0.9)        # forearm
    parts += limb((x, 1.5, -4.1), (x, 0.75, -4.35), 0.9, 1.05)      # wrist
    parts += paw(x, 0.45, -4.45, True)
    return union(P + "LegF" + ("L" if sx > 0 else "R"), parts, voxel=0.006, smooth=8)


def back_leg(sx):
    x = 1.6 * sx
    parts = []
    parts += [ell((x, 7.7, 4.6), (2.3, 4.2, 4.0), (8, 0, 0))]      # thigh (sits inside the haunch above)
    parts += limb((x, 8.0, 4.4), (x, 5.2, 3.2), 2.4, 1.6)           # down to the knee
    parts += [ell((x, 4.3, 4.2), (1.3, 2.4, 1.8), (35, 0, 0))]      # calf
    parts += limb((x, 5.0, 3.4), (x, 2.4, 5.8), 1.45, 0.85)         # lower leg back to the hock
    parts += limb((x, 2.4, 5.8), (x, 0.75, 5.4), 0.85, 1.0)         # long hind foot
    parts += paw(x, 0.45, 5.2, False)
    return union(P + "LegB" + ("L" if sx > 0 else "R"), parts, voxel=0.006, smooth=8)


def head():
    parts = [
        ell((0, 14.15, -7.9), (4.0, 3.5, 4.0)),               # cranium
        ell((0, 13.2, -8.3), (3.3, 2.4, 3.4)),                # back of the jaw
        ell((1.2, 13.15, -8.8), (1.9, 1.9, 2.4), (0, 15, 0)),   # cheeks
        ell((-1.2, 13.15, -8.8), (1.9, 1.9, 2.4), (0, -15, 0)),
        ell((0, 13.8, -9.7), (1.3, 1.0, 2.6), (-14, 0, 0)),   # nose bridge, sloping down
        ell((0, 12.9, -10.3), (1.7, 1.25, 1.6)),              # muzzle
        ell((0.46, 12.72, -10.68), (1.0, 0.9, 0.9)),          # whisker pads
        ell((-0.46, 12.72, -10.68), (1.0, 0.9, 0.9)),
        ell((0, 12.18, -10.2), (0.95, 0.66, 1.05)),           # chin
        ell((0.95, 14.3, -9.45), (1.45, 0.75, 1.1), (0, 0, -12)),   # brows
        ell((-0.95, 14.3, -9.45), (1.45, 0.75, 1.1), (0, 0, 12)),
    ]
    for sx, s in ((1, "L"), (-1, "R")):
        base = R(1.4 * sx, 15.0, -7.55)
        axis = V((0.34 * sx, 0.05, 1.0))
        ear = cone(P + "Ear" + s, base, axis, 0.122, 0.31, flat=0.44)
        cut = cone(P + "EarCut" + s, base + V((0, -0.03, 0.025)), axis, 0.094, 0.26, flat=0.30)
        boolean(ear, cut)
        parts.append(ear)
    return union(P + "Head", parts, voxel=0.005, smooth=10)


TAIL = [(0, 9.5, 6.3), (0, 8.7, 8.4), (0, 9.5, 10.7), (0, 12.0, 12.0), (0, 14.7, 11.8), (0, 16.4, 10.4)]
TIP = (0, 16.9, 9.9)


def tail():
    pts = [R(*p) for p in TAIL]
    t = tube(P + "TailTube", pts, 0.088, taper=[1.0, 0.9, 0.8, 0.74, 0.72, 0.74], res=6)
    parts = [t, ell(TIP, (2.1, 2.1, 2.1))]
    rnd = random.Random(7)
    away = (V(TIP) - V(TAIL[-2])).normalized()
    tip = V(TIP)
    for i in range(44):
        u = rnd.uniform(-1, 1); a = rnd.uniform(0, math.tau)
        d = V((math.sqrt(1 - u * u) * math.cos(a), math.sqrt(1 - u * u) * math.sin(a), u))
        if d.dot(away) < -0.45:
            continue
        L = rnd.uniform(1.0, 1.4) * (1 + 0.3 * max(0, d.dot(away)))
        c = tip + d * (0.75 + L * 0.3)
        parts.append(lock(c, d, 0.55, L))
    return union(P + "Tail", parts, voxel=0.006, smooth=5)


def run():
    c = coll()
    for o in list(c.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    body(); head(); tail()
    for sx in (1, -1):
        front_leg(sx); back_leg(sx)
    fur = fur_material("MK2Fur")
    for n in ("Body", "Head", "Tail", "LegFL", "LegFR", "LegBL", "LegBR"):
        o = bpy.data.objects[P + n]
        o.data.materials.clear(); o.data.materials.append(fur)
        print("PIECE", n, len(o.data.polygons))


if __name__ == "__main__" or True:
    run()
    bpy.ops.wm.save_mainfile()
    print("RENDERED", render("shape", color='SINGLE'))
