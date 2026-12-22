# Midnight King v2 anatomy, sculpted with signed distances (studs: x side, y up, z back; faces -z).
import sys, os, bpy, random, time
HERE = os.path.dirname(bpy.data.filepath)
exec(open(os.path.join(HERE, "mk2lib.py")).read(), globals())
exec(open(os.path.join(HERE, "sdf.py")).read(), globals())
import numpy as np


def to_mesh(name, sc, smooth=2):
    v, q = sc.mesh()
    bv = [(x * S, z * S, y * S) for x, y, z in v]
    remove(name)
    me = bpy.data.meshes.new(name)
    me.from_pydata(bv, [], [tuple(int(i) for i in f) for f in q])
    me.validate()
    o = bpy.data.objects.new(name, me)
    coll().objects.link(o)
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    if smooth:
        m = o.modifiers.new("Smooth", 'CORRECTIVE_SMOOTH'); m.iterations = smooth; m.use_only_smooth = True
        m.smooth_type = 'LENGTH_WEIGHTED'
        apply_mods(o)
    for p in o.data.polygons:
        p.use_smooth = True
    return o


# ---------------- proportions (studs) ----------------
HO = (0, -0.35, 0.6)   # the head sits this far back and down from where it was drawn (a shorter neck)
NECK = ((0, 9.9, -4.5), (0, 12.35, -6.6))
TAIL = [(0, 9.6, 5.6), (0, 8.8, 7.8), (0, 9.5, 10.1), (0, 12.0, 11.45), (0, 14.7, 11.25), (0, 16.4, 9.9)]
TAIL_R = [0.95, 0.86, 0.76, 0.7, 0.68, 0.7]
TIP = (0, 17.0, 9.3)
FX = 1.5     # front legs' x
BX = 1.55    # back legs' x


def body():
    sc = Sculpt((-3.6, 5.0, -8.2), (3.6, 13.8, 7.6), 0.06, minpad=2.9)
    sc.add(Ell((0, 8.75, -3.3), (3.9, 4.5, 5.0)))                       # deep chest
    sc.add(Ell((0, 8.1, -4.9), (2.5, 3.3, 2.4), (10, 0, 0)), 1.0)        # breastbone
    for sx in (1, -1):
        sc.add(Ell((1.35 * sx, 9.85, -3.4), (1.4, 3.0, 3.2), (-22, 0, 8 * sx)), 0.9)   # shoulder blades
        sc.add(Ell((1.45 * sx, 8.4, 4.35), (2.6, 4.3, 4.3)), 1.0)        # haunches
    sc.add(Ell((0, 9.05, -0.3), (3.7, 3.9, 4.8)), 1.6)                   # ribs
    sc.add(Ell((0, 9.4, 1.8), (3.1, 3.0, 3.0)), 1.6)                     # waist, tucked
    sc.add(Ell((0, 9.5, 3.9), (3.8, 3.5, 4.2)), 1.6)                     # pelvis
    sc.add(Ell((0, 9.8, 5.35), (3.2, 2.7, 2.6)), 1.0)                    # rump
    sc.add(Cone(NECK[0], NECK[1], 1.65, 1.2), 1.4)                       # neck
    # the soft chest ruff: a fuller front of the neck and chest, its lower edge in soft rounded locks
    sc.add(Ell((0, 9.9, -5.75), (3.0, 3.8, 1.9), (-18, 0, 0)), 0.9)
    rnd = random.Random(11)
    for i in range(6):
        x = (-1 + 2 * (i + 0.5) / 6) * 1.35 + rnd.uniform(-0.08, 0.08)
        y = 8.15 - 0.25 * (1 - abs(x) / 1.4)
        sc.add(Ell((x, y, -5.95 + 0.25 * abs(x)), (0.8, 1.5, 0.75), (-30, 0, -10 * x)), 0.45)
    return to_mesh(P + "Body", sc)


