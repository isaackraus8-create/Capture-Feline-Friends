# The valley walls of the other zones: the cliff modules of rocks.py in each zone's own stone and cover (Desert_CliffA, Snow_CliffA ...).
# Run: blender -b -t 2 -P rocks_themes.py -- Desert [--sheet]
import sys, os; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
TH = sys.argv[sys.argv.index("--") + 1]; sys.argv = [a for a in sys.argv if a != TH]
src = open(os.path.join(HERE_, "rocks.py"), encoding="utf-8").read(); src = src[:src.index('if "--probe" in ARGS')]; src = src.replace('shots("rocks_row"', 'shots("row_" + TH'); exec(compile(src, os.path.join(HERE_, "rocks.py"), "exec"))
S = dict(
    Desert=dict(rock="F09A5E", rock_hi="FFD09A", rock_lo="C2654F", grass="F6C987", grass_hi="FFE6B4", grass_lo="CF8F5E", leaf="8FA85A", leaf_hi="C6D584", leaf_lo="5F7F4C"),
    Snow=dict(rock="8E9CC9", rock_hi="CBD8F2", rock_lo="59659B", grass="E9F1FF", grass_hi="FFFFFF", grass_lo="AFC2EA", leaf="E3EEFF", leaf_hi="FFFFFF", leaf_lo="7FA6C8", water="A9DDF8", water_hi="F2FCFF", water_lo="76B4E6"),
    Coral=dict(rock="6FB3BE", rock_hi="BDEBE4", rock_lo="3F7397", grass="5FD0A8", grass_hi="B6F5C8", grass_lo="2F9A95", leaf="FF9BB0", leaf_hi="FFD3D6", leaf_lo="D9688F", water="58D8EE", water_hi="D8FFFB", water_lo="2F9FD8"),
    Crystal=dict(rock="8068BE", rock_hi="C6B0F2", rock_lo="4A3C8A", grass="DB9BEF", grass_hi="FFD6FA", grass_lo="9C64D2", leaf="C98BEA", leaf_hi="F2C8FF", leaf_lo="8A58C4", water="9BC4FF", water_hi="F1ECFF", water_lo="7E7BE8"),
    Jungle=dict(rock="8C9A84", rock_hi="CBD8AE", rock_lo="55695F", grass="4FAE4A", grass_hi="B4E566", grass_lo="1F6B45", leaf="2F9A50", leaf_hi="9BE060", leaf_lo="14593E"),
    Cavern=dict(rock="7C675A", rock_hi="C0A68A", rock_lo="43383F", grass="77704F", grass_hi="B2A878", grass_lo="464238", leaf="58B8A4", leaf_hi="B8F4DC", leaf_lo="2F6E74", water="5FD0D0", water_hi="E4FFF8", water_lo="2F7F98"),
    Volcanic=dict(rock="5C4E66", rock_hi="988AA2", rock_lo="33283F", grass="75646C", grass_hi="AC98A0", grass_lo="463848", leaf="54424A", leaf_hi="86707A", leaf_lo="2E2230", water="FF7A1E", water_hi="FFE66A", water_lo="E23A10"),
    Galaxy=dict(rock="7E85A6", rock_hi="D0D6EC", rock_lo="444A70", grass="B4BAD2", grass_hi="EEF1FA", grass_lo="7A81A6", leaf="4FCFB0", leaf_hi="C8FFDC", leaf_lo="1F7F8A", water="8AF0D0", water_hi="EAFFF4", water_lo="3AA8C8"),
)[TH]
P.update({k: hx(v) for k, v in S.items()}); HAZE = hx(dict(Desert="E9CFCB", Snow="CFE0F8", Coral="B5E0F0", Crystal="B9B4EE", Jungle="A9D6B8", Cavern="4A4248", Volcanic="A8707A", Galaxy="4A4E7C")[TH])
if TH == "Desert":      # sandstone lies in beds: every big block is a stack of slabs of slightly different width and tone
    B0 = Rocks.block
    def beds(s, at, size, yaw=0, n=6, seed=0, taper=.90, lean=(0, 0), tilt=0, chop=None, tone=0, facets=2, free=False, **k):
        h = size[2]; cnt = max(1, round(h / 8.5)); r = random.Random(seed * 7 + 1)
        if cnt == 1: return B0(s, at, size, yaw, n, seed, taper, lean, tilt, chop, tone, facets=facets, free=free, **k)
        z = 0; cy = [1.0] + [r.uniform(.72, 1.3) for _ in range(cnt - 1)]; tot = sum(cy)
        for i, q in enumerate(cy):
            hh = h * q / tot; t = z / h; w = (1 - (1 - taper) * t) * (1.0 if i % 2 == 0 else .93) * r.uniform(.985, 1.02); top = i == cnt - 1
            B0(s, (at[0] + lean[0] * t, at[1] + lean[1] * t, at[2] + z - (.25 if i else 0)), (size[0] * w, size[1] * w, hh + (.25 if i else 0)), yaw + r.uniform(-.04, .04), n, seed, .965, (0, 0), tilt if top else 0, None, max(-1, min(1, tone + (.45 if i % 2 else -.35))), facets=1 if i == 0 else 0, free=free, **{**k, "bevel": .11}); z += hh
        return s
    Rocks.block = beds
names = ["CliffA", "CliffB", "CliffC", "CliffLow", "CliffTall", "CliffCorner", "FarHillA", "FarMesa", "BoulderA", "BoulderB", "RockPile", "SpireRock"] + ([] if TH == "Desert" else ["CliffFall"])
def mk(n):
    def f(): m = MAKERS[n](); m.name = TH + "_" + m.name; return m
    return f
if "--row" in ARGS: row(ARGS[ARGS.index("--row") + 1].split(","))
else: main("rocks_" + TH, {TH + "_" + n: mk(n) for n in names})
