# Midnight King v3 build: proportions measured from the owner's 3D reference sheet (27 px = 1 stud).
# KING_STEP: shape | dress | rig | all
import os, sys, bpy, random, time
HERE = os.path.dirname(bpy.data.filepath)
os.environ["MK2_STEP"] = "none"
exec(open(os.path.join(HERE, "finish2.py")).read(), globals())
exec(open(os.path.join(HERE, "sdf.py")).read(), globals())
import numpy as np
STEP = os.environ.get("KING_STEP", "all")

_bvh = {}
def ray_hit(objs, origin, direction):
    """Same as mk2lib's, with the BVH kept between calls (all our objects sit at the origin, unscaled)."""
    best = None
    for o in objs:
        key = (o.name, len(o.data.vertices))
        if key not in _bvh:
            _bvh[key] = BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get())
        hit, n, i, dist = _bvh[key].ray_cast(origin, direction.normalized())
        if hit is not None and (best is None or dist < best[2]):
            best = (hit, n.normalized(), dist)
    return best

# ------------------------------------------------------------------ proportions
FX, BX = 1.42, 1.5
H = np.array((0, 13.4, -6.9))
TAIL = [(0, 9.5, 5.4), (0, 8.5, 7.6), (0, 8.3, 9.6), (0, 9.5, 11.2), (0, 11.5, 11.8), (0, 13.0, 11.6)]
TAIL_R = [1.05, 0.98, 1.0, 1.08, 1.16, 1.2]
TIP = V((0, 14.1, 11.3)); TIPR = 1.85

def lock(a, d, L, r=0.45, tip=0.05):
    a = np.array(a, float); d = np.array(d, float); d /= np.linalg.norm(d)
    return Cone(tuple(a), tuple(a + d * L), r, tip)

def catmull(pts, rad, per=8):
    p = [np.array(q, float) for q in pts]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out, rr = [], []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for j in range(per):
            t = j / per
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
            rr.append(rad[i - 1] + (rad[i] - rad[i - 1]) * t)
    return out + [p[-2]], rr + [rad[-1]]

def torso_shapes():
    s = [(Ell((0, 8.75, -3.1), (4.5, 5.0, 5.2)), 0),
         (Ell((0, 8.95, -0.3), (4.2, 4.3, 6.0)), 1.6),
         (Ell((0, 9.2, 2.2), (3.7, 3.6, 4.0)), 1.6),
         (Ell((0, 9.15, 4.1), (4.2, 4.1, 4.4)), 1.6),
         (Cone((0, 9.7, -4.0), (0, 12.8, -6.0), 1.95, 1.55), 1.4),
         (Ell((0, 9.5, -5.2), (3.3, 4.8, 2.5), (-12, 0, 0)), 0.9)]
    return s

def ruff_shapes():
    rnd = random.Random(4); s = []
    # chest locks: rows pointing down and a little forward, the longest in the middle
    for y, xs, L in ((10.6, (-1.0, -0.35, 0.35, 1.0), 1.1), (9.4, (-1.15, -0.6, 0, 0.6, 1.15), 1.2),
                     (8.3, (-0.85, -0.3, 0.3, 0.85), 1.3), (7.5, (-0.45, 0, 0.45), 1.35)):
        for x in xs:
            z = -6.15 + 0.35 * abs(x) ** 1.5 - 0.10 * (10.6 - y) * 0.2 + (0.35 if y < 8 else 0)
            s.append((lock((x, y, z + 0.25), (x * 0.12, -1, -0.16), L * rnd.uniform(0.9, 1.1), 0.42), 0.22))
    # the nape and the sides of the neck: short points lying back and down
    for y, z in ((12.4, -4.7), (11.5, -3.9), (10.8, -3.1)):
        for x in (-0.9, -0.3, 0.3, 0.9):
            s.append((lock((x, y - 0.25 * abs(x), z), (x * 0.25, -0.55, 1), 0.85, 0.42), 0.25))
    for sx in (1, -1):
        for y, z in ((11.9, -5.9), (11.2, -5.4), (10.5, -4.9)):
            s.append((lock((1.25 * sx, y, z), (0.45 * sx, -1, 0.35), 0.95, 0.42), 0.25))
        # belly and elbow
        for dx in (-0.4, 0.05, 0.5):                  # feathering behind the elbow and the thigh
            s.append((lock((FX * sx + dx, 6.2 + 0.3 * abs(dx), -3.2), (0.1 * dx, -1, 0.75), 1.15, 0.5), 0.35))
            s.append((lock((BX * sx + dx, 6.1 + 0.4 * abs(dx), 5.1), (0.1 * dx, -1, 0.5), 1.2, 0.55), 0.4))
    return s

def paw_shapes(x, z):
    s = [(Ell((x, 0.68, z), (2.0, 1.3, 2.3)), 0.4)]
    for ox, oz in ((-0.66, 0.2), (-0.22, -0.06), (0.22, -0.06), (0.66, 0.2)):
        s.append((Ell((x + ox, 0.52, z - 0.95 + oz), (0.62, 0.98, 0.95)), 0.1))
    return s

def front_shapes(sx):
    x = FX * sx
    return [(Cone((x, 8.7, -3.7), (x, 5.2, -3.75), 1.35, 1.02), 0.9),
            (Cone((x, 5.2, -3.75), (x, 1.2, -3.95), 1.02, 0.84), 0.5)] + paw_shapes(x, -4.3)

