# The painted ground of Toucan Tropics (2026-12-23): the first island's shape (island.py, same floor wedges) in rainforest colours: deep green turf, golden sand, mossy stone paths,
# fallen leaves instead of shells. Run: blender -b --factory-startup -P tropics_ground.py -- --sheet  -> out/tropics_ground.glb
import os; _H = os.path.dirname(os.path.abspath(__file__)); _t = open(os.path.join(_H, "island.py"), encoding="utf-8").read(); _t = _t[:_t.index('if __name__ == "__main__":')]
for a, b in (('"FFE2AC", "FFF2D0", "EDBE84", "D9A878", "B98465"', '"FFD68A", "FFEDB8", "E2AC66", "BE8A5C", "95674C"'), ('hx("63C74E"), hx("8FDC5C"), hx("3FA052")', 'hx("3DA84E"), hx("7CCB4C"), hx("217A52")'), ('hx("2F8650")', 'hx("1B6448")'),
             ('mix(hx("DDB98E"), hx("F3DDB6")', 'mix(hx("6F8C5E"), hx("A3B878")'), ('rg, ("path", "path_hi"), .92)', 'rg, ("jst", "jst_hi"), .92)'), ('def IslandGround():\n    m = Model("IslandGround", 1); rg = random.Random(12)', 'def TropicsGround():\n    m = Model("TropicsGround", 1); rg = random.Random(77)'),
             ('col=rg.choice(("stone", "stone_hi", "blossom_hi", "lilac_hi", "path_lo"))', 'col=rg.choice(("jst", "jst_hi", "jlm", "jor", "jst"))'), ('len(pts) < 78', 'len(pts) < 46'), ('n < 300', 'n < 420'), ('n < 64', 'n < 80')):
    assert a in _t, a; _t = _t.replace(a, b)
exec(compile(_t, "island.py", "exec"))
if "kit" not in globals(): import kit
kit.P.update({k: hx(v) for k, v in dict(stone="8E9C80", stone_hi="B9C896", stone_lo="5F7260", jst="98A58A", jst_hi="BECBA0", jst_lo="64775F", jlm="8FD04E", jor="F5A03E").items()})
if __name__ == "__main__": floor(.45); main("tropics_ground", dict(TropicsGround=TropicsGround), px=1100, cols=2, views=((-20, 55), (15, 24)))
