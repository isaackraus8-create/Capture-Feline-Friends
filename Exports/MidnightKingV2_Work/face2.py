# Midnight King v2: eyes, nose, mouth and whiskers on MK2_Head (studs; the head already sits at HO).
import os, bpy
HERE = os.path.dirname(bpy.data.filepath)
exec(open(os.path.join(HERE, "mk2lib.py")).read(), globals())

HO = V((0, -0.35, 0.6))
EYE = V((0.98, 13.62, -9.78)) + HO
TILT = math.radians(19)          # outer corners up


def mat(name, rgb, rough=0.4, emit=0.0, view=None):
    m = flat_material(name, rgb, rough=rough, emit=emit)
    m.diffuse_color = lin(view or rgb)
    return m


def hit_front(x, y):
    """Point on the head's front at stud x, y (ray along +z from in front)."""
    h = ray_hit([bpy.data.objects[P + "Head"]], R(x, y, -16), V((0, 1, 0)))
    return h[0], h[1]


def oriented(name, size, point, normal, sink, m, segs=32, up=V((0, 0, 1)), shape=None):
    """A flattened sphere lying on the surface: size (Blender units) x across, y through, z up."""
    remove(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=segs // 2, radius=1)
    if shape:
        for v in bm.verts:
            shape(v.co)
    yv = -normal.normalized()
    xv = up.cross(yv).normalized()
    zv = xv.cross(yv).normalized()
    rot = Matrix((xv, yv, zv)).transposed()
    bm.transform(Matrix.Translation(point - normal * sink) @ rot.to_4x4() @ Matrix.Diagonal((size.x, size.y, size.z, 1)))
    o = mesh_obj(name, bm)
    set_mat(o, m)
    return o


def almond(co):
    # pinch the ends of an oval into points: an almond eye
    t = abs(co.x)
    co.z *= (1 - t ** 2.2) ** 0.55 * 1.0 if t < 1 else 0


def slit(co):
    # a vertical cat pupil: pointed at the top and bottom
    t = abs(co.z)
    co.x *= (1 - t ** 1.6) ** 0.7 if t < 1 else 0


def ribbon(name, inner, outer, tip, n, m):
    remove(name)
    bm = bmesh.new()
    a = [bm.verts.new(v) for v in inner]
    b = [bm.verts.new(v) for v in outer]
    for i in range(len(a) - 1):
        bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    if tip is not None:
        tv = bm.verts.new(tip)
        bm.faces.new((a[-1], tv, b[-1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.faces[0].normal.dot(n) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    o = mesh_obj(name, bm)
    s_ = o.modifiers.new("Sol", 'SOLIDIFY'); s_.thickness = 0.003; s_.offset = 1
    apply_mods(o)
    set_mat(o, m)
    return o


def join(name, objs):
    vl = bpy.context.view_layer
    for x in vl.objects:
        x.select_set(False)
    for o in objs:
        o.select_set(True)
    vl.objects.active = objs[0]
    bpy.ops.object.join()
    out = vl.objects.active
    remove(name)
    out.name = name
    out.data.name = name
    return out


def build():
    for o in list(coll().objects):
        if o.get("mk2face"):
            bpy.data.objects.remove(o, do_unlink=True)
    IRIS = mat("MK2_Iris", (255, 226, 24), 0.15, emit=0.35)
    PUPIL = mat("MK2_Pupil", (18, 12, 30), 0.1)
    GLINT = mat("MK2_Glint", (255, 255, 255), 0.3, emit=2.0)
    LINER = mat("MK2_Liner", (14, 12, 34), 0.5)
    NOSE = mat("MK2_Nose", (150, 72, 168), 0.35)
    INK = mat("MK2_Ink", (30, 24, 60), 0.6)
    WHISK = mat("MK2_Whisker", (250, 248, 255), 0.6)
    made = []
    for side, sx in (("L", 1), ("R", -1)):
        cx, cy = EYE.x * sx, EYE.y
        p, n = hit_front(cx, cy)
        n = (n + V((0, -1.4, 0))).normalized()        # look mostly forward
        up = V((-sx * math.sin(TILT), 0, math.cos(TILT)))
        # everything is drawn in the front view (u: away from the nose, v: up) and laid onto the face
        A, HT, HB, TL = 0.075, 0.038, 0.05, 0.2     # half width, top and bottom heights, upward tilt
        head = bpy.data.objects[P + "Head"]
        FW = V((0, -1, 0))
        cx0, cz0 = p.x, p.z
        def W(u, v):
            return V((cx0 + sx * u, p.y, cz0 + v))
        def lay(q, off):
            h = ray_hit([head], q + FW * 0.4, -FW)
            return (h[0] + h[1].normalized() * off) if h else q
        def vtop(u):
            return HT * max(0.0, 1 - (u / A) ** 2) ** 0.6 + TL * u
        def vbot(u):
            return -HB * max(0.0, 1 - (u / A) ** 2) ** 0.5 + TL * u
        def decal(name, pts, off, m, rings=7, segs=48):
            remove(name)
            bm = bmesh.new()
            ctr = bm.verts.new(lay(pts(0, 0), off))
            rows = [[bm.verts.new(lay(pts(r / rings, k / segs * math.tau), off)) for k in range(segs)] for r in range(1, rings + 1)]
            for k in range(segs):
                bm.faces.new((ctr, rows[0][k], rows[0][(k + 1) % segs]))
            for i in range(rings - 1):
                for k in range(segs):
                    j = (k + 1) % segs
                    bm.faces.new((rows[i][k], rows[i][j], rows[i + 1][j], rows[i + 1][k]))
            fix_normals(bm)
            o = mesh_obj(name, bm); set_mat(o, m)
            return o
        def fix_normals(bm):
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            bm.normal_update()
            if sum(f_.normal.dot(FW) for f_ in bm.faces) < 0:
                bmesh.ops.reverse_faces(bm, faces=bm.faces)
        def eye_pt(r, a):
            u = A * r * math.cos(a)
            v = (vtop(u) if math.sin(a) > 0 else vbot(u)) * r * abs(math.sin(a)) ** 0.35 + TL * u * (1 - r * abs(math.sin(a)) ** 0.35)
            return W(u, v)
        def slit_pt(r, a):
            c, s_ = math.cos(a), math.sin(a)
            return W(0.006 * r * c * (1 - abs(s_) ** 1.6) ** 0.7, -0.006 + 0.034 * r * s_)
        def glint_pt(r, a):
            return W(-0.022 + 0.0095 * r * math.cos(a), 0.008 + 0.0095 * r * math.sin(a))
        made.append(decal(P + "Iris" + side, eye_pt, 0.004, IRIS))
        made.append(decal(P + "Pupil" + side, slit_pt, 0.0055, PUPIL, 4))
        made.append(decal(P + "Glint" + side, glint_pt, 0.007, GLINT, 2, 16))
        def band(name, inner, outer, tip, off, m):
            remove(name)
            bm = bmesh.new()
            ia = [bm.verts.new(lay(q, off)) for q in inner]
            oa = [bm.verts.new(lay(q, off)) for q in outer]
            for i in range(len(ia) - 1):
                bm.faces.new((ia[i], ia[i + 1], oa[i + 1], oa[i]))
            if tip is not None:
                tv = bm.verts.new(lay(tip, off))
                bm.faces.new((ia[-1], tv, oa[-1]))
            fix_normals(bm)
            o = mesh_obj(name, bm)
            sol = o.modifiers.new("Sol", 'SOLIDIFY'); sol.thickness = 0.002; sol.offset = 1
            apply_mods(o)
            set_mat(o, m)
            return o
        # upper liner: over the top edge, thin at the inner corner and widening outward into a flick
        us = [-A + 2 * A * k / 20 for k in range(21)]
        inner = [W(u, vtop(u) - 0.005) for u in us]
        outer_e = [W(u, vtop(u) + 0.011 + 0.013 * ((u / A + 1) / 2) ** 1.6) for u in us]
        band(P + "LinerTop" + side, inner, outer_e, W(A * 1.28, TL * A * 1.28 + 0.03), 0.0085, LINER)
        # lower liner: a thin line on the outer part, meeting the top at the outer corner
        us = [-0.1 * A + 1.1 * A * k / 12 for k in range(13)]
        band(P + "LinerBot" + side, [W(u, vbot(u) + 0.002) for u in us],
             [W(u, vbot(u) - 0.0035 - 0.003 * (u / A + 0.1)) for u in us], None, 0.0085, LINER)
        # closed eye (blink, sleep): a curve where the lids meet
        cl = [lay(W(u, TL * u - 0.006 * (1 - (u / A) ** 2)), 0.012) for u in (-A, -A * 0.6, -A * 0.3, 0, A * 0.3, A * 0.6, A)]
        made.append(tube(P + "EyeClosed" + side, cl, 0.008, None, res=2))
    for o in made[-1:]:
        pass
    for side in ("L", "R"):
        for nm in ("LinerTop", "LinerBot"):
            set_mat(bpy.data.objects[P + nm + side], LINER)
        set_mat(bpy.data.objects[P + "EyeClosed" + side], LINER)
        join(P + "Liner" + side, [bpy.data.objects[P + "LinerTop" + side], bpy.data.objects[P + "LinerBot" + side]])
    # nose: a small rounded triangle at the tip of the bridge
    p, n = hit_front(0, 12.95 + HO.y + 0.35)
    def tri(co):
        if co.z < 0:
            co.x *= 1 + co.z * 0.8
    nose = oriented(P + "Nose", V((0.034, 0.02, 0.022)), p, n, 0.008, NOSE, shape=tri)
    # mouth: a short line down from the nose, then a soft curve each way
    yb = 12.95 + HO.y + 0.12
    def on0(x, y, out=0.004):
        q, nn = hit_front(x, y)
        return q + nn * out
    m1 = tube(P + "m1", [on0(0, yb), on0(0, yb - 0.22)], 0.0032, None, res=2)
    m2 = tube(P + "m2", [on0(0, yb - 0.22), on0(-0.18, yb - 0.36), on0(-0.38, yb - 0.3)], 0.0032, [1, 0.9, 0.6], res=2)
    m3 = tube(P + "m3", [on0(0, yb - 0.22), on0(0.18, yb - 0.36), on0(0.38, yb - 0.3)], 0.0032, [1, 0.9, 0.6], res=2)
    for o in (m1, m2, m3):
        set_mat(o, INK)
    join(P + "Mouth", [m1, m2, m3])
    # whiskers: three each side from the whisker pads, long and fine, curving slightly down
    for side, sx in (("L", 1), ("R", -1)):
        ws = []
        for k, (dy, ang) in enumerate(((0.12, 0.16), (0.0, 0.0), (-0.12, -0.14))):
            a = on0(sx * 0.62, 12.8 + HO.y + dy, 0.0)
            L = 0.36
            b = a + V((sx * L * 0.5, 0.05, math.sin(ang) * L * 0.5))
            c = a + V((sx * L, 0.12, math.sin(ang) * L * 1.1 - 0.02))
            w = tube(P + "w%d%s" % (k, side), [a, b, c], 0.0022, [1, 0.75, 0.35], res=1)
            set_mat(w, WHISK)
            ws.append(w)
        join(P + "Whiskers" + side, ws)
    for n_ in ("IrisL", "IrisR", "PupilL", "PupilR", "GlintL", "GlintR", "LinerL", "LinerR", "EyeClosedL", "EyeClosedR",
               "Nose", "Mouth", "WhiskersL", "WhiskersR"):
        o = bpy.data.objects[P + n_]
        o["mk2face"] = True
        for p_ in o.data.polygons:
            p_.use_smooth = True
    bpy.data.objects[P + "EyeClosedL"].hide_render = True
    bpy.data.objects[P + "EyeClosedR"].hide_render = True
    fur = bpy.data.materials["MK2Fur"]
    fur.diffuse_color = lin((48, 44, 190))


build()
bpy.ops.wm.save_mainfile()
print("RENDERED", render("face", color='MATERIAL', hide=("MK2_EyeClosedL", "MK2_EyeClosedR"), views={
    "front": ((0, 13.8, -24), (0, 13.4, -8.5)),
    "face34": ((6, 14.2, -20), (0, 13.4, -8.5)),
    "full34": ((24, 16, -36), (0, 9, 1)),
}))
