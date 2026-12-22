import sys
p, f = sys.argv[1], sys.argv[2]
s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b)
# cheek fluff sweeping down and back along the jaw (not sideways gills)
rep("""        for j, (y, dy, L) in enumerate(((13.4, 0.1, 0.8), (13.0, -0.25, 1.05), (12.6, -0.55, 1.0), (12.25, -0.8, 0.8))):
            a0 = np.array((1.75 * sx, y, -8.45))
            d = np.array((1.0 * sx, dy, 0.35)); d /= np.linalg.norm(d)
            sc.add(Cone(tuple(a0), tuple(a0 + d * L), 0.55, 0.16), 0.5)""",
"""        for j, (y, L) in enumerate(((13.15, 0.8), (12.7, 1.0), (12.25, 0.85))):
            a0 = np.array((1.7 * sx, y, -8.3))
            d = np.array((0.55 * sx, -1.0, 0.45)); d /= np.linalg.norm(d)
            sc.add(Cone(tuple(a0), tuple(a0 + d * L), 0.6, 0.22), 0.6)""")
# a smooth fluffy tail tip
rep("sc.add(Ell(TIP, (2.3, 2.3, 2.3)), 0.6)", "sc.add(Ell(TIP, (2.45, 2.45, 2.45)), 0.6)")
rep("L = rnd.uniform(0.45, 0.7) * (1 + 0.4 * max(0.0, d @ away))", "L = rnd.uniform(0.25, 0.4) * (1 + 0.4 * max(0.0, d @ away))")
rep("sc.add(Cone(tuple(a0), tuple(a0 + d * L), 0.42, 0.26), 0.5)", "sc.add(Cone(tuple(a0), tuple(a0 + d * L), 0.5, 0.36), 0.6)")
open(p, "w", encoding="utf-8").write(s)

s = open(f, encoding="utf-8").read()
a = s.index('        AX, AZ, SINK = 0.07, 0.045, -0.012')
b = s.index('    for o in made[-1:]:')
s = s[:a] + '''        AX, AZ, SINK = 0.07, 0.042, -0.012
        iris = oriented(P + "Iris" + side, V((AX, 0.018, AZ)), p, n, SINK, IRIS, up=up, shape=almond)
        made.append(iris)
        made.append(oriented(P + "Pupil" + side, V((0.011, 0.018, 0.036)), p + n * 0.004, n, SINK, PUPIL, shape=slit))
        made.append(oriented(P + "Glint" + side, V((0.011, 0.004, 0.009)), p + n * 0.028 + V((-sx * 0.02, 0, 0.012)), n, 0.0, GLINT, 12))
        # the iris's own frame (as oriented() builds it)
        yv = -n
        xv = up.cross(yv).normalized()
        zv = xv.cross(yv).normalized()
        c0 = p - n * SINK
        head = bpy.data.objects[P + "Head"]
        def lay(q):
            h = ray_hit([head, iris], q + n * 0.3, -n)
            return (h[0] + n * 0.003) if h else q
        def rim(t, sgn):
            h = (1 - min(1.0, abs(t)) ** 2.2) ** 0.55
            return c0 + xv * (AX * t) + zv * (AZ * h * sgn)
        outer = 1.0 if (xv.x * sx) > 0 else -1.0
        # upper liner: a painted band lying on the face, its inner edge a little over the iris (a heavier lid),
        # widening toward the outer corner and ending in a flick that sweeps up and out
        inner, outer_e = [], []
        N = 16
        for k in range(N + 1):
            t = (-1 + 2 * k / N) * outer        # inner corner -> outer corner
            w = 0.010 + 0.010 * ((t * outer + 1) / 2) ** 1.5
            q = rim(t, 1) - zv * 0.006 * (1 - t * t)
            inner.append(lay(q)); outer_e.append(lay(q + zv * w + xv * (0.003 * t)))
        tipq = c0 + xv * (AX * 1.5 * outer) + zv * (AZ * 0.75)
        ribbon(P + "LinerTop" + side, inner, outer_e, lay(tipq), n, LINER)
        # lower liner: thinner, the outer two thirds only, meeting the upper one at the outer corner
        inner, outer_e = [], []
        for k in range(11):
            t = (-0.35 + 1.35 * k / 10) * outer
            w = 0.004 + 0.004 * ((t * outer + 0.35) / 1.35)
            q = rim(t, -1)
            inner.append(lay(q)); outer_e.append(lay(q - zv * w))
        ribbon(P + "LinerBot" + side, inner, outer_e, None, n, LINER)
        # closed eye (blink, sleep): a thick curve where the lids meet
        cl = [lay(c0 + xv * (AX * t) + zv * (-0.006 * (1 - t * t))) + n * 0.004 for t in (-1, -0.66, -0.33, 0, 0.33, 0.66, 1)]
        made.append(tube(P + "EyeClosed" + side, cl, 0.01, None, res=2))
''' + s[b:]
s = s.replace('''def join(name, objs):''', '''def slit(co):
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


def join(name, objs):''', 1)
s = s.replace('NOSE = mat("MK2_Nose", (120, 70, 110), 0.35)', 'NOSE = mat("MK2_Nose", (176, 96, 146), 0.35)')
open(f, "w", encoding="utf-8").write(s)
print("ok")