def back_shapes(sx):
    x = BX * sx
    return [(Ell((x, 7.5, 3.9), (2.7, 5.0, 4.6), (8, 0, 0)), 1.1),
            (Cone((x, 7.0, 3.5), (x, 4.9, 3.05), 1.4, 1.08), 0.9),
            (Cone((x, 4.9, 3.05), (x, 2.7, 4.75), 1.08, 0.78), 0.7),
            (Cone((x, 2.7, 4.75), (x, 1.0, 4.6), 0.78, 0.82), 0.4)] + paw_shapes(x, 4.2)

def tail_shapes():
    pts, rad = catmull(TAIL, TAIL_R)
    s = [(Cone(tuple(pts[i]), tuple(pts[i + 1]), rad[i], rad[i + 1]), 0.7 if i == 0 else 0.05) for i in range(len(pts) - 1)]
    tip = np.array(TIP)
    s.append((Ell(tuple(tip), (2 * TIPR,) * 3), 0.6))
    away = tip - np.array(TAIL[-2]); away /= np.linalg.norm(away)
    n = 64                                        # evenly spread points, each lying over toward the top of the pom
    for i in range(n):
        u = 1 - 2 * (i + 0.5) / n; a = i * 2.39996
        d = np.array((math.sqrt(1 - u * u) * math.cos(a), u, math.sqrt(1 - u * u) * math.sin(a)))
        if d @ away < 0.6: continue               # a smooth ball, with a few wisps at the crown
        tan = away - d * (d @ away)                 # combed over the ball toward the top, only the ends lifting
        s.append((lock(tip + d * (TIPR - 0.5), tan + d * 0.42, 1.0, 0.56, 0.1), 0.34))
    return s

EAR = {}
for sx in (1, -1):
    b = H + np.array((1.5 * sx, 1.25, 0.25)); ax_ = np.array((0.24 * sx, 1.0, 0.06)); ax_ /= np.linalg.norm(ax_)
    F_ = frame(ax_, forward=(-0.12 * sx, 0, -1))
    if F_[2, 2] > 0: F_[:, 2] *= -1; F_[:, 0] *= -1
    EAR[sx] = (b, ax_, F_)
EARS = {sx: (V(b), V(a), V(F_[:, 0]), V(F_[:, 2])) for sx, (b, a, F_) in EAR.items()}
EARL = 3.0

def ear_cut(sx):
    b, a, F_ = EAR[sx]
    return Cone(tuple(b + a * 0.35 + F_[:, 2] * 0.42), tuple(b + a * (EARL - 0.35) + F_[:, 2] * 0.12), 0.98, 0.03, frame=F_, squash=(1, 1, 0.36))

def head_sculpt():
    sc = Sculpt(H + (-3.4, -3.0, -3.6), H + (3.4, 5.0, 3.2), 0.036, minpad=1.7)
    def E_(c, s, k, r=(0, 0, 0)): sc.add(Ell(tuple(H + np.array(c)), s, r), k)
    E_((0, 0.25, 0), (4.7, 4.0, 4.4), 0)                                # cranium
    for sx in (1, -1):
        E_((1.1 * sx, -0.75, -0.65), (2.5, 2.1, 2.9), 0.9, (0, 12 * sx, 0))     # cheeks
        E_((0.95 * sx, 0.55, -1.6), (1.7, 0.7, 1.0), 0.6, (0, 0, 12 * sx))      # brows
    E_((0, -0.2, -1.85), (1.1, 1.0, 1.6), 0.7, (-18, 0, 0))            # bridge
    E_((0, -1.0, -2.0), (1.9, 1.1, 1.5), 0.6)                            # muzzle
    for sx in (1, -1): E_((0.42 * sx, -1.08, -2.28), (1.1, 0.9, 1.0), 0.25)      # whisker pads
    E_((0, -1.6, -1.85), (1.15, 0.65, 1.1), 0.35)                        # chin
    for sx in (1, -1):                                                    # cheek points
        # cheek fluff: overlapping broad locks fanning from the ear down to the jaw, in two layers
        for y, out, dy, L, z in ((0.15, 1.72, 0.0, 0.95, 0.15), (-0.3, 1.72, -0.12, 1.15, 0.0), (-0.75, 1.62, -0.35, 1.25, -0.1), (-1.15, 1.38, -0.6, 1.2, -0.2), (-1.45, 1.0, -0.95, 1.0, -0.3)):
            sc.add(lock(H + (out * sx, y, z), (sx, dy, 0.25), L, 0.62, 0.05), 0.3)
        for y, out, z, dy in ((0.3, 1.5, 0.95, -0.15), (-0.25, 1.5, 0.95, -0.3), (-0.8, 1.35, 0.85, -0.5), (-1.25, 1.05, 0.7, -0.8)):
            sc.add(lock(H + (out * sx, y, z), (0.75 * sx, dy, 0.6), 1.15, 0.62, 0.05), 0.3)
        b, a, F_ = EAR[sx]
        sc.add(Cone(tuple(b), tuple(b + a * EARL), 1.3, 0.05, frame=F_, squash=(1, 1, 0.42)), 0.35)
        sc.cut(ear_cut(sx), 0.06)
    E_((0, 0.25, 0), (4.72, 4.02, 4.42), 0.05)       # refill the skull where the ear hollows reached into it
    return sc

def body_all():
    return [torso_shapes(), front_shapes(1), front_shapes(-1), back_shapes(1), back_shapes(-1), tail_shapes(), ruff_shapes()]

