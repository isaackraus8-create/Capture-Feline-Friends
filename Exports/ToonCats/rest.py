# blender -b -P rest.py -- [--sheet] <Id> ... : solves every resting pose (Sit, Lie, Paws, Loaf, Curl, Side) on the cat's own mesh.
# Bends out/<Id>.glb the way Shared.CatMotion does, measures how deep the limbs, tail and head sink into the rest of the cat, and moves the
# joints until they clear, both ends of the body touch the ground and the head sits naturally. Writes "rest" into out/<Id>.json:
#   Sit=<height>;<bone>:<pitch>,<yaw>,<roll>;...|Lie=...   (the model attribute Rest; heights in body lengths)
# --sheet also draws renders/rest_<Id>.png (every pose from two sides).
# Space: the game's own. x right, y up, the cat faces -z; pitch + = nose up / limb forward, yaw + = to its left, "*" = both sides, mirrored.
import bpy, bmesh, sys, os, json, math, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); args = sys.argv[sys.argv.index("--") + 1:]; SHEET = "--sheet" in args; IDS = [a for a in args if a[0] != "-"]
def R(p, y=0, r=0):
    cp, sp, cy, sy, cr, sr = math.cos(p), math.sin(p), math.cos(y), math.sin(y), math.cos(r), math.sin(r)
    return np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]])
def euler(M): return (math.asin(max(-1, min(1, -M[1, 2]))), math.atan2(M[0, 2], M[2, 2]), math.atan2(M[1, 0], M[1, 1]))
G = lambda v: np.stack([-v[..., 0], v[..., 2], v[..., 1]], -1) * 10           # Blender -> game studs

