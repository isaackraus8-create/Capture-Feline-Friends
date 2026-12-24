# Plants of the map: trees, bushes, grass, flowers, climbers, water plants. Run: see STYLE.md (names after -- do only some).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import *
DROP = 16.0
class Hang(Model):
    """a model that hangs below z = 0: baked and pictured DROP higher, so the ground does not shade or hide it"""
    def objects(s, **k):
        for L in s.L.values(): L["v"] = [(x, min(y, -.02), z + DROP) for x, y, z in L["v"]]
        out = super().objects(**k); s.move(out, -DROP)
        for i in s.info.values(): i["mid"][1] = round(i["mid"][1] - DROP, 4)
        return out
    def move(s, obs, d):
        for o in obs: o.data.transform(Matrix.Translation((0, 0, d))); o.data.update()
def _sheet(f, ms, _old=kit.sheet, **k): [m.move(o, DROP) for m, o in ms if isinstance(m, Hang)]; _old(f, ms, **k)      # after the export
kit.sheet = _sheet
BARK = dict(col="bark", hi="bark_hi", lo="bark_lo"); TAU = 6.28318
sin, cos = math.sin, math.cos
# ---------------------------------------------------------------- small builders (raw two-sided sheets: far cheaper than solids)
def raw(m, vs, fs, cs):
    """vertices, faces and one colour per vertex, added as they are to the current layer (two-sided)"""
    L = m.L.setdefault(m.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"] += [tuple(float(x) for x in v) for v in vs]
    for f in fs: L["f"].append([b + i for i in f]); L["c"].append([np.asarray(cs[i], float) for i in f]); L["s"].append(False)
    m.flags.setdefault(m.layer, {})["two"] = True
def frame(n, d):
    """unit normal, direction lying in the surface, and the side direction"""
    n = V(n).normalized(); d = V(d); d = d - n * d.dot(n)
    if d.length < 1e-4: d = V((1, 0, 0)) - n * n.x
    d.normalize(); return n, d, n.cross(d)
def ramp3(lo, col, hi, t): t = min(max(t, 0), 1); return mix(c(lo), c(col), t * 2) if t < .5 else mix(c(col), c(hi), t * 2 - 1)
def leaf(m, p, n, d, k, t=.5, shape=.7, lift=.3, col=("leaf_lo", "leaf", "leaf_hi")):
    """one kite leaf (2 triangles) on a surface: n = away from it, d = where the tip points, t = 0 dark .. 1 light"""
    n, d, s = frame(n, d); p = V(p); q = (d + n * lift).normalized(); a = ramp3(*col, t); h = mix(a, c(col[2]), .28)
    raw(m, [p - q * k * .4, p + s * k * shape * .5 + n * k * .1, p + q * k * .6, p - s * k * shape * .5 + n * k * .1], [[0, 1, 2], [0, 2, 3]], [a * .86, a, h, a * .94])
def spade(m, p, n, d, k, t=.5, lift=.2, col=("leaf_lo", "leaf", "leaf_hi"), simple=False):
    """a rounded, creased ivy leaf (6 triangles; simple: 2), widest near its stalk"""
    n, d, s = frame(n, d); p = V(p); q = (d + n * lift).normalized(); a = ramp3(*col, t); h = mix(a, c(col[2]), .35); P_ = lambda f, g, z: p + q * k * f + s * k * g + n * k * z
    if simple: return raw(m, [P_(-.32, 0, .05), P_(.02, .42, -.05), P_(.6, 0, .03), P_(.02, -.42, -.05)], [[0, 1, 2], [0, 2, 3]], [a * .8, a, h, a * .94])
    raw(m, [P_(-.32, 0, 0), P_(-.30, .33, -.02), P_(.10, .40, -.05), P_(.62, 0, .02), P_(.10, -.40, -.05), P_(-.30, -.33, -.02), P_(.05, 0, .07)], [[0, 1, 2, 6], [6, 2, 3], [6, 3, 4], [0, 6, 4, 5]], [a * .8, a * .92, a, h, a * .94, a * .88, mix(a, h, .5)])
def bigleaf(m, p, d, k, w, n=(0, 0, 1), droop=.35, col=("leaf_lo", "leaf", "leaf_hi"), fold=.12):
    """a broad leaf growing out of p along d, arching down at its tip, creased along the middle (6 triangles)"""
    n, d, s = frame(n, d); p = V(p); A, B, H = (c(x) for x in col)
    a, b, t = p + d * k * .42 + n * k * .16, p + d * k * .78 + n * k * (.16 - droop * .4), p + d * k + n * k * (.1 - droop); u = n * w * fold * 2
    raw(m, [p, a, a + s * w * .5 + u, a - s * w * .5 + u, b, b + s * w * .34 + u, b - s * w * .34 + u, t], [[0, 2, 1], [0, 1, 3], [1, 2, 5, 4], [1, 4, 6, 3], [4, 5, 7], [4, 7, 6]], [A, B * .93, B, mix(B, H, .25), mix(B, H, .4), mix(B, H, .5), mix(B, H, .7), H])
def head(m, at, n, r, col, petals=5, mid="petal_yellow", inner=None, cup=.18, w=1.0, yaw=None, point=.62):
    """an open flower: creased petals (4 triangles each) and a little domed middle, facing n"""
    n, x, y = frame(n, (1, .13, .2)); at = V(at); C = c(col); I = c(inner) if inner is not None else C * np.array([.84, .78, .90]); T = mix(C, [1, 1, 1], .35); yaw = m.rng.random() * TAU if yaw is None else yaw
    for i in range(petals):
        a = yaw + TAU * i / petals; d = x * cos(a) + y * sin(a); s = n.cross(d); k = r * m.rng.uniform(.93, 1.06); q = k * w * 3.0 / petals; P_ = lambda f, g, z: at + d * k * f + s * q * g + n * k * z
        raw(m, [P_(.08, 0, 0), P_(.55, .55, cup), P_(.92, point * .6, cup * 1.1), P_(1.02, 0, cup * .8), P_(.92, -point * .6, cup * 1.1), P_(.55, -.55, cup)], [[0, 1, 2, 3], [0, 3, 4, 5]], [I, C, T, T, mix(C, T, .4), C * .96])
    if mid is None: return
    M = c(mid); vs = [at + (x * cos(j * TAU / 6) + y * sin(j * TAU / 6)) * r * .27 + n * r * .04 for j in range(6)] + [at + (x * cos(j * TAU / 6) + y * sin(j * TAU / 6)) * r * .18 + n * r * .2 for j in range(6)]
    raw(m, vs, [[j, (j + 1) % 6, 6 + (j + 1) % 6, 6 + j] for j in range(6)] + [[6, 7, 8, 9, 10, 11]], [M * np.array([.86, .74, .7])] * 6 + [mix(M, [1, 1, 1], .25)] * 6)
def stem(m, a, b, r=.07, bend=(0, 0), n=3, col="grass", lo="grass_lo"):
    a, b = V(a), V(b); mid = (a + b) / 2 + V((bend[0], bend[1], 0)); m.tube([a, mid, b], [r * 1.25, r, r * .85], n, col, hi=col, lo=lo)
def crown(m, clumps, total, size, col=("leaf_lo", "leaf", "leaf_hi"), shape=.62, under=.5, blunt=False):
    """a full crown: one kit leaf clump per (middle, radii); leaves buried in a neighbour are left out; the whole crown darkens downward"""
    area = [((r[0] * r[1]) ** 1.6 / 2 + (r[0] * r[2]) ** 1.6 / 4 + (r[1] * r[2]) ** 1.6 / 4) ** (1 / 1.6) for _, r in clumps]; z0 = min(a[2] - r[2] for a, r in clumps); z1 = max(a[2] + r[2] for a, r in clumps); Lo, C, H = (c(x) for x in col)
    for i, (at, r) in enumerate(clumps):
        dk = under * (1 - (at[2] - z0) / (z1 - z0)); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); bm.transform(Matrix.Translation(V(at)) @ Matrix.Diagonal((*[x * .87 for x in r], 1))); m.add(bm, mix(Lo, C, .55 - dk * .6), hi=mix(C, H, .15), lo=Lo * .84, smooth=True)
        t = Model("t", m.rng.random()); t.leaves(at, r, int(total * 1.18 * area[i] / sum(area)), size, *(col[1], col[2], col[0]), core=False, shape=shape); L = t.L["Main"]
        for j in range(0, len(L["v"]), 4):
            vs = L["v"][j:j + 4]; p = np.mean(vs, 0)
            if any(k != i and sum(((p - np.array(a2)) / np.array(r2)) ** 2) < .72 for k, (a2, r2) in enumerate(clumps)): continue
            f = j // 2; d = min(dk * .8 + .55 * max(0, .12 - (p[2] - at[2]) / r[2]), .8); cs = [mix(x, Lo, d) for x in (L["c"][f][0], L["c"][f][1], L["c"][f][2], L["c"][f + 1][2])]; 
            if blunt: a, b, e, g = (np.array(v) for v in vs); u = e - a; m_ = a + u * .5; vs = [a, m_ + (b - m_) * .92, b + u * .30 - (b - g) * .16, e - u * .02, g + u * .30 + (b - g) * .16, m_ + (g - m_) * .92]; raw(m, vs, [[0, 1, 2, 3], [0, 3, 4, 5]], [cs[0], cs[1], mix(cs[1], cs[2], .7), cs[2], mix(cs[3], cs[2], .6), cs[3]])
            else: raw(m, vs, [[0, 1, 2], [0, 2, 3]], cs)
