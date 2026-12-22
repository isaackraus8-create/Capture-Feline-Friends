# Builds one or more cats:  blender -b -P build.py -- <CatId> [<CatId> ...] [--draft] [--norender]
# Writes out/<id>.glb, out/<id>.json (ground contacts, collar radii, triangle count) and renders/<id>.png (4 views).
import bpy, sys, os, math, json, time
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anatomy import Cat, A, unit, nss
from coat import Coat
from parts import Dresser
import eyes, faces
import cats
HERE = os.path.dirname(os.path.abspath(__file__)); args = sys.argv[sys.argv.index("--") + 1:]
DRAFT = "--draft" in args; IDS = [a for a in args if not a.startswith("--")]
B = lambda v: np.asarray(v)[..., [0, 2, 1]] * .1                 # studs -> Blender units (a mirror: faces are flipped to match)
lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
TEX = 1024

def tomesh(name, v, f, flip=True):
    m = bpy.data.meshes.new(name); f = np.asarray(f); f = f[:, ::-1] if flip else f
    m.from_pydata(B(v).tolist(), [], f.tolist()); m.update(); o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o); return o
def active(o):
    for x in bpy.context.view_layer.objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
def toy(name, v, q, tris):
    """Closed clay mesh -> a clean low-poly one with exactly about `tris` triangles."""
    o = tomesh(name, v, q); active(o)
    tot = len(q) * 2; m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, tris / tot); m.use_collapse_triangulate = True; bpy.ops.object.modifier_apply(modifier="d")
    m = o.data; n = len(m.vertices); co = np.empty(n * 3); m.vertices.foreach_get("co", co); co = co.reshape(-1, 3); fa = np.array([p.vertices[:] for p in m.polygons])
    # surface nets can face either way: make the volume positive
    a, b, c = co[fa[:, 0]], co[fa[:, 1]], co[fa[:, 2]]
    if np.einsum('ij,ij->', a, np.cross(b, c)) < 0: m.flip_normals(); fa = fa[:, ::-1]
    for p in m.polygons: p.use_smooth = True
    return o
def arr(o):
    m = o.data; n = len(m.vertices); co = np.empty(n * 3); m.vertices.foreach_get("co", co); no = np.empty(n * 3); m.vertex_normals.foreach_get("vector", no)
    return co.reshape(-1, 3)[:, [0, 2, 1]] * 10, no.reshape(-1, 3)[:, [0, 2, 1]]
def occlusion(v, n, tree, rays=28, dist=2.6):
    r = np.random.RandomState(1); z = 1 - (np.arange(rays) + .5) / rays; ph = np.arange(rays) * 2.39996; d0 = np.stack([np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z], 1); out = np.zeros(len(v))
    for i in range(len(v)):
        u, w, nn = n[i], None, n[i]; t = np.cross(nn, (0, 1, 0) if abs(nn[1]) < .9 else (1, 0, 0)); t /= np.linalg.norm(t); b = np.cross(nn, t); D = d0[:, :1] * t + d0[:, 1:2] * b + d0[:, 2:] * nn; o = Vector(v[i] + nn * .06); s = 0
        for d in D:
            h = tree.ray_cast(o, Vector(d), dist)[3]; s += 1 if h is None else (h / dist) ** .7
        out[i] = s / rays
    return out
def grey(im):  # grow colours past the edges of each island so no seams show
    c, m = im
    for _ in range(6):
        if m.all(): break
        s = np.zeros_like(c); k = np.zeros(m.shape)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            mm = np.roll(m, (dy, dx), (0, 1)); s += np.roll(c, (dy, dx), (0, 1)) * mm[..., None]; k += mm
        g = (~m) & (k > 0); c[g] = s[g] / k[g][:, None]; m = m | g
    return c
