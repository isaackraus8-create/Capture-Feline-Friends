import sys
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b)
rep("FUR = C(40, 48, 165); DEEP = C(26, 30, 112); BIB = C(152, 150, 228); TIPC = C(228, 226, 250)",
    "FUR = C(46, 42, 188); DEEP = C(32, 28, 140); BIB = C(166, 156, 240); TIPC = C(214, 208, 250)")
rep('''def sphere(name, c, r, m, sub=2):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r, matrix=Matrix.Translation(c))''',
'''def sphere(name, c, r, m, sub=2):
    bm = bmesh.new()
    if sub == "diamond":   # an octahedron: a cut gem
        bmesh.ops.create_uvsphere(bm, u_segments=4, v_segments=2, radius=r, matrix=Matrix.Translation(c))
    else:
        bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r, matrix=Matrix.Translation(c))''')
rep('g = sphere(P + "cj%d" % k, cc + axis * 0.02 + d * (rad + 0.013), 0.012, MG, 1)', 'g = sphere(P + "cj%d" % k, cc + axis * 0.02 + d * (rad + 0.012), 0.014, MG, "diamond")')
rep('g = sphere(P + "ag" + nm, V((cx, front.y - 0.02, y * S)), 0.014, MG, 1)', 'g = sphere(P + "ag" + nm, V((cx, front.y - 0.016, y * S)), 0.016, MG, "diamond")')
open(f, "w", encoding="utf-8").write(s); print("ok")