def to_mesh(name, sc):
    v, q = sc.mesh()
    remove(name)
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x * S, z * S, y * S) for x, y, z in v], [], q.tolist()); me.validate()
    o = bpy.data.objects.new(name, me); coll().objects.link(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    o.data.materials.append(fur_material("MK2Fur"))
    print("PIECE", name, len(me.vertices)); return o

def verts(o):
    a = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", a); a = a.reshape(-1, 3) / S
    return a[:, [0, 2, 1]]
def norms(o):
    a = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("normal", a); a = a.reshape(-1, 3)
    return a[:, [0, 2, 1]]
def field(shapes, p):
    out = np.full(len(p), 1e3)
    for s, k in shapes: out = smin(out, s.d(p), k)
    return out
def nss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def nmix(a, b, t): return a * (1 - t[:, None]) + b * t[:, None]

def put_col(o, c):
    c = np.concatenate([c, np.ones((len(c), 1))], 1)
    me = o.data
    if "Col" in me.color_attributes: me.color_attributes.remove(me.color_attributes["Col"])
    at = me.color_attributes.new("Col", 'FLOAT_COLOR', 'POINT')
    at.data.foreach_set("color", c.ravel().astype(np.float32)); me.color_attributes.active_color = at

A3 = lambda c: np.array(c[:3])
FUR = lin((70, 64, 164)); DEEP = lin((52, 47, 134)); BIB = lin((172, 163, 236)); TIPC = lin((220, 215, 248))
def soft_shade(p, n, shapes):
    # shading baked into the fur (Roblox's bright ambient light flattens a deep blue): darker where the body
    # closes in on itself (legs, chin, tail root) and on undersides, lighter on top
    ao = np.zeros(len(p))
    for d_, w_ in ((0.35, 0.4), (1.0, 0.6)): ao += w_ * np.clip(field(shapes, p + n * d_) / d_, 0, 1)
    return (0.5 + 0.5 * ao) * (0.76 + 0.36 * nss(-0.9, 0.9, n[:, 1]))
HEADISH = [(Ell(tuple(H + (0, 0.1, 0)), (4.7, 4.3, 4.6)), 0), (Ell(tuple(H + (0, -1.0, -2.0)), (1.9, 1.2, 1.6)), 0.6)]
def paint_all():
    o = bpy.data.objects[P + "Body"]; p = verts(o); n = norms(o)
    c = np.tile(A3(FUR), (len(p), 1))
    c = nmix(c, A3(DEEP), 0.3 * nss(9.8, 11.2, p[:, 1]) * nss(0.3, 0.9, n[:, 1]))
    jag = np.mod(p[:, 1] * 1.35, 1.0)                                      # fur points along the bib's edge
    hw = np.interp(p[:, 1], [6.0, 6.9, 8.3, 9.5, 11.0, 13.0], [0.0, 0.5, 1.05, 1.45, 1.2, 1.15]) + 0.3 * (jag - 0.5)
    bib = (1 - nss(-0.06, 0.06, np.abs(p[:, 0]) - hw)) * nss(0.0, 0.25, -n[:, 2] + 0.25) * (1 - nss(-4.7, -4.3, p[:, 2]))
    c = nmix(c, A3(BIB), bib)
    # tail pom, its lower edge in points
    tip = np.array(TIP); away = np.array(TIP) - np.array(TAIL[-2]); away /= np.linalg.norm(away)
    u = np.cross(away, (1, 0, 0)); q = p - tip
    ang = np.arctan2(q @ u, q[:, 0]) / (2 * math.pi)
    saw = np.abs(np.mod(ang * 11, 1.0) - 0.5) * 2
    pom = nss(-0.08, 0.08, q @ away + 1.45 - 0.75 * saw) * (np.linalg.norm(q, axis=1) < 3.2)
    c = nmix(c, A3(TIPC), pom)
    k = 0.86 + 0.2 * nss(2, 12, p[:, 1])
    put_col(o, c * (np.where(pom > 0.5, 1.0, k) * soft_shade(p, n, [x for g in body_all()[:5] for x in g] + tail_shapes()[:42] + HEADISH))[:, None])
    o = bpy.data.objects[P + "Head"]; p = verts(o)
    c = np.tile(A3(FUR), (len(p), 1)) * 1.04
    for sx in (1, -1):
        b, a, F_ = EAR[sx]
        m = 1 - nss(0.03, 0.09, np.abs(ear_cut(sx).d(p)))
        m = m * ((p - b) @ a > 0.12) * (Ell(tuple(H + (0, 0.25, 0)), (4.7, 4.0, 4.4)).d(p) > 0.13)
        t = (p - b) @ a / EARL
        c = nmix(c, nmix(np.tile(A3(PINKD), (len(p), 1)), A3(PINK), nss(0.0, 0.7, t)), m)
    n = norms(o)
    sh = soft_shade(p, n, HEADISH + [(s_, k_) for s_, k_ in torso_shapes()])
    ear_ = np.max([(p - EAR[i][0]) @ EAR[i][1] for i in (1, -1)], axis=0)
    put_col(o, c * np.where(ear_ > 0.3, np.maximum(sh, 0.88), sh)[:, None])

# ------------------------------------------------------------------ face
def face():
    head = bpy.data.objects[P + "Head"]
    def mat(name, rgb, rough=0.4, emit=0.0):
        m = flat_material(name, rgb, rough=rough, emit=emit); m.diffuse_color = lin(rgb); return m
    IRIS, PUPIL = mat("MK2_Iris", (255, 222, 40), 0.15, 0.35), mat("MK2_Pupil", (16, 12, 28), 0.3)
    GLINT, LINER = mat("MK2_Glint", (255, 255, 255), 0.3, 2.0), mat("MK2_Liner", (12, 10, 30), 0.6)
    NOSE, INK, WHISK = mat("MK2_Nose", (142, 66, 158), 0.4), mat("MK2_Ink", (20, 16, 70), 0.6), mat("MK2_Whisker", (250, 248, 255), 0.6)
    FW = V((0, -1, 0))
    def lay(x, y, off):            # studs, from the front
        h = ray_hit([head], R(x, y, -16), V((0, 1, 0)))
        return h[0] + (h[1] + FW).normalized() * off
    def surf(name, rows, m, closed=False, thick=0.0):
        remove(name); bm = bmesh.new()
        rr = [[bm.verts.new(q) for q in r] for r in rows]
        for a, b in zip(rr, rr[1:]):
            n = len(a)
            for i in range(n if closed else n - 1):
                j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
        if closed: bm.faces.new(rr[0])
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
        if sum(f.normal.dot(FW) * f.calc_area() for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
        o = mesh_obj(name, bm)
        if thick:
            s_ = o.modifiers.new("Sol", 'SOLIDIFY'); s_.thickness = thick; s_.offset = 0; apply_mods(o)
        set_mat(o, m); return o
    A, HT, HB, TL = 0.66, 0.34, 0.42, 0.26
    ex, ey = 1.13, H[1] - 0.12
    top = lambda u: HT * max(0.0, 1 - (u / A) ** 2) ** 0.6 + TL * u
    bot = lambda u: -HB * max(0.0, 1 - (u / A) ** 2) ** 0.55 + TL * u
    for side, sx in (("L", 1), ("R", -1)):
        W = lambda u, v, off: lay(ex * sx + sx * u, ey + v, off)
        N = 24
        us = [-A * math.cos(math.pi * i / N) for i in range(N + 1)]
        surf(P + "Iris" + side, [[W(u, bot(u) + (top(u) - bot(u)) * k / 8, 0.004) for u in us] for k in range(9)], IRIS)
        ph = [(-0.36 + 0.68 * k / 12) for k in range(13)]
        pw = lambda t: 0.125 * max(0.02, 1 - abs(2 * t - 1) ** 2) ** 0.75
        surf(P + "Pupil" + side, [[W(-pw(k / 12), v, 0.0065), W(0, v, 0.0065), W(pw(k / 12), v, 0.0065)] for k, v in enumerate(ph)], PUPIL)
        surf(P + "Glint" + side, [[W(-0.2 + r * math.cos(a), 0.14 + r * math.sin(a), 0.0085) for a in [i / 14 * math.tau for i in range(14)]] for r in (0.03, 0.085)], GLINT, True)
        # upper liner: thick, widening outward and running on into the flick
        us = [-A + 2 * A * k / 20 for k in range(21)]
        w = lambda u: 0.07 + 0.15 * ((u / A + 1) / 2) ** 1.2
        lo = [(u, top(u) - 0.05) for u in us]; hi = [(u, top(u) + w(u)) for u in us]
        for t in (0.35, 0.7, 1.0):
            uu = A + 0.42 * t; c_ = TL * A + 0.05 + 0.27 * t ** 1.3
            hw = 0.105 * (1 - t) + 0.004
            lo.append((uu, c_ - hw)); hi.append((uu, c_ + hw))
        lt = surf(P + "LinerTop" + side, [[W(u, v, 0.0095) for u, v in lo], [W((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.011) for a, b in zip(lo, hi)], [W(u, v, 0.0075) for u, v in hi]], LINER, thick=0.004)
        us = [-0.5 * A + 1.5 * A * k / 16 for k in range(17)]
        wb = lambda u: 0.02 + 0.045 * (u / A + 0.5) / 1.5
        lb = surf(P + "LinerBot" + side, [[W(u, bot(u) + 0.02, 0.008) for u in us], [W(u, bot(u) - wb(u), 0.008) for u in us]], LINER, thick=0.004)
        join(P + "Liner" + side, [lt, lb])
        us = [-A + 2 * A * k / 14 for k in range(15)]                      # shut lids: fur over the eye, then a curved line
        arc = lambda u: TL * u - 0.16 * (1 - (u / A) ** 2)
        ec = surf(P + "EyeClosed" + side, [[W(u, arc(u) + 0.07 * (1 - 0.6 * (u / A) ** 2), 0.012) for u in us], [W(u, arc(u) - 0.07 * (1 - 0.6 * (u / A) ** 2), 0.012) for u in us]], LINER, thick=0.004)
    # nose: a soft rounded triangle, wide at the top
    ny = H[1] - 0.78
    pt = lambda a: (0.30 * math.cos(a) * (0.62 + 0.38 * math.sin(a)), 0.185 * math.sin(a))
    surf(P + "Nose", [[lay(pt(a)[0] * r, ny + pt(a)[1] * r, 0.004 + 0.012 * math.sqrt(max(0, 1 - r * r))) for a in [i / 28 * math.tau for i in range(28)]] for r in (0.02, 0.35, 0.65, 0.88, 1.0)], NOSE, True)
    line = lambda n, pts, tp: set_mat(tube(P + n, [lay(x, ny + y, 0.001) for x, y in pts], 0.0038, tp, res=2), INK)
    line("m1", [(0, -0.17), (0, -0.28), (0, -0.4)], None)
    for n, s_ in (("m2", 1), ("m3", -1)):
        line(n, [(0, -0.4), (0.16 * s_, -0.52), (0.38 * s_, -0.55), (0.6 * s_, -0.44)], [1, 1, 0.9, 0.4])
    join(P + "Mouth", [bpy.data.objects[P + n] for n in ("m1", "m2", "m3")])
    for side, sx in (("L", 1), ("R", -1)):
        ws = []
        for k, (dy, rise, drop) in enumerate(((0.1, 0.45, 0.2), (-0.08, 0.2, -0.25), (-0.24, 0.0, -0.95))):
            a = lay(0.62 * sx, ny - 0.22 + dy, 0.0); L = 3.0 - 0.15 * k
            q = lambda t, r_: a + V((sx * L * t * S, 0.045 * t, r_ * S))
            w_ = tube(P + "w%d%s" % (k, side), [a, q(0.35, rise * 0.75), q(0.7, (rise + drop) * 0.5 + 0.08), q(1, drop)], 0.0032, [1, 0.9, 0.65, 0.2], res=1)
            set_mat(w_, WHISK); ws.append(w_)
        join(P + "Whiskers" + side, ws)

# ------------------------------------------------------------------ accessories
def crown():
    head = bpy.data.objects[P + "Head"]
    MS, MG, MV = gmat("MK2_Silver", SILVER, 0.25, metal=0.6), gmat("MK2_Gem", GEMPINK, 0.2, emit=0.6), gmat("MK2_Velvet", (200, 40, 110), 0.85)
    top = ray_hit([head], R(0, 24, H[2] - 0.45), V((0, 0, -1)))[0]
    axis = V((0, -0.1, 1)).normalized(); fr = frame_from(axis)
    cc = top - axis * 0.012; rad = 0.082
    D_ = lambda a: fr.col[0] * math.cos(a) + fr.col[1] * math.sin(a)
    bm = bmesh.new(); N = 48; rows = []                                    # band: flares a little upward
    for r_, h in ((rad, 0), (rad + 0.008, 0.045), (rad + 0.02, 0.045), (rad + 0.012, 0)):
        rows.append([bm.verts.new(cc + D_(i / N * math.tau) * r_ + axis * h) for i in range(N)])
    for k in range(4):
        for i in range(N): bm.faces.new((rows[k][i], rows[k][(i + 1) % N], rows[(k + 1) % 4][(i + 1) % N], rows[(k + 1) % 4][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    parts = [mesh_obj(P + "CrownBand", bm)]; gems = []
    a_front = min((i / 360 * math.tau for i in range(360)), key=lambda a: D_(a).y)
    for i in range(6):
        a = a_front + i / 6 * math.tau; d = D_(a); t = axis.cross(d)
        h = 0.095 if i == 0 else 0.072; hw = 0.036
        b0 = cc + axis * 0.04; bm = bmesh.new()                            # a flat triangular point leaning outward
        vs = []
        for r_ in (rad + 0.008, rad + 0.02):
            for s_, z_, lean in ((-hw, 0, 0), (hw, 0, 0), (0.004, h, 0.018), (-0.004, h, 0.018)):
                ca = (d * (r_ + lean) + t * s_); vs.append(bm.verts.new(b0 + ca - d * (abs(s_) ** 2 / (2 * rad)) + axis * z_))
        for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)): bm.faces.new([vs[j] for j in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        o = mesh_obj(P + "cs%d" % i, bm); parts.append(o)
        for p_ in o.data.polygons: p_.use_smooth = False
        gems.append(sphere(P + "cg%d" % i, b0 + d * (rad + 0.032) + axis * (h + 0.012), 0.02 if i == 0 else 0.017, MG, 2))
        gems.append(diamond(P + "cj%d" % i, cc + d * (rad + 0.017) + axis * 0.024, d, axis, 0.015, 0.021, MG))
    for o in parts: set_mat(o, MS)
    join(P + "Crown", parts); join(P + "CrownGem", gems)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=10, radius=1)
    q = V((0, 0, 1)).rotation_difference(axis)
    bm.transform(Matrix.Translation(cc + axis * 0.03) @ q.to_matrix().to_4x4() @ Matrix.Diagonal((0.08, 0.08, 0.045, 1)))
    set_mat(mesh_obj(P + "CrownVelvet", bm), MV)

def diamond(name, c, out, up, w, h, m):
    out = out.normalized(); side = up.cross(out).normalized(); up = out.cross(side)
    bm = bmesh.new()
    r = [bm.verts.new(c + v) for v in (side * w, up * h, -side * w, -up * h)]
    f, b = bm.verts.new(c + out * w * 0.75), bm.verts.new(c - out * w * 0.75)
    for i in range(4): bm.faces.new((r[i], r[(i + 1) % 4], f)); bm.faces.new((r[(i + 1) % 4], r[i], b))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm); set_mat(o, m)
    for p_ in o.data.polygons: p_.use_smooth = False
    return o

def hem(z):
    return np.interp(z, [-3.3, -2.6, -1.7, -0.8, 0.0, 0.7, 2.0, 3.5, 4.6, 5.3], [11.2, 9.6, 8.1, 7.2, 6.85, 7.0, 7.9, 9.0, 10.0, 11.2])

def smooth_loop(pts, it):
    p = np.array(pts)
    for _ in range(it): p = 0.5 * p + 0.25 * (np.roll(p, 1, 0) + np.roll(p, -1, 0))
    return p

def cape():
    body = bpy.data.objects[P + "Body"]
    MC, MSTAR, MP = gmat("MK2_Cape", (32, 26, 84), 0.8), gmat("MK2_Star", (240, 238, 255), 0.3, emit=0.8), gmat("MK2_Pearl", (238, 236, 248), 0.2)
    MS = bpy.data.materials["MK2_Silver"]
    pv = verts(body); ok = (pv[:, 1] > hem(pv[:, 2])) & (pv[:, 2] > -3.3) & (pv[:, 2] < 5.3)
    bm = bmesh.new(); bm.from_mesh(body.data); bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not ok[v.index]], context='VERTS')
    # the biggest connected piece only
    seen, best = set(), []
    for v in bm.verts:
        if v in seen: continue
        st_, comp = [v], []; seen.add(v)
        while st_:
            x = st_.pop(); comp.append(x)
            for e in x.link_edges:
                y = e.other_vert(x)
                if y not in seen: seen.add(y); st_.append(y)
        if len(comp) > len(best): best = comp
    keep = set(best); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v not in keep], context='VERTS')
    for _ in range(6): bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bm.normal_update()
    for v in bm.verts: v.co += v.normal * 0.02
    # the outer edge, walked in order and smoothed: the cape's hem, and the line the pearls follow
    nxt = {}
    for e in bm.edges:
        if e.is_boundary:
            for a in e.verts: nxt.setdefault(a, []).append(e.other_vert(a))
    left, loops = set(nxt), []
    while left:
        v = next(iter(left)); loop = []; 
        while v is not None:
            loop.append(v); left.discard(v); v = next((w for w in nxt[v] if w in left), None)
        loops.append(loop)
    loop = max(loops, key=len)
    sm = smooth_loop([tuple(v.co) for v in loop], 60)
    for v, c in zip(loop, sm): v.co = c
    nr = [v.normal.copy() for v in loop]
    remove(P + "Cape"); me = bpy.data.meshes.new(P + "Cape"); bm.to_mesh(me); bm.free()
    cp = bpy.data.objects.new(P + "Cape", me); coll().objects.link(cp)
    d = cp.modifiers.new("Dec", 'DECIMATE'); d.ratio = 1600 / max(1, 2 * len(me.polygons))
    s_ = cp.modifiers.new("Sol", 'SOLIDIFY'); s_.thickness = 0.012; s_.offset = 0
    apply_mods(cp)
    for p_ in cp.data.polygons: p_.use_smooth = True
    set_mat(cp, MC)
    seg_ = np.linalg.norm(np.roll(sm, -1, 0) - sm, axis=1); tot = seg_.sum(); n = int(tot / 0.041); cum = np.concatenate([[0], np.cumsum(seg_)])
    pb = bmesh.new()
    for i in range(n):
        j = min(len(sm) - 1, int(np.searchsorted(cum, tot * i / n, 'right')) - 1)
        bmesh.ops.create_icosphere(pb, subdivisions=2 if False else 1, radius=0.0195, matrix=Matrix.Translation(V(sm[j]) + nr[j] * 0.006))
    set_mat(mesh_obj(P + "Pearls", pb), MP); print("PEARLS", n)
    # harness: a flat silver band round the base of the neck, and a strap down each side to the cape's corner
    c = R(0, 9.9, -4.3); ax_ = R(0, 1.0, -0.78).normalized()
    fr = frame_from(ax_); rr = [ray_hit([body], c, fr.col[0] * math.cos(i / 64 * math.tau) + fr.col[1] * math.sin(i / 64 * math.tau))[2] for i in range(64)]
    rr = list(smooth_loop(np.array(rr)[:, None], 6)[:, 0])
    strap = [band(P + "sb", c, fr, [r_ + 0.002 for r_ in rr], 0.05, 0.016, MS)]
    for sx in (1, -1):
        rows = [[], []]
        for i in range(9):
            t = i / 8; z = -3.9 + 2.75 * t; y = 9.75 - 2.2 * t
            for k, o_ in enumerate((-0.2, 0.2)):
                h_ = ray_hit([body], R(sx * 8, y + o_ * 0.8, z + o_ * 0.6), V((-sx, 0, 0)))
                rows[k].append(h_[0] + h_[1] * 0.02)
        b2 = bmesh.new(); rv = [[b2.verts.new(q) for q in r_] for r_ in rows]
        for i in range(8): b2.faces.new((rv[0][i], rv[0][i + 1], rv[1][i + 1], rv[1][i]))
        o = mesh_obj(P + "ss%d" % sx, b2); m_ = o.modifiers.new("Sol", 'SOLIDIFY'); m_.thickness = 0.018; m_.offset = 0; apply_mods(o)
        bx = bmesh.new(); bx.from_mesh(o.data); bmesh.ops.recalc_face_normals(bx, faces=bx.faces); bx.to_mesh(o.data); bx.free()
        set_mat(o, MS); strap.append(o)
    join(P + "Strap", strap)
    # stars: five points, scattered evenly, each laid on the cloth
    rnd = random.Random(8); sb = bmesh.new(); placed = []; ps = list(cp.data.polygons); tries = 0
    while len(placed) < 46 and tries < 6000:
        tries += 1; f = rnd.choice(ps); c_ = f.center.copy(); n_ = f.normal.copy(); cs = st(c_)
        if n_.dot(c_ - R(0, 8.8, cs.z)) < 0 or cs.y < hem(cs.z) + 0.55 or not -2.7 < cs.z < 4.7: continue
        size = rnd.choice((0.016, 0.022, 0.03, 0.036))
        if any((c_ - q).length < 0.055 + (size + r_) * 0.7 for q, r_ in placed): continue
        placed.append((c_, size)); q = V((0, 0, 1)).rotation_difference(n_).to_matrix(); a0 = rnd.uniform(0, 6)
        ring = [sb.verts.new(c_ + n_ * 0.0045 + q @ V((math.cos(a0 + k * math.pi / 5), math.sin(a0 + k * math.pi / 5), 0)) * (size if k % 2 == 0 else size * 0.42)) for k in range(10)]
        ctr = sb.verts.new(c_ + n_ * 0.007)
        for k in range(10): sb.faces.new((ctr, ring[k], ring[(k + 1) % 10]))
    set_mat(mesh_obj(P + "CapeStars", sb), MSTAR)

