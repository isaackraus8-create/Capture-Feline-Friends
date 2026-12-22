
import bpy, bmesh, math
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

S = 0.1  # 1 Blender unit = 10 studs; Roblox (x, y, z) -> Blender (x, z, y), cat faces -Y

def R(x, y, z):  # Roblox studs -> Blender
    return Vector((x * S, z * S, y * S))

def coll():
    c = bpy.data.collections.get("CloverKitten")
    if not c:
        c = bpy.data.collections.new("CloverKitten")
        bpy.context.scene.collection.children.link(c)
    return c

def remove(name):
    o = bpy.data.objects.get(name)
    if o:
        bpy.data.objects.remove(o, do_unlink=True)

def lin(c):  # sRGB 0-255 -> linear
    def f(v):
        v = v / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (f(c[0]), f(c[1]), f(c[2]), 1.0)

def blob(name, elems, resolution=0.02, threshold=0.6, remesh=0.012, smooth=6):
    """elems: list of (centre Vector, size Vector (full diameters, Blender units), stiffness).
    Metaball ellipsoids blend into one smooth surface, then become a clean mesh."""
    remove(name)
    mb = bpy.data.metaballs.new(name + "_mb")
    mb.resolution = resolution
    mb.render_resolution = resolution
    mb.threshold = threshold
    for c, size, stiff in elems:
        e = mb.elements.new(type='ELLIPSOID')
        e.co = c
        # measured: a single element with stiffness 2 is 1.15 x radius x size across each axis
        r = min(size) / 1.15
        e.radius = r
        e.size_x, e.size_y, e.size_z = size.x / (1.15 * r), size.y / (1.15 * r), size.z / (1.15 * r)
        e.stiffness = stiff
    ob = bpy.data.objects.new(name + "_mbobj", mb)
    coll().objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(ev)
    bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.metaballs.remove(mb)
    out = bpy.data.objects.new(name, me)
    coll().objects.link(out)
    if remesh:
        m = out.modifiers.new("Remesh", 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = remesh
        s = out.modifiers.new("Smooth", 'CORRECTIVE_SMOOTH'); s.iterations = smooth; s.use_only_smooth = True
        apply_mods(out)
    for p in out.data.polygons:
        p.use_smooth = True
    return out

def apply_mods(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(ev)
    old = ob.data
    ob.modifiers.clear()
    ob.data = me
    bpy.data.meshes.remove(old)

def union(name, objs, voxel=0.012, smooth=4):
    """Fuse several meshes into one closed smooth mesh (voxel remesh of the joined meshes)."""
    for o in objs[1:]:
        pass
    bm = bmesh.new()
    for o in objs:
        tmp = o.data.copy()
        tmp.transform(o.matrix_world)
        bm.from_mesh(tmp)
        bpy.data.meshes.remove(tmp)
    remove(name)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    out = bpy.data.objects.new(name, me)
    coll().objects.link(out)
    m = out.modifiers.new("Remesh", 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel
    s = out.modifiers.new("Smooth", 'CORRECTIVE_SMOOTH'); s.iterations = smooth; s.use_only_smooth = True
    apply_mods(out)
    for p in out.data.polygons:
        p.use_smooth = True
    for o in objs:
        bpy.data.objects.remove(o, do_unlink=True)
    return out

def paint(ob, fn, attr="Col"):
    """fn(world position Vector, normal Vector) -> RGBA linear. Writes a point colour attribute."""
    me = ob.data
    a = me.color_attributes.get(attr) or me.color_attributes.new(attr, 'FLOAT_COLOR', 'POINT')
    mw = ob.matrix_world
    nm = mw.to_3x3()
    for v in me.vertices:
        a.data[v.index].color = fn(mw @ v.co, (nm @ v.normal).normalized())
    me.color_attributes.active_color = a
    me.color_attributes.render_color_index = me.color_attributes.find(attr)

def fur_material(name="CatFur"):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    nt = m.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    ca = nt.nodes.new("ShaderNodeVertexColor"); ca.layer_name = "Col"
    nt.links.new(ca.outputs[0], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.62
    for key in ("Sheen Weight",):
        if key in bsdf.inputs: bsdf.inputs[key].default_value = 0.35
    return m

def flat_material(name, rgb, rough=0.5, emit=0.0, coat=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    nt = m.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = lin(rgb)
    bsdf.inputs["Roughness"].default_value = rough
    if emit > 0:
        bsdf.inputs["Emission Color"].default_value = lin(rgb)
        bsdf.inputs["Emission Strength"].default_value = emit
    if coat > 0 and "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
    return m

def set_mat(ob, mat):
    ob.data.materials.clear(); ob.data.materials.append(mat)

def raycast_front(objs, x, z, from_y=-5):
    """Hit point on the front (-Y side) of these meshes at Blender x, z."""
    best = None
    for o in objs:
        mw = o.matrix_world; inv = mw.inverted()
        bvh = BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get())
        orig = inv @ Vector((x, from_y, z)); d = (inv.to_3x3() @ Vector((0, 1, 0))).normalized()
        hit, n, i, dist = bvh.ray_cast(orig, d)
        if hit is not None:
            w = mw @ hit
            if best is None or w.y < best[0].y:
                best = (w, (mw.to_3x3() @ n).normalized())
    return best
