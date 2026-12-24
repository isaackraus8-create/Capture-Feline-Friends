"""pilots.py: the cats of the Galaxy's flying saucers (owner request 2026-12-23: real looking cats). They are the game's own Little Martian Cat,
seated and waving, baked into plain textured meshes without bones, so the saucers can carry them like any other part.
Writes out/pilots.glb/.json (parts GalaxyPilotSit__Fur ...).   blender -b -P pilots.py"""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Promo")); HERE = os.path.dirname(os.path.abspath(__file__))
import bpy, stage as S
from mathutils import Matrix
S.reset()
def plain(kind, tint=None, attr="Color", emit=0, rough=.8, tex=None, *a, **k):
    m = bpy.data.materials.new(kind); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = .8
    if tex: t = nt.nodes.new("ShaderNodeTexImage"); t.image = tex
    else: t = nt.nodes.new("ShaderNodeVertexColor"); t.layer_name = attr
    nt.links.new(t.outputs[0], b.inputs["Base Color"]); return m
S.mat = plain; CAT = "MoonstonePanther"
SIT = S.rest(CAT, "Sit"); WAVE = dict(SIT)
WAVE.update({"UpperArmR": (1.2, 0, -.8), "ForearmR": (.2, 0, 0)})
out, info = [], {}
for name, pose, h, turn in (("GalaxyPilotSit", SIT, 3.85, None), ("GalaxyPilotWave", WAVE, 5.2, (.02, 0, .12))):
    hold = S.cat(CAT, (0, 0, 0), 0, h, pose, "open" if name.endswith("Sit") else "happy", None, turn); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); parts = {}
    for o in [o for o in bpy.data.objects if o.type == "MESH" and o not in out]:
        e = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(e, preserve_all_data_layers=True, depsgraph=dg); me.transform(e.matrix_world); n = o.name.split(".")[0].split("_")[0]; q = bpy.data.objects.new(name + "__" + n, me); bpy.context.scene.collection.objects.link(q); parts[n] = q
    for o in [o for o in bpy.data.objects if o not in out and o not in parts.values()]: bpy.data.objects.remove(o)
    lo, hi = [min(v.co[i] for q in parts.values() for v in q.data.vertices) for i in range(3)], [max(v.co[i] for q in parts.values() for v in q.data.vertices) for i in range(3)]
    for n, q in parts.items():
        a, b = ([f(v.co[i] for v in q.data.vertices) for i in range(3)] for f in (min, max)); info[q.name] = dict(min=a, max=b, tris=sum(len(p.vertices) - 2 for p in q.data.polygons))
    print("PILOT", name, [round(x, 2) for x in lo], [round(x, 2) for x in hi], {n: info[q.name]["tris"] for n, q in parts.items()}); out += list(parts.values())
json.dump(info, open(HERE + "/out/pilots.json", "w"), indent=1); bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in out]
bpy.ops.export_scene.gltf(filepath=HERE + "/out/pilots.glb", use_selection=True, export_apply=False, export_animations=False, export_skins=False, export_vertex_color="ACTIVE", export_image_format="AUTO")
