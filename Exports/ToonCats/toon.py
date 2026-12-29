# The simplified, cartoony cats (owner request 2026-12-22):  blender -b -P toon.py -- <CatId> ... [--norender]
# Three shared bases (ADULT, FIERCE for Secret and up, KITTEN); each cat keeps its colours, markings, ears, tail and accessories from
# FelineWork/cats.py, laid over its base. Same skeleton, bone names and mesh names as before, so Shared.CatMotion, CatEyes and the
# game scripts work unchanged. Writes out/<Id>.glb (measurements in the mesh names), out/<Id>.json and renders/<Id>.png.
import sys, os, math, json, time, random
HERE = os.path.dirname(os.path.abspath(__file__)); OLD = os.path.join(HERE, "..", "FelineWork"); ARGS = sys.argv[sys.argv.index("--") + 1:]; sys.path[:0] = [HERE, OLD]; sys.argv = sys.argv[:1] + ["--"]
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
import style; style.apply = lambda s, b, t: dict(s)              # (the plain designs, without the realistic styling)
import coat as coatm, parts, anatomy, faces, cats, build as B_
from anatomy import Cat, A, unit, nss, lock, field
from sdf import Ell, Cone, Sculpt
from coat import Coat, rgb
from parts import Dresser, lathe
B_.HERE = HERE; B_.TEX = TEX = 512

# ---------------------------------------------------------------- the three bases
ADULT = dict(leg=.80, length=.86, girth=.94, chest=1.02, waist=.98, hips=1.0, limb=.98, thigh=1.0, paw=1.06, neck=.80, neckw=.98, head=1.36, headw=1.06, ear=1.10, earw=1.16, taill=.90, tailw=.95,
             slope=.35, hindz=.5, stance=1.12, earz=.62, earlean=.10, earturn=.42, earthick=.62, earout=.10, shoulder=0, eyeW=.64, eyeT=.62, eyeB=.50, tilt=.10, round=.75, lash=1.0, wing=.45, eyex=1.06, eyey=-.16, muzzle=.86, muzzlew=1.0, cheek=1.06, points=1, brow=0, pup=.60)
FIERCE = dict(ADULT, leg=1.04, length=1.24, girth=.93, chest=1.10, waist=.92, limb=1.16, paw=1.14, neck=.94, neckw=1.26, head=1.24, headw=1.02, ear=1.34, earw=1.12, taill=1.12, tailw=.95,
              slope=.40, hindz=.8, earout=.02, eyeW=.74, eyeT=.40, eyeB=.50, tilt=.22, round=.45, lash=1.6, wing=1.0, eyex=1.18, eyey=-.22, muzzle=1.25, cheek=1.04, points=3, brow=1, pup=.24)
KITTEN = dict(ADULT, leg=.66, length=.68, girth=.90, chest=.96, waist=1.04, limb=.84, thigh=.92, paw=.86, neck=.52, neckw=.9, head=1.46, headw=1.10, ear=1.14, earw=1.24, taill=.70, tailw=.86,
              slope=.15, hindz=.3, stance=1.10, eyeW=.72, eyeT=.80, eyeB=.62, tilt=.04, round=1.0, lash=.8, wing=.18, eyex=1.12, eyey=-.32, muzzle=.62, muzzlew=.92, cheek=1.18, points=1, pup=.88)
RARITY = {l.split()[0]: l.split()[1].split("|") for l in open(os.path.join(OLD, "rarity.txt")) if l.strip()}
TIERS = dict(KIT=cats.KIT, YNG=cats.YNG, ADT=cats.ADT, MAJ=cats.MAJ, APX=cats.APX, MOM=cats.MOM) if hasattr(cats, "MOM") else dict(KIT=cats.KIT, YNG=cats.YNG, ADT=cats.ADT, MAJ=cats.MAJ, APX=cats.APX)
clamp = lambda x, a, b: min(max(x, a), b)
def kind(cid):
    r = RARITY.get(cid, ["", "Common"])[1]; return "KITTEN" if cid.endswith("Kitten") else "FIERCE" if r in ("Secret", "Eternal", "Divine") or cid.startswith("Mother_") else "ADULT"
from tweaks import TWEAK
import newcats, variety, variety2, mamas, details, tokyo, weekcat, cavern2, xmas, sleepcat
def coat_length(raw, tail):
    """0 no fur, 1 short, 2 medium, 3 long: from the breed (fluff and shag of its FelineWork design)"""
    f, g = raw.get("fluff", .4), raw.get("shag", 0); return 0 if f == 0 else 3 if g >= .3 or f >= .85 else 2 if f >= .55 or g > 0 or tail == "plume" else 1
def design(cid):
    """base + this breed's own build, head, ears, tail and coat length"""
    sp = cats.CATS[cid]; k = kind(cid); raw = dict(sp["shape"]); t = TIERS.get(sp["tier"], cats.APX); o = dict(globals()[k]); f = dict(faces.FACE.get(cid, faces.T["wild"])); fierce = k == "FIERCE"; w = .6 if k == "KITTEN" else .8 if fierce else 1.0
    if "ear" in f: raw["ear"] = f["ear"]
    r = lambda n, p, lo=.76, hi=1.28: clamp((raw.get(n, 1) / t.get(n, 1)) ** p, lo, hi)
    for n, p in (("leg", .9), ("length", .8), ("girth", .9), ("limb", .8), ("ear", .9), ("earw", .6), ("taill", .7), ("tailw", .7), ("paw", .8), ("neck", .7), ("neckw", .6)): o[n] *= r(n, p * w)
    m = lambda n, p, lo=.7, hi=1.35: clamp(f.get(n, 1) ** (p * w), lo, hi)
    o["headw"] *= m("headw", .75); o["cheek"] *= m("cheek", .55); o["muzzle"] *= m("muzzle", .9); o["muzzlew"] *= m("muzzlew", .8); o["eyeW"] *= m("eye", .5); o["eyeT"] *= m("eye", .5) * m("eyeh", .6); o["eyeB"] *= m("eye", .5) * m("eyeh", .4); o["eyex"] *= m("eyex", 1); o["nosez"] = m("nose", .7)
    o["tilt"] += (f.get("eyetilt", .2) - .22) * .45 * w; o["round"] = clamp(o["round"] + (f.get("eround", .3) - .4) * .45 * w, .15, 1); o["eyey"] += f.get("eyey", 0) * .5; o["smile"] = f.get("smile", .3); o["wing"] *= clamp(f.get("wing", .8), .3, 1.6) ** .5; o["faceline"] = f.get("fl", "m")
    o.update(earround=max(raw.get("earround", 0), f.get("earround", 0)) * .9, earside=max(raw.get("earside", 0), f.get("earside", 0)) * .8, tuft=max(raw.get("tuft", 0), f.get("tuft", 0)), tail=raw.get("tail", "curl"), tailend=raw.get("tailend", "taper"), mane=raw.get("mane", 0), manelen=raw.get("manelen", 1)); o["earout"] += f.get("earout", 0) * .5
    h = coat_length(raw, o["tailend"]); o["hair"] = h; o.update(TWEAK.get(cid, {})); h = o["hair"]
    if h == 3: o["tailw"] *= 1.22
    if h == 0: o.update(points=0, tailw=min(o["tailw"], .52), limb=o["limb"] * .92, whisk=.5)
    elif not fierce: o["points"] = {1: 0, 2: 1, 3: 2}[h]
    if h == 1: o["tailw"] *= .92
    if h == 3: o["tailw"] = max(o["tailw"], 1.05 if k == "KITTEN" else 1.2); o["neckw"] *= 1.12; o["mane"] = max(o["mane"], .55)
    o["fluffy"] = (0, .1, .6, 1.0)[h]
    if o["tailend"] == "pom": o.update(tailend="club", pom=True)
    o.update(kind=k, tufts=0, soft=0, plush=0, long=0, shag=0, skull=1.0, skulld=0, fluff=0, cheekfur=0, carry=0, nose=1.0, jaw=1.0, eye=1.0, eyetilt=o["tilt"], lid=0); return o