def trunk(m, pts, rad, n=9, roots=5, reach=1.7, lift=1.3):
    """bent trunk with chunky roots that run into the ground"""
    m.tube(pts, rad, n, **BARK); r = rad[0]; q = m.rng.random() * 6
    for i in range(roots): a = q + TAU * i / roots + m.rng.uniform(-.25, .25); x, y = cos(a), sin(a); k = m.rng.uniform(.85, 1.15) * reach; m.tube([(x * r * .3, y * r * .3, lift), (x * r * 1.05, y * r * 1.05, lift * .42), (x * r * k, y * r * k, -.35)], [r * .42, r * .36, r * .12], 5, **BARK)
def gblade(m, at, h, w, lean=(0, 0), yaw=0, col="grass", hi="grass_hi", lo="grass_lo"):
    """grass blade with a narrow foot and a soft bend (3 pieces, 5 triangles)"""
    x, y, z = at; lx, ly = lean; vs, cs = [], []; sx, sy = cos(yaw) * w / 2, sin(yaw) * w / 2; dr = .16 * math.hypot(lx, ly)
    for t, ww, k in ((0, .55, 0), (.34, 1, .42), (.70, .74, .78)): px, py, pz = x + lx * t * t, y + ly * t * t, z + h * t - dr * t * t; vs += [(px - sx * ww, py - sy * ww, pz), (px + sx * ww, py + sy * ww, pz)]; cs += [ramp3(lo, col, hi, k)] * 2
    vs.append((x + lx * 1.05, y + ly * 1.05, z + h - dr)); cs.append(c(hi)); raw(m, vs, [[0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 6]], cs)
def blades(m, n, h, w, spread, lean, at=(0, 0), **k):
    for i in range(n): a = i * 2.39996 + m.rng.uniform(-.3, .3); q = math.sqrt((i + .4) / n); hh = h * m.rng.uniform(.8, 1.1) * (1.1 - .32 * q); gblade(m, (at[0] + cos(a) * q * spread, at[1] + sin(a) * q * spread, -.12), hh, w * (.6 + .4 * hh / h) * m.rng.uniform(.8, 1.05), (cos(a) * lean * q, sin(a) * lean * q), yaw=a + 1.57 + m.rng.uniform(-.5, .5), **k)
# ---------------------------------------------------------------- trees
BLOSSOM = tuple(mix(P[k], P["red"], f) for k, f in (("blossom_lo", .12), ("blossom", .10), ("blossom_hi", .0)))
def oak_big():
    m = Model("OakBig", 3); trunk(m, [(0, 0, -.5), (.5, 0, 3), (.1, .1, 6.5), (-.6, 0, 10), (-.3, 0, 14)], [2.3, 1.6, 1.35, 1.25, .9], 9, 6)
    m.tube([(-.2, 0, 7.6), (3.4, -.5, 9.8), (6.4, -.4, 13)], [.95, .72, .5], 6, **BARK); m.tube([(-.4, 0, 8.6), (-3.8, -.6, 10.8), (-6.4, -.2, 13.6)], [.85, .65, .45], 6, **BARK); m.on("Leaves")
    crown(m, [((-.3, 0, 19), (6.6, 6, 5)), ((7.2, -.6, 14.8), (5, 4.6, 3.7)), ((-7.2, -.2, 15.2), (5, 4.7, 3.8)), ((1.6, -5, 15), (5, 4.2, 3.6)), ((-1.2, 5, 15.2), (5.2, 4.4, 3.8)), ((-3.6, -4, 17.4), (3.6, 3.2, 2.8))], 800, 2.55); return m
def oak_mid():
    m = Model("OakMid", 8); trunk(m, [(0, 0, -.5), (-.4, 0, 2.4), (.1, 0, 5), (.5, 0, 9.5)], [1.65, 1.1, .95, .65], 8, 5)
    m.tube([(-.1, 0, 5.2), (-2.4, -.3, 7), (-4, 0, 9)], [.62, .5, .36], 6, **BARK); m.on("Leaves")
    crown(m, [((.3, 0, 13.2), (4.8, 4.5, 3.8)), ((4.4, -.5, 10.6), (3.6, 3.4, 2.7)), ((-4.4, -.2, 10.8), (3.7, 3.5, 2.8)), ((.3, -3.4, 10.4), (3.7, 3.1, 2.6)), ((0, 3.4, 10.8), (3.8, 3.2, 2.7))], 640, 2.0); return m