class Mesh:
    def __init__(s, cid):
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, "out", cid + ".glb"))
        arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]; s.P = {b.name: G(np.array(arm.matrix_world @ b.head_local)) for b in arm.data.bones}; s.par = {b.name: b.parent.name if b.parent else None for b in arm.data.bones}
        dep = lambda n: 0 if s.par[n] is None else 1 + dep(s.par[n]); s.order = sorted(s.P, key=dep); s.ix = {n: i for i, n in enumerate(s.order)}; s.ln = float(np.linalg.norm(s.P["Head"] - s.P["Tail1"]))
        fur = [o for o in bpy.data.objects if o.name.startswith("FurToy")][0]; s.V, s.N, s.W = s.read(fur)
        # the body and the head are the two big closed pieces; locks of fur are small loose ones and may touch
        bm = bmesh.new(); bm.from_mesh(fur.data); wm = {}; lay = bm.verts.layers.int.new("i"); [v.__setitem__(lay, v.index) for v in bm.verts]; bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.verts.index_update(); seen = set(); isl = []
        for v in bm.verts:
            if v.index in seen: continue
            st, l = [v], []; seen.add(v.index)
            while st:
                q = st.pop(); l.append(q[lay])
                for e in q.link_edges:
                    w = e.other_vert(q)
                    if w.index not in seen: seen.add(w.index); st.append(w)
            isl.append(l)
        isl.sort(key=len, reverse=True); core = np.array(sorted(isl[0] + (isl[1] if len(isl) > 1 and len(isl[1]) > 400 else []))); bm.free()
        s.v, s.n, s.w = s.V[core], s.N[core], s.W[core]; dom = np.array(s.order)[s.w.argmax(1)]; top = s.w.max(1); s.is_ = lambda *k: np.array([d.startswith(k) for d in dom])
        def along(a, b):                                          # 0 at a joint, 1 at the next: skips the skin at the fold itself
            A, B = s.P[a], s.P[b]; return (s.v - A) @ (B - A) / ((B - A) @ (B - A))
        rnd = np.random.RandomState(3); pick = lambda k, n: (lambda i: i if len(i) <= n else np.sort(rnd.choice(i, n, False)))(np.nonzero(k)[0])
        s.pt, s.ob = {}, {}
        for S in "LR":
            fa = s.is_("PawF" + S) | (s.is_("Forearm" + S) & (along("Forearm" + S, "PawF" + S) > .45)); lg = s.is_("PawB" + S, "Hock" + S) | (s.is_("Shin" + S) & (along("Shin" + S, "Hock" + S) > .5))
            s.pt["Arm" + S] = pick(fa, 90); s.pt["Leg" + S] = pick(lg, 90); s.ob["Arm" + S] = pick(s.is_("PawF" + S, "Forearm" + S), 200); s.ob["Leg" + S] = pick(s.is_("PawB" + S, "Hock" + S, "Shin" + S), 200)
        s.pt["Tail"] = pick(s.is_("Tail3", "Tail4", "Tail5") | (s.is_("Tail2") & (top > .7)), 100); s.pt["Head"] = pick(s.is_("Head") & (s.v[:, 1] < s.P["Head"][1] + 1.2) & (np.linalg.norm((s.v - s.P["Head"])[:, [0, 2]], axis=1) > 1.7), 130); s.ob["Head"] = pick(s.is_("Head"), 260)
        nk = np.linalg.norm(s.v - (s.P["Neck"] + s.P["Head"]) / 2, axis=1) > 1.9; s.ob["Torso"] = pick(s.is_("Hips", "Spine", "Chest", "Shoulder", "UpperArm", "Thigh", "Tail1") & nk, 700); s.ob["Trunk"] = pick(s.is_("Hips", "Spine", "Chest"), 500); s.ob["Tail"] = pick(s.is_("Tail"), 160)   # (a shin may press on its own thigh)
        s.use = np.unique(np.concatenate(list(s.pt.values()) + list(s.ob.values()) + [pick(s.is_(k), 60) for k in ("PawFL", "PawFR", "PawBL", "PawBR", "Hips", "Spine", "Chest", "Hock", "Shin", "Forearm", "Thigh", "Tail", "Ear")]))
        back = {q: i for i, q in enumerate(s.use)}; m = lambda i: np.array([back[q] for q in i], int); s.pt = {k: m(i) for k, i in s.pt.items()}; s.ob = {k: m(i) for k, i in s.ob.items()}
        s.uv, s.un, s.uw = s.v[s.use], s.n[s.use], s.w[s.use]; s.ud = dom[s.use]; s.base = {}; q, n, _ = s.bend({}); s.base = s.sink(q, n, raw=True)
    def read(s, o):
        n = len(o.data.vertices); V = np.empty(n * 3); o.data.vertices.foreach_get("co", V); N = np.empty(n * 3); o.data.vertex_normals.foreach_get("vector", N); mw = np.array(o.matrix_world)
        V = V.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]; N = N.reshape(-1, 3) @ mw[:3, :3].T; vg = [g.name for g in o.vertex_groups]; W = np.zeros((n, len(s.order)))
        for i, v in enumerate(o.data.vertices):
            for e in v.groups:
                j = s.ix.get(vg[e.group])
                if j is not None: W[i, j] = e.weight
        return G(V), G(N) / 10, W / np.maximum(W.sum(1), 1e-9)[:, None]
    def fk(s, a):
        M = {}
        for n in s.order:
            r = R(*a.get(n, (0, 0, 0))); t = s.P[n] - r @ s.P[n]; p = M.get(s.par[n]); M[n] = (r, t) if p is None else (p[0] @ r, p[0] @ t + p[1])
        return M
    def bend(s, a, V=None, N=None, W=None):
        if V is None: V, N, W = s.uv, s.un, s.uw
        M = s.fk(a); A = np.stack([M[n][0] for n in s.order]).reshape(len(s.order), 9); T = np.stack([M[n][1] for n in s.order]); B = (W @ A).reshape(-1, 3, 3)
        return np.einsum("ijk,ik->ij", B, V) + W @ T, None if N is None else np.einsum("ijk,ik->ij", B, N), M
    PAIRS = (("ArmL", "Torso"), ("ArmR", "Torso"), ("LegL", "Trunk"), ("LegR", "Trunk"), ("Tail", "Torso"), ("Head", "Torso"), ("ArmL", "ArmR"), ("LegL", "LegR"), ("ArmL", "LegL"), ("ArmR", "LegR"), ("Head", "ArmL"), ("Head", "ArmR"), ("Tail", "LegL"), ("Tail", "LegR"), ("Tail", "ArmL"), ("Tail", "ArmR"), ("Head", "Tail"), ("Head", "LegL"), ("Head", "LegR"))
    def sink(s, q, n, raw=False):
        o = {}
        for a, b in s.PAIRS:
            p, t = q[s.pt[a]], s.ob[b]; r = q[t]; d2 = (p * p).sum(1)[:, None] + (r * r).sum(1)[None] - 2 * p @ r.T; i = d2.argmin(1); d = np.sqrt(np.maximum(d2[np.arange(len(p)), i], 0)); dt = ((p - r[i]) * n[t][i]).sum(1); inside = (dt < -.35 * d) & (d < 3.5)      # (behind the nearest skin, not beside an open edge)
            e = np.where(inside, d, 0); o[a, b] = e if raw else np.maximum(e - s.base[a, b] - .12, 0)
        return o
    def low(s, q, *k):
        y = np.sort(q[np.array([d.startswith(k) for d in s.ud]), 1]); return y[min(2, len(y) - 1)]

