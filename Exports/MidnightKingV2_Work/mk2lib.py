# Midnight King v2: shared helpers. Run inside Blender after catkit.py (bpy.data.texts) is exec'd.
import bpy, bmesh, math, os
from mathutils import Vector, Matrix, Euler, Quaternion
from mathutils.bvhtree import BVHTree

exec(bpy.data.texts["catkit.py"].as_string())   # R(), S, blob(), union(), paint(), apply_mods(), materials

V = Vector
COL = "MidnightKingV2"
P = "MK2_"
HERE = os.path.dirname(bpy.data.filepath)
RENDERS = os.path.join(HERE, "renders")


def coll():  # (catkit's blob/union link into coll(): point them at our collection)
    c = bpy.data.collections.get(COL)
    if not c:
        c = bpy.data.collections.new(COL)
        bpy.context.scene.collection.children.link(c)
    return c


def link(o):
    for c in o.users_collection:
        c.objects.unlink(o)
    coll().objects.link(o)
    return o


def E(cx, cy, cz, sx, sy, sz, st=2.0):
    """Metaball ellipsoid in studs: centre (x, up, back) and full sizes (width, height, length)."""
    return (R(cx, cy, cz), V((sx * S, sz * S, sy * S)), st)


def seg(a, b, da, db, n=None, st=2.0):
    """A tapered limb from stud point a to b: a chain of spheres, diameter da -> db."""
    a, b = V(a), V(b)
    L = (b - a).length
    if n is None:
        n = max(2, int(L / (min(da, db) * 0.35)) + 1)
    out = []
    for i in range(n):
        t = i / (n - 1)
        p = a.lerp(b, t)
        d = da + (db - da) * t
        out.append(E(p.x, p.y, p.z, d, d, d, st))
    return out


def mesh_obj(name, bm):
    remove(name)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    coll().objects.link(o)
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def cone(name, base, axis, r, h, flat=1.0, forward=V((0, -1, 0)), segs=32):
    """A cone in Blender units: base centre, axis (tip direction), radius, height; flat squashes it along `forward`."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r, radius2=r * 0.04, depth=h)
    for v in bm.verts:
        v.co.z += h / 2
    z = V(axis).normalized()
    y = V(forward)
    x = y.cross(z).normalized()
    y = z.cross(x).normalized()
    rot = Matrix((x, y, z)).transposed().to_4x4()
    bm.transform(Matrix.Translation(base) @ rot @ Matrix.Diagonal((1, flat, 1, 1)))
    return mesh_obj(name, bm)


def boolean(o, cutter, op='DIFFERENCE'):
    m = o.modifiers.new("Bool", 'BOOLEAN')
    m.operation = op
    m.object = cutter
    m.solver = 'EXACT'
    apply_mods(o)
    bpy.data.objects.remove(cutter, do_unlink=True)
    return o


def tube(name, pts, r, taper=None, res=4):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    sp = cu.splines.new('BEZIER')
    sp.bezier_points.add(len(pts) - 1)
    for i, (bp, p) in enumerate(zip(sp.bezier_points, pts)):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = 'AUTO'
        bp.radius = taper[i] if taper else 1.0
    cu.bevel_depth = r
    cu.bevel_resolution = res
    cu.use_fill_caps = True
    tmp = bpy.data.objects.new(name + "_tmp", cu)
    coll().objects.link(tmp)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp, do_unlink=True)
    bpy.data.curves.remove(cu)
    remove(name)
    o = bpy.data.objects.new(name, me)
    coll().objects.link(o)
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def ray_hit(objs, origin, direction):
    best = None
    for o in objs:
        mw = o.matrix_world
        inv = mw.inverted()
        bvh = BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get())
        d = (inv.to_3x3() @ direction).normalized()
        hit, n, i, dist = bvh.ray_cast(inv @ origin, d)
        if hit is not None:
            w = mw @ hit
            dd = (w - origin).length
            if best is None or dd < best[2]:
                best = (w, (mw.to_3x3() @ n).normalized(), dd)
    return best


def only_ours_render():
    for o in bpy.data.objects:
        o.hide_render = not (COL in [c.name for c in o.users_collection])


def render(tag, views=None, res=760, color='VERTEX', hide=()):
    """Workbench renders from a few angles into renders/<tag>_<view>.png. views: name -> (cam stud pos, look-at stud pos)."""
    sc = bpy.context.scene
    only_ours_render()
    for n in hide:
        o = bpy.data.objects.get(n)
        if o:
            o.hide_render = True
    sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading
    sh.light = 'STUDIO'
    sh.color_type = color
    sh.show_shadows = True
    sh.show_cavity = True
    sh.cavity_type = 'BOTH'
    sh.show_specular_highlight = True
    sc.render.resolution_x = res
    sc.render.resolution_y = res
    sc.render.film_transparent = False
    sc.world.color = (0.55, 0.65, 0.85)
    cam = bpy.data.objects.get("MK2_Cam")
    if not cam:
        cam = bpy.data.objects.new("MK2_Cam", bpy.data.cameras.new("MK2_Cam"))
        coll().objects.link(cam)
    cam.hide_render = True
    sc.camera = cam
    cam.data.lens = 60
    views = views or {
        "front34": ((24, 16, -36), (0, 9, 1)),
        "side": ((50, 9.5, 1.5), (0, 9, 1.5)),
        "back34": ((-26, 19, 34), (0, 9, 1)),
        "face": ((4, 14.2, -21), (0, 13.6, -8.5)),
    }
    out = []
    for name, (cp, lp) in views.items():
        cam.location = R(*cp)
        d = R(*lp) - R(*cp)
        cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        path = os.path.join(RENDERS, "%s_%s.png" % (tag, name))
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        out.append(path)
    return out