class Toon(Cat):
    def __init__(s, params):
        Cat.__init__(s, params); g = s.a
        if g["kind"] == "KITTEN":                                # a kitten's legs: nearly straight little columns under a round tummy, only a hint of a hock
            p, hy, zf, zb = g["paw"], s.hy, s.zf, s.zb; s.fx *= .92; s.bx *= .92
            s.F = dict(sh=(hy - .2, zf + .25), el=(hy * .55, zf + .30), wr=(1.15 * p + .15, zf + .02), pz=zf - .22); s.B = dict(hip=(hy + .1, zb - .15), kn=(hy * .52, zb - .62), hk=(hy * .34, zb + .62), an=(1.0 * p + .15, zb + .48), pz=zb + .12)
    def front(s, sx):
        if s.a["kind"] != "KITTEN": return Cat.front(s, sx)
        x = s.fx * sx; f = s.F; t = s.a["limb"]; return [(Ell((x * .95, f["sh"][0] - .5, f["sh"][1]), (2.3 * t, s.hy * .52, 3.0 * t)), 1.0), (Cone((x, *f["sh"]), (x, *f["el"]), 1.30 * t, 1.06 * t), .9), (Cone((x, *f["el"]), (x, *f["wr"]), 1.06 * t, .86 * t), .5)] + s.paws(x, f["pz"])
    def back(s, sx):
        if s.a["kind"] != "KITTEN": return Cat.back(s, sx)
        x = s.bx * sx; b = s.B; t = s.a["limb"]; th = s.a["thigh"] * t
        return [(Ell((x, b["hip"][0] * .55 + b["kn"][0] * .45, s.zb - .25), (2.5 * th, (b["hip"][0] - b["kn"][0]) * 1.35, 3.7 * th)), 1.1), (Cone((x, b["kn"][0] + .8, s.zb - .35), (x, *b["kn"]), 1.35 * th, 1.12 * t), .9), (Cone((x, *b["kn"]), (x, *b["hk"]), 1.12 * t, .84 * t), .7), (Cone((x, *b["hk"]), (x, *b["an"]), .84 * t, .82 * t), .4)] + s.paws(x, b["pz"])
    def paws(s, x, z):
        p = s.a["paw"]; o = [(Ell((x, .74 * p, z + .10), (2.10 * p, 1.62 * p, 2.30 * p)), .5)]
        return o + [(Ell((x + ox * p, .56 * p, z + (-.86 + abs(ox) * .28) * p), (.80 * p, 1.10 * p, .95 * p)), .13) for ox in (-.62, 0, .62)]
    def fur(s):
        """the coat's length, told by a few big points that break the outline. 1 short: sleek; 2 medium: a bib, elbows and
        trousers; 3 long: also a skirt below the belly, locks over shoulders and hips"""
        g = s.a; c = g["girth"] * g["chest"]; h = g["girth"] * g["hips"]; hy, zf, zb = s.hy, s.zf, s.zb; n = g["hair"]; q = hy / 7.8; o = []; P = lambda a, d, L, r, k: o.append((lock(a, d, L, r, .10), k)); kit = g["kind"] == "KITTEN"; j = .8 if kit else 1
        if n == 3:                                              # chest ruff
            for x, y, L in ((0, -.95, 2.3), (-.85, -.15, 2.0), (.85, -.15, 2.0)): P((x * c, hy + y * c, zf - 1.95 * c + .25 * abs(x)), (x * .25, -1, -.42), L * j, .95 * c, .22)
        elif n == 2 or g["kind"] == "FIERCE":
            f = .75 if n == 2 else .6; z0 = zf - 2.30 * c
            for x, y, L in ((0, -.75, 1.45), (-.62, .10, 1.2), (.62, .10, 1.2)): P((x * c, hy + y * c, z0 + .55 + .2 * abs(x)), (x * .12, -1, -.22), L * (.75 + .55 * f) * q ** .5, .66, .25)
        if n >= 2:
            L = (1.6 if n == 2 else 2.4) * q * j; r = (.68 if n == 2 else .95) * q
            for sx in (1, -1):
                P((s.fx * sx, s.F["el"][0] + .7 * q, zf + .95), (0, -1, .70), L * .9, r * .9, .22)      # elbow
                for y, l in () if kit else ((.42, 1.0), (.02, .85)): P((s.bx * sx, s.B["kn"][0] + (s.B["hip"][0] - s.B["kn"][0]) * y + .5 * q, zb + 1.75 * h), (0, -1, .60), L * l, r, .25)      # trousers (not on kittens: on their short legs they hang down like an extra foot when they sit or lie)
        if n == 3:
            m = 4 if kit else 5
            for sx in (1, -1):
                for i in range(m): z = zf + 1.2 + (zb - zf - 1.9) * i / (m - 1); P((1.25 * c * sx, hy - 1.55 * c, z), (sx * .14, -1, .38), (2.6 if i % 2 else 2.0) * q * j, 1.0 * q, .18)      # skirt
                for z, y, w in ((zf + .3, .5, c), ((zf + zb) / 2, .2, (c + h) / 2 * .88), (zb + .4, .4, h)): P((2.05 * w * sx, hy + y, z), (sx * .40, -1, .80), 2.6 * q * j, 1.0 * q, .14)      # shoulder, flank, hip
        return o
    def maneshape(s):
        g = s.a; m = g["mane"]
        if m < .3: return []
        w = (.62 + .42 * m) * (.88 if g["kind"] == "KITTEN" else 1); c = s.NB * .55 + s.NT * .45; o = [(Ell(tuple(c + A(0, .1, .1)), (4.9 * w, 4.6 * w, 4.7 * w)), .9)]; n = 9      # a big soft ruff with a few chunky points
        for ring, (y, R, L) in enumerate(((.6, 2.15, 2.1), (-1.0, 2.1, 2.3)) if m >= .8 else ((-.55, 2.2, 2.0), (-1.5, 2.1, 2.2))):
            for i in range(n):
                a = 2 * math.pi * (i + .5 * ring) / n; sn, cs = math.sin(a), math.cos(a)
                if ring and cs > .5: continue
                p = c + A(sn * R * w, y * w, cs * R * w); o.append((lock(p, (sn * .80, -1, cs * .65), L * w * g["manelen"] ** .5, .92 * w, .10), .2))
        return o
    def headmane(s):
        """a lion's mane round the face: one ring of big points behind the cheeks and between the ears"""
        g, h, H = s.a, s.hs, s.H; m = g["mane"]
        if m < .8: return []
        o = [(Ell(tuple(H + A(0, -.15, 1.15) * h), (5.9 * h * g["headw"], 5.5 * h, 3.2 * h)), .5)]; n = 13
        for i in range(n):
            a = 2 * math.pi * (i + .5) / n; sn, cs = math.sin(a), math.cos(a); up = .55 if cs > .6 else 1; o.append((lock(H + A(sn * 2.15 * g["headw"], -.15 + cs * 1.95, .95) * h, (sn, cs - .35, .30 + .5 * (up < 1)), 1.75 * h * up * g["manelen"] ** .5, 1.12 * h, .08), .22))
        return o
    def tail(s):
        e = s.a["tailend"]; s.a["tailend"] = "taper" if e == "plume" else e; o = Cat.tail(s); s.a["tailend"] = e; w = s.a["tailw"]; pts, rad = s.tailpts, s.tailrad
        if e == "plume":                                         # a brush: a few big points along its lower side and at the tip
            d = unit(pts[-1] - pts[-3]); o.append((lock(pts[-1] - d * .3, d, 1.7 * w, rad[-1] * 1.05, .06), .3)); n = len(pts)
            for t in (.45, .62, .79, .92):
                i = min(n - 2, int(n * t)); d = unit(pts[i + 1] - pts[i]); u = unit(np.cross(d, (1, 0, 0))); u = -u if u[1] + u[2] * .3 > 0 else u
                for sx in (-.8, 0, .8): q = unit(u + A(sx, 0, 0)); o.append((lock(pts[i] + q * rad[i] * .55, d + q * .55, 1.35 * w, .55 * w, .05), .3))
        if s.a.get("pom"): d = unit(s.tailpts[-1] - s.tailpts[-3]); o.append((Ell(tuple(s.tailpts[-1] + d * .2), (3.1 * w, 3.3 * w, 3.1 * w)), .5))
        return o
    def bodyparts(s): return dict(torso=s.torso(), FL=s.front(1), FR=s.front(-1), BL=s.back(1), BR=s.back(-1), tail=s.tail())
    def skullshape(s): h, g = s.hs, s.a; return Ell(tuple(s.H + A(0, .12, .10) * h), (4.55 * h * g["headw"], 4.05 * h, 4.25 * h))
    def headshapes(s):
        g, h, H = s.a, s.hs, s.H; w, ck, mz, mw = g["headw"], g["cheek"], g["muzzle"], g["muzzlew"]; o = [(s.skullshape(), 0)]
        E = lambda c, q, k, r=(0, 0, 0): o.append((Ell(tuple(H + A(*c) * h), tuple(A(*q) * h), r), k * h))
        for sx in (1, -1): E((1.12 * sx * w, -.62, -.25), (2.45 * ck, 2.10, 2.9), .7)      # full cheeks: the widest part
        E((0, -1.10, -.70), (2.7 * w, 1.5, 2.7), .6); E((0, -.42, -1.70), (1.0, 1.15, .95), .55)
        E((0, -.98, -1.70 - .28 * mz), (1.95 * mw, 1.12, 1.55 * mz ** .5), .50)
        for sx in (1, -1): E((.40 * sx * mw, -1.06, -1.92 - .36 * mz), (1.02 * mw, .84, 1.0), .18)      # the two whisker pads
        E((0, -1.47, -1.80 - .22 * mz), (.98, .62, .85), .25)
        if g["brow"]:
            for sx in (1, -1): E((.98 * sx, .42, -1.62), (1.55, .42, .75), .42, (0, 0, 14 * sx))
        return o
    def cheekpoints(s):
        g, h, H = s.a, s.hs, s.H; w = g["headw"]; n = g["points"]; f = .8 + .35 * min(1, g["fluffy"]); o = []
        f *= 1.25 if g['kind'] == 'FIERCE' else 1; rows = {0: (), 1: ((-.92, 1.62, -.30, .95, .50),), 2: ((-.48, 1.84, -.16, .95, .46), (-1.05, 1.50, -.40, .95, .46)), 3: ((-.12, 1.72, .10, 1.00, .56), (-.62, 1.66, -.16, 1.12, .60), (-1.10, 1.30, -.46, 1.05, .56))}[n]
        for y, x, dy, L, r in rows:
            for sx in (1, -1): o.append((lock(H + A(x * sx * w, y, .15) * h, (sx, dy, .30), L * h * f, r * h, .04), .16))
        return o
    def head_sculpt(s, res=.065):
        g, h, H = s.a, s.hs, s.H; w = (3.7 if g["mane"] < .8 else 4.9) * h * max(1, g["headw"]); top = max(e[0][1] + e[1][1] * s.EL for e in s.EARS.values()); wide = max(abs(e[0][0] + e[1][0] * s.EL) for e in s.EARS.values()) + .8
        sc = Sculpt(A(-max(w, wide), H[1] - (2.9 if g["mane"] < .8 else 5.0) * h, H[2] - 3.6 * h), A(max(w, wide), max(top, H[1] + (4.6 * h if g["mane"] >= .8 else 0)) + 1.2 + 1.3 * g["tuft"], H[2] + (3.2 if g["mane"] < .8 else 4.2) * h), res, minpad=1.2)
        for sh, k in s.headshapes() + s.headmane() + s.cheekpoints(): sc.add(sh, k)
        for sx in (1, -1):
            b, a, F = s.EARS[sx]; sc.add(s.earcone(sx), .45); sc.cut(s.ear_cut(sx), .08)
            sc.add(s.skullshape(), .06)
            if g["tuft"] > .25: sc.add(lock(b + a * s.EL * .86, a, 1.25 * g["tuft"] + .35, .24, .03), .12)
        return sc
    def body_sculpt(s, res=.10):
        g = s.a; w = 3.4 * max(1, g["girth"] * max(g["chest"], g["hips"])) + 1.2 + 2.6 * g["mane"]; T = np.array(s.T); m = 1.6 + 2.0 * g["tailw"]
        sc = Sculpt(A(-w, -.35, min(s.zf - 4.8 - 2 * g["mane"], s.NT[2] - 3)), A(w, max(s.NT[1] + 2.6 + 2 * g["mane"], T[:, 1].max() + m), T[:, 2].max() + m), res, minpad=1.8)
        for grp in list(s.bodyparts().values()) + [s.fur(), s.maneshape()]:
            for sh, k in grp: sc.add(sh, k)
        return sc

