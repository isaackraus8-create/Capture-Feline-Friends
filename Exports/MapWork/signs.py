# Leaderboard frames and the signs that hover over the shop pads (2026-12-22). Front at -Y.
# BoardBells / BoardDonors: the 20 x 16 board's middle is at z 11.5, its face at y 0. SignShop / SignRods / SignMarket: middle at z 4, face at y -.36 (4.9 x 1.55 free for the text).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wheel import *
def rr(w, h, r, n=5, x=0, z=0):
    o = []
    for cx, cz, a in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, PI / 2), (-w / 2 + r, -h / 2 + r, PI), (w / 2 - r, -h / 2 + r, 3 * PI / 2)): o += [(x + cx + r * math.cos(a + PI / 2 * i / n), z + cz + r * math.sin(a + PI / 2 * i / n)) for i in range(n + 1)]
    return o
def rim(m, w, h, r, t, d, y, z, k, b=.2, n=5):
    """a thick frame round a w x h opening, d deep, its back at y"""
    A, B = rr(w + 2 * t, h + 2 * t, r + t, n, 0, z), rr(w, h, r, n, 0, z); bm = bmesh.new(); N = len(A); P_ = lambda o, y_: [bm.verts.new((p[0], y_, p[1])) for p in o]
    sh = lambda o, s: [(p[0] * (1 - s / (w / 2)), (p[1] - z) * (1 - s / (h / 2)) + z) for p in o]
    R = [P_(A, y), P_(A, y - d + b), P_(sh(A, b), y - d), P_(sh(B, -b), y - d), P_(B, y - d + b), P_(B, y)]; T = bm.faces.layers.int.new("edge")
    for q, (a, c_) in enumerate(zip(R, R[1:])):
        for i in range(N): f = bm.faces.new([a[i], a[(i + 1) % N], c_[(i + 1) % N], c_[i]]); f[T] = 1 if q in (1, 3) else 0
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, k["col"], hi=k["hi"], lo=k["lo"])
def stud(m, x, z, y, r=.42): m.lathe([(r, 0), (r, .14), (r * .6, .32), (0, .36)], (x, y, z), FRONT, 8, smooth=False, **GD)
def frame_(name, seed, k, inner, topper):
    m = Model(name, seed); Z = 11.5
    for a in (-1, 1): m.box((1.5, 1.2, 6), (a * 7.2, .75, -.4), bevel=.2, taper=.94, **WOOD); m.box((2.3, 2.0, 1.0), (a * 7.2, .75, -.4), bevel=.22, **STONE)
    block(m, rr(22.2, 18.2, 2.0, 5, 0, Z), .7, (0, 1.0, 0), FRONT, bevel=.1, **k)
    rim(m, 20.0, 16.0, .9, 1.15, 1.25, .5, Z, k, .3); rim(m, 19.6, 15.6, .8, .22, .95, .5, Z, GD, .08)
    for a in (-1, 1):
        ear(m, (a * 7.4, .5, Z + 8.6), 4.8, 4.6, 1.5, (0, a * .16, 0), inner=inner, **k)
        for b in (-1, 1): stud(m, a * 10.2, Z + b * 8.2, -.72)
    m.lathe([(2.2, 0), (2.2, .35), (1.9, .55), (0, .55)], (0, -.35, Z + 9.0), FRONT, 20, smooth=False, **GD); m.lathe([(1.7, .5), (1.6, .66), (0, .66)], (0, -.35, Z + 9.0), FRONT, 20, smooth=False, **CREAM); topper(m, Z + 9.0)
    block(m, rr(8.2, 1.3, .6, 4, 0, Z - 8.7), .5, (0, -.65, 0), FRONT, bevel=.16, **k); pawp(m, .42, (0, -1.13, Z - 8.7), FRONT, h=.14, **CREAM)
    return m
def bell_(m, z): m.lathe([(0, -.70), (.98, -.70), (1.02, -.52), (.74, -.10), (.62, .62), (.32, 1.0), (0, 1.05)], (0, -1.05, z + .02), (0, 0, 0), 14, smooth=False, sy=.55, **GD); m.ball(.22, (0, -1.1, z - .82), sub=1, **GD); m.box((1.25, .86, .2), (0, -1.05, z - .30), bevel=.06, **G3("ruby"))
def heart_(m, z): with_ = [(x * 1.45, y * 1.45) for x, y in HEART_]; cz = (max(p[1] for p in with_) + min(p[1] for p in with_)) / 2; block(m, [(x, z + y - cz) for x, y in with_], .42, (0, -.98, 0), FRONT, bevel=.14, **PI_)
def sign_(name, seed, k, inner):
    m = Model(name, seed); Z = 4.0
    block(m, rr(5.9, 2.5, 1.2, 6, 0, Z), .62, (0, .31, 0), FRONT, bevel=.16, **k); block(m, rr(5.25, 1.85, .9, 6, 0, Z), .10, (0, -.27, 0), FRONT, bevel=.04, **CREAM)
    for a in (-1, 1): ear(m, (a * 1.95, .02, Z + 1.0), 1.35, 1.35, .62, (0, a * .2, 0), inner=inner, **k)
    block(m, [(-.62, Z - 1.30), (0, Z - 2.05), (.62, Z - 1.30)], .5, (0, .25, 0), FRONT, bevel=.12, **k)
    return m
S_ = dict(BoardBells=lambda: frame_("BoardBells", 501, PI_, "blossom_hi", bell_), BoardDonors=lambda: frame_("BoardDonors", 502, G3("viol"), "blossom_hi", heart_),
          SignShop=lambda: sign_("SignShop", 503, PI_, "blossom_hi"), SignRods=lambda: sign_("SignRods", 504, G3("sky"), "blossom_hi"), SignMarket=lambda: sign_("SignMarket", 505, G3("coralr"), "blossom_hi"))
if __name__ == "__main__": main("signs", S_, cols=5, px=420, views=((-18, 8),))