def paw(sc, x, y, z):
    sc.add(Ell((x, y + 0.12, z), (1.6, 1.0, 1.9)), 0.35)
    for ox, oz in ((-0.56, 0.14), (-0.19, -0.1), (0.19, -0.1), (0.56, 0.14)):
        sc.add(Ell((x + ox, y - 0.02, z - 0.78 + oz), (0.56, 0.66, 0.72)), 0.12)


def front_leg(sx):
    x = FX * sx
    sc = Sculpt((x - 1.6, -0.2, -6.2), (x + 1.6, 10.2, -1.8), 0.035, minpad=1.4)
    sc.add(Cone((x, 8.9, -4.1), (x, 6.0, -3.45), 1.05, 0.8))            # upper arm
    sc.add(Ell((x + 0.05 * sx, 7.5, -3.8), (1.95, 3.4, 2.4), (-10, 0, 0)), 0.7)   # its muscle
    sc.add(Cone((x, 5.9, -3.5), (x, 1.5, -4.05), 0.8, 0.55), 0.5)        # forearm
    sc.add(Ell((x, 4.85, -3.8), (1.45, 2.5, 1.65)), 0.7)                 # forearm muscle
    sc.add(Cone((x, 1.5, -4.05), (x, 0.65, -4.3), 0.55, 0.6), 0.3)       # wrist
    paw(sc, x, 0.42, -4.42)
    return to_mesh(P + "LegF" + ("L" if sx > 0 else "R"), sc)


def back_leg(sx):
    x = BX * sx
    sc = Sculpt((x - 1.8, -0.2, 1.1), (x + 1.8, 10.4, 7.1), 0.035, minpad=1.5, shift=(0, 0, -0.5))
    sc.add(Ell((x, 7.6, 4.6), (2.3, 4.4, 4.2), (8, 0, 0)))               # thigh
    sc.add(Cone((x, 7.9, 4.4), (x, 5.2, 3.25), 1.25, 0.85), 0.8)         # down to the knee
    sc.add(Ell((x, 4.35, 4.2), (1.4, 2.5, 1.9), (35, 0, 0)), 0.6)        # calf
    sc.add(Cone((x, 5.05, 3.45), (x, 2.4, 5.75), 0.78, 0.46), 0.75)       # lower leg back to the hock
    sc.add(Cone((x, 2.4, 5.75), (x, 0.65, 5.4), 0.5, 0.58), 0.3)         # long hind foot
    paw(sc, x, 0.42, 5.2)
    return to_mesh(P + "LegB" + ("L" if sx > 0 else "R"), sc)


EYE = (0.98, 13.62, -9.78)


def head():
    sc = Sculpt((-3.2, 10.2, -11.2), (3.2, 18.4, -4.6), 0.032, minpad=1.6, shift=HO)
    sc.add(Ell((0, 14.15, -7.9), (3.9, 3.4, 3.9)))                     # cranium
    sc.add(Ell((0, 13.15, -8.3), (3.2, 2.3, 3.3)), 0.9)                 # back of the jaw
    for sx in (1, -1):
        sc.add(Ell((1.25 * sx, 13.1, -8.85), (1.95, 1.85, 2.3), (0, 15 * sx, 0)), 0.9)   # cheeks, wide
        sc.add(Ell((0.9 * sx, 14.28, -9.25), (1.4, 0.6, 1.0), (0, 0, -12 * sx)), 0.6)    # soft brows
        sc.add(Ell((0.45 * sx, 12.8, -9.95), (1.05, 0.86, 0.8)), 0.4)     # whisker pads
    sc.add(Ell((0, 13.75, -9.35), (0.9, 0.6, 1.3), (-18, 0, 0)), 0.8)   # nose bridge, short and low
    sc.add(Ell((0, 12.95, -9.7), (1.7, 1.0, 1.0)), 0.6)                 # muzzle, short and wide
    sc.add(Ell((0, 12.3, -9.7), (0.85, 0.55, 0.9)), 0.4)                # chin
    rnd = random.Random(5)
    for sx in (1, -1):
        for j, (y, L) in enumerate(((13.15, 0.8), (12.7, 1.0), (12.25, 0.85))):
            a0 = np.array((1.6 * sx, y, -8.0))
            d = np.array((0.55 * sx, -1.0, 0.45)); d /= np.linalg.norm(d)
            sc.add(Cone(tuple(a0), tuple(a0 + d * L * 0.85), 0.48, 0.16), 0.5)
    # eye sockets: a gentle hollow where each eye sits
    for sx in (1, -1):
        pass   # eyes are flush (no socket): decals laid on the face
    # ears: tall, pointed, hollow at the front, tipped outward
    for sx in (1, -1):
        base = np.array((1.42 * sx, 14.95, -7.5))
        axis = np.array((0.3 * sx, 1.0, 0.08))
        axis = axis / np.linalg.norm(axis)
        tip = base + axis * 3.4
        F = frame(axis, forward=(-0.25 * sx, 0, -1))
        sc.add(Cone(tuple(base), tuple(tip), 1.3, 0.06, frame=F, squash=(1, 1, 0.4)), 0.35)
        hb = base + axis * 0.25 + F[:, 2] * 0.3
        sc.cut(Cone(tuple(hb), tuple(base + axis * 3.1 + F[:, 2] * 0.1), 0.98, 0.03, frame=F, squash=(1, 1, 0.3)), 0.08)
    return to_mesh(P + "Head", sc)


