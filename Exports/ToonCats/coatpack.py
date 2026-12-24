# blender -b -P coatpack.py -- <folder> <out name> <per pack> all|<Id>... : coats of one kind (out/<folder>/<Id>.npy, made by beach.py or toucan.py) into small GLBs of tiny triangles (one per cat, its coat as the texture), for one upload each
import bpy, sys, os, glob, json, struct, numpy as np
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); KIND, NAME, PER, *ids = sys.argv[sys.argv.index("--") + 1:]; PER = int(PER); ids = [os.path.basename(p)[:-4] for p in sorted(glob.glob(H + "/%s/*.npy" % KIND))] if ids == ["all"] else ids
bpy.context.scene.render.image_settings.file_format = "JPEG"
for part in range((len(ids) + PER - 1) // PER):
    use = ids[part * PER:(part + 1) * PER]; buf = bytearray(); bv = []; ac = []; me = []; mt = []; tx = []; im = []; nd = []
    def view(b):
        while len(buf) % 4: buf.append(0)
        bv.append({"buffer": 0, "byteOffset": len(buf), "byteLength": len(b)}); buf.extend(b); return len(bv) - 1
    N = view(np.tile(np.array([0, 0, 1], np.float32), 3).tobytes()); U = view(np.array([0, 0, 1, 0, 0, 1], np.float32).tobytes()); I = view(np.array([0, 1, 2], np.uint16).tobytes()); ac += [{"bufferView": N, "componentType": 5126, "count": 3, "type": "VEC3"}, {"bufferView": U, "componentType": 5126, "count": 3, "type": "VEC2"}, {"bufferView": I, "componentType": 5123, "count": 3, "type": "SCALAR"}]
    for k, c in enumerate(use):
        p = np.load(H + "/%s/%s.npy" % (KIND, c))[::-1].astype(np.float32) / 255; i = bpy.data.images.new(c, 512, 512); i.pixels.foreach_set(np.concatenate([p, np.ones((512, 512, 1), np.float32)], 2).ravel()); f = H + "/%s/%s.jpg" % (KIND, c); i.filepath_raw = f; i.file_format = "JPEG"; i.save(quality=93); bpy.data.images.remove(i)
        P = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0]], np.float32) + (k % 9 * 1.5, k // 9 * 1.5, 0); P = P.astype(np.float32); ac.append({"bufferView": view(P.tobytes()), "componentType": 5126, "count": 3, "type": "VEC3", "min": P.min(0).tolist(), "max": P.max(0).tolist()})
        im.append({"bufferView": view(open(f, "rb").read()), "mimeType": "image/jpeg", "name": c}); tx.append({"source": k}); mt.append({"name": c, "pbrMetallicRoughness": {"baseColorTexture": {"index": k}, "metallicFactor": 0, "roughnessFactor": .9}}); me.append({"name": c, "primitives": [{"attributes": {"POSITION": len(ac) - 1, "NORMAL": 0, "TEXCOORD_0": 1}, "indices": 2, "material": k}]}); nd.append({"name": c, "mesh": k})
    while len(buf) % 4: buf.append(0)
    j = json.dumps({"asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": list(range(len(nd)))}], "nodes": nd, "meshes": me, "materials": mt, "textures": tx, "images": im, "accessors": ac, "bufferViews": bv, "buffers": [{"byteLength": len(buf)}]}).encode(); j += b" " * (-len(j) % 4)
    open(H + "/%s_%d.glb" % (NAME, part + 1), "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(buf)) + struct.pack("<II", len(j), 0x4E4F534A) + j + struct.pack("<II", len(buf), 0x004E4942) + bytes(buf)); print("PACK", part + 1, len(use), len(buf) // 1024, "KB")
