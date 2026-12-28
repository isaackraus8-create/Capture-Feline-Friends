# Shared builders for the map models (owner's style references, 2026-12-22): chunky bevelled shapes with light edges, leaf-clump
# foliage, hand-painted looking gradients. No textures: every colour is baked into the mesh (vertex colours, sRGB as they are,
# like the cats), with soft shading in corners. 1 Blender unit = 1 stud, Z up, a model stands on z = 0 with its FRONT toward -Y
# (Roblox: x = x, y = z, z = -y, so the front looks to +Z). Run: blender -b -t 2 -P <file>.py -- <Name> ... [--sheet]
import bpy, bmesh, sys, os, json, math, random, numpy as np
from mathutils import Vector as V, Matrix, Euler, noise
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def hx(s): s = s.lstrip("#"); return np.array([int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def mix(a, b, t): return np.asarray(a) * (1 - t) + np.asarray(b) * t
# the one palette of the whole map; use these names, never loose colours
P = {k: hx(v) for k, v in dict(
    grass="6CCB52", grass_hi="A6E667", grass_lo="3E9E4C", leaf="58B84E", leaf_hi="A3E063", leaf_lo="2F7F4C", leaf_teal="3FA98A", leaf_teal_hi="8FE0B0", pine="2F8F7A", pine_hi="7FD6B0",
    blossom="FFA9CF", blossom_hi="FFDCEB", blossom_lo="DD6FA8", bark="8A5A48", bark_hi="B98262", bark_lo="5A3A3C", wood="B07A4E", wood_hi="D9A871", wood_lo="7A4E3A", vine="6FCF4A", vine_hi="B2EE6A",
    rock="9A93AE", rock_hi="D2CCDC", rock_lo="655F85", stone="D8D2DC", stone_hi="F6F1F2", stone_lo="A79FBC", path="F2DFC4", path_hi="FFF3DF", path_lo="D3B79C", soil="A9714F", soil_lo="7C4D3E",
    pink="F58CC0", pink_hi="FFC0DE", pink_lo="CE5E9D", cream="FFF4EC", cream_lo="E3D2DC", blue="A9CDF2", blue_hi="D5E9FF", blue_lo="7FA3DB", lilac="C3AEEF", lilac_hi="E3D7FF", lilac_lo="9579CE",
    iron="4B4A68", iron_hi="7C7AA0", iron_lo="2F2D48", gold="FFCB57", gold_hi="FFE9A0", gold_lo="D8913A", glow="FFF0B8", water="58C4F0", water_hi="C8F4FF", water_lo="3285D6", foam="F4FDFF",
    white="FFFFFF", petal_white="FFFDF6", petal_yellow="FFD95A", petal_violet="A98BF0", petal_blue="7FB6FF", red="F0637A", glass="9FD4F5").items()}
def c(x): return P[x] if isinstance(x, str) and x in P else hx(x) if isinstance(x, str) else np.asarray(x, float)
class Model:
    """Geometry in named layers; each layer becomes one MeshPart (one draw), so keep layers few: split only what must be tinted,
    glow (Neon), be see-through or move by script. ramp: lo/hi colours over the model's height."""
    def __init__(s, name, seed=1): s.name = name; s.L = {}; s.rng = random.Random(seed); s.layer = "Main"; s.flags = {}
    def on(s, layer, **flags): s.layer = layer; s.flags.setdefault(layer, {}).update(flags); return s      # flags go to Studio: material="Neon", transparency=.3, ao=False, collide=True ...
    def add(s, bm, col, hi=None, lo=None, M=None, smooth=False, tag=None, edge=.5):
        """bm: bmesh (freed here). col base, lo..hi = gradient over THIS piece's height (default: a little darker below, lighter on top); edge: how much bevel faces (tag layer) lighten"""
        if M is not None: bm.transform(M)
        bm.normal_update(); bm.verts.index_update(); bm.verts.ensure_lookup_table(); col = c(col); lo_ = c(lo) if lo is not None else col * np.array([.80, .78, .88]); hi_ = c(hi) if hi is not None else mix(col, [1, 1, 1], .22)
        zs = [v.co.z for v in bm.verts]; z0, z1 = min(zs), max(zs); L = s.L.setdefault(s.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); L["v"] += [tuple(v.co) for v in bm.verts]; tg = bm.faces.layers.int.get("edge")
        for f in bm.faces:
            L.setdefault("t", {})[len(L["f"])] = tuple(float(x) for x in col)
            L["f"].append([b + v.index for v in f.verts]); L["s"].append(smooth); cs = []
            for v in f.verts:
                t = (v.co.z - z0) / max(z1 - z0, 1e-6); k = mix(lo_, col, t * 2) if t < .5 else mix(col, hi_, t * 2 - 1)
                if tg and f[tg]: k = mix(k, hi_, edge)
                cs.append(k)
            L["c"].append(cs)
        bm.free(); return s
    # ---- solids ----
    def box(s, size, at=(0, 0, 0), rot=(0, 0, 0), col="stone", bevel=.12, taper=1.0, wob=0, **k):
        """at = middle of the bottom face; taper: top size / bottom size; wob: hand-made unevenness"""
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        for v in bm.verts:
            t = taper if v.co.z > 0 else 1; v.co = V((v.co.x * size[0] * t, v.co.y * size[1] * t, (v.co.z + .5) * size[2]))
            if wob: v.co += V([s.rng.uniform(-wob, wob) for _ in range(3)])
        bevel_(bm, min(bevel, min(size) * .45)); return s.add(bm, col, M=mat(at, rot), **k)
    def cyl(s, r, h, at=(0, 0, 0), rot=(0, 0, 0), r2=None, n=12, col="stone", bevel=.1, **k):
        r2 = r if r2 is None else r2; b = min(bevel, h * .4, max(r, r2) * .4); pr = [(0, 0), (r - b, 0), (r, b), (r2, h - b), (max(r2 - b, 0), h), (0, h)] if bevel else [(0, 0), (r, 0), (r2, h), (0, h)]
        return s.lathe(pr, at, rot, n, col, **k)
    def lathe(s, prof, at=(0, 0, 0), rot=(0, 0, 0), n=16, col="stone", smooth=True, sx=1, sy=1, **k):
        """prof: (radius, height) from bottom to top"""
        bm = bmesh.new(); rings = [[bm.verts.new((r * math.cos(6.28318 * i / n) * sx, r * math.sin(6.28318 * i / n) * sy, z)) for i in range(n)] if r > 1e-5 else [bm.verts.new((0, 0, z))] for r, z in prof]
        for a, b in zip(rings, rings[1:]):
            for i in range(n):
                q = [a[i % len(a)], a[(i + 1) % len(a)], b[(i + 1) % len(b)], b[i % len(b)]]; q = list(dict.fromkeys(q))
                if len(q) > 2: bm.faces.new(q)
        return s.add(bm, col, M=mat(at, rot), smooth=smooth, **k)
    def ball(s, r, at=(0, 0, 0), rot=(0, 0, 0), col="stone", sub=2, **k):
        """at = middle; r: number or (x, y, z)"""
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); r = (r, r, r) if np.isscalar(r) else r; bm.transform(Matrix.Diagonal((*r, 1))); k.setdefault("smooth", True); return s.add(bm, col, M=mat(at, rot), **k)
    def tube(s, pts, rad, n=8, col="bark", smooth=True, **k):
        """a bent, tapering limb through pts; rad: number or one per point"""
        pts = [V(p) for p in pts]; rad = [rad] * len(pts) if np.isscalar(rad) else rad; bm = bmesh.new(); rings = []; up = None
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); up = (V((1, 0, 0)) if abs(d.x) < .8 else V((0, 1, 0))) if up is None else up; x = (up - d * up.dot(d)).normalized(); up = x; y = d.cross(x)
            rings.append([bm.verts.new(p + (x * math.cos(6.28318 * j / n) + y * math.sin(6.28318 * j / n)) * rad[i]) for j in range(n)])
        for a, b in zip(rings, rings[1:]):
            for j in range(n): bm.faces.new([a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]])
        bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1]); return s.add(bm, col, smooth=smooth, **k)
    def slab(s, outline, h, at=(0, 0, 0), rot=(0, 0, 0), col="path", bevel=.12, **k):
        """a flat shape pushed up by h: outline = (x, y) points counter-clockwise (convex or not)"""
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in outline]); f.normal_update()
        if f.normal.z > 0: f.normal_flip()
        e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "z", h) for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bevel_(bm, min(bevel, h * .45), top=True); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); return s.add(bm, col, M=mat(at, rot), **k)
    def rock(s, size, at=(0, 0, 0), rot=(0, 0, 0), col="rock", cuts=5, bevel=.07, taper=.78, skew=.10, seed=None, **k):
        """chunky block of stone: a leaning, tapering box with corners cut off by planes and wide light bevels. at = middle of the bottom"""
        r = random.Random(s.rng.random() if seed is None else seed); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); lx, ly = r.uniform(-skew, skew), r.uniform(-skew, skew)
        for v in bm.verts:
            t = taper if v.co.z > 0 else 1; v.co = V((v.co.x * t + (lx if v.co.z > 0 else 0) + r.uniform(-.06, .06), v.co.y * t + (ly if v.co.z > 0 else 0) + r.uniform(-.06, .06), v.co.z + (r.uniform(-.10, .06) if v.co.z > 0 else 0)))
        for i in range(cuts):
            a = r.uniform(0, 6.283) if i > 1 else i * 3.1416 + r.uniform(-.6, .6) + .8; n = V((math.cos(a), math.sin(a), r.choice((r.uniform(.5, 1.3), r.uniform(-.1, .25))))).normalized(); d = max(v.co.dot(n) for v in bm.verts) - r.uniform(.08, .24)
            g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=n * d, plane_no=n, clear_outer=True); e = [x for x in g["geom_cut"] if isinstance(x, bmesh.types.BMEdge)]
            if len(e) > 2: bmesh.ops.holes_fill(bm, edges=e)
        bmesh.ops.dissolve_degenerate(bm, dist=.02, edges=bm.edges); lo = [min(v.co[i] for v in bm.verts) for i in range(3)]; hi = [max(v.co[i] for v in bm.verts) for i in range(3)]
        for v in bm.verts: v.co = V(((v.co.x - (lo[0] + hi[0]) / 2) / (hi[0] - lo[0]) * size[0], (v.co.y - (lo[1] + hi[1]) / 2) / (hi[1] - lo[1]) * size[1], (v.co.z - lo[2]) / (hi[2] - lo[2]) * size[2]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bevel_(bm, min(size) * bevel)
        if isinstance(col, str) and col + "_hi" in P: k.setdefault("hi", col + "_hi"); k.setdefault("lo", col + "_lo")
        return s.add(bm, col, M=mat(at, rot), **k)
    # ---- plants ----
    def leaves(s, at, r, n=260, size=1.1, col="leaf", hi="leaf_hi", lo="leaf_lo", core=True, flat=.0, shape=.55, up=.35, inner=.86):
        """a leaf clump: dark core and n pointed leaves lying over it like shingles, light where the sun is. r: number or (x, y, z)"""
        r = np.array([r] * 3 if np.isscalar(r) else r, float); at = np.array(at, float); C, H, Lo = c(col), c(hi), c(lo); rg = s.rng
        if core: bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); bm.transform(Matrix.Translation(V(at)) @ Matrix.Diagonal((*(r * inner), 1))); s.add(bm, mix(Lo, C, .35), hi=mix(C, H, .15), lo=Lo * .82, smooth=True)
        L = s.L.setdefault(s.layer, dict(v=[], f=[], c=[], s=[]))
        for i in range(n):
            z = 1 - 2 * (i + .5) / n
            if z < -.75 + flat: continue
            a = i * 2.39996 + rg.uniform(-.3, .3); q = math.sqrt(1 - z * z); d = np.array([q * math.cos(a), q * math.sin(a), z]); nr = d / r; nr /= np.linalg.norm(nr); p = at + d * r * rg.uniform(.9, 1.04)
            down = np.array([0, 0, -1.0]) - nr * -nr[2]; ln = np.linalg.norm(down); down = down / ln if ln > .15 else np.array([math.cos(a), math.sin(a), 0]); tw = rg.uniform(-.7, .7); sd = np.cross(nr, down); dr = down * math.cos(tw) + sd * math.sin(tw); sd = np.cross(nr, dr); k = size * rg.uniform(.75, 1.2); dr = dr + nr * up
            b = len(L["v"]); L["v"] += [tuple(p - dr * k * .45), tuple(p + sd * k * shape * .5 + nr * k * .10), tuple(p + dr * k * .6), tuple(p - sd * k * shape * .5 + nr * k * .10)]; t = np.clip(.5 + .42 * d[2] + .18 * (d[0] * .5 - d[1] * .5) + rg.uniform(-.14, .14), 0, 1); k1 = mix(Lo, C, t * 2) if t < .5 else mix(C, H, t * 2 - 1)
            L["f"] += [[b, b + 1, b + 2], [b, b + 2, b + 3]]; L["s"] += [False, False]; m1 = mix(k1, H, .20); L["c"] += [[k1 * .88, k1, m1], [k1 * .88, m1, k1 * .95]]; s.flags.setdefault(s.layer, {})["two"] = True
        return s
    def blade(s, at, h, w=.3, lean=(0, 0), col="grass", hi="grass_hi", lo="grass_lo", yaw=0):
        """a bent grass blade / long leaf, 3 pieces, two-sided"""
        ca, sa = math.cos(yaw), math.sin(yaw); L = s.L.setdefault(s.layer, dict(v=[], f=[], c=[], s=[])); b = len(L["v"]); lx, ly = lean; q = []
        for t, ww in ((0, .8), (.45, 1), (1, 0)):
            x, y, z = at[0] + lx * t * t, at[1] + ly * t * t, at[2] + h * (t - .12 * t * t * math.hypot(lx, ly) / max(h, .1)); q += [(x - ca * w * ww / 2, y - sa * w * ww / 2, z), (x + ca * w * ww / 2, y + sa * w * ww / 2, z)] if ww else [(x, y, z)]
        L["v"] += q; A, B, D = c(lo), c(col), c(hi); L["f"] += [[b, b + 1, b + 3, b + 2], [b + 2, b + 3, b + 4]]; L["c"] += [[A, A, B, B], [B, B, D]]; L["s"] += [False] * 2; s.flags.setdefault(s.layer, {})["two"] = True; return s
    def flower(s, at, r=.5, petals=5, col="petal_white", mid="petal_yellow", stem=1.2, tilt=(0, 0)):
        x, y, z = at
        if stem: s.tube([(x, y, z), (x + tilt[0] * .4, y + tilt[1] * .4, z + stem * .6), (x + tilt[0], y + tilt[1], z + stem)], r * .10, 4, "grass", hi="grass", lo="grass_lo")
        M = mat((x + tilt[0], y + tilt[1], z + stem), (-tilt[1] * .5 + .25, tilt[0] * .5, s.rng.random() * 6))
        for i in range(petals): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); bm.transform(Matrix.Rotation(6.28318 * i / petals, 4, "Z") @ Matrix.Translation((r * .58, 0, r * .08)) @ Matrix.Rotation(-.3, 4, "Y") @ Matrix.Diagonal((r * .5, r * 2.0 / petals * .95, r * .12, 1))); s.add(bm, col, M=M, smooth=True, lo=c(col) * .88)
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r * .24); bm.transform(Matrix.Translation((0, 0, r * .12))); return s.add(bm, mid, M=M, smooth=True)
    def paw(s, r, at, rot=(0, 0, 0), h=.15, col="pink", **k):
        """a flat paw print lying in x-y (rot stands it up: (pi/2, 0, 0) faces the front)"""
        M = mat(at, rot)
        for x, y, a, b in ((0, -.22, .50, .40), (-.62, .22, .20, .26), (-.24, .60, .21, .28), (.24, .60, .21, .28), (.62, .22, .20, .26)):
            bm = bmesh.new(); vs = [bm.verts.new((r * (x + a * math.cos(t)), r * (y + b * math.sin(t)), 0)) for t in np.linspace(0, 6.28318, 15)[:-1]]; f = bm.faces.new(vs); e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "z", h) for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bevel_(bm, h * .4, top=True); s.add(bm, col, M=M, **k)
        return s
    # ---- finishing ----
    def objects(s, ao=.55, reach=None):
        """builds the Blender objects, bakes corner shading; returns them"""
        for L in s.L.values(): L["V"] = np.array(L["v"], float)
        allv = np.concatenate([L["V"] for L in s.L.values()]); size = allv.max(0) - allv.min(0); reach = reach or max(1.2, min(9, float(size.max()) * .22)); vs, fs = [], []
        for n, L in s.L.items():
            if s.flags.get(n, {}).get("ao", True) and not s.flags.get(n, {}).get("transparency") and not s.flags.get(n, {}).get("thin"): b = len(vs); vs += [V(v) for v in L["V"]]; fs += [[b + i for i in f] for f in L["f"]]
        g = float(size.max()) * 3; b = len(vs); vs += [V((-g, -g, -.02)), V((g, -g, -.02)), V((g, g, -.02)), V((-g, g, -.02))]; fs.append([b, b + 1, b + 2, b + 3]); tree = BVHTree.FromPolygons(vs, fs); rays = []
        for i in range(14): z = 1 - (i + .5) / 14; a = i * 2.39996; q = math.sqrt(1 - z * z); rays.append(V((q * math.cos(a), q * math.sin(a), z)))
        out = []; s.info = {}; base = tintbase(s) if TINT else None
        for n, L in s.L.items():
            fl = s.flags.get(n, {}); me = bpy.data.meshes.new(s.name + "__" + n); me.from_pydata([tuple(v) for v in L["V"]], [], L["f"]); me.update(); N = np.zeros((len(L["V"]), 3))
            for f, p in zip(L["f"], me.polygons): N[f] += np.array(p.normal) * p.area
            ln = np.linalg.norm(N, axis=1); N[ln > 0] /= ln[ln > 0][:, None]; N[ln == 0] = (0, 0, 1); sh = np.ones(len(N))
            if fl.get("ao", True):
                for i, (p, nn) in enumerate(zip(L["V"], N)):
                    nn = V(nn if not fl.get("two") else nn if nn[2] > -.2 else -nn); q = V((0, 0, 1)).rotation_difference(nn); o = V(p) + nn * .06; hit = 0
                    for d in rays:
                        h = tree.ray_cast(o, q @ d, reach)
                        if h[0] is not None: hit += 1 - h[3] / reach * .7
                    sh[i] = 1 - ao * min(hit / len(rays), 1)
            col = me.color_attributes.new("Color", "FLOAT_COLOR", "CORNER"); buf = np.ones((len(me.loops), 4), np.float32); j = 0; uv = np.zeros((len(me.loops), 2), np.float32); uv[:, 1] = .5; mark = []
            may = base is not None and not (fl.get("transparency") or fl.get("material")); ti = L.get("t", {})
            for i, (f, cs) in enumerate(zip(L["f"], L["c"])):
                mark.append(may and i in ti and fits(ti[i], base))
                if mark[-1]: q = [split(k, base) for k in cs]; cs = [np.ones(3) * g for g, w in q]; uv[j:j + len(f), 0] = [.03 + .94 * w for g, w in q]
                for vi, k in zip(f, cs): a = sh[vi]; buf[j, :3] = np.clip(k * (a + (1 - a) * np.array([.42, .36, .62])), 0, 1); j += 1      # shade leans violet-blue, never gray
            col.data.foreach_set("color", buf.ravel()); me.polygons.foreach_set("use_smooth", L["s"]); lo, hi = L["V"].min(0), L["V"].max(0)
            if any(mark): me.uv_layers.new(name="UVMap").data.foreach_set("uv", uv.ravel())
            me.update()
            for name, keep in ((n, [not q for q in mark]), (n + "_T", mark)):
                if not any(keep): continue
                m2 = me.copy(); m2.name = s.name + "__" + name; L2 = L["V"]
                if not all(keep):
                    bm = bmesh.new(); bm.from_mesh(m2); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[i] for i, q in enumerate(keep) if not q], context="FACES"); bm.to_mesh(m2); bm.free(); L2 = np.array([v.co[:] for v in m2.vertices]); lo, hi = L2.min(0), L2.max(0)
                else: lo, hi = L2.min(0), L2.max(0)
                o = bpy.data.objects.new(s.name + "__" + name, m2); bpy.context.scene.collection.objects.link(o); mid = (lo + hi) / 2; tris = sum(len(f) - 2 for f, q in zip(L["f"], keep) if q)
                s.info[name] = dict(**(dict(tint="%02X%02X%02X" % tuple(int(round(x * 255)) for x in base)) if name != n else {}), tris=tris, size=[round(float(x), 4) for x in (hi - lo)[[0, 2, 1]]], mid=[round(float(mid[0]), 4), round(float(mid[2]), 4), round(float(-mid[1]), 4)], **{k: v for k, v in fl.items() if k not in ("ao",)}); out.append(o)
                if tris > 15000: print("WARN", s.name, name, "has", tris, "triangles (Roblox limit 20000)")
        return out
