# The richer Jungle, Volcano and Cloud Mama (owner request 2026-12-23). Same bodies, faces and poses as in variety.py: only coat and accessories.
# Owner: more elaborate, like the other Mother Cats; Cloud Mama has a rainbow in EverprismCat's colours and no halo. Accessories: acc4.py.
import cats
from acc4 import PRISM
C = cats.CATS; AX = (.02, .10, .085)
def layers(id, coat, acc, **kw): C[id].update(coat=coat, acc=acc, **kw)
layers("Mother_Jungle", [("grad", "4f9a50", dict(lo=.60, hi=.0, op=.75)), ("back", "a8842c", {}), ("rosfill", "7a9a3a", dict(op=.9)), ("rosettes", "1a452c", dict(n=130, r=.80, ring=.22)), ("spots", "1a452c", dict(n=230, r=.27, seed=11)), ("belly", "f8efc4", {}), ("dorsal", "1f4f34", dict(w=.26)),
    ("facelines", "1f4f34", dict(w=1.2)), ("muzzle", "fdf6da", {}), ("eyerim", "f4e8b0", {}), ("rings", "1f4f34", dict(n=6, w=.36)), ("socks", "2a6a40", dict(y=1.5)), ("earback", "1f4f34", dict(frm=.35)), ("cheekspot", "f8efc4", {})],
    [("junglecrown", {}), ("garland", {}), ("vine", dict(col="3f6f30", leaf="6fc058", flowers=("ff5fa2", "ffd23f", "ff8a4a"), n=9, r=.17)), ("anklets", dict(col="f2c14e", gem="1fd070")), ("tailruff", dict(kind="feather", col=("e8453a", "ffc83a", "2f8ae0", "3fbf6a"), col2=("ff9a7a", "fff0a0", "9fd8ff", "c8f59a"), n=5, L=2.1, W=.62, frm=.62))])
layers("Mother_Volcanic", [("back", "2a2028", {}), ("grad", "2a2028", dict(lo=.55, hi=0, op=.8)), ("tabby", "ff6a1c", dict(n=7, w=.30)), ("veins", "ffb03a", dict(f=.42, w=.030)), ("belly", "7a5a58", {}), ("facelines", "ff7a1c", dict(w=1.3)), ("muzzle", "a08a88", {}), ("eyerim", "ff9a3a", dict(op=.75)),
    ("tail", "2e242c", {}), ("rings", "ff6a1c", dict(n=6, w=.24)), ("tailtip", "b8341a", dict(at=.42)), ("tailtip", "ff7a1c", dict(at=.58)), ("tailtip", "ffc83a", dict(at=.80)), ("socks", "ff7a1c", dict(y=1.7)), ("paws", "1e181e", {}), ("earback", "ff7a1c", dict(frm=.55)), ("brow", "ffc04a", dict(kind="flame", size=.55))],
    [("lavahorns", {}), ("lavacollar", {}), ("basalt", {}), ("tailruff", dict(kind="flame", col=("e8401a", "ff7a1c"), col2=("ffb02a", "ffe88a"), n=5, L=1.7, W=.44, frm=.50, glow=2)), ("anklets", dict(col="3a3038", mat="Acc", gem="ff8a1c", h=.55, y=1.75))])
layers("Mother_Sky", [("back", list(PRISM), dict(axis=AX, op=.66, at=.52, soft=.45)), ("belly", "ffffff", {}), ("tail", list(PRISM), dict(axis=(.0, .13, .13), op=.70)), ("socks", list(PRISM), dict(axis=(.10, .22, .06), y=1.9, op=.62)), ("muzzle", "ffffff", {}), ("eartip", "c0b0ff", dict(op=.8))],
    [("prismwings", dict(z=1.35)), ("cloudruff", {}), ("cloudtiara", {}), ("anklets", dict(col="f2c14e", gem="a8d0ff"))])
