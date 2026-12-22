import bpy
for side in "LR":
    o = bpy.data.objects.get("MK2_LinerL" if side=="L" else "MK2_LinerR")
    ir = bpy.data.objects["MK2_Iris"+side]
    xs = [ (ir.matrix_world @ v.co) for v in ir.data.vertices]
    print(side, "iris x", round(min(v.x for v in xs)/0.1,2), round(max(v.x for v in xs)/0.1,2), "z", round(min(v.z for v in xs)/0.1,2), round(max(v.z for v in xs)/0.1,2))
    vs = [(o.matrix_world @ v.co) for v in o.data.vertices]
    # thickness of the liner in screen (x,z) in bands of x
    lo = min(v.x for v in vs); hi = max(v.x for v in vs)
    for k in range(6):
        a = lo + (hi-lo)*k/6; b = lo + (hi-lo)*(k+1)/6
        zz = [v.z for v in vs if a <= v.x < b and v.z > (sum(x.z for x in xs)/len(xs))]
        if zz: print("  x %.2f..%.2f top-liner z %.2f..%.2f (h %.2f studs)" % (a/0.1, b/0.1, min(zz)/0.1, max(zz)/0.1, (max(zz)-min(zz))/0.1))