def anklets():
    body = bpy.data.objects[P + "Body"]; MS, MG = bpy.data.materials["MK2_Silver"], bpy.data.materials["MK2_Gem"]
    rings, gems = [], []
    for nm, x, z in (("FL", FX, -3.93), ("FR", -FX, -3.93), ("BL", BX, 4.66), ("BR", -BX, 4.66)):
        c = R(x, 1.75, z); fr = Matrix.Identity(3); rr = []
        for i in range(32):                                                # from inside out: the legs share one mesh
            a = i / 32 * math.tau; d = V((math.cos(a), math.sin(a), 0)); h_ = ray_hit([body], c, d); rr.append(min(0.13, h_[2]))
        rings.append(band(P + "ank" + nm, c, fr, [r_ + 0.004 for r_ in rr], 0.046, 0.016, MS))
        gems.append(diamond(P + "ag" + nm, c + V((0, -(rr[24] + 0.021), 0)), V((0, -1, 0)), V((0, 0, 1)), 0.021, 0.03, MG))
    join(P + "Anklets", rings); join(P + "AnkletGem", gems)

HIDE = ("MK2_EyeClosedL", "MK2_EyeClosedR")
VIEWS = {"front34": ((20, 13, -38), (0, 9, 1)), "side": ((52, 9.5, 1.5), (0, 9, 1.5)), "back34": ((-22, 17, 38), (0, 9, 1)), "face": ((0, 13.8, -27), (0, 14.3, -7))}
if STEP in ("shape", "all"):
    t0 = time.time()
    parts_ = os.environ.get("KING_PARTS", "body,head")
    if parts_ == "body,head":
        for o in list(coll().objects): bpy.data.objects.remove(o, do_unlink=True)
    sc = Sculpt((-3.3, -0.3, -7.6), (3.3, 16.8, 14.2), 0.055, minpad=2.2)
    if "body" in parts_:
        for grp in body_all():
            for s, k in grp: sc.add(s, k)
        to_mesh(P + "Body", sc)
    if "head" in parts_: to_mesh(P + "Head", head_sculpt())
    paint_all(); print("T shape", round(time.time() - t0)); bpy.ops.wm.save_mainfile()
