# python gempack.py <pack> <Variant> <Id>... : these cats' coats as one GLB of tiny triangles (a coat each), for one upload -> out/gem/<pack>.glb
import sys, os, json, struct, numpy as np
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "gem"); pack, kind, *use = sys.argv[1:]
buf = bytearray(); bv = []; ac = []; me = []; mt = []; tx = []; im = []; nd = []
def view(b):
    while len(buf) % 4: buf.append(0)
    bv.append({"buffer": 0, "byteOffset": len(buf), "byteLength": len(b)}); buf.extend(b); return len(bv) - 1
N = view(np.tile(np.array([0, 0, 1], np.float32), 3).tobytes()); U = view(np.array([0, 0, 1, 0, 0, 1], np.float32).tobytes()); I = view(np.array([0, 1, 2], np.uint16).tobytes())
ac += [{"bufferView": N, "componentType": 5126, "count": 3, "type": "VEC3"}, {"bufferView": U, "componentType": 5126, "count": 3, "type": "VEC2"}, {"bufferView": I, "componentType": 5123, "count": 3, "type": "SCALAR"}]
for k, c in enumerate(use):
    P = (np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0]], np.float32) + (k % 9 * 1.5, k // 9 * 1.5, 0)).astype(np.float32); ac.append({"bufferView": view(P.tobytes()), "componentType": 5126, "count": 3, "type": "VEC3", "min": P.min(0).tolist(), "max": P.max(0).tolist()})
    f = c + "_" + kind; im.append({"bufferView": view(open(os.path.join(G, f + ".png"), "rb").read()), "mimeType": "image/png", "name": f}); tx.append({"source": k}); mt.append({"name": f, "alphaMode": "BLEND" if kind == "Rainbow" else "OPAQUE", "pbrMetallicRoughness": {"baseColorTexture": {"index": k}, "metallicFactor": 0, "roughnessFactor": .9}})
    me.append({"name": f, "primitives": [{"attributes": {"POSITION": len(ac) - 1, "NORMAL": 0, "TEXCOORD_0": 1}, "indices": 2, "material": k}]}); nd.append({"name": f, "mesh": k})
while len(buf) % 4: buf.append(0)
j = json.dumps({"asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": list(range(len(nd)))}], "nodes": nd, "meshes": me, "materials": mt, "textures": tx, "images": im, "accessors": ac, "bufferViews": bv, "buffers": [{"byteLength": len(buf)}]}).encode(); j += b" " * (-len(j) % 4)
open(os.path.join(G, pack + ".glb"), "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(buf)) + struct.pack("<II", len(j), 0x4E4F534A) + j + struct.pack("<II", len(buf), 0x004E4942) + bytes(buf)); print(pack, len(use), len(buf) // 1024, "KB")
