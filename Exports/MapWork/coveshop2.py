# Purrfect Cove's shop as the game uses it: zone_c's CoveShop with the door in the middle and a counter on each side (rods left, fish right).
# The texts, the wares and the deck are the old parts in Studio. Run: blender -b -t 3 -P coveshop2.py -- [--sheet]
import sys, os, re; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_)
import zone_c as Q; from zone_c import *
s = open(os.path.join(H_, "zone_c.py"), encoding="utf-8").read(); s = s[s.index("def coveshop():"):s.index("def lighthouse():")]
def cut(a, b): global s; i = s.index(a); j = s.index(b, i); s = s[:i] + s[j:]
s = s.replace("def coveshop():", "def coveshop2():").replace('Model("CoveShop", 72)', 'Model("CoveHouse", 72)').replace("boards([-W, ox0], 0, H, nb); boards([ox1, W], 0, H, nb); boards([ox0, (ox0 + ox1) / 2, ox1], 0, 3.4, 2); boards([ox0, (ox0 + ox1) / 2, ox1], 8.7, H, 1)", "boards([-W, -4, 4, W], 0, H, nb)")
cut("    # the counter: a warm", "    # the door on the right"); s = s.replace("dx = 7.6;", "dx = 0;"); cut("    m.tube([(-1.9, y - .1, sz)", "    # windows: sides"); s = s.replace('m.pop("two", None)', "")
s = s.replace("    # windows: sides", """    board(m, -4.9, 4.9, sz - 1.2, sz + 1.2, sy - .52, .3)
    G = awning.__globals__; old = G["PK"]
    for e, K, AW in ((-1, K3("blue"), dict(col="blue", hi="blue_hi", lo="blue_lo")), (1, K3("pink"), old)):
        x = e * 7.0; window(m, x, -D - .08, 4.0, 4.6, 4.6, d=.6, t=.5, frame="cream", sill="pink"); G["PK"] = AW; awning(m, x, -D - .2, 11.0, 8.6, out=3.3, h=2.2, n=5); G["PK"] = old
        m.box((7.4, 2.3, 3.0), (x, -D - 1.35, .1), bevel=.18, **K); m.box((8.0, 2.8, .4), (x, -D - 1.4, 2.72), bevel=.12, **WOOD); m.box((7.6, 2.5, .5), (x, -D - 1.4, 0), bevel=.14, **CREAM)
        for q in (-1, 1): m.box((.5, 2.5, 3.0), (x + q * 3.6, -D - 1.38, .1), bevel=.12, **CREAM)
    # windows: sides""", 1)
exec(compile(s, "coveshop2", "exec")); main("coveshop2", dict(CoveHouse=coveshop2), cols=2, px=900, views=((0, 8), (-35, 18)))