# ---- one colour the player can change (owner request 2026-12-27) ----
# Every piece has one family of colours (its cloth, paint or wood). Its faces lie, by their U, on a picture that runs from see-through
# to white (out/tint_ramp.png): there the MeshPart's own Color shows, mixed with white by U and darkened by the gray vertex colour. So part.Color = tint looks as before, any other colour repaints it.
# These faces become a MeshPart of their own, <Layer>_T, with one SurfaceAppearance (AlphaMode Overlay, ColorMap = the ramp).
TINT = False
def split(k, b):
    """the gray g and the share of white w for which g * mix(b, white, w) comes nearest to the colour k"""
    k = np.asarray(k, float); W = np.linspace(0, 1, 26)[:, None]; M = b * (1 - W) + W; g = np.clip((M @ k) / (M * M).sum(1), 0, 1); e = np.abs(g[:, None] * M - k).sum(1) + W[:, 0] * .004; i = int(e.argmin()); return float(g[i]), float(W[i, 0])
def fits(k, b):
    g, w = split(k, b); return np.abs(g * (np.asarray(b) * (1 - w) + w) - np.asarray(k)).max() < .075 and w < .86
def tintbase(s):
    """the colour most of the model is painted in; wood, gold and white count less than cloth and paint"""
    A = {}
    for n, L in s.L.items():
        fl = s.flags.get(n, {})
        if fl.get("transparency") or fl.get("material") or n in ("Water", "Pool"): continue
        for i, k in L.get("t", {}).items():
            f = [V(L["v"][j]) for j in L["f"][i]]; A[k] = A.get(k, 0) + sum((f[j] - f[0]).cross(f[j + 1] - f[0]).length / 2 for j in range(1, len(f) - 1))
    if s.flags.get("tint"): return hx(s.flags["tint"]["col"]) if isinstance(s.flags["tint"]["col"], str) else np.asarray(s.flags["tint"]["col"], float)
    NOT = [hx(v) for v in ("3D3560", "4A3F5C", "CFEBFA")]; best, top = None, 0
    def weight(k):
        a = np.array(k); sat = a.max() - a.min(); h = a / max(a.max(), .01)
        if any(np.abs(a - q).max() < .02 for q in NOT): return 0
        if np.abs(a - hx("FFC93C")).max() < .16: return .15            # gold
        if sat < .12: return .3                                         # white, cream, gray
        if h[0] == 1 and .55 < h[1] < .85 and h[2] < .72 and a[0] < .92 and a[2] < .62: return .55      # wood
        return 1.0
    ks = sorted(A, key=lambda k: -A[k] * weight(k))[:8]
    for b in ks:
        if weight(b) == 0: continue
        t = sum(a * weight(k) for k, a in A.items() if fits(k, np.array(b)))
        if t > top * 1.06: best, top = np.array(b), t
    return best
