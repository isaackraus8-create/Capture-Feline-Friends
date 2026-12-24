# The seven fishing rods with a small skeleton, so they can flex when you cast (2026-12-22). Shapes come from gear.py.
# Bones Flex1..Flex4 along the blank (hinges at HINGE), everything below the first hinge stays stiff on Base. -> out/rods.glb
import bpy, sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gear
HINGE = [1.9, 3.1, 4.3, 5.5]; END = 6.7; NAMES = ["Base", "Flex1", "Flex2", "Flex3", "Flex4"]
bpy.ops.wm.read_factory_settings(use_empty=True); every = []
for i in range(1, 8):
    for o in gear.MAKERS["Rod%d" % i]().objects():
        arm = bpy.data.armatures.new(o.name + "_Rig"); ao = bpy.data.objects.new(o.name + "_Rig", arm); bpy.context.scene.collection.objects.link(ao)
        bpy.context.view_layer.objects.active = ao; bpy.ops.object.mode_set(mode="EDIT"); prev = None; ys = [0] + HINGE + [END]
        for k, n in enumerate(NAMES):
            b = arm.edit_bones.new(n); b.head = (0, ys[k], 0); b.tail = (0, ys[k + 1], 0); b.roll = 0; b.parent = prev; prev = b
        bpy.ops.object.mode_set(mode="OBJECT")
        for n in NAMES: o.vertex_groups.new(name=n)
        off = o.matrix_world.copy()
        for v in o.data.vertices:
            y = (off @ v.co).y; k = sum(y > h for h in HINGE); w = {k: 1.0}
            for j, h in enumerate(HINGE):      # blend across each hinge
                t = (y - h) / .9 + .5
                if 0 < t < 1: t = t * t * (3 - 2 * t); w = {j: 1 - t, j + 1: t}
            for q, x in w.items(): o.vertex_groups[NAMES[q]].add([v.index], x, "REPLACE")
        o.parent = ao; o.modifiers.new("Armature", "ARMATURE").object = ao; every += [o, ao]; print("ROD", o.name, len(o.data.polygons), tuple(round(x, 3) for x in o.location))
bpy.ops.object.select_all(action="DESELECT")
for o in every: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(HERE, "out", "rods.glb"), export_format="GLB", use_selection=True, export_skins=True, export_animations=False, export_yup=True, export_vertex_color="ACTIVE", export_active_vertex_color_when_no_material=True, export_normals=True, export_materials="NONE")