def both(o, name, v): o[name + "L"] = v; o[name + "R"] = (v[0], -v[1], -v[2])
def hind(o, up, x):                                                 # thigh, shin, foot by their own angles in the world
    both(o, "Thigh", (x["th"] - up, x["sp"], 0)); both(o, "Shin", (x["sh"] - x["th"], 0, 0)); both(o, "Hock", (x["hk"] - x["sh"], 0, 0)); both(o, "PawB", (-x["hk"], 0, 0))
def fore(o, up, x):
    both(o, "UpperArm", (x["ua"] - up, x["ay"], 0)); both(o, "Forearm", (x["fa"] - x["ua"], 0, 0)); both(o, "PawF", (x["pw"] - x["fa"], 0, 0))
def tail(o, m, body, x, tip):
    par = body
    for i in range(1, 6):
        b, n = m.P["Tail%d" % i], m.P.get("Tail%d" % (i + 1)); rise = tip if n is None else math.atan2((n - b)[1], (n - b)[2])
        want = R(0, x["ts"] + (i - 1) * x["tc"]) @ R(rise - (x["t1"] if i == 1 else x["t2"] if i == 2 else x["t3"])); o["Tail%d" % i] = euler(par.T @ want); par = want
def sit(m, x, tip):
    o = {"Root": (x["r"], 0, 0), "Spine": (-.10, 0, 0), "Chest": (-.08, 0, 0)}; up = x["r"] - .18; hind(o, x["r"], x); fore(o, up, x); o["Neck"] = (-up + x["nk"], 0, 0); o["Head"] = (-x["nk"], 0, 0); tail(o, m, R(x["r"]), x, tip); return o
def lie(m, x, tip):
    o = {"Root": (x["r"], 0, 0)}; hind(o, x["r"], x); fore(o, x["r"], x); o["Neck"] = (-x["r"] + x["nk"], x["ny"], 0); o["Head"] = (-x["nk"] + x["hp"], x["ny"] * .8, x["hr"]); tail(o, m, R(x["r"]), x, tip)
    if x["ears"]: both(o, "Ear", (-.16, 0, .12))
    return o
def curl(m, x, tip):
    c = x["c"]; o = lie(m, x, tip); o["Root"] = (x["r"], -.95 * c, 0); o["Spine"] = (0, .55 * c, 0); o["Chest"] = (0, .62 * c, 0); o["Neck"] = (x["nk"], .55 * c, 0); o["Head"] = (-x["nk"] + x["hp"], .45 * c, x["hr"]); tail(o, m, R(x["r"]), x, tip); return o
def side(m, x, tip):                                                # rolled onto its side, paws softly bent in front of it
    o = {"Root": (0, 0, x["roll"]), "Spine": (-.08, 0, 0), "Chest": (-.12, 0, 0), "Neck": (x["nk"], x["ny"], 0), "Head": (x["hp"], x["ny"] * .3, 0)}
    for S, k, l in (("L", x["k1"], x["y1"]), ("R", x["k2"], x["y2"])):
        o["UpperArm" + S] = (.15 + .25 * k, l, 0); o["Forearm" + S] = (.95 * k, 0, 0); o["PawF" + S] = (-1.0 * k, 0, 0); o["Thigh" + S] = (.25 + .6 * k, l, 0); o["Shin" + S] = (-.75 * k, 0, 0); o["Hock" + S] = (.65 * k, 0, 0); o["PawB" + S] = (-.75, 0, 0)
    for i, (p, y) in enumerate(((.55, x["ts"]), (.25, x["tc"]), (.1, x["tc"]), (-.15, x["tc"]), (-.3, x["tc"]))): o["Tail%d" % (i + 1)] = (p, y, 0)
    both(o, "Ear", (-.12, 0, .1)); return o

