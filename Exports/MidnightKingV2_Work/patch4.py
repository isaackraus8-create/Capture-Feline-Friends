import sys
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
a = s.index('        AX, AZ, SINK = ')
b = s.index('        # upper liner:')
s = s[:a] + '''        AX, AZ = 0.068, 0.04
        yv = V((0, 1, 0))
        xv = up.cross(yv).normalized()
        zv = xv.cross(yv).normalized()
        if zv.z < 0:
            zv = -zv
        c0 = p
        head = bpy.data.objects[P + "Head"]
        FW = V((0, -1, 0))
        def lay(q, off=0.003):
            h = ray_hit([head], q + FW * 0.4, -FW)
            return (h[0] + FW * off) if h else q
        def decal(name, shape, off, m, rings=7, segs=40):
            remove(name)
            bm = bmesh.new()
            ctr = bm.verts.new(lay(shape(0, 0), off))
            rows = []
            for r in range(1, rings + 1):
                rr = r / rings
                rows.append([bm.verts.new(lay(shape(rr, k / segs * math.tau), off)) for k in range(segs)])
            for k in range(segs):
                bm.faces.new((ctr, rows[0][k], rows[0][(k + 1) % segs]))
            for i in range(rings - 1):
                for k in range(segs):
                    j = (k + 1) % segs
                    bm.faces.new((rows[i][k], rows[i][j], rows[i + 1][j], rows[i + 1][k]))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            bm.normal_update()
            if sum((f_.normal.dot(FW) for f_ in bm.faces)) < 0:
                bmesh.ops.reverse_faces(bm, faces=bm.faces)
            o = mesh_obj(name, bm); set_mat(o, m)
            return o
        def almond_pt(r, a):
            c, s_ = math.cos(a), math.sin(a)
            return c0 + xv * (AX * r * c) + zv * (AZ * r * s_ * (1 - abs(c) ** 2.2) ** 0.55)
        def slit_pt(r, a):
            c, s_ = math.cos(a), math.sin(a)
            return c0 + V((0, 0, 1)) * (0.036 * r * s_) + V((1, 0, 0)) * (0.0095 * r * c * (1 - abs(s_) ** 1.6) ** 0.7)
        gc = c0 + V((-sx * 0.02, 0, 0.012))
        def glint_pt(r, a):
            return gc + V((0.01 * r * math.cos(a), 0, 0.009 * r * math.sin(a)))
        iris = decal(P + "Iris" + side, almond_pt, 0.004, IRIS)
        made.append(iris)
        made.append(decal(P + "Pupil" + side, slit_pt, 0.0055, PUPIL, 4))
        made.append(decal(P + "Glint" + side, glint_pt, 0.007, GLINT, 2, 16))
        def rim(t, sgn):
            h = (1 - min(1.0, abs(t)) ** 2.2) ** 0.55
            return c0 + xv * (AX * t) + zv * (AZ * h * sgn)
        lay0 = lay
        lay = lambda q: lay0(q, 0.0085)
        outer = 1.0 if (xv.x * sx) < 0 else -1.0
''' + s[b:]
s = s.replace("        outer = 1.0 if (xv.x * sx) > 0 else -1.0\n", "", 1)
open(f, "w", encoding="utf-8").write(s)
print("ok")