if STEP in ("shape", "dress", "all"):
    t0 = time.time(); face(); crown(); cape(); anklets(); print("T dress", round(time.time() - t0))
    bpy.ops.wm.save_mainfile()
    print("RENDERED", len(render("king", views=VIEWS, color='VERTEX', hide=HIDE)))

# ------------------------------------------------------------------ rig, weights, low-poly fur, bake, export
def bones():
    n_ = lambda a: tuple(float(v) for v in a)
    b = {"Root": ((0, 0, 0.6), (0, 2, 0.6), None), "Hips": ((0, 9.2, 4.2), (0, 9.2, 1.4), "Root"),
         "Spine": ((0, 9.2, 1.4), (0, 9.1, -1.2), "Hips"), "Chest": ((0, 9.1, -1.2), (0, 9.4, -3.9), "Spine"),
         "Neck": ((0, 9.9, -4.2), (0, 12.3, -5.8), "Chest"), "Head": ((0, 12.3, -5.8), (0, 15.4, -6.6), "Neck")}
    for s, sx in (("L", 1), ("R", -1)):
        e, a, _ = EAR[sx]; b["Ear" + s] = (n_(e + a * 0.3), n_(e + a * 2.8), "Head")
        x = FX * sx
        b["Shoulder" + s] = ((1.0 * sx, 10.2, -3.0), (x, 8.7, -3.7), "Chest"); b["UpperArm" + s] = ((x, 8.7, -3.7), (x, 5.2, -3.75), "Shoulder" + s)
        b["Forearm" + s] = ((x, 5.2, -3.75), (x, 1.3, -3.95), "UpperArm" + s); b["PawF" + s] = ((x, 1.3, -3.95), (x, 0.4, -5.3), "Forearm" + s)
        x = BX * sx
        b["Thigh" + s] = ((1.2 * sx, 9.0, 3.9), (x, 4.9, 3.05), "Hips"); b["Shin" + s] = ((x, 4.9, 3.05), (x, 2.7, 4.75), "Thigh" + s)
        b["Hock" + s] = ((x, 2.7, 4.75), (x, 1.1, 4.6), "Shin" + s); b["PawB" + s] = ((x, 1.1, 4.6), (x, 0.4, 3.4), "Hock" + s)
    for i in range(5): b["Tail%d" % (i + 1)] = (TAIL[i], TAIL[i + 1], "Hips" if i == 0 else "Tail%d" % i)
    return b

