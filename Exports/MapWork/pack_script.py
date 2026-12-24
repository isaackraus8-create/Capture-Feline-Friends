# python pack_script.py Name ... : packs scripts/<Name>.luau into out/scripts.rbxm (a Folder of StringValues), so long scripts can be uploaded
# (asset "CFF script pack") and copied into Studio in one piece. Roblox takes only the binary format (same writer as ToonCats/restfile.py).
import sys, os
from struct import pack
H = os.path.dirname(os.path.abspath(__file__)); ids = sys.argv[1:]; n = len(ids)
s = lambda t: pack("<I", len(t.encode())) + t.encode()
def refs(a):
    prev = 0; w = []
    for x in a: d = x - prev; prev = x; w.append(pack(">I", ((d << 1) ^ (d >> 31)) & 0xffffffff))
    return b"".join(bytes(q[i] for q in w) for i in range(4))
chunk = lambda name, d: name + pack("<III", 0, len(d), 0) + d
o = b"<roblox!\x89\xff\r\n\x1a\n" + pack("<HII", 0, 2, n + 1) + b"\0" * 8
o += chunk(b"INST", pack("<I", 0) + s("Folder") + b"\0" + pack("<I", 1) + refs([0])) + chunk(b"INST", pack("<I", 1) + s("StringValue") + b"\0" + pack("<I", n) + refs(range(1, n + 1)))
o += chunk(b"PROP", pack("<I", 0) + s("Name") + b"\x01" + s("Scripts")) + chunk(b"PROP", pack("<I", 1) + s("Name") + b"\x01" + b"".join(map(s, ids)))
o += chunk(b"PROP", pack("<I", 1) + s("Value") + b"\x01" + b"".join(s(open(f"{H}/scripts/{c}.luau", encoding="utf8", newline="").read().replace("\r\n", "\n")) for c in ids))
o += chunk(b"PRNT", b"\0" + pack("<I", n + 1) + refs(range(n + 1)) + refs([-1] + [0] * n)) + chunk(b"END\0", b"</roblox>")
open(f"{H}/out/scripts.rbxm", "wb").write(o); print(n, len(o))