def mat(at=(0, 0, 0), rot=(0, 0, 0), sc=1): return Matrix.Translation(V(at)) @ Euler(rot).to_matrix().to_4x4() @ (Matrix.Diagonal((sc, sc, sc, 1)) if np.isscalar(sc) else Matrix.Diagonal((*sc, 1)))
def bevel_(bm, w, top=False):
    if w <= 1e-4: return
    L = bm.faces.layers.int.new("edge"); [f.__setitem__(L, 0) for f in bm.faces]; bm.normal_update(); es = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > .35 and (not top or sum(v.co.z for v in e.verts) > 1e-3 and abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-3)]
    if es: r = bmesh.ops.bevel(bm, geom=es, offset=w, segments=1, affect="EDGES", profile=.5, clamp_overlap=True); [f.__setitem__(L, 1) for f in r["faces"]]
def export(fname, models):
    """all models into out/<fname>.glb (one MeshPart per layer, named Model__Layer) and out/<fname>.json (sizes, pivots, flags)"""
    bpy.ops.object.select_all(action="DESELECT"); info = {}
    for m, obs in models:
        info[m.name] = m.info
        for o in obs: o.select_set(True)
    p = os.path.join(HERE, "out", fname); bpy.ops.export_scene.gltf(filepath=p + ".glb", export_format="GLB", use_selection=True, export_animations=False, export_yup=True, export_vertex_color="ACTIVE", export_active_vertex_color_when_no_material=True, export_normals=True, export_materials="NONE", export_apply=False)
    json.dump(info, open(p + ".json", "w")); print("KIT", fname, os.path.getsize(p + ".glb") // 1024, "KB", {k: sum(x["tris"] for x in v.values()) for k, v in info.items()}, flush=True)
def sheet(fname, models, cols=4, px=380, views=((-28, 22),)):
    """renders/<fname>.png: every model on its own tile, from the front-left"""
    sc = bpy.context.scene; mt = bpy.data.materials.new("vc"); mt.use_nodes = True; mt.use_backface_culling = bool(os.environ.get("CULL")); nt = mt.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Color"; g = nt.nodes.new("ShaderNodeGamma"); g.inputs[1].default_value = 2.2; nt.links.new(a.outputs[0], g.inputs[0]); nt.links.new(g.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .9; b.inputs["Specular IOR Level"].default_value = .1
    try: sc.render.engine = "BLENDER_EEVEE"
    except TypeError: sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.eevee.taa_render_samples = 8; sc.view_settings.view_transform = "Standard"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs; bg[0].default_value = (.62, .72, .95, 1); bg[1].default_value = .85
    su = bpy.data.lights.new("s", "SUN"); su.energy = 2.6; su.angle = .05; su.color = (1, .94, .84); so = bpy.data.objects.new("s", su); so.rotation_euler = (.75, .25, -.6); sc.collection.objects.link(so); cd = bpy.data.cameras.new("c"); cd.type = "ORTHO"; cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam; sc.render.resolution_x = sc.render.resolution_y = px; T = []
    gm = bpy.data.meshes.new("g"); gm.from_pydata([(-900, -900, -.03), (900, -900, -.03), (900, 900, -.03), (-900, 900, -.03)], [], [(0, 1, 2, 3)]); go = bpy.data.objects.new("g", gm); sc.collection.objects.link(go); q = bpy.data.materials.new("g"); q.use_nodes = True; next(n for n in q.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.22, .52, .16, 1); gm.materials.append(q); go.hide_render = bool(os.environ.get("NOGROUND"))
    for m, obs in models:
        for o in obs:
            q = m.info[o.name.split("__")[1].split(".")[0]]
            if "tint" in q:      # (the picture shows the piece in its own colour)
                n = len(o.data.loops); C = np.empty(n * 4, np.float32); U = np.empty(n * 2, np.float32); o.data.color_attributes["Color"].data.foreach_get("color", C); o.data.uv_layers[0].data.foreach_get("uv", U); C = C.reshape(-1, 4); w = np.clip((U[::2] - .03) / .94, 0, 1)[:, None]; C[:, :3] *= hx(q["tint"]) * (1 - w) + w; o.data.color_attributes["Color"].data.foreach_set("color", C.ravel())
            o.data.materials.append(mt); o.hide_render = True
    models = [(m, [o for o in obs if m.info[o.name.split("__")[1].split(".")[0]].get("transparency", 0) < .5]) for m, obs in models]
    for m, obs in models:
        P_ = np.concatenate([np.array([v.co[:] for v in o.data.vertices]) for o in obs]); mid = (P_.min(0) + P_.max(0)) / 2; R = np.linalg.norm(P_.max(0) - P_.min(0)); cd.clip_end = R * 8 + 100
        for o in obs: o.hide_render = False
        for az, el in views:
            d = V((math.sin(math.radians(az)) * math.cos(math.radians(el)), -math.cos(math.radians(az)) * math.cos(math.radians(el)), math.sin(math.radians(el)))); cam.location = V(mid) + d * R * 3; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cd.ortho_scale = R * 1.02; p = os.path.join(HERE, "renders", "_%s_%d.png" % (fname, os.getpid())); sc.render.filepath = p; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(p); T.append(np.array(i.pixels[:], np.float32).reshape(px, px, 4)); bpy.data.images.remove(i); os.remove(p)
        for o in obs: o.hide_render = True
    while len(T) % cols and len(T) > cols: T.append(np.ones_like(T[0]))
    cols = min(cols, len(T)); A = np.concatenate([np.concatenate(T[k:k + cols], 1) for k in range(0, len(T), cols)][::-1], 0); i = bpy.data.images.new("o", A.shape[1], A.shape[0]); i.pixels.foreach_set(A.ravel()); i.filepath_raw = os.path.join(HERE, "renders", fname + ".png"); i.file_format = "PNG"; i.save(); print("SHEET", fname, [m.name for m, _ in models], flush=True)
def main(fname, makers, **kw):
    """makers: {Name: function() -> Model}. Command line: names (default all), --sheet (picture), --noexport"""
    bpy.ops.wm.read_factory_settings(use_empty=True); names = [a for a in ARGS if a[0] != "-"] or list(makers); ms = []
    for n in names: m = makers[n](); ms.append((m, m.objects()))
    if "--noexport" not in ARGS: export(fname if len(names) == len(makers) else fname + "_part", ms)
    if "--sheet" in ARGS: sheet(fname if len(names) == len(makers) else fname + "_part", ms, **kw)