def oak_young():
    m = Model("OakYoung", 12); trunk(m, [(0, 0, -.4), (.2, 0, 1.6), (-.1, 0, 3.4), (0, 0, 6)], [.85, .56, .48, .36], 7, 4, lift=.9); m.on("Leaves")
    crown(m, [((0, 0, 7), (3.3, 3.1, 2.9)), ((1.5, -1.1, 5.3), (2.2, 2.1, 1.7)), ((-1.7, .3, 5.5), (2.2, 2.2, 1.8))], 450, 1.6); return m
def oak_tall():
    m = Model("OakTall", 21); trunk(m, [(0, 0, -.6), (.5, 0, 5), (-.4, 0, 11), (.2, 0, 19)], [1.7, 1.1, .9, .6], 7, 4)
    m.tube([(-.2, 0, 11.5), (2.8, 0, 14), (4.4, 0, 16)], [.6, .46, .34], 5, **BARK); m.on("Leaves")
    crown(m, [((0, 0, 23.6), (5.6, 5.2, 4.2)), ((4.9, -.6, 18.8), (4.3, 4, 3)), ((-4.6, -.2, 19.4), (4.3, 4.1, 3.1)), ((0, 0, 18.6), (4.4, 5.2, 2.9))], 290, 3.3); return m
def blossom_big():
    m = Model("BlossomBig", 5); trunk(m, [(0, 0, -.5), (1, 0, 2.6), (1, .1, 5.4), (-.2, .1, 8.4), (-.8, 0, 12)], [1.9, 1.25, 1.05, .9, .6], 8, 5)
    m.tube([(.9, 0, 5.6), (3.8, -.4, 7.6), (6, -.2, 10.6)], [.75, .58, .4], 6, **BARK); m.tube([(.1, 0, 7.6), (-2.8, -.5, 9), (-5, -.2, 11)], [.62, .5, .36], 6, **BARK); m.on("Leaves")
    crown(m, [((-.6, 0, 15.6), (5.4, 5, 4.2)), ((6, -.4, 12.4), (4.3, 4, 3.1)), ((-6, -.2, 12.4), (4.2, 4, 3)), ((.6, -4.2, 12.2), (4.3, 3.5, 2.9)), ((-.8, 4.2, 12.6), (4.4, 3.7, 3.1)), ((3.2, -2.4, 15), (3, 2.7, 2.3))], 405, 2.6, BLOSSOM, .8, .5, True); return m
def blossom_mid():
    m = Model("BlossomMid", 6); trunk(m, [(0, 0, -.5), (-.7, 0, 1.9), (-.5, 0, 4), (.4, 0, 8)], [1.3, .85, .72, .46], 7, 5, lift=1)
    m.tube([(-.4, 0, 4.2), (-2.4, -.3, 5.6), (-3.4, 0, 7.4)], [.5, .4, .28], 5, **BARK); m.on("Leaves")
    crown(m, [((.3, 0, 10.8), (3.9, 3.7, 3.1)), ((3.5, -.4, 8.4), (3, 2.8, 2.2)), ((-3.5, -.2, 8.6), (3, 2.9, 2.3)), ((.1, -2.7, 8.2), (3, 2.5, 2.1)), ((0, 2.7, 8.6), (3.1, 2.6, 2.2))], 400, 1.95, BLOSSOM, .8, .5, True); return m
def pine():
    m = Model("Pine", 4); trunk(m, [(0, 0, -.5), (.1, 0, 2), (0, 0, 6)], [1.35, .9, .7], 7, 5, lift=1); m.on("Leaves"); col = ("leaf_lo", "pine", "pine_hi")
    for i, (z0, z1, r) in enumerate(((3.2, 9.6, 5.9), (7.6, 13.6, 4.8), (11.6, 17.2, 3.6), (15.2, 20.4, 2.4))):
        m.lathe([(0, z0 + 1), (r * .80, z0 + .5), (r * .5, z0 + (z1 - z0) * .5), (.12, z1 - .4)], n=9, col=mix(P["leaf_lo"], P["pine"], .5), lo=P["leaf_lo"] * .8, hi="pine", rot=(0, 0, i))
        for row, (f, n) in enumerate(((.98, 15), (.70, 12), (.40, 8), (.12, 5))):
            for j in range(n):
                a = TAU * (j + .5 * (row % 2)) / n + i + m.rng.uniform(-.08, .08); x, y = cos(a), sin(a); q = r * f * .84; z = z0 + .5 + (z1 - z0 - .7) * (1 - f) ** 1.05; k = (2.75 - .3 * i) * (1 - .10 * row) * m.rng.uniform(.9, 1.12)
                leaf(m, (x * q, y * q, z + .25), (x * .75, y * .75, .75), (x * .75, y * .75, -.75), k, .30 + .16 * row + .05 * i + m.rng.uniform(-.1, .1), .72, .16, col)
    leaf(m, (0, 0, 20.1), (0, -1, .1), (0, 0, 1), 1.6, .9, .6, 0, col); leaf(m, (0, 0, 20.1), (1, 0, .1), (0, 0, 1), 1.6, .9, .6, 0, col); return m
# ---------------------------------------------------------------- bushes
def bush_round():
    m = Model("BushRound", 2).on("Leaves"); crown(m, [((0, 0, 1.7), (2.2, 2.1, 1.75)), ((1.2, -.7, 1.0), (1.35, 1.3, 1.1)), ((-1.3, -.4, 1.1), (1.3, 1.3, 1.15))], 270, 1.2, shape=.72); return m
def bush_low():
    m = Model("BushLow", 7).on("Leaves"); crown(m, [((-2.5, 0, .9), (1.7, 1.5, 1.25)), ((-.4, .2, 1.3), (1.9, 1.7, 1.5)), ((2, -.1, 1.0), (1.9, 1.5, 1.25)), ((.7, -1, .7), (1.3, 1, .9))], 235, 1.35, shape=.75); return m