def segd(p, a, b):
    a, b = np.array(a, float), np.array(b, float); ab = b - a
    t = np.clip((p - a) @ ab / (ab @ ab), 0, 1); return np.linalg.norm(p - a - t[:, None] * ab, axis=1)

def body_weights(p):
    bs = bones(); names = [k for k in bs if k != "Root"]; W = {k: np.zeros(len(p)) for k in names}
    def share(group, amount, pw):
        w = np.stack([1 / (segd(p, bs[g][0], bs[g][1]) ** pw + 1e-6) for g in group]); w /= w.sum(0)
        for g, x in zip(group, w): W[g] += x * amount
    rest = np.ones(len(p)); core = field(torso_shapes(), p)
    limbs = ([(front_shapes(sx), ["UpperArm" + s, "Forearm" + s, "PawF" + s]) for s, sx in (("L", 1), ("R", -1))] +
                          [(back_shapes(sx), ["Thigh" + s, "Shin" + s, "Hock" + s, "PawB" + s]) for s, sx in (("L", 1), ("R", -1))] +
                          [(tail_shapes(), ["Tail%d" % i for i in range(1, 6)])])
    fl = [field(sh, p) for sh, _ in limbs]
    for i, (_, group) in enumerate(limbs):
        other = np.min([d for j, d in enumerate(fl) if j != i], axis=0)      # a limb only takes fur nearer to it than to the others
        f = nss(-0.1, 1.5, core - fl[i]) * nss(-0.3, 0.3, other - fl[i]); rest = np.clip(rest - f, 0, 1)
        share(group, f, 6)
    nk = nss(11.4, 12.8, p[:, 1]) * (p[:, 2] < 0) * rest; W["Head"] += nk; rest = rest - nk
    share(["Hips", "Spine", "Chest", "Neck"], rest, 4)
    return W