# ---------------------------------------------------------------- coat: flat clean areas of colour, no hair strands, no grain
coatm.fbm = lambda p, f, seed=0, o=3: coatm.noise(p, np.minimum(np.array(f, float) * np.ones(3), .75), seed)      # soft wavy edges instead of ragged ones
BOLD = dict(tabby=lambda k: dict(k, n=k.get("n", 7) * .72, w=min(.62, k.get("w", .4) * 1.25), legn=4, brk=0, warp=.3), spots=lambda k: dict(k, n=max(26, int(k.get("n", 150) * .34)), r=k.get("r", .26) * 1.75), rosettes=lambda k: dict(k, n=max(22, int(k.get("n", 95) * .42)), r=k.get("r", .5) * 1.55, ring=.24),
            rings=lambda k: dict(k, n=k.get("n", 6) * .7, w=k.get("w", .45)), waves=lambda k: dict(k, n=k.get("n", 5) * .7), speckle=lambda k: dict(k, f=k.get("f", 3.2) * .62))
class ToonCoat(Coat):
    def m_bib(s, o, k, w=1.0, low=-1.9):
        """a pale chest running from the chin to a zigzag point between the front legs"""
        p = o["p"]
        if o["head"]: q = o["q"]; return nss(-1.42, -1.62, q[:, 1]) * nss(.9, .3, q[:, 2]) * nss(1.25, 1.05, np.abs(q[:, 0]))
        c = s.cat; g = c.a["girth"] * c.a["chest"]; y = (p[:, 1] - c.hy) / g; jag = np.abs(np.mod(y * 1.15 + .2, 1.0) - .5) * 2; hw = np.interp(y, [low, -1.0, .2, 1.4, 5], [0, .50, 1.02, 1.12, 1.22]) * w * g * (.80 + .24 * jag)
        return nss(.05, -.05, np.abs(p[:, 0]) - hw) * (o["n"][:, 2] < .1) * (p[:, 2] < c.zf + .4)
    def m_muzzle(s, o, k, blaze=.0, w=1.0, chin=True):
        if not o["head"]: return 0 * o["p"][:, 0]
        q = o["q"]; x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; m = nss(1.05, .97, np.hypot(x / (1.02 * w * s.cat.a["muzzlew"]), (y + 1.20) / .62)) * (z < -1.0); m = np.maximum(m, nss(-1.40, -1.50, y) * (z < .6) * (x < 1.6))
        if blaze: hw = np.interp(y, [-.8, -.3, .4, 1.25, 1.6], [.46, .30, .22 * blaze, .10 * blaze, -.1]); m = np.maximum(m, nss(.04, -.04, x - hw) * (y > -.9) * (z < .4))
        return m
    def m_mane(s, o, k):
        c = s.cat; p = o["p"]
        if o["head"]: q = o["q"]; return 0 * q[:, 0] if c.a["mane"] < .8 else nss(.06, -.02, np.min([sh.d(p) for sh, _ in c.headmane()], axis=0)) * nss(-.1, .25, q[:, 2] + .25 * np.abs(q[:, 0])) * (np.max([(p - c.EARS[i][0]) @ c.EARS[i][1] for i in (1, -1)], axis=0) < .6)
        return nss(.12, -.02, field(c.maneshape(), p)) * (1 - o["tail"]) if c.a["mane"] >= .3 else 0 * p[:, 0]
    def m_eyerim(s, o, k, r=.42): return 0 * o["p"][:, 0]
    def facelines(s, o, w=1.0):
        """three bold strokes on the forehead, one or two on each cheek"""
        q = o["q"]; x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; e = lambda d: nss(.04, -.04, d); m = 0
        for x0, wd, y0 in ((0, .17, .62), (.60, .15, .86)): m = np.maximum(m, e(np.abs(x - x0 - .10 * (y - y0)) - w ** .5 * wd * nss(y0 - .05, y0 + .55, y)) * (y > y0) * (z < 1.4))
        for yy, wd in ((-.28, .17), (-.88, .15)): m = np.maximum(m, e(np.abs(y - yy + .16 * (z + 1)) - w ** .5 * wd * np.sqrt(np.clip(1 - ((z - .05) / 1.05) ** 2, 0, 1))) * (x > 1.3) * (np.abs(z - .05) < 1.05))
        ear = np.max([(o["p"] - s.cat.EARS[i][0]) @ s.cat.EARS[i][1] for i in (1, -1)], axis=0); return m * (ear < .5)
    def colour(s, p, n, head, ao):
        o = s.ctx(p, n, head); sp = s.spec; c = np.tile(rgb(sp["base"]), (len(p), 1))
        for layer in sp["coat"]:
            kind_, col = layer[0], layer[1]; kw = dict(layer[2]) if len(layer) > 2 else {}; kw = BOLD[kind_](kw) if kind_ in BOLD else kw
            if kind_ == "dorsal" or kind_ == "facelines" and False: pass
            if isinstance(col, (list, tuple)): fl = {k: kw.pop(k) for k in ("f", "seed", "axis") if k in kw and (kind_ == "all" or k == "axis")}; cc = s.flow(p, col, **fl)
            else: cc = rgb(col)
            op = kw.pop("op", 1.0); only = kw.pop("on", None); under = kw.pop("clear", None)
            if only and (only == "head") != head: continue
            if kind_ not in ("back", "grad", "rump", "points", "all", "facets", "veins", "patches", "waves", "layers"): op = 1.0 if op >= .5 else op
            m = getattr(s, "m_" + kind_)(o, sp, **kw) * op; m = m * (1 - under * s.m_belly(o, sp)) if under is not None else m; m = np.clip(m * np.ones(len(p)), 0, 1)
            if kind_ not in ("back", "grad", "rump", "all", "facets"): m = np.clip((m / max(op, 1e-3) - .5) * 2.2 + .5, 0, 1) * op      # crisp, like a sticker
            c = coatm.mix(c, cc, m)
        if head:                                                 # the inside of the ear: one plain shape
            pk = rgb(sp.get("inner", "f0a4b4")); pf = rgb(sp["innerfur"]) if "innerfur" in sp else np.clip(pk * .55 + .45, 0, 1)
            for sx in (1, -1):
                b, a, F = s.cat.EARS[sx]; r = p - b; t = (r @ a) / s.cat.EL; d = s.cat.ear_cut(sx).d(p); m = nss(.085, .045, d) * (t > .02) * nss(-.5, -.2, n @ F[:, 2]) * nss(.16, .24, s.cat.skullshape().d(p) / s.cat.hs); c = coatm.mix(c, pk, m)
                x = -(r @ F[:, 0]) * np.sign(F[0, 0]) * sx / (1.1 * s.cat.a["earw"]); jag = np.abs(np.mod(t * 5, 1) - .5) * .5; c = coatm.mix(c, pf, m * nss(.04, -.04, t - .20 - .50 * x + jag) * (x > -.1) * .75)
        # painted light: a little darker underneath and in the folds, a little lighter on top; shadows lean to violet like the map's
        up = nss(-.9, .9, n[:, 1]); sh = (.80 + .20 * nss(.1, .95, ao)) * (.90 + .13 * up); c = c * np.stack([sh ** 1.04, sh ** 1.10, sh ** .86], 1); return np.clip(c, 0, 1)

