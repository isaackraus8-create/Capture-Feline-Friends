# blender -b -P tag.py -- <Id> ... : writes the numbers from out/<Id>.json into the mesh names of out/<Id>.glb, so they travel with
# the upload (CatImportKit.PrepareFeline reads them back): Eye_<contacts 1,2>, Trim_<contacts 3,4>, EyeClosed_<pose, tail tip, mouth, head size>
import json, struct, sys, os
H = os.path.dirname(os.path.abspath(__file__)); n = lambda v: ("n" if round(float(v) * 1000) < 0 else "") + str(abs(round(float(v) * 1000)))
for cid in sys.argv[sys.argv.index("--") + 1:]:
    p = os.path.join(H, "out", cid + ".glb"); b = open(p, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; g = json.loads(b[20:20 + L]); rest = b[20 + L:]; j = json.load(open(p[:-3] + "json"))
    c = ["_".join([e.split(":")[0]] + [n(x) for x in e.split(":")[1].split(",")]) for e in j["contacts"].split(";")]; m = j["mouth"]
    tag = {"Eye": "_".join(c[:2]), "Trim": "_".join(c[2:]), "EyeClosed": "_".join([n(x) for x in j["pose"].split(",")] + [n(j["tailtip"]), n(m[1]), n(m[2]), n(j["hs"])] + [n(x) for x in j["sleep"].split(",")])}; k = 0
    for o in g["nodes"] + g["meshes"]:
        q = o.get("name", "").split("_")[0].split(".")[0]
        if q in tag and ("mesh" in o or "primitives" in o): o["name"] = q + "_" + tag[q]; k += 1
    s = json.dumps(g, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4); open(p, "wb").write(b[:8] + struct.pack("<I", 20 + len(s) + len(rest)) + struct.pack("<I", len(s)) + b[16:20] + s + rest); print("TAG", cid, k, max(len(x) for x in tag.values()))
