# python restfile.py : packs every out/rest_<Id>.txt into out/rests.rbxm (a folder of StringValues for ServerStorage.FelineRest).
# Roblox takes only the binary format, so this writes it by hand (uncompressed chunks).
from struct import pack
ids = open("ids.txt").read().split(); n = len(ids)
s = lambda t: pack("<I", len(t.encode())) + t.encode()
def refs(a):
    prev = 0; w = []
    for x in a: d = x - prev; prev = x; w.append(pack(">I", ((d << 1) ^ (d >> 31)) & 0xffffffff))
    return b"".join(bytes(q[i] for q in w) for i in range(4))
chunk = lambda name, d: name + pack("<III", 0, len(d), 0) + d
o = b"<roblox!\x89\xff\r\n\x1a\n" + pack("<HII", 0, 2, n + 1) + b"\0" * 8
o += chunk(b"INST", pack("<I", 0) + s("Folder") + b"\0" + pack("<I", 1) + refs([0])) + chunk(b"INST", pack("<I", 1) + s("StringValue") + b"\0" + pack("<I", n) + refs(range(1, n + 1)))
o += chunk(b"PROP", pack("<I", 0) + s("Name") + b"\x01" + s("ToonRest")) + chunk(b"PROP", pack("<I", 1) + s("Name") + b"\x01" + b"".join(map(s, ids)))
o += chunk(b"PROP", pack("<I", 1) + s("Value") + b"\x01" + b"".join(s(open("out/rest_%s.txt" % c).read().strip()) for c in ids))
o += chunk(b"PRNT", b"\0" + pack("<I", n + 1) + refs(range(n + 1)) + refs([-1] + [0] * n)) + chunk(b"END\0", b"</roblox>")
open("out/rests.rbxm", "wb").write(o); print(n, len(o))