def on_clump(at, r, a, z): d = V((cos(a) * math.sqrt(1 - z * z), sin(a) * math.sqrt(1 - z * z), z)); return V(at) + V((d.x * r[0], d.y * r[1], d.z * r[2])) * 1.06, V((d.x / r[0], d.y / r[1], d.z / r[2])).normalized()
def bush_flower():
    m = Model("BushFlower", 9).on("Leaves"); cl = [((0, 0, 1.4), (2, 1.9, 1.5)), ((1.5, -.6, .9), (1.4, 1.3, 1.05)), ((-1.6, -.3, 1), (1.4, 1.35, 1.1))]; crown(m, cl, 135, 1.4, shape=.75)
    for k, a, z, col in ((0, -1.2, .75, "petal_white"), (0, -2.3, .55, "blossom"), (0, .1, .75, "blossom"), (0, 1.4, .6, "petal_white"), (1, -1.5, .35, "blossom"), (1, -.5, .6, "petal_white"), (1, .7, .3, "blossom"), (2, -1.9, .45, "petal_white"), (2, -2.9, .5, "blossom"), (0, -1.5, .3, "petal_white")):
        p, n = on_clump(*cl[k], a, z); head(m, p + n * .12, n + V((0, 0, .3)), .48, col, 5)
    return m
def hedge():
    m = Model("Hedge", 10).on("Leaves"); prof = [(-1.2, 0), (-1.38, 1.2), (-1.3, 2.7), (-.85, 3.22), (.85, 3.22), (1.3, 2.7), (1.38, 1.2), (1.2, 0)]; bm = bmesh.new(); xs = (-6, 0, 6); R = [[bm.verts.new((x, y, z)) for y, z in prof] for x in xs]
    for a, b in zip(R, R[1:]): [bm.faces.new([a[j], b[j], b[j + 1], a[j + 1]]) for j in range(7)]
    bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, mix(P["leaf_lo"], P["leaf"], .4), hi=mix(P["leaf"], P["leaf_hi"], .2), lo=P["leaf_lo"] * .85)
    pr = [V((0, y, z)) for y, z in prof]; ln = [(b - a).length for a, b in zip(pr, pr[1:])]; tot = sum(ln); rows = 11; cols = 13
    for i in range(rows):
        s = (i + .5) / rows * tot; j = 0
        while s > ln[j]: s -= ln[j]; j += 1
        p = pr[j].lerp(pr[j + 1], s / ln[j]); e = (pr[j + 1] - pr[j]).normalized(); n = V((0, -e.z, e.y)); n = -n if n.dot(p - V((0, 0, 1.6))) < 0 else n
        for k in range(cols):
            x = -6 + 12 * (k + .5 + .5 * (i % 2) - .25) / cols + m.rng.uniform(-.12, .12); x = min(max(x, -5.62), 5.62); top = n.z > .7; d = V((m.rng.uniform(-.55, .55), 0, -1)) if not top else V((m.rng.uniform(-1, 1), -1 if p.y < 0 else 1, 0))
            leaf(m, p + V((x, 0, 0)) + n * m.rng.uniform(.06, .16), n, d, 1.4 * m.rng.uniform(.88, 1.1), .22 + p.z * .17 + m.rng.uniform(-.13, .13), .72, .3)
    for sx in (-1, 1):
        for i in range(4):
            for y in ((-.8, 0, .8) if i % 2 else (-.45, .45)): leaf(m, (sx * 6.0, y, .55 + i * .75), (sx, 0, 0), (0, m.rng.uniform(-.4, .4), -1), 1.25, .25 + i * .13, .75, .04)
    return m
# ---------------------------------------------------------------- grass and ferns
def tuft_a(): m = Model("GrassTuftA", 1).on("Leaves"); blades(m, 11, 2.1, .46, .55, .95); return m
def tuft_b(): m = Model("GrassTuftB", 4).on("Leaves"); blades(m, 8, 1.75, .5, .45, .8, (-.25, .05)); blades(m, 5, 1.15, .4, .35, .65, (.45, -.25)); return m
def grass_long():
    m = Model("GrassLong", 6).on("Leaves")
    for i in range(38): x = -2.85 + 5.7 * i / 37 + m.rng.uniform(-.1, .1); b = i % 3; h = (3.1, 2.4, 1.7)[b] * m.rng.uniform(.82, 1.12); gblade(m, (x, (.35, 0, -.35)[b] + m.rng.uniform(-.1, .1), -.12), h, .30 + .085 * h, (m.rng.uniform(-.6, .6), (.15, -.2, -.45)[b]), yaw=m.rng.uniform(-.35, .35))
    return m
def fern():
    m = Model("Fern", 3).on("Leaves"); col = ("leaf_lo", "leaf", "leaf_hi"); K = 6
    for i in range(10):
        a = i * 2.39996; inner = i >= 7; R = (1.35 if inner else 2.35) * m.rng.uniform(.92, 1.08); H = 2.2 if inner else 1.55; d = V((cos(a), sin(a), 0)); s = V((-sin(a), cos(a), 0)); at = lambda t: d * R * t ** 1.1 + V((0, 0, H * sin(t * 2.2) - .1))
        for j in range(K):      # pairs of lobes that share the rib; every lobe is wide at the rib, so the frond stays closed
            t0, t1 = .06 + .94 * j / K, .06 + .94 * (j + 1) / K; p, q = at(t0), at(t1); w = (.30, .52, .60, .52, .38, .22)[j] * (.85 if inner else 1); A, B, H_ = (ramp3(*col, x) for x in (.10 + .45 * t0, .25 + .55 * t0, .5 + .5 * t0)); e = q - p; o = V((0, 0, .1 + w * .15))
            raw(m, [p, q, p + s * w + e * .25 - o, p + s * w * .95 + e * 1.0 - o, p - s * w + e * .25 - o, p - s * w * .95 + e * 1.0 - o], [[0, 1, 3, 2], [0, 4, 5, 1]], [A, B, B * .92, H_, B * .92, H_])
        gblade(m, (d * .05)[:], .5, .12, (d.x * .2, d.y * .2), a + 1.57)
    return m
# ---------------------------------------------------------------- flowers
def patch(name, seed, col, petals, spots, r, mid="petal_yellow", inner=None, w=1.0, cup=.18, point=.62, leaves=6, lw=.55):
    """a natural cluster: spots = (x, y, height, size)"""
    m = Model(name, seed).on("Leaves")
    for x, y, h, k in spots:
        t = (x * .22 + m.rng.uniform(-.1, .1), y * .2 - .12); p = V((x + t[0], y + t[1], h)); stem(m, (x * .8, y * .8, -.1), p, .075, (x * .06, y * .06)); head(m, p, (t[0] * 1.2 + m.rng.uniform(-.15, .15), t[1] - .45, 1), r * k, col, petals, mid, inner, cup, w, point=point)
        if h > 1.3: a = m.rng.random() * TAU; bigleaf(m, (x * .85 + t[0] * .3, y * .85 + t[1] * .3, h * .32), (cos(a), sin(a), .55), .85, .38)
    for i in range(leaves): a = i * TAU / leaves + m.rng.uniform(-.3, .3); q = m.rng.uniform(.25, .7); bigleaf(m, (cos(a) * q, sin(a) * q * .8, -.05), (cos(a), sin(a) * .85, .5), m.rng.uniform(1.0, 1.35), lw)
    blades(m, 7, 1.15, .32, 1.25, .5); return m