# parameter: start, least, most (radians). Turning a joint far from its start costs a little, so the poses stay natural.
HIND = dict(th=(1.22, .85, 1.62), sh=(-.32, -.62, .12), hk=(1.40, 1.0, 1.7), sp=(.30, .10, .65)); ARM = dict(ua=(-1.05, -1.35, -.5), fa=(1.52, 1.2, 1.75), pw=(0, -.1, .1), ay=(.05, -.12, .22))
TAIL = dict(ts=(.55, .25, 1.1), tc=(.62, .3, .85), t1=(-.35, -1.0, .6), t2=(0, -.4, .4), t3=(.06, -.15, .35)); HEAD = dict(nk=(-.12, -.5, .1), ny=(0, 0, 0), hp=(0, 0, 0), hr=(0, 0, 0), ears=(0, 0, 0))
POSES = {
    "Sit": (sit, dict(r=(.92, .62, 1.28), th=(1.42, 1.0, 1.95), sh=(-.25, -.95, .15), hk=(1.45, 1.1, 1.7), sp=(.26, .05, .55), ua=(-.10, -.3, .12), fa=(.02, -.1, .2), pw=(0, 0, 0), ay=(-.02, -.12, .1), nk=(-.12, -.35, .1), **{**TAIL, "t1": (-.25, -1.2, .5)})),
    "Lie": (lie, dict(r=(0, -.15, .22), **HIND, **ARM, **TAIL, **HEAD)),
    "Paws": (lie, dict(r=(0, -.15, .22), **HIND, **ARM, **TAIL, **{**HEAD, "nk": (-.95, -1.25, -.4), "ny": (.10, .10, .10), "hp": (-.08, -.35, .25), "hr": (.08, .08, .08), "ears": (1, 1, 1)})),
    "Loaf": (lie, dict(r=(0, -.15, .22), **HIND, **{**ARM, "ua": (-1.25, -1.55, -.9), "fa": (1.50, 1.2, 1.8), "pw": (-1.5, -2.1, -1.0), "ay": (-.10, -.35, .05)}, **{**TAIL, "ts": (.7, .3, 1.2), "tc": (.7, .4, .9)}, **{**HEAD, "nk": (-.62, -.85, -.35), "hp": (-.12, -.25, .05), "ears": (1, 1, 1)})),
    "Curl": (curl, dict(r=(0, -.15, .2), c=(1.12, .75, 1.3), **HIND, **ARM, **{**TAIL, "ts": (.95, .3, 1.7), "tc": (.72, .4, 1.0)}, **{**HEAD, "nk": (-1.0, -1.3, -.4), "hp": (-.05, -.35, .3), "hr": (.18, .18, .18), "ears": (1, 1, 1)})),
    "Side": (side, dict(roll=(1.42, 1.2, 1.6), nk=(-.25, -.5, .1), ny=(.25, -.6, .7), hp=(.05, -.2, .25), k1=(.75, .4, 1.1), k2=(1.0, .5, 1.25), y1=(0, -.4, .4), y2=(0, -.4, .4), ts=(0, -.5, .5), tc=(.04, -.25, .25))),
}
VIEWS = ((90, .12), (35, .4))
WT = {"Tail": .7, "Head": 1.6}
TUCK = {}
# A kitten's hind legs are short, nearly straight columns: folded in a Z like a grown cat's they crush the haunch and pull the fur out in blades.
# So a kitten rests with soft, almost straight legs that point forward beside its tummy, only the paw turned flat.
KIT = dict(th=(1.35, .90, 1.85), sh=(1.12, .70, 1.60), hk=(1.32, .95, 1.70), sp=(.38, .15, .70))
def kitten(cid):
    if not cid.endswith("Kitten"): return False
    for n, (f, x) in POSES.items():
        if n != "Side": x.update({**KIT, **({} if n == "Sit" else {"sp": (.04, -.12, .20)})})      # lying down, the legs are tucked under the tummy: only the paws peek out
    TUCK.update(LegL=.15, LegR=.15); return True