# ---------------------------------------------------------------- the face
class Eye:
    """One eye in its own frame on the face (looking out along its own normal, never projected from the front). u runs outward, v up."""
    def __init__(s, cat, dr, sx):
        g, k = cat.a, cat.hs; s.k, s.sx = k, sx; s.W, s.T, s.B, s.tl, s.r = g["eyeW"] * k, g["eyeT"] * k, g["eyeB"] * k, g["tilt"], g["round"]; H = cat.H
        c0 = dr.cast("head", A(g["eyex"] * k * g["headw"] ** .6 * sx, H[1] + g["eyey"] * k, H[2] - 12), A(0, 0, 1)); s.c = c0[0]; n = unit(sum((dr.cast("head", s.c + A(a * sx, b, -9) * 1.0, A(0, 0, 1)) or c0)[1] for a in (-.45, 0, .45) for b in (-.4, 0, .4)))
        yaw = clamp(math.atan2(abs(n[0]), -n[2]), math.radians(24), math.radians(40)); pt = clamp(n[1], -.02, .22); s.n = unit(A(math.sin(yaw) * sx, pt, -math.cos(yaw))); U = unit(np.cross((0, 1, 0), s.n)); s.U = U if U[0] * sx > 0 else -U; V = np.cross(s.U, s.n); s.V = V if V[1] > 0 else -V
        P, D = [], []
        for u in np.linspace(-1.2, 1.5, 12):
            for v in np.linspace(-1.35, 1.5, 11):
                t = dr.cast("head", s.at(u * s.W, v * s.T) + s.n * 2 * k, -s.n, 4 * k)
                if t: P.append((u * s.W, v * s.T)); D.append(2 * k - t[2])
        P, D = np.array(P), np.array(D); s.M = lambda u, v: np.stack([np.ones_like(u), u, v, u * u, u * v, v * v], -1); s.co = np.linalg.lstsq(s.M(P[:, 0], P[:, 1]), D, rcond=None)[0]; e = np.abs(P[:, 0]) < 1.1 * s.W; s.lift = float(np.percentile((D - s.M(P[:, 0], P[:, 1]) @ s.co)[e], 60))
        s.dr = dr
    def at(s, u, v): return s.c + s.U * u + s.V * v
    def P(s, u, v, up=0.0):
        h = float(s.M(np.array(u, float), np.array(v, float)) @ s.co) + s.lift; return s.at(u, v) + s.n * (h + up * s.k)
    def rim(s, a, grow=0.0):
        """outline at angle a (0 = outer corner, 90 = top): almond to round"""
        c, q = math.cos(a), math.sin(a); p = .62 + .38 * s.r; v = (s.T if q > 0 else s.B) * math.copysign(abs(q) ** (1 / p if abs(q) < 1 else 1), q); sh = 1.0 + .10 * (1 - s.r) * c; u = s.W * c * sh
        x = math.hypot(c * s.T, q * s.W) + 1e-6; u += grow * s.k * c * s.T / x; v += grow * s.k * q * s.W / x; return u, v + s.tl * u