def texture(o, V, N, headmask, coat, ao, name):
    me = o.data; uv = np.empty(len(me.loops) * 2); me.uv_layers.active.data.foreach_get("uv", uv); uv = uv.reshape(-1, 3, 2) * TEX; fa = np.array([p.vertices[:] for p in me.polygons]); idx = np.full((TEX, TEX), -1, np.int32); bc = np.zeros((TEX, TEX, 3), np.float32)
    for t in range(len(fa)):
        a, b, c = uv[t]; x0, y0 = np.maximum(np.floor(uv[t].min(0) - 1).astype(int), 0); x1, y1 = np.minimum(np.ceil(uv[t].max(0) + 1).astype(int), TEX); 
        if x1 <= x0 or y1 <= y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(d) < 1e-9: continue
        w1 = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; w2 = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d; w0 = 1 - w1 - w2; lo = np.minimum(np.minimum(w0, w1), w2); L = max(1e-6, np.linalg.norm(b - a), np.linalg.norm(c - a)); eps = .8 * L / abs(d) * 1.0
        ins = (lo >= -1e-6) | ((lo > -eps) & (idx[y0:y1, x0:x1] < 0)); s = idx[y0:y1, x0:x1]; s[ins] = t; bc[y0:y1, x0:x1][ins] = np.stack([w0, w1, w2], -1)[ins]
    got = idx >= 0; t = idx[got]; w = bc[got].astype(float); P = np.einsum('ij,ijk->ik', w, V[fa[t]]); n = np.einsum('ij,ijk->ik', w, N[fa[t]]); n /= np.linalg.norm(n, axis=1)[:, None]; O = np.einsum('ij,ij->i', w, ao[fa[t]]); hm = headmask[fa[t][:, 0]]; col = np.zeros((len(t), 3))
    for h in (True, False):
        k = hm == h
        if k.any(): col[k] = coat.colour(P[k], n[k], h, O[k])
    im = np.zeros((TEX, TEX, 3)); im[got] = col; im = grey((im, got.copy())); img = bpy.data.images.new(name, TEX, TEX); img.pixels.foreach_set(np.concatenate([im, np.ones((TEX, TEX, 1))], 2).astype(np.float32).ravel()); img.filepath_raw = os.path.join(HERE, "out", name + ".png"); img.file_format = "PNG"; img.save(); img.pack(); return img