def set_weights(o, W):
    M = np.stack(list(W.values())); names = list(W)
    order = np.argsort(-M, axis=0)[4:]                                    # Roblox: at most four bones a vertex
    np.put_along_axis(M, order, 0, axis=0); M[M < 0.01] = 0; M /= M.sum(0)
    o.vertex_groups.clear()
    for n, row in zip(names, M):
        idx = np.nonzero(row)[0]
        if len(idx):
            g = o.vertex_groups.new(name=n)
            for i in idx: g.add([int(i)], float(row[i]), 'REPLACE')

PIECES = {"Body": (11000, []), "Head": (6800, [])}
def make_toys(rig):
    for name, (tris, _) in PIECES.items():
        src = bpy.data.objects[P + name]; remove(P + "Toy" + name); me = src.data.copy()
        o = bpy.data.objects.new(P + "Toy" + name, me); coll().objects.link(o)
        d = o.modifiers.new('dec', 'DECIMATE'); d.ratio = tris / (2 * len(me.polygons)); d.use_collapse_triangulate = True; apply_mods(o)
        p = verts(o)
        if name == "Body": W = body_weights(p)
        else:
            W = {"Head": np.ones(len(p))}
            for s, sx in (("L", 1), ("R", -1)):
                b, a, F_ = EAR[sx]; q = p - b
                e = nss(0.35, 1.1, q @ a) * (np.abs(q @ F_[:, 0]) < 1.6) * (p[:, 0] * sx > 0.4); W["Ear" + s] = e; W["Head"] = W["Head"] - e
        set_weights(o, W); print("TOY", name, len(o.data.polygons))