def tail_curve(per=8):
    """The tail's centre line as a smooth Catmull-Rom curve through TAIL, with radii eased along it."""
    P_ = [np.array(p, float) for p in TAIL]
    P_ = [2 * P_[0] - P_[1]] + P_ + [2 * P_[-1] - P_[-2]]
    pts, rad = [], []
    for i in range(1, len(P_) - 2):
        p0, p1, p2, p3 = P_[i - 1], P_[i], P_[i + 1], P_[i + 2]
        for j in range(per):
            t = j / per
            pts.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
            r0, r1 = TAIL_R[i - 1], TAIL_R[i]
            rad.append(0.95 * (r0 + (r1 - r0) * (t * t * (3 - 2 * t))))
    pts.append(np.array(TAIL[-1], float)); rad.append(0.95 * TAIL_R[-1])
    return pts, rad


def tail():
    sc = Sculpt((-2.2, 7.4, 4.8), (2.2, 19.4, 13.6), 0.04, minpad=1.2)
    pts, rad = tail_curve()
    for i in range(len(pts) - 1):
        sc.add(Cone(tuple(pts[i]), tuple(pts[i + 1]), rad[i], rad[i + 1]))
    sc.add(Ell(TIP, (2.45, 2.45, 2.45)), 0.6)
    rnd = random.Random(7)
    tip = np.array(TIP); away = tip - np.array(TAIL[-2]); away /= np.linalg.norm(away)
    for i in range(56):
        u = rnd.uniform(-1, 1); a = rnd.uniform(0, math.tau)
        d = np.array((math.sqrt(1 - u * u) * math.cos(a), math.sqrt(1 - u * u) * math.sin(a), u))
        if d @ away < -0.4:
            continue
        L = rnd.uniform(0.25, 0.4) * (1 + 0.4 * max(0.0, d @ away))
        a0 = tip + d * 0.7
        sc.add(Cone(tuple(a0), tuple(a0 + d * L), 0.5, 0.36), 0.6)        # a soft rounded lock
    return to_mesh(P + "Tail", sc)


def run():
    c = coll()
    for o in list(c.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    t0 = time.time()
    out = [body(), head(), tail()]
    for sx in (1, -1):
        out += [front_leg(sx), back_leg(sx)]
    fur = fur_material("MK2Fur")
    for o in out:
        o.data.materials.clear(); o.data.materials.append(fur)
        print("PIECE", o.name, len(o.data.polygons))
    print("TIME", round(time.time() - t0, 1))


run()
bpy.ops.wm.save_mainfile()
print("RENDERED", render("sdf", color='SINGLE'))