def cost(m, name, x, tip, detail=False):
    f, spec = POSES[name]; q, n, _ = m.bend(f(m, x, tip)); sk = m.sink(q, n); c = sum(WT.get(a, 1) * (TUCK.get(a, 1) if b == "Trunk" else 1) * (2.2 * e.mean() + .35 * e.max()) for (a, b), e in sk.items())
    L = m.low; fr, hd = L(q, "PawF"), L(q, "PawB", "Hock"); body = L(q, "Hips", "Spine", "Chest", "Thigh"); allq = np.sort(q[:, 1]); g = allq[4]; tl, he = L(q, "Tail"), L(q, "Head")
    if name == "Sit": c += 1.3 * (abs(fr - g) + abs(hd - g)) + 1.5 * abs(L(q, "Hips", "Thigh") - g) + .35 * max(0, tl - g - .1) + 1.2 * max(0, g - tl)
    elif name == "Side": c += .8 * (abs(L(q, "Hips", "Thigh") - g) + abs(L(q, "Chest", "Spine") - g) + abs(he - g)) + .15 * max(0, tl - g)
    else:
        c += (2.4 if TUCK else .9) * abs(body - g) + 1.6 * abs(hd - g) + (.9 * abs(fr - g) if name != "Loaf" else .3 * max(0, fr - g - .6)) + .35 * max(0, tl - g - .1)
        c += .5 * abs(L(q, "Chest") - L(q, "Hips"))
        if name in ("Paws", "Curl"): c += .45 * max(0, he - g - .15)      # the head comes right down, but only as far as the paws or the ground let it
    c += .10 * sum(((x[k] - s) / max(b - a, 1e-6)) ** 2 for k, (s, a, b) in spec.items() if b > a)
    return (c, sk, dict(front=fr - g, hind=hd - g, body=body - g, tail=tl - g, head=he - g)) if detail else c
def solve(m, name, tip, start=None):
    f, spec = POSES[name]; x = {k: v[0] for k, v in spec.items()}
    for k in start or {}:
        if k in x and spec[k][2] > spec[k][1]: x[k] = min(max(start[k], spec[k][1]), spec[k][2])
    free = [k for k, v in spec.items() if v[2] > v[1]]; best = cost(m, name, x, tip); h = {k: (spec[k][2] - spec[k][1]) * .22 for k in free}
    for _ in range(6):
        for k in free:
            for d in (1, -1):
                y = dict(x); y[k] = min(max(x[k] + d * h[k], spec[k][1]), spec[k][2]); c = cost(m, name, y, tip) if y[k] != x[k] else best
                if c < best - 1e-5: best, x = c, y; h[k] *= 1.25; break
            else: h[k] *= .5
    return x
def run(cid):
    t = time.time(); kitten(cid); m = Mesh(cid); p = os.path.join(HERE, "out", cid + ".json"); j = json.load(open(p)); tip = j["tailtip"]; out, rep, xs = [], [], {}
    for name in POSES:
        x = xs[name] = solve(m, name, tip, xs.get("Lie") and {k: xs["Lie"][k] for k in ("r", "th", "sh", "hk", "sp")}); a = POSES[name][0](m, x, tip); c, sk, g = cost(m, name, x, tip, True); q, _, _ = m.bend(a, m.v, None, m.w); y = np.sort(q[:, 1]); low = y[min(12, len(y) - 1)]
        out.append("%s=%.4f;%s" % (name, -low / m.ln, ";".join("%s:%.3f,%.3f,%.3f" % (b, *a[b]) for b in m.order if b in a and max(map(abs, a[b])) > .0005))); k, e = max(sk.items(), key=lambda t: t[1].max())
        rep.append("%s c%.2f deep %.2f %s-%s %s" % (name, c, e.max(), *k, " ".join("%s%.1f" % (u[0], v) for u, v in g.items()))); m.last = getattr(m, "last", {}); m.last[name] = (a, low)
    j["rest"] = "|".join(out); json.dump(j, open(p, "w")); print("REST %s %.0fs | %s" % (cid, time.time() - t, " | ".join(rep)), flush=True)
    if SHEET: sheet(cid, m)
