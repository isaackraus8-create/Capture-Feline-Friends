# python merge.py <out name> <Id>... : several finished cats in one GLB (one upload for many cats). Every node, mesh and skin gets the
# cat's id in front ("Id@Head"), so the import can be taken apart again in Studio.
import sys, json, struct
O = dict(asset=dict(version="2.0"), scene=0, scenes=[dict(nodes=[])]); KEYS = ("nodes", "meshes", "skins", "materials", "textures", "images", "samplers", "accessors", "bufferViews"); buf = bytearray()
for k in KEYS: O[k] = []
for n, c in enumerate(sys.argv[2:]):
    b = open("out/%s.glb" % c, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + L]); d = b[28 + L:]; at = {k: len(O[k]) for k in KEYS}; o0 = len(buf)
    for v in j["bufferViews"]: v["byteOffset"] = v.get("byteOffset", 0) + o0
    for a in j["accessors"]: a["bufferView"] += at["bufferViews"]
    for i in j.get("images", []): i["bufferView"] += at["bufferViews"]
    for t in j.get("textures", []):
        if "source" in t: t["source"] += at["images"]
        if "sampler" in t: t["sampler"] += at["samplers"]
    def fix(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "index" and isinstance(v, int): o[k] = v + at["textures"]
                else: fix(v)
    for m in j.get("materials", []): fix(m); m["name"] = c + "@" + m.get("name", "")
    for m in j["meshes"]:
        m["name"] = c + "@" + m.get("name", "")
        for p in m["primitives"]:
            p["attributes"] = {k: v + at["accessors"] for k, v in p["attributes"].items()}; p["indices"] += at["accessors"]
            if "material" in p: p["material"] += at["materials"]
    for s in j.get("skins", []):
        s["joints"] = [q + at["nodes"] for q in s["joints"]]; s["inverseBindMatrices"] += at["accessors"]
        if "skeleton" in s: s["skeleton"] += at["nodes"]
    bones = {x for s in j.get("skins", []) for x in s["joints"]}
    for i, q in enumerate(j["nodes"]):
        if i + at["nodes"] not in bones: q["name"] = c + "@" + q["name"]      # (the fur looks its bones up by name)
        if "children" in q: q["children"] = [x + at["nodes"] for x in q["children"]]
        if "mesh" in q: q["mesh"] += at["meshes"]
        if "skin" in q: q["skin"] += at["skins"]
    for k in KEYS: O[k] += j.get(k, [])
    O["scenes"][0]["nodes"] += [x + at["nodes"] for x in j["scenes"][j.get("scene", 0)]["nodes"]]; buf += d[:struct.unpack("<I", b[20 + L:24 + L])[0]]; buf += b"\0" * (-len(buf) % 4)
O["buffers"] = [dict(byteLength=len(buf))]; O = {k: v for k, v in O.items() if v != []}; J = json.dumps(O, separators=(",", ":")).encode(); J += b" " * (-len(J) % 4)
open("out/merge/%s.glb" % sys.argv[1], "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(J) + len(buf)) + struct.pack("<I4s", len(J), b"JSON") + J + struct.pack("<I4s", len(buf), b"BIN\0") + buf); print(sys.argv[1], len(sys.argv) - 2, len(buf) // 1024, "KB", len(O["nodes"]), "nodes")