class ToonDresser(Dresser):
    def ball(s, m, c, r, col, w, su=8, sv=6, M=None): return Dresser.ball(s, m, c, r, col, w, min(su, 7 if np.max(r) > .25 else 6), min(sv, 5 if np.max(r) > .25 else 4), M)
    def face(s):
        c, g, sp = s.c, s.c.a, s.spec; H, k = c.H, c.hs; HD = {"Head": 1}; e = sp.get("eye", "4fae3f"); e1, e2 = (rgb(e[0]), rgb(e[1])) if isinstance(e, (list, tuple)) else (rgb(e), np.clip(rgb(e) * .6 + .4, 0, 1)); ink = rgb(sp.get("liner", "17121f")); fierce = g["kind"] == "FIERCE"; N = 20; ang = [2 * math.pi * i / N for i in range(N)]; s.eyes = {}; s.lids = []
        F3 = (lambda E: ("dir", E.n))
        for sx in (1, -1):
            E = s.eyes[sx] = Eye(c, s, sx); out = F3(E); pw = g["pup"] * E.W * (.62 if fierce else .80); ph = (E.T + E.B) * .5 * (.92 if fierce else .84); vc = (E.T - E.B) * .5
            def pupil(a, r=1.0, f=1.0): u = -.06 * E.W + pw * r * f * math.cos(a) * (1 - .30 * fierce * abs(math.sin(a))); return u, vc + E.tl * u + ph * r * math.sin(a)
            def fan(buf, edge, col, up): V = [E.P(*np.mean([edge(a) for a in ang], 0), up)] + [E.P(*edge(a), up) for a in ang]; s.buf(buf).add(V, [(0, 1 + i, 1 + (i + 1) % N) for i in range(N)], col, HD, out=out)
            def band(buf, ea, eb, ca, cb, ua, ub): V, f = lathe([[E.P(*ea(a), ua) for a in ang], [E.P(*eb(a), ub) for a in ang]]); s.buf(buf).add(V, f, np.concatenate([ca, cb]), HD, out=out)
            t = np.array([[.5 + .5 * math.sin(a)] for a in ang]); iris = lambda d: (e2 * (1 - t) + e1 * t) * d; pc = rgb(sp.get("pupilcol", "0d0a14"))
            inside = lambda a: tuple(np.array(pupil(a)) + (np.array(E.rim(a)) - np.array(pupil(a))) * 0)      # pupil, iris and liner share their edges: no layers to flicker
            fan("Eye", inside, pc, .050); band("Eye", inside, E.rim, iris(1.0), iris(.90), .050, .040)
            lash = g["lash"] * sp.get("lash", 1.0); lw = lambda a: (.045 + .105 * max(0, math.sin(a)) ** .7 * (1 + .25 * math.cos(a))) * lash if math.sin(a) > -.05 else .038
            band("Eye", E.rim, lambda a: E.rim(a, lw(a)), np.tile(ink, (N, 1)), np.tile(ink, (N, 1)), .042, .020)
            wl = g["wing"] * .40 * k                              # the flick at the outer corner
            if wl > .1: a0, a1 = E.rim(.12, .02), E.rim(.85, lw(.85)); tip = (E.W * 1.10 + wl, E.tl * E.W + .30 * k + .55 * wl); s.buf("Eye").add([E.P(*a0, .034), E.P(*a1, .034), E.P(*tip, .030)], [(0, 1, 2)], ink, HD, out=out)
            for gu, gv, gr in (((-.30, .46, .13),) if fierce else ((-.26 * sx - .05, .46, .21), (.22 * sx - .05, -.34, .10))):      # catchlights
                gu, gv, gr = gu * E.W, gv * E.T, gr * E.W; s.buf("Eye").add([E.P(gu, gv, .066)] + [E.P(gu + gr * math.cos(a), gv + E.tl * gu + gr * math.sin(a), .064) for a in ang[::2]], [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)], A(1, 1, 1), HD, out=out)
            # other faces (Shared.CatEyes): shut and smiling hide the eye, so only their line is needed; the lids lie over the open eye
            us = np.linspace(-1, 1, 9)
            def line(buf, f, w_): V, q = lathe([[E.P(u * E.W, f(u) + d * w_ * k * (1 - .55 * u * u), .050) for u in us] for d in (1, -1)], False); s.buf(buf).add(V, q, ink, HD, out=out)
            line("EyeClosed", lambda u: E.tl * u * E.W - .42 * E.B * (1 - u * u) - .10 * E.B, .070 * max(1, lash * .8)); line("EyeHappy", lambda u: E.tl * u * E.W + .62 * E.T * (1 - abs(u) ** 2.2) - .30 * E.B, .085 * max(1, lash * .8))
            def lid(buf, f):
                up_ = [E.rim(math.pi * (1 - i / 12), lw(math.pi * (1 - i / 12)) + .01) for i in range(13)]; lo = [(u, min(max(f(u / E.W), E.rim(-math.acos(clamp(u / E.W, -1, 1)), .04)[1]), v)) for u, v in up_]; V, q = lathe([[E.P(u0 + (u1 - u0) * r / 5, v0 + (v1 - v0) * r / 5, .080 + .001 * r) for (u0, v0), (u1, v1) in zip(up_, lo)] for r in range(6)], False); s.lids.append((buf, len(s.buf(buf).c), V, E.n, 1.0)); s.buf(buf).add(V, q, ink, HD, out=out)
                V, q = lathe([[E.P(u, v + .01 * k, .090) for u, v in lo], [E.P(u, v - .085 * k * (1 - .5 * (u / E.W) ** 2), .086) for u, v in lo]], False); s.buf(buf).add(V, q, ink, HD, out=out)
            lid("LidAngry", lambda u: E.T * (.30 + .50 * u) + E.tl * u * E.W); dz = sp.get("drowsy"); lid("LidHalf", (lambda u: E.T * (.20 - .34 * u + .20 * (1 - u * u))) if dz else lambda u: E.T * .10 + E.tl * u * E.W * .8)
            big = lambda a: (-.04 * E.W + min(E.W * .74, ph) * math.cos(a), vc + ph * .98 * math.sin(a)); fan("EyeWide", big, pc, .070)
            for gu, gv, gr in ((-.26 * sx, .42, .24), (.22 * sx, -.34, .11)): gu, gv, gr = gu * E.W, gv * E.T, gr * E.W; s.buf("EyeWide").add([E.P(gu, gv, .084)] + [E.P(gu + gr * math.cos(a), gv + gr * math.sin(a), .082) for a in ang[::2]], [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)], A(1, 1, 1), HD, out=out)
        # nose, mouth, whiskers
        FW = A(0, 0, -1); ny = -.72
        def lay(x, y, off): t_ = s.cast("head", H + A(x * k, y * k, -12), A(0, 0, 1)); return (t_[0] if t_ else H + A(x, y, -2.2) * k) + FW * off * k
        nc = rgb(sp.get("nose", "e88a98")); ns = g.get('nosez', 1); pts = [(x * ns, y * ns) for x, y in [(-.27, .13), (-.14, .19), (.14, .19), (.27, .13), (.20, -.02), (.05, -.15), (-.05, -.15), (-.20, -.02)]]
        V, f = lathe([[lay(x * r, ny + y * r, z) for x, y in pts] for r, z in ((1.12, -.02), (.92, .075))]); a_ = len(V); V = np.concatenate([V, [lay(0, ny + .03, .10)]]); f += [(a_, 8 + i, 8 + (i + 1) % 8) for i in range(8)]; s.buf("Trim").add(V, f, nc, HD, out=("dir", FW))
        s.lay, s.ny = lay, ny; mc = rgb(sp.get("mouth", "5a3038")); s.mouth = lay(0, ny - .42, 0)
        def ribbon(P_, w_, col, buf="Trim", off=.022):            # a flat painted line
            P_ = [A(*p) for p in P_]; V = []
            for i, p in enumerate(P_): d = unit(P_[min(i + 1, len(P_) - 1)] - P_[max(i - 1, 0)]); o = np.cross(d, A(0, 0, 1)); o = o / (np.linalg.norm(o) + 1e-9); w1 = w_ * (1 - (0 if off > .1 else .55) * (i / (len(P_) - 1)) ** 3); V += [lay(*(p + o * w1)[:2], off), lay(*(p - o * w1)[:2], off)]
            s.buf(buf).add(V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P_) - 1)], col, HD, out=("dir", FW))
        ribbon([(0, ny - .13, 0), (0, ny - .24, 0), (0, ny - .35, 0)], .032, mc)
        for q in (1, -1): ribbon([(q * x, ny + y, 0) for x, y in ((0, -.35), (.12, -.44), (.27, -.48), (.42, -.45), (.56, -.36), (.62, -.30))], .034, mc)
        up = [(x, ny - .40 - .10 * math.sin(math.pi * abs(x) / .40)) for x in np.linspace(-.38, .38, 7)]; lo = [(x, ny - .42 - .46 * (1 - (abs(x) / .38) ** 2.4) ** .6) for x in np.linspace(-.38, .38, 7)]
        V, f = lathe([[lay(*p, .05) for p in up], [lay(*p, .05) for p in lo]], False); s.buf("MouthOpen").add(V, f, rgb("7c2c40"), HD, out=("dir", FW)); t_ = [(.20 * math.cos(a), ny - .72 + .11 * math.sin(a)) for a in ang[::2]]; s.buf("MouthOpen").add([lay(0, ny - .70, .075)] + [lay(*p, .07) for p in t_], [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)], rgb("ee8a9c"), HD, out=("dir", FW))
        wc = rgb(sp.get("whisker", "ffffff")); L = ((2.7 if fierce else 2.1) if g["kind"] != "KITTEN" else 1.7) * g.get("whisk", 1)
        for sx in (1, -1):
            for y, up_, dr_ in ((-.86, .34, .22), (-1.02, .12, .42), (-1.16, -.10, .72)):
                b = lay(.62 * sx * g["muzzlew"], y, -.03); P_ = [b + A(sx * L * t, up_ * t * 1.4 - dr_ * t ** 2 * 1.2, .55 * t) * k for t in (0, .35, .7, 1)]; Dresser.tube(s, "Trim", P_, [.026 * k, .021 * k, .013 * k, .003], wc, HD, 3)
        if c.id.startswith("Mother_"):                           # a snarl: a wide mouth with four fangs and a wrinkled nose
            xs = np.linspace(-.62, .62, 9); up = [(x, ny - .36 - .12 * math.sin(math.pi * abs(x) / .62)) for x in xs]; lo = [(x, ny - .40 - .60 * (1 - (abs(x) / .62) ** 2.4) ** .6) for x in xs]; V, f = lathe([[lay(p[0] + (q[0] - p[0]) * r / 5, p[1] + (q[1] - p[1]) * r / 5, .085) for p, q in zip(up, lo)] for r in range(6)], False); s.buf("MouthSnarl").add(V, f, rgb("6a2036"), HD, out=("dir", FW))
            for q in (1, -1): s.fang("MouthSnarl", q * .36, ny - .455, .40, .115, .075); s.fang("MouthSnarl", q * .20, ny - .955, -.24, .085, .070)
            ribbon([(x, y + .005, 0) for x, y in up], .034, mc, "MouthSnarl", .150)       # the lip lies over the roots of the teeth
            for q in (1, -1):
                for y in (.24, .40): ribbon([(q * .16, ny + y, 0), (q * .32, ny + y + .07, 0), (q * .48, ny + y + .03, 0)], .035, mc, "MouthSnarl")