def f_yellow(): return patch("FlowersYellow", 1, "petal_yellow", 5, ((0, .3, 2.0, 1), (-1.1, -.1, 1.45, .95), (1.1, .2, 1.6, .95), (.35, -.8, 1.15, 1), (-.6, .9, 1.65, .85), (1.45, -.75, .95, .75)), .6, "gold", "petal_yellow", cup=.26, w=1.05, point=.8)
def f_white(): return patch("FlowersWhite", 2, "petal_white", 7, ((-.2, .4, 2.1, 1), (1.0, .1, 1.65, .95), (-1.3, 0, 1.5, .95), (.15, -.85, 1.15, .95), (1.5, -.8, .95, .72)), .66, w=1.15, cup=.1, inner="cream_lo")
def f_violet(): return patch("FlowersViolet", 3, "petal_violet", 5, ((.1, .4, 2.15, 1), (-1.05, .3, 1.7, .95), (1.2, 0, 1.6, 1), (-.4, -.75, 1.2, .95), (.85, -.95, .95, .8), (-1.5, -.6, 1.0, .75)), .58, w=.95, point=.45, inner="lilac_lo")
def f_pink(): return patch("FlowersPink", 5, "blossom", 5, ((-.3, .45, 2.0, 1), (.95, .35, 1.75, .9), (-1.35, -.05, 1.35, .95), (.25, -.75, 1.2, 1), (1.4, -.6, 1.05, .8)), .64, inner="blossom_lo", w=1.08, cup=.24, point=.8)
def f_blue(): return patch("FlowersBlue", 6, "petal_blue", 5, ((0, .35, 1.75, 1.08), (-1.2, .15, 1.35, .95), (1.15, .3, 1.5, .9), (-.35, -.85, 1.0, .95), (1.1, -.75, .9, .78)), .72, inner="blue_lo", w=1.08, cup=.12, point=.85, lw=.65)
def lupine():
    m = Model("Lupine", 4).on("Leaves"); vio = ("lilac_lo", "petal_violet", "lilac_hi")
    for x, y, h, r in ((0, .3, 5.2, .62), (-1.05, -.3, 4.1, .55), (1.0, -.45, 3.5, .5)):
        lx = x * .16; z0 = h * .36; stem(m, (x * .7, y * .7, -.1), (x, y, z0 + .3), .1, n=4); ax = lambda z: V((x + lx * (z - z0), y, z)); m.lathe([(0, 0), (r * .62, .25), (r * .5, (h - z0) * .5), (.05, h - z0 - .1)], at=(x, y, z0), rot=(0, math.atan(lx), 0), n=6, col=P["lilac_lo"] * .9, hi="petal_violet", lo=P["lilac_lo"] * .8); rows = 7
        for i in range(rows):
            t = i / rows; n = (6, 6, 5, 5, 4, 4, 3)[i]; q = r * (.80 - .55 * t ** 1.3) * (.8 if i == 0 else 1); z = z0 + .15 + (h - z0 - .45) * t
            for j in range(n): a = TAU * (j + .5 * (i % 2)) / n + x; d = V((cos(a), sin(a), 0)); spade(m, ax(z + .1) + d * q, d * .5 + V((0, 0, .8)), d + V((0, 0, .15)), r * (1.25 - .55 * t), .5 + .4 * t + m.rng.uniform(-.15, .15), .15, vio, True)
        for k in range(2): a = 2.6 * k + x * 2 + .4; bigleaf(m, (x * .85, y * .85, z0 * (.45 + .3 * k)), (cos(a), sin(a), .6), 1.0, .4)
    for i in range(9): a = i * TAU / 9 + m.rng.uniform(-.2, .2); bigleaf(m, (cos(a) * .4, sin(a) * .4, -.05), (cos(a), sin(a), .75 if i % 2 else .4), m.rng.uniform(1.4, 1.75), .55)
    return m
def sunflowers():
    m = Model("Sunflowers", 8).on("Leaves")
    for x, y, h, r, tx in ((0, .4, 6.6, 1.35, .1), (-1.75, -.2, 5.0, 1.12, -.35), (1.7, -.4, 4.1, 1.0, .4)):
        n = V((tx, -1, .38)).normalized(); top = V((x + tx * .3, y - .1, h)); hd = top + n * .32 + V((0, 0, .1)); m.tube([(x * .7, y * .7, -.2), (x * .95, y + .12, h * .5), (x + tx * .15, y + .18, h * .9), top + V((0, 0, .12))], [.2, .16, .14, .12], 5, "grass", hi="grass", lo="grass_lo"); _, u, s = frame(n, (0, 0, 1))
        for ring, (cnt, k, z, cc) in enumerate(((11, 1.0, .0, "petal_yellow"), (11, .84, .1, mix(P["petal_yellow"], P["gold_hi"], .2)))):
            for j in range(cnt):
                a = TAU * (j + .5 * ring) / cnt; d = u * cos(a) + s * sin(a); e = n.cross(d); w = r * .23; p = hd + n * z * r; C = c(cc); q = r * k * m.rng.uniform(.95, 1.06)
                raw(m, [p + d * r * .3, p + d * q * .68 + e * w + n * .1 * r, p + d * q + n * .02, p + d * q * .68 - e * w + n * .1 * r], [[0, 1, 2], [0, 2, 3]], [P["gold"], C, mix(C, P["gold_hi"], .5), C * .95])
        M = Matrix.Translation(hd - n * .12) @ n.to_track_quat("Z", "Y").to_matrix().to_4x4(); pr = [(r * .1, -.12), (r * .4, 0), (r * .47, r * .2), (r * .3, r * .32), (0, r * .34)]; t = Model("t"); t.lathe(pr, n=9, col="bark"); L = t.L["Main"]
        raw(m, [M @ V(v) for v in L["v"]], L["f"], [P["leaf_lo"] if i < 9 else P["leaf"] if i < 18 else P["bark_lo"] if i < 27 else P["bark"] if i < 36 else P["bark_hi"] for i in range(len(L["v"]))])
        for k, f in enumerate((.26, .42, .58, .72) if h > 4.5 else (.3, .5, .68)): a = k * 2.5 + x + .5; bigleaf(m, (x * (.7 + .28 * min(f * 2, 1)), y + .1, h * f), (cos(a), sin(a) - .15, .35), 1.75 - .5 * f, 1.15 - .3 * f, droop=.5)
    blades(m, 9, 1.4, .4, 1.6, .5); return m