MATS = {"Acc": (.65, 0, 0), "Cloth": (.85, 0, 0), "Metal": (.28, .85, 0), "Gem": (.12, 0, .12), "Glass": (.15, 0, .1), "Glow": (.6, 0, .9), "Eye": (.35, 0, .12), "Trim": (.6, 0, 0), "EyeClosed": (.6, 0, 0)}
def material(name, img=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    if img: t = nt.nodes.new("ShaderNodeTexImage"); t.image = img; nt.links.new(t.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .9; return m
    r, me, em = MATS[name]; t = nt.nodes.new("ShaderNodeVertexColor"); t.layer_name = "Col"; nt.links.new(t.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = me * .6
    if em: nt.links.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = em
    return m
def rig(cat, extra):
    arm = bpy.data.armatures.new("Rig"); o = bpy.data.objects.new("Rig", arm); bpy.context.scene.collection.objects.link(o); active(o); bpy.ops.object.mode_set(mode="EDIT"); bs = dict(cat.bones()); bs.update(extra)
    for n, (h, t, p) in bs.items(): e = arm.edit_bones.new(n); e.head = B(h).tolist(); e.tail = B(t).tolist(); e.roll = 0
    for n, (h, t, p) in bs.items():
        if p: arm.edit_bones[n].parent = arm.edit_bones[p]
    bpy.ops.object.mode_set(mode="OBJECT"); return o
def skin(o, names, W, arm):
    for i, n in enumerate(names):
        w = W[i]; k = np.nonzero(w > .005)[0]
        if len(k) == 0: continue
        g = o.vertex_groups.get(n) or o.vertex_groups.new(name=n); q = np.round(w[k], 2)
        for val in np.unique(q): g.add(k[q == val].tolist(), float(val), "REPLACE")
    o.parent = arm; m = o.modifiers.new("Armature", "ARMATURE"); m.object = arm

def build(cid):
    t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); spec = cats.CATS[cid]; cat = Cat(faces.shape(cid, spec["shape"]))
    bv, bq = cat.body_sculpt(.11 if DRAFT else .08).mesh(); eyes.place(cat); hv, hq = cat.head_sculpt(.07 if DRAFT else .05).mesh(); t1 = time.time()
    big = spec.get("detail", 1.0); body = toy("Body", bv, bq, int(5200 * big)); head = toy("Head", hv, hq, int(4700 * big)); BV, BN = arr(body); HV, HN = arr(head); bf = np.array([p.vertices[:] for p in body.data.polygons]); hf = np.array([p.vertices[:] for p in head.data.polygons])
    dr = Dresser(cat, spec, (HV, hf), (BV, bf)); dr.face()
    for a in spec.get("acc", []): getattr(dr, "a_" + a[0])(**(a[1] if len(a) > 1 else {}))
    arm = rig(cat, dr.extra); nb, wb = cat.weights(BV); nh, wh = cat.head_weights(HV); skin(body, nb, wb, arm); skin(head, nh, wh, arm); body.modifiers.clear(); head.modifiers.clear()
    nB = len(BV); active(body); head.select_set(True); body.select_set(True); bpy.ops.object.join(); fur = body; fur.name = fur.data.name = "FurToy"; V, N = arr(fur); hm = np.arange(len(V)) >= nB; t2 = time.time()
    fa = np.array([p.vertices[:] for p in fur.data.polygons]); tree = BVHTree.FromPolygons([Vector(v) for v in V], fa.tolist()); ao = occlusion(V, N, tree)
    active(fur); fur.data.uv_layers.new(name="UV"); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=.004, area_weight=.3); bpy.ops.object.mode_set(mode="OBJECT")
    coat = Coat(cat, spec, HV, BV); img = texture(fur, V, N, hm, coat, ao, cid)
    for bn, i, lv, ln_, dk in dr.lids: dr.bufs[bn].c[i] = coat.colour(np.array(lv, float).reshape(-1, 3), np.tile(ln_, (np.array(lv).reshape(-1, 3).shape[0], 1)), True, np.full(np.array(lv).reshape(-1, 3).shape[0], .85)) * dk   # eyelids take the fur's colour
    fur.data.materials.clear(); fur.data.materials.append(material("Fur", img)); m = fur.modifiers.new("Armature", "ARMATURE"); m.object = arm; t3 = time.time()
    objs = [fur]; info = {"tris": len(fa), "parts": {}}
    for name, buf in dr.bufs.items():
        v, f, c = buf.get(); o = tomesh(name, v, f, True); at = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.concatenate([np.clip(c, 0, 1), np.ones((len(c), 1))], 1).astype(np.float32).ravel())
        for p in o.data.polygons: p.use_smooth = name not in ("Gem",)
        o.data.materials.append(material(name)); names, k = {}, 0
        for n, w in buf.w:
            if isinstance(w, str):                                # moves like the fur under it ('body1': as one solid piece)
                q = v[k:k + n]; q = np.tile(q[:1], (n, 1)) if False else q; nn, ww = cat.weights(q); ww = np.tile(ww[:, :1] * 0 + ww.mean(1, keepdims=True), (1, n)) if w == "body1" else ww
                for a, b in zip(nn, ww):
                    if b.max() > .005: names.setdefault(a, np.zeros(len(v)))[k:k + n] = b
            else:
                for a, b in w.items(): names.setdefault(a, np.zeros(len(v)))[k:k + n] = b
            k += n
        W = np.stack(list(names.values())); od = np.argsort(-W, axis=0)[4:]; np.put_along_axis(W, od, 0, axis=0); W /= np.maximum(W.sum(0), 1e-9); skin(o, list(names), W, arm); objs.append(o); info["parts"][name] = len(f); info["tris"] += len(f)
    # numbers for the game: where the body touches the ground when it sits or lies, and the neck's radius for collars
    bs = cat.bones(); ln = np.linalg.norm(A(*bs["Head"][0]) - A(*bs["Tail1"][0])); core = ~hm; con = []
    for bone, z in (("Hips", cat.zb + .9), ("Hips", cat.zb - .6), ("Spine", 0), ("Chest", cat.zf + .7)):
        k = core & (np.abs(V[:, 0]) < .7) & (np.abs(V[:, 2] - z) < .7) & (V[:, 1] > 2.2); y = V[k][:, 1].min() if k.any() else cat.hy - 2; con.append("%s:0,%.3f,%.3f" % (bone, y / ln, z / ln))
    info["contacts"] = ";".join(con); t = .5; ctr = cat.NB + (cat.NT - cat.NB) * t; ax = unit(cat.NT - cat.NB); bk = np.cross((1, 0, 0), ax); bk = bk if bk[2] > 0 else -bk; rad = []; bt = dr.bb
    for i in range(18):
        a = i / 18 * 2 * math.pi; d = -math.sin(a) * A(1, 0, 0) - math.cos(a) * bk; best = 0
        for dy in (-.4, 0, .4): h = bt.ray_cast(Vector(ctr + ax * dy), Vector(d), 6)[3]; best = max(best, h or 0)
        rad.append("%.2f" % best)
    mh = dr.on("head", (0, cat.H[1] - 1.31 * cat.hs, cat.H[2] - 12), (0, 0, 1))[0]; info["mouth"] = [round(float(q), 2) for q in mh]; info["hs"] = cat.hs; d5 = cat.T[5] - cat.T[4]; info["tailtip"] = round(math.atan2(d5[1], d5[2]), 3); info["collar"] = ",".join(rad); info["anatomy"] = {k: cat.a[k] for k in ("leg", "length", "girth")}; json.dump(info, open(os.path.join(HERE, "out", cid + ".json"), "w"))
    for o in objs: o.data.validate()
    for x in bpy.context.view_layer.objects: x.select_set(False)
    for o in objs + [arm]: o.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.export_scene.gltf(filepath=os.path.join(HERE, "out", cid + ".glb"), export_format="GLB", use_selection=True, export_skins=True, export_animations=False, export_yup=True, export_vertex_color="MATERIAL")
    for o in objs[1:]:                                           # (the engine reads these colours as they are; Blender wants them linear)
        at = o.data.color_attributes["Col"]; q = np.empty(len(at.data) * 4, np.float32); at.data.foreach_get("color", q); q = q.reshape(-1, 4); q[:, :3] = lin(q[:, :3]); at.data.foreach_set("color", q.ravel())
    if "--norender" not in args: render(cid, cat, objs)
    print("BUILT %s tris %d parts %s | sculpt %.0f dress %.0f skin %.0f total %.0fs" % (cid, info["tris"], info["parts"], t1 - t0, t2 - t1, t3 - t2, time.time() - t0), flush=True)