def sheet(cid, m):
    HID = ("LidAngry", "LidHalf", "EyeHappy", "EyeWide", "MouthOpen", "MouthSnarl", "Icosphere"); sc = bpy.context.scene; ms = []
    for mt in bpy.data.materials:
        if mt.node_tree:
            for b in mt.node_tree.nodes:
                if b.type == "BSDF_PRINCIPLED": b.inputs["Specular IOR Level"].default_value = 0
    for o in list(bpy.data.objects):
        if o.type != "MESH" or o.name.startswith(HID): o.hide_render = True; continue
        V, N, W = m.read(o); o.modifiers.clear(); o.parent = None; o.matrix_world.identity(); ms.append((o, V, W))
        if o.data.color_attributes: at = o.data.color_attributes[0]; q = np.empty(len(at.data) * 4, np.float32); at.data.foreach_get("color", q); q = q.reshape(-1, 4); r = q[:, :3]; q[:, :3] = np.where(r <= .04045, r / 12.92, ((r + .055) / 1.055) ** 2.4); at.data.foreach_set("color", q.ravel())
    sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 8; sc.view_settings.view_transform = "Standard"; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; b = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs; b[0].default_value = (.44, .43, .45, 1); b[1].default_value = 1
    L = bpy.data.lights.new("s", "SUN"); L.energy = 2; L.angle = .3; l = bpy.data.objects.new("s", L); l.rotation_euler = (.7, .2, .5); sc.collection.objects.link(l); c = bpy.data.cameras.new("c"); c.type = "ORTHO"; cam = bpy.data.objects.new("c", c); sc.collection.objects.link(cam); sc.camera = cam; N = 300; sc.render.resolution_x = sc.render.resolution_y = N
    gm = bpy.data.meshes.new("g"); gm.from_pydata([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [], [(0, 1, 2, 3)]); go = bpy.data.objects.new("g", gm); sc.collection.objects.link(go); mt = bpy.data.materials.new("g"); mt.use_nodes = True; next(n for n in mt.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.30, .42, .30, 1); gm.materials.append(mt)
    from mathutils import Vector as V3
    cols = []
    for name, (a, low) in m.last.items():
        lo, hi = np.full(3, 1e9), np.full(3, -1e9)
        for o, V, W in ms:
            if o.name.startswith("Eye_") or o.name.split(".")[0] == "Eye": o.hide_render = name in ("Paws", "Loaf", "Curl", "Side")
            if o.name.startswith("EyeClosed"): o.hide_render = name in ("Sit", "Lie")
            q, _, _ = m.bend(a, V, None, W); q[:, 1] -= low; o.data.vertices.foreach_set("co", (np.stack([-q[:, 0], q[:, 2], q[:, 1]], 1) / 10).astype(np.float32).ravel())
            if o.data.has_custom_normals: bpy.context.view_layer.objects.active = o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
            o.data.update(); lo, hi = np.minimum(lo, q.min(0)), np.maximum(hi, q.max(0))
        mid = (lo + hi) / 2; c.ortho_scale = max(hi - lo) * .112; T = []
        for az, el in VIEWS:
            d = V3((math.sin(math.radians(az)), -math.cos(math.radians(az)), el)).normalized(); cam.location = V3((-mid[0] / 10, mid[2] / 10, mid[1] / 10)) + d * 8; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); p = os.path.join(HERE, "renders", "_r_%s.png" % cid); sc.render.filepath = p; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(p); T.append(np.array(i.pixels[:]).reshape(N, N, 4)); bpy.data.images.remove(i); os.remove(p)
        cols.append(np.concatenate(T[::-1], 0))
    A = np.concatenate(cols, 1); i = bpy.data.images.new("o", A.shape[1], A.shape[0]); i.pixels = A.ravel().tolist(); i.filepath_raw = os.path.join(HERE, "renders", "rest_%s.png" % cid); i.file_format = "PNG"; i.save()
if __name__ == "__main__":
    for c_ in IDS:
        try: run(c_)
        except Exception: import traceback; print("RESTFAIL", c_); traceback.print_exc()