import acc; acc.install(ToonDresser)
import acc2; acc2.install(ToonDresser, ToonCoat, coatm)
import acc3; acc3.install(ToonDresser, ToonCoat, coatm)
import acc4; acc4.install(ToonDresser, ToonCoat, coatm)
import acc5; acc5.install(ToonDresser, ToonCoat, coatm)
import acc6; acc6.install(ToonDresser, ToonCoat, coatm); import acc7; acc7.install(ToonDresser, ToonCoat, coatm); import acc8; acc8.install(ToonDresser, ToonCoat, coatm); import acc9; acc9.install(ToonDresser, ToonCoat, coatm); import acc10; acc10.install(ToonDresser, ToonCoat, coatm)

# ---------------------------------------------------------------- one cat
def normals(sculpt_v, sculpt_q, V, Nlow, n=14):
    """soft shading taken from the smooth sculpt, so few triangles still look round"""
    o = B_.tomesh("hi", sculpt_v, sculpt_q); v, nn = B_.arr(o); bpy.data.objects.remove(o); t = KDTree(len(v)); [t.insert(p, i) for i, p in enumerate(v)]; t.balance(); out = np.empty_like(V)
    for i, p in enumerate(V):
        q = nn[[j for _, j, _ in t.find_n(p, n)]]; q = q * np.sign(q @ Nlow[i] + 1e-9)[:, None]; out[i] = unit(q.sum(0) + 1e-6)
    return out
