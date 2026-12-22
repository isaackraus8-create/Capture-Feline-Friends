import bpy
for o in bpy.data.collections["MidnightKingV2"].objects:
    if any(k in o.name for k in ("Eye","Iris","Pupil","Liner","Glint")) or o.name.startswith("MK2_m") or o.name.startswith("MK2_w"):
        print("OBJ", o.name, o.hide_render, len(o.data.vertices) if o.type=='MESH' else o.type)
