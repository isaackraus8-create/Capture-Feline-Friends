import sys
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
a = s.index('        AX, AZ = 0.068, 0.04')
b = s.index('        made.append(tube(P + "EyeClosed" + side, cl, 0.01, None, res=2))')
b = s.index('\n', b) + 1
s = s[:a] + '''        # everything is drawn in the front view (u: away from the nose, v: up) and laid onto the face
        A, HT, HB, TL = 0.07, 0.032, 0.046, 0.22     # half width, top and bottom heights, upward tilt
        head = bpy.data.objects[P + "Head"]
        FW = V((0, -1, 0))
        cx0, cz0 = p.x, p.z
        def W(u, v):
            return V((cx0 + sx * u, p.y, cz0 + v))
        def lay(q, off):
            h = ray_hit([head], q + FW * 0.4, -FW)
            return (h[0] + FW * off) if h else q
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
        outer_e = [W(u, vtop(u) + 0.007 + 0.011 * ((u / A + 1) / 2) ** 1.6) for u in us]
        band(P + "LinerTop" + side, inner, outer_e, W(A * 1.38, TL * A * 1.38 + 0.03), 0.0085, LINER)
        # lower liner: a thin line on the outer part, meeting the top at the outer corner
        us = [-0.1 * A + 1.1 * A * k / 12 for k in range(13)]
        band(P + "LinerBot" + side, [W(u, vbot(u) + 0.002) for u in us],
             [W(u, vbot(u) - 0.0035 - 0.003 * (u / A + 0.1)) for u in us], None, 0.0085, LINER)
        # closed eye (blink, sleep): a curve where the lids meet
        cl = [lay(W(u, TL * u - 0.006 * (1 - (u / A) ** 2)), 0.012) for u in (-A, -A * 0.6, -A * 0.3, 0, A * 0.3, A * 0.6, A)]
        made.append(tube(P + "EyeClosed" + side, cl, 0.008, None, res=2))
''' + s[b:]
s = s.replace('IRIS = mat("MK2_Iris", (255, 214, 60), 0.15, emit=0.35)', 'IRIS = mat("MK2_Iris", (255, 226, 24), 0.15, emit=0.35)')
s = s.replace('NOSE = mat("MK2_Nose", (176, 96, 146), 0.35)', 'NOSE = mat("MK2_Nose", (150, 72, 168), 0.35)')
s = s.replace('fur.diffuse_color = lin((44, 52, 165))', 'fur.diffuse_color = lin((48, 44, 190))')
open(f, "w", encoding="utf-8").write(s)
print("ok")