FACE = ("EyeClosed", "LidAngry", "LidHalf", "EyeHappy", "EyeWide", "MouthOpen", "MouthSnarl"); MERGE = ("Cloth", "Metal", "Gem", "Glass", "Trim")
BUDGET = dict(ADULT=(2100, 1500), FIERCE=(2400, 1700), KITTEN=(1700, 1400))
def settle(o, V, eyes):
    """lay the fur round each eye level with it, so the eye sits in the face instead of on it"""
    V = V.copy(); k = 1
    for E in eyes.values():
        d = V - E.c; u, v, h = d @ E.U, d @ E.V, d @ E.n; want = E.M(u, v) @ E.co + E.lift - .035 * E.k; m = v - E.tl * u; r = np.hypot(u / (E.W * 1.12), m / (max(E.T, E.B) * 1.2)); w = nss(1.75, 1.05, r) * (np.abs(h - want) < .7 * E.k); V += E.n * ((want - h) * w)[:, None]
    o.data.vertices.foreach_set("co", (V[:, [0, 2, 1]] / 10).astype(np.float32).ravel()); o.data.update(); return V
def make(cid):
    t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); spec = dict(cats.CATS[cid]); spec.update(TWEAK.get(cid, {}).get("spec", {})); cat = Toon(design(cid)); cat.id = cid; nb_, nh_ = BUDGET[cat.a["kind"]]; nb_ += (0, 0, 250, 900)[cat.a["hair"]]; nh_ += 350 * (cat.a["mane"] >= .8)
    bv, bq = cat.body_sculpt().mesh(); hv, hq = cat.head_sculpt().mesh(); body = B_.toy("Body", bv, bq, nb_ + int(300 * (cat.a["mane"] > .4))); head = B_.toy("Head", hv, hq, nh_); BV, BN = B_.arr(body); HV, HN = B_.arr(head); BN = normals(bv, bq, BV, BN); HN = normals(hv, hq, HV, HN)
    tri = lambda o: np.array([p.vertices[:] for p in o.data.polygons]); bf, hf = tri(body), tri(head); dr = ToonDresser(cat, spec, (HV, hf), (BV, bf)); dr.face()
    for a in spec.get("acc", []): parts.Buf.now = a[0] in ("collar", "scarf", "usekh", "armor"); getattr(dr, "a_" + a[0])(**(a[1] if len(a) > 1 else {}))
    HV = settle(head, HV, dr.eyes); parts.Buf.now = False; arm = B_.rig(cat, dr.extra); nb, wb = cat.weights(BV); nh, wh = cat.head_weights(HV); B_.skin(body, nb, wb, arm); B_.skin(head, nh, wh, arm); body.modifiers.clear(); head.modifiers.clear(); nB = len(BV); B_.active(body); head.select_set(True); body.select_set(True); bpy.ops.object.join(); fur = body; fur.name = fur.data.name = "FurToy"
    V, _ = B_.arr(fur); N = np.concatenate([BN, HN]); hm = np.arange(len(V)) >= nB; fa = tri(fur); ao = B_.occlusion(V, N, BVHTree.FromPolygons([Vector(v) for v in V], fa.tolist()), 20); coat = ToonCoat(cat, spec, HV, BV)
    B_.active(fur); fur.data.uv_layers.new(name="UV"); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.006, area_weight=.3); bpy.ops.object.mode_set(mode="OBJECT"); img = B_.texture(fur, V, N, hm, coat, ao, cid)
    fur.data.normals_split_custom_set_from_vertices(N[:, [0, 2, 1]].tolist())
    for bn, i, lv, ln_, dk in dr.lids: q = np.array(lv, float).reshape(-1, 3); dr.bufs[bn].c[i] = coat.colour(q, np.tile(ln_, (len(q), 1)), True, np.full(len(q), .9)) * dk
    fur.data.materials.clear(); fur.data.materials.append(B_.material("Fur", img)); m = fur.modifiers.new("Armature", "ARMATURE"); m.object = arm; objs = [fur]; info = {"tris": len(fa), "parts": {"FurToy": len(fa)}}
    for n in MERGE:                                              # everything it wears is one mesh: one draw call
        if n in dr.bufs:
            b, a = dr.bufs.pop(n), dr.buf("Acc")
            for v, f, c_, (cnt, w), h in zip(b.v, b.f, b.c, b.w, b.held): f0 = f - f.min() if len(f) else f; a.v.append(v); a.f.append(f - (OFF := sum(len(x) for x in b.v[:next(i for i, x in enumerate(b.v) if x is v)])) + a.n); a.c.append(c_); a.w.append((cnt, w)); a.held.append(h); a.n += len(v)
    for name, buf in dr.bufs.items():
        v, f, c = buf.get(); o = B_.tomesh(name, v, f, True); at = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.concatenate([np.clip(c, 0, 1), np.ones((len(c), 1))], 1).astype(np.float32).ravel())
        for p in o.data.polygons: p.use_smooth = True
        o.data.materials.append(B_.material(name)); names, k = {}, 0
        for j, (n, w) in enumerate(buf.w):
            q = v[k:k + n]; near = None
            if isinstance(w, str): nn, ww = cat.weights(q); near = dict(zip(nn, np.tile(ww.mean(1, keepdims=True), (1, n)) if w == "body1" else ww))
            elif any(a.startswith(B_.ROOTED) for a in w) and (any(a.startswith(B_.ROOTED[:5]) for a in w) or np.ptp(q, axis=0).max() < 3) and not buf.held[j] and type(w).__name__ != "Rigid":
                hit = [dr.bb.find_nearest(Vector(x)) for x in q]; d = np.array([h[3] for h in hit]); i = np.argsort(d)[:max(3, n // 5)]
                if d.min() < 1.2: nn, ww = cat.weights(np.array([hit[t][0][:] for t in i])); near = dict(zip(nn, ww.mean(1)))
            for a, b in (near or w).items():
                if np.max(b) > .005: names.setdefault(a, np.zeros(len(v)))[k:k + n] = b
            k += n
        W = np.stack(list(names.values())); od = np.argsort(-W, axis=0)[4:]; np.put_along_axis(W, od, 0, axis=0); W /= np.maximum(W.sum(0), 1e-9)
        if name in ("Acc", "Glow", "Metal", "Gem"):              # points that touch move together, whatever piece they belong to
            _, same = np.unique(np.round(v * 2000 / 5).astype(int), axis=0, return_inverse=True); same = same.ravel(); cnt = np.bincount(same); W = np.stack([np.bincount(same, x) / cnt for x in W])[:, same]; od = np.argsort(-W, axis=0)[4:]; np.put_along_axis(W, od, 0, axis=0); W /= np.maximum(W.sum(0), 1e-9)
        B_.skin(o, list(names), W, arm); objs.append(o); info["parts"][name] = len(f); info["tris"] += len(f)
    info["shown"] = sum(n for k, n in info["parts"].items() if k not in FACE); d5 = cat.T[5] - cat.T[4]; info["tailtip"] = round(math.atan2(d5[1], d5[2]), 3); info["mouth"] = [round(float(q), 2) for q in dr.mouth]; info["hs"] = cat.hs; info["kind"] = cat.a["kind"]; json.dump(info, open(os.path.join(HERE, "out", cid + ".json"), "w"))
    num = lambda x: ("n" if round(x * 1000) < 0 else "") + str(abs(round(x * 1000)))
    for o in objs: o.data.validate(); o.name = o.data.name = o.name if o.name != "EyeClosed" else "EyeClosed_" + "_".join(map(num, (info["tailtip"], info["mouth"][1], info["mouth"][2], cat.hs)))
    for x in bpy.context.view_layer.objects: x.select_set(False)
    for o in objs + [arm]: o.select_set(True)
    bpy.context.view_layer.objects.active = arm; bpy.ops.export_scene.gltf(filepath=os.path.join(HERE, "out", cid + ".glb"), export_format="GLB", use_selection=True, export_skins=True, export_animations=False, export_yup=True, export_vertex_color="MATERIAL")
    for o in objs[1:]: at = o.data.color_attributes["Col"]; q = np.empty(len(at.data) * 4, np.float32); at.data.foreach_get("color", q); q = q.reshape(-1, 4); q[:, :3] = B_.lin(q[:, :3]); at.data.foreach_set("color", q.ravel())
    for o in objs: o.name = o.name.split("_")[0]
    if "--norender" not in ARGS: B_.render(cid, cat, objs)
    print("TOON", cid, cat.a["kind"], "tris", info["tris"], "shown", info["shown"], info["parts"], "%.0fs" % (time.time() - t0), flush=True)
for c in [a for a in ARGS if a[0] != "-"]:
    try: make(c)
    except Exception: import traceback; print("FAILED", c); traceback.print_exc()