YEL = P["petal_yellow"]; TUL = mix(P["pink"], P["red"], .28)
def tulips():
    m = Model("Tulips", 3).on("Leaves")
    for x, y, h, col, hi, lo in ((0, .4, 2.5, TUL, mix(P["pink_hi"], P["white"], .2), P["pink_lo"]), (-1.1, .1, 2.05,  YEL, "gold_hi", mix(P["petal_yellow"], P["gold"], .5)), (1.1, .25, 2.15,  YEL, "gold_hi", mix(P["petal_yellow"], P["gold"], .5)), (-.45, -.7, 1.6, TUL, mix(P["pink_hi"], P["white"], .2), P["pink_lo"]), (.75, -.75, 1.45, TUL, mix(P["pink_hi"], P["white"], .2), P["pink_lo"])):
        t = V((x * .12, y * .1 - .05, 0)); p = V((x, y, h)) + t; stem(m, (x * .8, y * .8, -.1), p + V((0, 0, .08)), .08); C, H, Lo = c(col), c(hi), c(lo); ya = m.rng.random(); ax = V((t.x, t.y, 1)).normalized(); r = .46
        ring = lambda n, q, z, o=0: [p + ax * z + V((cos(ya + TAU * (i + o) / n) * q, sin(ya + TAU * (i + o) / n) * q, 0)) for i in range(n)]
        raw(m, ring(6, .1, 0) + ring(6, r, .3) + ring(6, r * .96, .68) + ring(6, r * .8, 1.12, .5) + [p + ax * .55], [[i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i] for i in range(6)] + [[6 + i, 6 + (i + 1) % 6, 12 + (i + 1) % 6, 12 + i] for i in range(6)] + [[12 + i, 12 + (i + 1) % 6, 18 + i] for i in range(6)] + [[12 + (i + 1) % 6, 12 + i, 24] for i in range(6)], [Lo] * 6 + [mix(Lo, C, .8), C] * 3 + [mix(C, H, .35), C] * 3 + [H] * 6 + [Lo * .85])
        for k in range(2): a = ya * 6 + k * 3.0; bigleaf(m, (x * .8 + cos(a) * .08, y * .8 + sin(a) * .08, -.08), (cos(a) * .42, sin(a) * .42, 1), h * m.rng.uniform(.62, .78), .46, n=(cos(a), sin(a), .25), droop=-.12, col=("grass_lo", "leaf", "leaf_hi"))
    blades(m, 6, .9, .3, 1.2, .4); return m