if STEP in ("rig", "all"):
    t0 = time.time()
    src_ = open(os.path.join(HERE, "finish2.py")).read()
    i0 = src_.index("def bake(fur):"); i1 = src_.index("EXPORTED = [")
    bk = src_[i0:i1]
    a = bk.index("    scales = {"); b_ = bk.index("    for n, sc_ in scales")
    bk = bk[:a] + '    scales = {"Body": (110, 34, 60), "Head": (90, 60, 60)}\n' + bk[b_:]
    exec(bk.replace("sc.cycles.samples = 4", "sc.cycles.samples = 1"), globals())
    for n in ("Body", "Head"): bpy.data.objects[P + n].hide_set(False)
    paint_all()
    for n, r_ in (("Anklets", 0.35), ("Strap", 0.5), ("Mouth", 0.35), ("WhiskersL", 0.35), ("WhiskersR", 0.35), ("Cape", 0.7)):
        o = bpy.data.objects[P + n]
        for m_ in list(o.modifiers): o.modifiers.remove(m_)
        want = {"Anklets": 1450, "Strap": 1100, "Mouth": 520, "WhiskersL": 440, "WhiskersR": 440, "Cape": 2500}[n]
        have = sum(len(q.vertices) - 2 for q in o.data.polygons)
        if have > want * 1.1:
            d = o.modifiers.new('dec', 'DECIMATE'); d.ratio = want / have; apply_mods(o)
    rig = build_rig(); make_toys(rig); fur = finish(rig); print("T rig", round(time.time() - t0))
    bake(fur); tris_report()
    for n in EXPORTED[1:]:                                               # no paint layer in the file: Roblox would multiply it in
        me = bpy.data.objects[P + n].data
        while me.color_attributes: me.color_attributes.remove(me.color_attributes[0])
    bpy.ops.wm.save_mainfile(); export(); print("T all", round(time.time() - t0))
    print("RENDERED", len(render("baked", views=VIEWS, color='TEXTURE', hide=HIDE + ("MK2_Body", "MK2_Head"))))

    # a mid-stride pose, to see the joints bend
    pb_ = rig.pose.bones
    def turn(bn, deg, ax=(1, 0, 0)):
        b = pb_[bn]; q = Quaternion(V(ax), math.radians(deg)); m3 = b.bone.matrix_local.to_quaternion()
        b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = m3.inverted() @ q @ m3
    for bn, d in (("UpperArmL", -32), ("ForearmL", 25), ("UpperArmR", 30), ("ForearmR", 20), ("ThighL", 28), ("ShinL", -30), ("ThighR", -30), ("ShinR", 25), ("HockR", -20), ("Tail2", 18), ("Tail3", 18)): turn(bn, d)
    turn("Head", 30, (0, 0, 1)); turn("Spine", 6, (0, 0, 1))
    bpy.context.view_layer.update()
    render("pose", views={k: VIEWS[k] for k in ("front34", "side", "back34")}, color='TEXTURE', hide=HIDE + ("MK2_Body", "MK2_Head"))