def render(cid, cat, objs):
    sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 16; sc.view_settings.view_transform = "Standard"; w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.60, .62, .70, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55
    nt = w.node_tree; b2 = nt.nodes.new("ShaderNodeBackground"); b2.inputs[0].default_value = (.092, .102, .150, 1); mx = nt.nodes.new("ShaderNodeMixShader"); lp = nt.nodes.new("ShaderNodeLightPath"); nt.links.new(lp.outputs[0], mx.inputs[0]); nt.links.new(nt.nodes["Background"].outputs[0], mx.inputs[1]); nt.links.new(b2.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes["World Output"].inputs[0])
    for o in objs:
        if o.name == "EyeClosed": o.hide_render = True
    def sun(rot, e, c=(1, 1, 1)): l = bpy.data.lights.new("s", "SUN"); l.energy = e; l.color = c; l.angle = .3; o = bpy.data.objects.new("s", l); o.rotation_euler = [math.radians(a) for a in rot]; sc.collection.objects.link(o)
    sun((48, 0, -28), 2.3, (1, .97, .92)); sun((62, 0, 120), 1.0, (.85, .9, 1)); sun((60, 0, 20), .5)
    g = bpy.data.meshes.new("g"); g.from_pydata([(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)], [], [(0, 1, 2, 3)]); go = bpy.data.objects.new("g", g); sc.collection.objects.link(go); gm = bpy.data.materials.new("g"); gm.use_nodes = True; gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.10, .11, .16, 1); gm.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0; g.materials.append(gm)
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; R = 560; sc.render.resolution_x = sc.render.resolution_y = R; pts = np.concatenate([np.array(o.bound_box) for o in objs]); lo, hi = pts.min(0), pts.max(0); mid = (lo + hi) / 2; ims = []
    H = B(cat.H); size = max(hi[2] - lo[2], hi[1] - lo[1]) * 1.10
    for name, d, tgt, s in (("front", (.30, -1, .10), mid, size), ("side", (1, -.04, .05), mid, size), ("back", (-.42, 1, .18), mid, size), ("face", (.10, -1, .03), H + np.array([0, 0, .03]), .62 * cat.hs + .10 * cat.EL)):
        d = Vector(d).normalized(); cam.data.type = "PERSP"; cam.data.lens = 75; cam.location = Vector(tgt) + d * (s * 75 / 36 * 1.0 + .2); cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); p = os.path.join(HERE, "renders", "_%s_%s.png" % (cid, name)); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        i = bpy.data.images.load(p); a = np.empty(R * R * 4, np.float32); i.pixels.foreach_get(a); ims.append(a.reshape(R, R, 4)); os.remove(p)
    s = np.concatenate(ims, 1); i = bpy.data.images.new("sheet", s.shape[1], s.shape[0]); i.pixels.foreach_set(s.ravel()); i.filepath_raw = os.path.join(HERE, "renders", cid + ".png"); i.file_format = "PNG"; i.save()

for c in IDS:
    try: build(c)
    except Exception:
        import traceback; print("FAILED", c); traceback.print_exc()