def mushrooms():
    m = Model("Mushrooms", 2)
    for x, y, h, r, tx, n in ((0, .2, 2.3, 1.25, -.06, 10), (1.35, -.35, 1.45, .85, .16, 8), (-1.1, -.55, 1.0, .68, -.2, 7)):
        rot = (.06, tx, 0); M = mat((x, y, 0), rot); m.lathe([(r * .36, -.25), (r * .38, h * .12), (r * .24, h * .5), (r * .26, h * .86)], (x, y, 0), rot, 6, "cream", lo="cream_lo", hi="white")
        m.lathe([(r * .2, h * .84), (r * .9, h * .74)], (x, y, 0), rot, n, "cream_lo", lo="stone_lo", hi="cream_lo"); prof = [(.9, -.02), (1.02, .12), (.94, .42), (.62, .74), (0, .9)]; b = h * .74; m.lathe([(r * a, b + r * z) for a, z in prof], (x, y, 0), rot, n, "red", lo=P["red"] * np.array([.78, .7, .85]), hi=mix(P["red"], [1, .8, .7], .3))
        for i, (a, f) in enumerate([(-1.5, .30), (-2.5, .52), (-.6, .5), (.5, .32), (1.6, .45), (2.9, .3), (-1.5, .8)][:7 if r > 1 else 5]):
            q, z = (.99 - .19 * f if f < .5 else .895 - .6 * (f - .5)), .12 + .78 * f; q, z = np.interp(f, (0, .4, .8, 1), (1.02, .94, .62, 0)), np.interp(f, (0, .4, .8, 1), (.12, .42, .74, .9)); nr = V((cos(a) * (.98 - .75 * f), sin(a) * (.98 - .75 * f), .2 + .85 * f)).normalized(); p = V((cos(a) * q * r, sin(a) * q * r, b + z * r)); _, u, s = frame(nr, (0, .1, 1)); k = r * (.2 if i % 2 else .155)
            rg = [M @ (p + (u * cos(j * TAU / 5) + s * sin(j * TAU / 5)) * k - nr * .03) for j in range(5)] + [M @ (p + (u * cos(j * TAU / 5) + s * sin(j * TAU / 5)) * k * .7 + nr * r * .07) for j in range(5)]; bm = bmesh.new(); vs = [bm.verts.new(v) for v in rg]; [bm.faces.new([vs[j], vs[(j + 1) % 5], vs[5 + (j + 1) % 5], vs[5 + j]]) for j in range(5)]; bm.faces.new(vs[5:]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add(bm, "cream", lo="cream", hi="white")
    m.on("Leaves"); blades(m, 5, .95, .32, .4, .4, (-.2, -1.0)); blades(m, 4, .9, .32, .35, .4, (1.0, .7)); blades(m, 4, .8, .3, .3, .4, (-1.5, .35)); return m
def clover():
    m = Model("Clover", 5).on("Leaves"); N = 13; vs = [(0, 0, .12)] + [(cos(TAU * i / N) * (1.75 + .3 * sin(i * 2.1)), sin(TAU * i / N) * (1.5 + .28 * cos(i * 1.7)), -.04) for i in range(N)]; raw(m, vs, [[0, 1 + i, 1 + (i + 1) % N] for i in range(N)], [mix(P["leaf"], P["leaf_lo"], .3)] + [mix(P["leaf"], P["leaf_lo"], .45)] * N)
    for i in range(22):
        a = i * 2.39996; q = 1.75 * math.sqrt((i + .3) / 22); x, y = cos(a) * q, sin(a) * q * .87; z = .34 - .1 * q + m.rng.uniform(0, .14); k = m.rng.uniform(.36, .48); t = m.rng.uniform(.4, .85); ya = m.rng.random() * TAU; A = ramp3("leaf_lo", "leaf", "leaf_hi", t)
        for j in range(3):
            b = ya + TAU * j / 3; d = V((cos(b), sin(b), .12)); s = V((-sin(b), cos(b), 0)); p = V((x, y, z)); raw(m, [p, p + d * k * .75 + s * k * .52 + V((0, 0, .05)), p + d * k + s * k * .24, p + d * k * .86, p + d * k - s * k * .24, p + d * k * .75 - s * k * .52 + V((0, 0, .05))], [[0, 1, 2, 3], [0, 3, 4, 5]], [A * .8, A, mix(A, P["leaf_hi"], .3), mix(A, P["leaf_hi"], .55), mix(A, P["leaf_hi"], .3), A * .95])
    for x, y, h in ((.7, -.55, .75), (-.85, .1, .85), (.15, .75, .7)): stem(m, (x, y, 0), (x, y - .05, h), .05); m.lathe([(0, 0), (.2, .07), (.25, .2), (.15, .36), (0, .4)], (x, y - .05, h - .05), n=7, col="petal_white", lo="blossom", hi="white")
    return m
# ---------------------------------------------------------------- climbers (back on the wall at y = 0, front to -Y)
VINE = (mix(P["leaf_lo"], P["vine"], .15), "vine", "vine_hi")
def vines(name, seed, lens, flowers=()):
    m = Hang(name, seed).on("Leaves"); n = len(lens); W = 7.0; X = lambda i: -W / 2 + W * i / (n - 1)
    for i, ln in enumerate(lens):
        x = X(i); fr = (i % 2) * .22; sw = m.rng.uniform(-.35, .35); at = lambda t: x + sw * sin(t * 2.6); K = 4; vs, cs = [], []
        for j in range(K + 1): t = j / K; w = (.62, .58, .5, .38, .08)[j]; y = -.06 - fr * .5; vs += [(at(t) - w, y, -.4 - t * (ln * .95 - .35)), (at(t) + w, y, -.4 - t * (ln * .95 - .35))]; cs += [mix(P["leaf_lo"], P["vine"], .3 - .3 * t)] * 2
        raw(m, vs, [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(K)], cs); q = max(3, int(ln / .92))
        for j in range(q):
            t = (j + .35) / q; z = -t * ln; tip = t > .88; sd = (1 if j % 2 else -1) * (.36 if not tip else .1); k = 1.62 * (1 - .42 * t ** 3) * m.rng.uniform(.88, 1.12)
            spade(m, (at(t) + sd, -.24 - fr - .16 * sin(t * 3), z - .12), (sd * .4, -1, .12), (sd * 1.3 + m.rng.uniform(-.25, .25), 0, -1), k, .74 - .46 * t + fr * .5 + m.rng.uniform(-.2, .2), .2, VINE)
    for i in range(12): x = -3.75 + 7.5 * i / 11; spade(m, (x, -.42, -.42 - .16 * (i % 2)), (0, -1, .8), (m.rng.uniform(-.5, .5), 0, -1), 1.6, .82 + m.rng.uniform(-.12, .12), .22, VINE)
    for x, z, r in flowers: head(m, (x, -.95, z), (x * .06, -1, .3), r, "blossom", 5, inner="blossom_lo", point=.8, w=1.05)
    return m
def vines_a(): return vines("VinesA", 3, (3.4, 6.6, 9.4, 5.6, 7.4, 11.2, 8.2, 4.8, 3.0))
def vines_b(): return vines("VinesB", 8, (4.6, 8.4, 6.2, 11.6, 13.4, 8.6, 5.4, 7.2, 3.8), ((-2.7, -2.4, .55), (-1.0, -5.6, .5), (.5, -1.9, .52), (1.15, -7.4, .48), (2.7, -3.6, .55), (-1.95, -3.2, .42)))
def ivy():
    m = Model("IvyPatch", 6).on("Leaves"); stems = [((0, 0), (-.2, 2.4), (.4, 4.6), (.1, 6.6)), ((-.7, 0), (-1.4, 1.7), (-1.9, 3.4), (-2.6, 4.7)), ((.8, 0), (1.5, 1.5), (1.9, 3.1), (2.7, 4.2)), ((-1.6, 0), (-2.3, .9), (-2.7, 1.8), (-2.9, 2.5)), ((1.7, 0), (2.3, .7), (2.7, 1.3), (2.9, 1.9)), ((.2, 1.8), (-.4, 3.4), (-1.0, 4.8), (-1.3, 5.7)), ((.4, 2.2), (1.0, 3.6), (1.3, 4.7), (1.7, 5.5))]; put = []
    for s in stems:
        m.tube([(x, -.1, z) for x, z in s], [.13, .1, .08, .05], 3, **BARK); wid = [.9, .8, .55, .1]; vs, cs = [], []
        for (x, z), w in zip(s, wid): vs += [(x - w, -.07, z), (x + w, -.07, z)]; cs += [mix(P["leaf_lo"], P["vine"], .12 + z * .02)] * 2
        k0 = len(put); raw(m, [(x, y - .012 * stems.index(s), z) for x, y, z in vs], [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(3)], cs); L = sum(math.dist(a, b) for a, b in zip(s, s[1:])); q = int(L / .36)
        for j in range(q + 1):
            t = j / q * 2.999; i = int(t); f = t - i; x = s[i][0] * (1 - f) + s[i + 1][0] * f; z = s[i][1] * (1 - f) + s[i + 1][1] * f; w = (wid[i] * (1 - f) + wid[i + 1] * f) * .85; put.append((x + (1 if j % 2 else -1) * w * m.rng.uniform(.4, 1), z, w))
    kept = []
    for x, z, w in sorted(put, key=lambda p: m.rng.random()):
        if all(math.hypot(x - a, z - b) > .50 for a, b in kept): kept.append((x, z))
    for x, z in kept: spade(m, (x, -.24 - m.rng.uniform(0, .14), max(z, .5)), (x * .05, -1, .15), (x * .28 + m.rng.uniform(-.45, .45), 0, -1), m.rng.uniform(1.05, 1.4) * (1 - .035 * z), .10 + z * .11 + m.rng.uniform(-.12, .2), .22, VINE)
    L = m.L["Leaves"]; L["v"] = [(x, min(y, -.02), z) for x, y, z in L["v"]]; return m
# ---------------------------------------------------------------- water plants, log
def lily_pads():
    m = Model("LilyPads", 5)
    for i, (x, y, r, ya) in enumerate(((-1.5, .7, 1.75, -.9), (1.7, 1.2, 1.45, 3.6), (1.1, -1.5, 1.25, -2.2), (-1.3, -2.1, .95, 1.2))):
        N = 13; g = .28; an = [ya + g + (TAU - 2 * g) * j / (N - 1) for j in range(N)]; z = .10 + .015 * i; vs = [(x + cos(ya) * r * .12, y + sin(ya) * r * .12, z)] + [(x + cos(a) * r * .8, y + sin(a) * r * .8, z) for a in an] + [(x + cos(a) * r, y + sin(a) * r, z + .09) for a in an] + [(x + cos(a) * r * .93, y + sin(a) * r * .93, 0) for a in an]; A = P["leaf"]; B = mix(A, P["leaf_hi"], .4)
        raw(m, vs, [[0, 1 + j, 2 + j] for j in range(N - 1)] + [[1 + j, 1 + N + j, 2 + N + j, 2 + j] for j in range(N - 1)] + [[1 + N + j, 1 + 2 * N + j, 2 + 2 * N + j, 2 + N + j] for j in range(N - 1)], [mix(A, P["leaf_lo"], .35)] + [A if j % 2 else mix(A, B, .5) for j in range(N)] + [P["leaf_hi"] if j % 2 else B for j in range(N)] + [P["leaf_lo"]] * N)
    for x, y, r, z in ((-1.35, .85, .95, .15), (1.25, -1.45, .75, .17)):
        for ring, (n, k, e, cc) in enumerate(((8, 1.0, .35, "blossom"), (7, .82, .85, "blossom"), (5, .55, 1.6, "blossom_hi"))):
            for j in range(n): a = TAU * (j + .5 * ring) / n + ring; d = V((cos(a), sin(a), e)).normalized(); s = V((-sin(a), cos(a), 0)); p = V((x, y, z)); w = r * k * .26; C = c(cc); raw(m, [p + d * r * .1, p + d * r * k * .6 + s * w, p + d * r * k + V((0, 0, .06)), p + d * r * k * .6 - s * w], [[0, 1, 2], [0, 2, 3]], [P["blossom_lo"], C, P["blossom_hi"], C * .96])
        m.ball((r * .2, r * .2, r * .22), (x, y, z + r * .25), col="petal_yellow", sub=1, lo="gold")
    return m
def cattails():
    m = Model("Cattails", 7).on("Leaves")
    for x, y, h, tx in ((0, .2, 6.2, .15), (-.75, -.1, 5.1, -.4), (.8, 0, 5.5, .5), (.35, -.55, 4.2, .3), (-.4, .6, 4.6, -.2)):
        b = V((x * .7, y * .7, -.4)); t = V((x + tx, y, h)); d = (t - V((x * .85, y * .85, h * .5))).normalized(); m.tube([b, (x * .85, y * .85, h * .5), t], [.1, .085, .05], 4, "grass", hi="grass", lo="grass_lo"); p = t - d * 1.75; m.tube([p, p + d * .14, p + d * 1.1, p + d * 1.24], [.12, .27, .27, .1], 7, "bark", hi="bark_hi", lo="bark_lo")
    for i in range(14): a = i * 2.39996; q = .25 + .06 * i; h = 4.6 * m.rng.uniform(.62, 1.05); gblade(m, (cos(a) * q, sin(a) * q * .8, -.3), h, m.rng.uniform(.36, .48), (cos(a) * 1.25, sin(a) * .95), yaw=a + 1.57 + m.rng.uniform(-.4, .4), col="leaf", hi="leaf_hi", lo="leaf_lo")
    return m
def log():
    m = Model("FallenLog", 11); N = 9; R = [(1.28, -4.5), (1.12, -4.1), (1.02, -1.5), (1.08, 1.2), (1.0, 3.6), (1.16, 4.3)]; zc = .98; rg = m.rng; k = [1 + .05 * (-1) ** j + rg.uniform(-.03, .03) for j in range(N)]; bend = lambda x: .16 * sin(x * .7)
    def ring(r, x, off=0): return [V((x + (.18 * sin(j * 2.2) if off else 0), bend(x) + cos(j * TAU / N) * r * k[j], zc + sin(j * TAU / N) * r * k[j])) for j in range(N)]
    def skin(rings, cols, flip=False):
        bm = bmesh.new(); vs = [[bm.verts.new(p) for p in r] for r in rings]
        for a, b in zip(vs, vs[1:]):
            for j in range(N): q = [a[j], a[(j + 1) % N], b[(j + 1) % N], b[j]]; bm.faces.new(q[::-1] if flip else q)
        return bm
    bm = skin([ring(r, x, abs(x) > 4.2) for r, x in R], 0, True); m.add(bm, "bark", hi="bark_hi", lo="bark_lo", smooth=False)
    for s, (r, x) in ((-1, R[0]), (1, R[-1])):      # both ends: pale cut wood around a dark hollow
        m.add(skin([ring(r, x, 1), ring(r * .72, x, 1)], 0, s > 0), "wood", hi="wood_hi", lo="wood_lo"); m.add(skin([ring(r * .72, x, 1), ring(r * .62, x - s * 1.6)], 0, s > 0), "bark_lo", hi="bark", lo=P["bark_lo"] * .7)
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p) for p in ring(r * .62, x - s * 1.6)]); (f.normal_update(), f.normal_flip() if f.normal.x * s < 0 else 0); m.add(bm, P["bark_lo"] * .62, hi=P["bark_lo"] * .62, lo=P["bark_lo"] * .55)
    m.tube([(1.9, -.4, 1.5), (2.3, -1.1, 2.2), (2.45, -1.35, 2.75)], [.42, .33, .27], 6, **BARK)
    MO = mix(P["leaf"], P["grass"], .5)
    for x, y, r in ((-2.9, .1, (1.1, .9, .34)), (-1.9, -.3, (.8, .72, .3)), (-3.4, -.55, (.55, .5, .3)), (.5, -.1, (1.0, .85, .3)), (1.1, -.5, (.55, .5, .28)), (3.4, .15, (.72, .8, .27))): m.ball(r, (x, y + bend(x), zc + .95 - .42 * y * y), (-y * .9, 0, 0), col=MO, hi=mix(P["grass"], P["grass_hi"], .55), lo="leaf_lo", sub=2 if r[0] > .9 else 1)
    x, y, z = -.95, -.55, zc + .72; m.lathe([(.17, -.1), (.13, .35), (.14, .62)], (x, y, z), (.25, 0, 0), 6, "cream", lo="cream_lo"); m.lathe([(.12, .6), (.5, .52), (.55, .62), (.4, .88), (0, 1.02)], (x, y, z), (.25, 0, 0), 9, "red", lo="cream_lo", hi=mix(P["red"], [1, .8, .7], .3))
    m.on("Leaves"); blades(m, 6, 1.2, .36, .45, .45, (-3.2, -1.25)); blades(m, 5, 1.0, .34, .4, .45, (.9, -1.3)); blades(m, 5, 1.2, .36, .4, .45, (3.4, 1.25)); return m
main("nature", px=int(os.environ.get("PX", 380)), views=eval(os.environ.get("VIEWS", "((-28, 22),)")), makers=dict(OakBig=oak_big, OakMid=oak_mid, OakYoung=oak_young, OakTall=oak_tall, BlossomBig=blossom_big, BlossomMid=blossom_mid, Pine=pine, BushRound=bush_round, BushLow=bush_low, BushFlower=bush_flower, Hedge=hedge,
    GrassTuftA=tuft_a, GrassTuftB=tuft_b, GrassLong=grass_long, Fern=fern, FlowersYellow=f_yellow, FlowersWhite=f_white, FlowersViolet=f_violet, FlowersPink=f_pink, FlowersBlue=f_blue, Lupine=lupine, Sunflowers=sunflowers, Tulips=tulips, Mushrooms=mushrooms, Clover=clover,
    VinesA=vines_a, VinesB=vines_b, IvyPatch=ivy, LilyPads=lily_pads, Cattails=cattails, FallenLog=log))
