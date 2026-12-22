# The feline builder, part 2: coats. Colours every texel of a cat's skin from where it sits on the body.
import math
import numpy as np
from anatomy import A, unit, nss, field
from sdf import Ell

_T = np.random.RandomState(5).rand(64, 64, 64).astype(np.float32)
def noise(p, f, seed=0):
    """Smooth value noise 0..1; f = frequency per stud (one number or one per axis)."""
    q = p * np.array(f, float) + seed * 7.31 + 100.0
    i = np.floor(q).astype(int); t = q - i; t = t * t * (3 - 2 * t); out = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (t[:, 0] if dx else 1 - t[:, 0]) * (t[:, 1] if dy else 1 - t[:, 1]) * (t[:, 2] if dz else 1 - t[:, 2])
                out = out + w * _T[(i[:, 0] + dx) & 63, (i[:, 1] + dy) & 63, (i[:, 2] + dz) & 63]
    return out
def fbm(p, f, seed=0, o=3):
    f = np.array(f, float) * np.ones(3); s = 0; a = 1; t = 0
    for k in range(o): s = s + a * noise(p, f * 2 ** k, seed + k); t += a; a *= .5
    return s / t
def rgb(c):
    if isinstance(c, str): c = c.lstrip("#"); return A(*(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)))
    return A(*c) / 255
def mix(c, d, m): return c * (1 - m[:, None]) + d * m[:, None]
def tri(x): return np.abs(np.mod(x, 1.0) - .5) * 2          # 1 at whole numbers, 0 between them
def poisson(v, n, seed, keep):
    """About n evenly spread points of the vertices v where keep is true."""
    r = np.random.RandomState(seed); c = v[keep]
    if len(c) == 0: return np.zeros((0, 3))
    c = c[r.permutation(len(c))[:4000]]; out = [c[0]]; d = np.linalg.norm(c - c[0], axis=1)
    for _ in range(min(n, len(c)) - 1):
        w = d * (1 + .35 * r.rand(len(d))); i = int(np.argmax(w)); out.append(c[i]); d = np.minimum(d, np.linalg.norm(c - c[i], axis=1))
    return np.array(out)
def nearest(p, c):
    bd = np.full(len(p), 1e3, np.float32); bi = np.zeros(len(p), int); p = p.astype(np.float32); c = c.astype(np.float32)
    for i in range(0, len(p), 60000):
        q = p[i:i + 60000]; d2 = (q ** 2).sum(1)[:, None] + (c ** 2).sum(1)[None] - 2 * q @ c.T
        j = d2.argmin(1); bi[i:i + 60000] = j; bd[i:i + 60000] = np.sqrt(np.maximum(d2[np.arange(len(q)), j], 0))
    return bd, bi

# ---- small shapes painted on the flanks (u right, v up, in units of their size); each returns 0..1
def _poly(u, v, n, k, rot=0):
    a = np.arctan2(u, v) + rot; r = np.hypot(u, v); return r * (1 + k * np.cos(a * n))
def shape2d(kind, u, v):
    r = np.hypot(u, v); a = np.arctan2(u, v); e = lambda d: nss(.06, -.06, d)
    if kind == "dot": return e(r - .8)
    if kind == "flower": return e(r - (.62 + .34 * np.cos(5 * a)))
    if kind == "clover": return np.maximum(e(r - (.50 + .42 * np.abs(np.cos(1.5 * a + 0)) ** .6 * 1.0) * (.92)), e(np.maximum(np.abs(u - .12 * v ** 2) - .07, np.abs(v + .75) - .45)))
    if kind == "star": return e(r * (1 + .55 * tri(a / (2 * math.pi) * 5 + .5) * 1.0) / 1.0 - .85) if False else e(r - (.42 + .55 * (1 - tri_star(a, 5)) ** 1.0))
    if kind == "diamond": return e(np.abs(u) * 1.35 + np.abs(v) - .95)
    if kind == "snow":
        m = 0
        for k in range(3):
            b = k * math.pi / 3; x, y = u * math.cos(b) - v * math.sin(b), u * math.sin(b) + v * math.cos(b)
            m = np.maximum(m, e(np.maximum(np.abs(x) - .07, np.abs(y) - .95)))
            for s in (.55,): m = np.maximum(m, e(np.maximum(np.abs(np.abs(y) - s - np.abs(x)) - .07, np.abs(x) - .28)))
        return m
    if kind == "leaf": return e(np.abs(u) - .42 * np.sqrt(np.clip(1 - v ** 2, 0, 1))) * (1 - .55 * e(np.abs(u) - .04))
    if kind == "fern":
        m = e(np.maximum(np.abs(u) - .05, np.abs(v) - 1))
        for k in np.arange(-.8, .9, .32): L = .62 * (1 - .55 * (k + .8) / 1.7); m = np.maximum(m, e(np.maximum(np.abs(v - k - np.abs(u) * .7) - .075, np.abs(u) - L)))
        return m
    if kind == "rose": return np.maximum(e(r - .85) * (.55 + .45 * nss(.25, .6, tri(r * 1.6 + a / (2 * math.pi)))), 0)
    if kind == "cactus":
        m = e(np.maximum(np.abs(u) - .17, np.abs(v) - .9))
        for s, h in ((1, .1), (-1, -.15)):
            m = np.maximum(m, e(np.maximum(np.abs(v - h) - .11, np.abs(u - s * .32) - .32))); m = np.maximum(m, e(np.maximum(np.abs(u - s * .55) - .11, np.abs(v - h - .22) - .3)))
        return m
    if kind == "sun": return np.maximum(e(r - .5), e(np.abs(r - .8) - .16) * e(.35 - tri(a / (2 * math.pi) * 10)))
    if kind == "moon": return e(r - .85) * (1 - e(np.hypot(u - .38, v - .15) - .72))
    if kind == "drop": return e(np.hypot(u, np.where(v > 0, v * .62, v)) - .6 * (1 - .45 * np.clip(v, 0, 1)))
    if kind == "coral":
        m = e(np.maximum(np.abs(u) - .09, np.abs(v + .3) - .7))
        for s in (1, -1):
            for h, L in ((-.35, .55), (.1, .45)): m = np.maximum(m, e(np.maximum(np.abs(v - h - s * u * 1.1) - .11, np.abs(s * u - L / 2) - L / 2)))
        return m
    if kind == "acorn": return np.maximum(e(np.hypot(u, (v + .2) * .8) - .5), 0)
    if kind == "shell": return e(np.hypot(u, v * .95) - .8) * (.5 + .5 * nss(.15, .4, tri(a * 2.2)))
    if kind == "ring": return e(np.abs(r - .7) - .17)
    raise KeyError(kind)
def tri_star(a, n): return np.abs(np.mod(a / (2 * math.pi) * n + .5, 1.0) - .5) * 2

class Coat:
    def __init__(s, cat, spec, hv, bv):
        s.cat, s.spec, s.hv, s.bv = cat, spec, hv, bv           # hv, bv: head and body vertices (for spreading spots)
    def ctx(s, p, n, head):
        """What each point is part of: masks and coordinates the patterns use."""
        c = s.cat; o = dict(p=p, n=n, head=head); N = len(p)
        if head:
            o["q"] = (p - c.H) / c.hs; return o
        bp = c.bodyparts(); core = field(bp["torso"] + c.maneshape()[:1], p)
        o["legF"] = nss(-.1, .5, core - np.minimum(field(bp["FL"], p), field(bp["FR"], p))); o["legB"] = nss(-.1, .7, core - np.minimum(field(bp["BL"], p), field(bp["BR"], p)))
        o["leg"] = np.maximum(o["legF"], o["legB"]); T = np.array(c.tailpts); d, i = nearest(p, T); R = np.array(c.tailrad)[i]
        nx = np.clip(i, 0, len(T) - 2); seg = T[nx + 1] - T[nx]; f = np.einsum('ij,ij->i', p - T[nx], seg) / np.einsum('ij,ij->i', seg, seg)
        o["tt"] = np.clip((nx + np.clip(f, -.5, 2)) / (len(T) - 1), 0, 1.1); o["tail"] = nss(-.2, .5, core - (d - R)) * (p[:, 2] > c.zb + .8)
        o["u"] = (p[:, 2] - c.zf) / (c.zb - c.zf); o["h"] = (p[:, 1] - (c.hy - 2.1 * c.a["girth"])) / (4.4 * c.a["girth"])
        o["nk"] = nss(.1, .7, ((p - c.NB) @ (c.NT - c.NB)) / ((c.NT - c.NB) @ (c.NT - c.NB))) * (p[:, 2] < c.zf + 3)
        return o
    # ------------------------------------------------------------ masks: each returns 0..1 for every point
    def m_belly(s, o, k, w=1.0, soft=.18):                      # pale underside, chest front, inner legs
        p, n = o["p"], o["n"]
        if o["head"]: q = o["q"]; return nss(-.9, -1.4, q[:, 1] + .15 * fbm(p, 1.6, 3)) * (nss(1.9, -.7, q[:, 2] + .5 * (fbm(p, 1.6, 9) - .5)) if s.cat.a["soft"] else nss(.4, -.2, q[:, 2]))
        j = .22 * (fbm(p, 1.5, 3) - .5) * 2; m = nss(.32 + soft, .32 - soft, o["h"] / w + j) * (1 - o["leg"]) * (1 - o["tail"])
        ch = nss(-.15, -.55, n[:, 2] + j) * nss(1.35 * w, .95 * w, np.abs(p[:, 0]) / s.cat.a["girth"] + j) * (p[:, 2] < s.cat.zf + .3) * (1 - o["legF"] * nss(.62, .5, p[:, 1] / s.cat.hy))
        inn = o["leg"] * nss(-.1, -.6, n[:, 0] * np.sign(p[:, 0]) + j)
        return np.maximum(np.maximum(m, ch), inn)
    def m_bib(s, o, k, w=1.0, low=-1.6):
        p, n = o["p"], o["n"]
        if o["head"]: return s.m_belly(o, k)
        y = p[:, 1] - s.cat.hy; jag = np.mod(p[:, 1] * 1.2, 1.0) - .5; hw = np.interp(y, [low, low + .8, -.2, .8, 2, 5], [0, .5, 1.0, 1.35, 1.25, 1.3]) * w + .3 * jag
        return nss(.06, -.06, np.abs(p[:, 0]) - hw) * nss(0, .25, -n[:, 2] + .25) * (p[:, 2] < s.cat.zf + .2)
    def m_socks(s, o, k, y=2.2, front=None):
        if o["head"]: return 0 * o["p"][:, 0]
        h = np.where(o["p"][:, 2] < 0, front or y, y); return nss(.25, -.25, o["p"][:, 1] - h + 1.1 * (fbm(o["p"], 1.8, 8) - .5)) * o["leg"]
    def m_tailtip(s, o, k, at=.8):
        if o["head"]: return 0 * o["p"][:, 0]
        return nss(-.05, .05, o["tt"] - at + .12 * (fbm(o["p"], 2.2, 4) - .5) * 2) * o["tail"]
    def m_tail(s, o, k): return 0 * o["p"][:, 0] if o["head"] else o["tail"]
    def m_rings(s, o, k, n=6, w=.45, frm=.12):
        if o["head"]: return 0 * o["p"][:, 0]
        x = o["tt"] * n + .25 * (noise(o["p"], .8, 6) - .5); return nss(1 - w - .08, 1 - w + .08, tri(x)) * o["tail"] * nss(frm - .05, frm + .05, o["tt"])
    def m_back(s, o, k, at=.8, soft=.25):                       # darker saddle
        if o["head"]: return nss(.6, 1.6, o["q"][:, 1] + .5 * o["q"][:, 2]) * .8
        return nss(at - soft, at + soft, o["h"] + .25 * (fbm(o["p"], 1.2, 9) - .5)) * (1 - o["leg"]) * (1 - .3 * o["tail"])
    def m_dorsal(s, o, k, w=.32):
        p, n = o["p"], o["n"]
        if o["head"]: q = o["q"]; return nss(w + .08, w - .08, np.abs(p[:, 0])) * nss(1.2, 1.6, q[:, 1]) * (q[:, 2] > -.6)
        top = np.maximum(nss(.45, .75, n[:, 1]) * (1 - o["tail"]), o["tail"] * nss(.1, .5, n[:, 1] + .5 * n[:, 2] * (o["tt"] > .4)))
        return nss(w + .1, w - .1, np.abs(p[:, 0]) + .15 * (noise(p, 1.5, 2) - .5)) * np.maximum(top, o["nk"] * nss(.1, .5, n[:, 2]))
    def m_tabby(s, o, k, n=7, w=.4, low=.18, legs=1.0, face=1.0, warp=.55, brk=0.0, slant=.35, fw=1.0, legn=7):
        """Stripes: down the flanks from the spine, thinning to points; bands on the legs; lines on the face."""
        p = o["p"]
        if o["head"]: return s.facelines(o, fw) * face
        wv = warp * (fbm(p, (.5, .45, .35), 12) - .5) * 2
        x = o["u"] * n + wv + slant * (o["h"] - .5) * 1.6
        th = w * nss(low, low + .75, o["h"] + .2 * (noise(p, .9, 14) - .5)) ** .7
        m = nss(-.16, .14, th - (1 - tri(x))) * nss(.02, .12, th)
        if brk: m = m * nss(brk - .08, brk + .08, fbm(p, (.8, 1.0, .5), 17) + .25)
        fork = nss(.0, .08, .16 * nss(.75, .3, o["h"]) - (1 - tri(x + .5))) * nss(.2, .5, o["h"])
        m = np.maximum(m, fork * .9) * (1 - o["leg"]) * (1 - o["tail"]) * (p[:, 2] > s.cat.zf - 1.5) * nss(-.85, -.5, o["n"][:, 2])
        y = p[:, 1] / s.cat.hy; lx = y * legn + .5 * (noise(p, .9, 21) - .5) + np.abs(p[:, 0]) * .1 - (.32 * (p[:, 2] - s.cat.zb) * o["legB"] if s.cat.a["tufts"] else 0); out = nss(-.75, .1, o["n"][:, 0] * np.sign(p[:, 0]))
        if s.cat.a["tufts"]: out = np.maximum(out, nss(.15, .6, -o["n"][:, 2]) * o["legF"])      # the bands reach round the front of the legs
        lt = w * .95 * nss(.12, .5, y) * out; lg = (np.maximum(nss(.30, .46, fbm(p, (.7, .5, .7), 23)), .9 * o["legF"]) if s.cat.a["tufts"] else nss(.30, .46, fbm(p, (.7, .5, .7), 23))) * nss(-.16, .14, lt - (1 - tri(lx))) * nss(.02, .14, lt) * o["leg"] * nss(.16, .24, y)
        nk = nss(-.07, .07, w * .8 - (1 - tri(p[:, 1] * .75 + .35 * p[:, 2] + .4 * wv))) * o["nk"] * nss(-.25, .25, o["n"][:, 2]) * (1 - np.clip(s.m_mane(o, k) * 1.0, 0, 1))
        return np.maximum(np.maximum(m, lg * legs), nk * .9 * (o["nk"] > .3))
    def facelines(s, o, w=1.0):
        q, n = o["q"], o["n"]; x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; m = 0; e = lambda d: nss(.05, -.05, d)
        # soft brush strokes like the owner's sheet: broad on the crown, fading out above the eyes; little dabs over the brows; short curved cheek strokes
        o_ = o["p"]; wob = .10 * (fbm(o_, .9, 31) - .5) * 2; soft = lambda d: nss(.07, -.07, d)
        for x0, wd, y0, lean in ((0.0, .10, .95, .0), (.42, .135, .55, .16), (.92, .13, .85, .22)):
            m = np.maximum(m, soft(np.abs(x - x0 - lean * (y - .6) + wob) - w * wd * nss(y0 - .1, y0 + .9, y)) * nss(y0 - .1, y0 + .35, y) * (z < 1.9))
        for x0, y0, a_, L_ in ((.86, .62, .35, .20), (1.32, .60, .75, .22)):                                           # dabs above each brow
            u_, v_ = (x - x0) * math.cos(a_) - (y - y0) * math.sin(a_), (x - x0) * math.sin(a_) + (y - y0) * math.cos(a_); m = np.maximum(m, soft((np.hypot(u_ / .085, v_ / L_) - 1) * .085 * w) * (z < .2) * .9)
        back = np.clip(z + 1.3, 0, 3)
        for yy, sl, wd in ((-.20, .30, .15), (-.72, .34, .13)):
            m = np.maximum(m, soft(np.abs(y - yy + sl * back ** 1.25 + wob) - w * wd * nss(0, .35, back) * nss(1.75, .7, back)) * (x > 1.3) * (z > -1.3) * nss(1.8, 1.3, back) * .9)
        return m
    def m_facelines(s, o, k, w=1.0): return s.facelines(o, w) if o["head"] else 0 * o["p"][:, 0]
    def m_tears(s, o, k):                                       # a cheetah's tear lines, inner eye corner to mouth
        if not o["head"]: return 0 * o["p"][:, 0]
        q = o["q"]; x, y = np.abs(q[:, 0]), q[:, 1]; path = np.interp(y, [-1.35, -.8, -.25], [.74, .52, .42])
        return nss(.05, -.05, np.abs(x - path) - .075) * (y > -1.35) * nss(-.16, -.36, y) * (q[:, 2] < -1.0)
    def spots_at(s, o, n, seed, minh=.12, face=True, legs=True):
        head = o["head"]
        if head:
            v = s.hv; q = (v - s.cat.H) / s.cat.hs; ear = np.max([(v - s.cat.EARS[i][0]) @ s.cat.EARS[i][1] for i in (1, -1)], axis=0) > .35
            keep = (q[:, 1] > .45) & (q[:, 2] > -2.0) & ~ear; n = max(6, n // 7)
        else:
            v = s.bv; keep = (v[:, 1] > s.cat.hy * .22) & ((v[:, 1] > s.cat.hy - 1.6) | (np.abs(v[:, 0]) > s.cat.fx * .95)) & (v[:, 1] < s.cat.NT[1] - .3)
        c = poisson(v, n, seed, keep); return nearest(o["p"] + .22 * np.stack([noise(o["p"], 1.7, 31 + i) - .5 for i in range(3)], 1), c) + (c,)
    def fade(s, o):                                             # spots shrink toward the feet and belly
        if o["head"]: return .55
        return np.where(o["leg"] > .5, .68 * np.clip(o["p"][:, 1] / (s.cat.hy * .7), .5, 1), np.clip(.55 + .55 * o["h"], .5, 1)) * (1 - .35 * o["tail"])
    def m_spots(s, o, k, n=150, r=.26, seed=3, **kw):
        d, i, c = s.spots_at(o, n, seed, **kw); rr = r * (.75 + .5 * _T[i % 64, 3, seed % 64]); return nss(.05, -.05, d - rr * s.fade(o))
    def m_rosettes(s, o, k, n=95, r=.5, seed=3, ring=.17, gap=.35, fill=None):
        d, i, c = s.spots_at(o, n, seed); f = s.fade(o); rr = r * (.8 + .4 * _T[i % 64, 5, seed % 64]) * f; v = o["p"] - c[i]
        a = np.arctan2(v[:, 1], v[:, 2] + .6 * v[:, 0]); small = (o["leg"] > .5) if not o["head"] else np.ones(len(d), bool)
        br = nss(gap - .1, gap + .1, .5 + .5 * np.sin(a * 2 + i * 1.7) + .5 * (noise(o["p"], 2.2, 41) - .5) + .25)
        ring_ = nss(.05, -.05, np.abs(d - rr) - ring * f) * br; o["rosfill"] = nss(.05, -.05, d - rr) * (~small)
        return np.where(small, nss(.05, -.05, d - rr * .62), ring_)
    def m_rosfill(s, o, k): return o.get("rosfill", 0 * o["p"][:, 0])
    def m_patches(s, o, k, f=.42, at=.56, seed=50, soft=.02): return nss(at - soft, at + soft, fbm(o["p"], f, seed, 3))
    def m_speckle(s, o, k, f=3.2, at=.74, seed=60):             # round dots of mixed sizes, scattered (at: higher = fewer)
        cell = 2.0 / f; q = o["p"] / cell; b = np.floor(q); out = np.zeros(len(q)); keep = min(.9, (1 - at) * 2.4)
        def h(c, n): x = np.sin(c @ np.array([127.1, 311.7, 74.7]) + n * 53.3 + seed) * 43758.5453; return x - np.floor(x)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for m in (-1, 0, 1):
                    c = b + A(i, j, m); ctr = c + .2 + .6 * np.stack([h(c, 1), h(c, 2), h(c, 3)], 1); r = .13 + .24 * h(c, 4) ** 2; d = np.linalg.norm(q - ctr, axis=1); out = np.maximum(out, (h(c, 5) < keep) * nss(-.05, .05, r - d))
        return out
    def m_waves(s, o, k, n=5, w=.32, amp=.8, seed=70, f=.38):   # flowing, marbled bands along the body
        p = o["p"]; x = p[:, 1] * n * .18 + amp * (fbm(p, f, seed) - .5) * 3 + .25 * np.sin(p[:, 2] * .9); return nss(1 - w - .06, 1 - w + .06, tri(x)) * (1 if not o["head"] else (o["q"][:, 1] > .5))
    def m_layers(s, o, k, n=4.5, w=.4, seed=80):                # sandstone strata
        p = o["p"]; return nss(1 - w - .05, 1 - w + .05, tri(p[:, 1] * n * .16 + .35 * (fbm(p, (.25, .5, .25), seed) - .5) * 2)) * (1 if not o["head"] else (o["q"][:, 1] > .55))
    def m_veins(s, o, k, f=.55, w=.035, seed=90):               # thin branching lines (glowing cracks)
        r = np.minimum(np.abs(fbm(o["p"], f, seed, 2) - .5), np.abs(fbm(o["p"], f * 1.1, seed + 4, 2) - .47)); m = nss(w, w * .4, r); return m if not o["head"] else m * (o["q"][:, 1] > .7)
    def m_facets(s, o, k, n=230, seed=97, w=.06):               # cut-gem facets: lines where neighbouring cells meet
        v = s.hv if o["head"] else s.bv; c = poisson(v, n if not o["head"] else n // 3, seed, np.ones(len(v), bool)); d, i = nearest(o["p"], c); o["cell"] = _T[i % 64, 7, 11]; return o["cell"]
    def atear(s, p):                                            # 1 on the ears themselves, fading out just past their roots (so their colour never caps the head)
        return np.max([np.maximum(nss(.34, .02, s.cat.earcone(i).d(p) + .10 * (fbm(p, 2.2, 6) - .5)), nss(.70, .82, ((p - s.cat.EARS[i][0]) @ s.cat.EARS[i][1]) / s.cat.EL) * (p[:, 0] * i > 0)) for i in (1, -1)], axis=0) * nss(.10, .34, s.cat.skullshape().d(p) / s.cat.hs) if s.cat.a["plush"] else 1.0
    def m_points(s, o, k, legs=.55, face=1.25):                 # siamese points: mask, ears, legs, tail
        if o["head"]:
            q = o["q"]; r = np.linalg.norm((q - A(0, -.7, -2.0)) * A(.85, .8, .8), axis=1); ear = np.max([(o["p"] - s.cat.EARS[i][0]) @ s.cat.EARS[i][1] for i in (1, -1)], axis=0)
            return np.maximum(nss(face + .45, face - .35, r), nss(.1, .9, ear) * s.atear(o["p"]))
        return np.maximum(o["leg"] * nss(legs + .2, legs - .3, o["p"][:, 1] / s.cat.hy), o["tail"])
    def m_muzzle(s, o, k, blaze=.0, w=1.0, chin=True):          # white muzzle and chin, optional blaze up the forehead
        if not o["head"]: return 0 * o["p"][:, 0]
        q = o["q"]; j = .16 * (fbm(o["p"], 2.4, 5) - .5) * 2; mz = s.cat.a["muzzlew"]
        r = np.linalg.norm((q - A(0, -1.25, -2.5)) * np.stack([.72 / w / mz + 0 * j, 1.15 + 0 * j, .55 + 0 * j], 1), axis=1); m = nss(.95, .75, r + j) * nss(.2, -.35, q[:, 1] + .35)
        m = np.maximum(m, (nss(-.75, -1.6, q[:, 1] + j) * nss(1.9, -.7, q[:, 2] + 3 * j) if s.cat.a["soft"] else nss(-1.0, -1.45, q[:, 1] + j) * nss(.6, 0, q[:, 2])))
        if blaze: hw = np.interp(q[:, 1], [-.6, -.1, .5, 1.0, 1.3], [.62, .40, .20 * blaze, .13 * blaze, -.25]); m = np.maximum(m, nss(.07, -.07, np.abs(q[:, 0]) - hw + .5 * j) * (q[:, 1] > -.8) * (q[:, 2] < .4) * (q[:, 1] < 1.8))
        return m
    def m_eyerim(s, o, k, r=.42):                               # paler fur round the eyes, like many wild cats
        if not o["head"]: return 0 * o["p"][:, 0]
        q = o["q"]; x, y = np.abs(q[:, 0]) - 1.16 * s.cat.a["eyex"], q[:, 1] + .20; y = y - s.cat.a["eyetilt"] * x
        return nss(r, r - .25, np.hypot(np.maximum(np.abs(x) - .55, 0), np.maximum(np.abs(y) - .38, 0))) * (q[:, 2] < -.6)
    def m_cheekspot(s, o, k):                                   # the white spot on the back of a big cat's ear
        if not o["head"]: return 0 * o["p"][:, 0]
        m = 0
        for sx in (1, -1): b, a, F = s.cat.EARS[sx]; r = o["p"] - b; m = np.maximum(m, nss(.45, .3, np.hypot(r @ F[:, 0], (r @ a - s.cat.EL * .5) * .9)) * (r @ F[:, 2] < 0))
        return m
    def m_earback(s, o, k, frm=.25):
        if not o["head"]: return 0 * o["p"][:, 0]
        m = 0
        for sx in (1, -1): b, a, F = s.cat.EARS[sx]; r = o["p"] - b; m = np.maximum(m, nss(frm - .15, frm + .15, (r @ a) / s.cat.EL) * ((1 - nss(.0, .18, r @ F[:, 2]) * nss(.80, .50, (r @ a) / s.cat.EL)) if s.cat.a["plush"] else np.abs(r @ F[:, 0]) < 2) * (o["p"][:, 0] * sx > 0))
        return m * s.atear(o["p"])
    def m_eartip(s, o, k): return s.m_earback(o, k, .68)
    def m_mane(s, o, k):
        if s.cat.a["mane"] <= 0: return 0 * o["p"][:, 0]
        L = s.cat.a.get("long", 0); hd, zf, Q = s.cat.H, s.cat.zf, s.cat.hy / 7.8
        if L > 0:                                                 # the long coat (anatomy.py): all of a lion's mane; on a fluffy cat only the ruff under the chin and the bib
            p = o["p"]; q = (p - hd) / s.cat.hs; wob = .5 * (fbm(p, 2, 4) - .5)
            if o["head"]:
                m = nss(.40, .15, field([(s.cat.headmass(), 0)], p)) * nss(.05, .45, q[:, 2] + .30 * np.maximum(np.abs(q[:, 0]) - 1.9, 0) + wob) if L > .6 else nss(-1.35, -2.0, q[:, 1] + wob) * nss(.2, .8, q[:, 2]) * .9
                return m * (s.m_earback(o, k) < .5)
            m = nss(.34, .12, field(s.cat.longbody()[:1], p) + .3 * wob); m = m * (1 - nss(1.15 * Q, .75 * Q, np.abs(p[:, 0]) + .5 * wob) * nss(zf + .4, zf - .2, p[:, 2]) * (L > .6)); return m * (1 - o["tail"]) * (nss(zf + 5.2 * Q, zf + 3.6 * Q, p[:, 2]) if L > .6 else nss(zf + .4, zf - .3, p[:, 2] + wob))
        if o["head"]: q = o["q"]; return nss(.55, 1.15, q[:, 2] + .35 * np.maximum(np.abs(q[:, 0]) - 1.5, 0) + .25 * (fbm(o["p"], 2, 4) - .5)) * (s.m_earback(o, k) < .5)
        p = o["p"]; m = np.minimum(field(s.cat.maneshape(), p), np.where((p[:, 2] < s.cat.zf + .5) & (p[:, 1] > s.cat.hy - 2.6), field(s.cat.fur(), p), 9)); return nss(.12, -.02, m) * (1 - o["tail"])
    def m_motif(s, o, k, kind="flower", at=((.55, .62),), size=.9, center=None):
        """Little pictures on both flanks. at = (along 0..1, height 0..1[, size])."""
        if o["head"]: return 0 * o["p"][:, 0]
        p, n = o["p"], o["n"]; c = s.cat; m = 0
        for e in at:
            z, y = c.zf + e[0] * (c.zb - c.zf), c.hy - 2.1 * c.a["girth"] + e[1] * 4.4 * c.a["girth"]; r = size * (e[2] if len(e) > 2 else 1)
            u, v = (p[:, 2] - z) / r * np.sign(p[:, 0]), (p[:, 1] - y) / r / np.maximum(.45, 1 - .5 * np.maximum(n[:, 1], 0))
            m = np.maximum(m, shape2d(kind, u, v) * (np.abs(u) < 1.4) * (np.abs(v) < 1.4) * (np.abs(n[:, 0]) > .25))
        return m
    def m_brow(s, o, k, kind="diamond", size=.4, y=1.05):       # one small shape on the forehead
        if not o["head"]: return 0 * o["p"][:, 0]
        q = o["q"]; return shape2d(kind, q[:, 0] / size, (q[:, 1] - y) / size) * (q[:, 2] < .2) * (np.hypot(q[:, 0], q[:, 1] - y) < size * 1.5)
    def m_all(s, o, k): return np.ones(len(o["p"]))
    def m_grad(s, o, k, lo=0.0, hi=1.0):                        # rises from the paws to the back
        return nss(lo, hi, o["p"][:, 1] / s.cat.H[1])
    def m_rump(s, o, k): return np.zeros(len(o["p"])) if o["head"] else nss(.2, 1.1, o["u"])
    def m_paws(s, o, k): return s.m_socks(o, k, 1.25)

    def flow(s, p, cols, f=.16, seed=120, axis=None):           # colours running softly into each other (opal, aurora, galaxy)
        t = (fbm(p, f, seed, 2) - .22) / .56 if axis is None else p @ np.array(axis, float) + .5 * (fbm(p, f, seed, 2) - .5)
        t = np.mod(t, 1.0) * len(cols) if axis is not None else np.clip(t, 0, .999) * (len(cols) - 1); i = t.astype(int); k = nss(0, 1, t - i); C = np.array([rgb(x) for x in cols]); return C[i % len(cols)] * (1 - k[:, None]) + C[(i + 1) % len(cols)] * k[:, None]
    def colour(s, p, n, head, ao, _join=False):
        """sRGB 0..1 colour at each point."""
        sf = s.cat.a["soft"]
        if sf > 0 and not head and not _join:                   # where the neck runs into the head, the two coats fade into each other
            d = field(s.cat.headblend(), p); m = nss(1.05, .05, d + .35 * (fbm(p, (4, 1.2, 4), 77) - .5) * 2) * (p[:, 1] > s.cat.NB[1]); ao = np.maximum(ao, 1 - (1 - ao) * (1 - .9 * nss(1.3, .3, d)))
            c = s.colour(p, n, False, ao, True); k = m > .002
            if k.any(): c[k] = mix(c[k], s.colour(p[k], n[k], True, ao[k], True), m[k])
            return c
        o = s.ctx(p, n, head); sp = s.spec; c = np.tile(rgb(sp["base"]), (len(p), 1))
        if sf > 0:                                               # hair: a lie (b runs along the hair, a across it), strands, and soft overlapping clumps
            cat = s.cat
            if head:
                v = o["q"] - A(0, -.95, -2.3); R = np.linalg.norm(v, axis=1) + 1e-6; a_, b_ = np.arctan2(v[:, 0], v[:, 1]) * 2.6, R * 1.15; fl = v / R[:, None]; fl = fl - n * np.einsum('ij,ij->i', fl, n)[:, None]; fl = fl / (np.linalg.norm(fl, axis=1)[:, None] + .2); amt = nss(.55, 1.5, R)
                ao = np.maximum(ao, 1 - (1 - ao) * (1 - .9 * nss(1.5, .3, field(cat.bodyparts()["torso"], p))))
            else:
                dn = np.clip(np.maximum(o["leg"], np.maximum(nss(cat.zf - .2, cat.zf - 1.6, p[:, 2]), o["nk"])), 0, 1) * (1 - o["tail"]); D = (dn > .5) & (o["tail"] < .5); tl = o["tail"] >= .5
                a_ = np.where(tl, p[:, 0] * 1.5 + p[:, 1] * .4, np.where(D, p[:, 0] * 1.25 + p[:, 2] * .9, np.arctan2(p[:, 0], p[:, 1] - cat.hy) * 1.9)); b_ = np.where(tl, o["tt"] * 9, np.where(D, -p[:, 1], p[:, 2] * .95 - p[:, 1] * .15))
                fl = np.where(D[:, None], A(0, -1, .1), A(0, -.15, 1)); amt = 1 - .55 * o["leg"] * nss(.45, .25, p[:, 1] / cat.hy)
            wv = fbm(p, .9, 41, 2) - .5; a_ = a_ + .55 * wv; b_ = b_ + .5 * wv; Z = 0 * a_
            strand = .6 * noise(np.stack([a_ * 10, b_ * 1.5, Z], 1), 1, 51) + .4 * noise(np.stack([a_ * 20, b_ * 2.6, Z], 1), 1, 52)
            def clump(fa, fb, seed): x = a_ * fa + .35 * (noise(np.stack([a_ * 3, b_ * 2, Z], 1), 1, seed) - .5); i = np.floor(x); t = np.mod(b_ * fb + np.mod(np.sin(i * 12.9898 + seed) * 43758.5453, 1.0) + .42 * tri(x + .5) + .25 * strand, 1.0); return t * nss(1.0, .84, t)      # pale towards each tip, a soft shadow where the next lock begins
            lay = .6 * clump(1.7, 1.05, 61) + .4 * clump(2.6, 1.7, 62); o = s.ctx(p + fl * ((strand - .5) * (.60 if head else .42) * sf * amt)[:, None], n, head)      # markings end in hair, not in a line
        for layer in sp["coat"]:
            kind, col = layer[0], layer[1]; kw = dict(layer[2]) if len(layer) > 2 else {}
            if isinstance(col, (list, tuple)): fl = {k: kw.pop(k) for k in ("f", "seed", "axis") if k in kw and (kind == "all" or k == "axis")}; cc = s.flow(p, col, **fl)
            else: cc = rgb(col)
            op = kw.pop("op", 1.0); only = kw.pop("on", None); under = kw.pop("clear", None)
            if only and (only == "head") != head: continue
            m = getattr(s, "m_" + kind)(o, sp, **kw) * op
            if under is not None: m = m * (1 - under * s.m_belly(o, sp))
            c = mix(c, cc, np.clip(m * np.ones(len(p)), 0, 1))
        earm = np.zeros(len(p))
        if head:                                                 # inside of the ears: pink, with pale fur along the edges
            pk, pf = rgb(sp.get("inner", "f0a4b4")), rgb(sp.get("innerfur", "fff4ee")); sk = nss(*((.20, .32) if sf > 0 and s.cat.a["tufts"] else (.20, .40)), s.cat.skullshape().d(p) / s.cat.hs)
            for sx in (1, -1):
                b, a, F = s.cat.EARS[sx]; r = p - b; t = (r @ a) / s.cat.EL; m = (1 - nss(.03, .10, np.abs(s.cat.ear_cut(sx).d(p)))) * (t > .04) * sk * (r @ F[:, 2] > -.05)
                x = (r @ F[:, 0]) * np.sign(F[0, 0]) * -sx; w = 1.2 * s.cat.a["earw"] * (1 - .8 * t); inn = -(r @ F[:, 0]) * np.sign(F[0, 0]) * sx / (1.1 * s.cat.a["earw"]); tuft = nss(-.12, .14, inn + .10 - .95 * np.maximum(t - .15, 0) - .42 * tri(t * 8 - inn * 1.6) ** 1.6)      # a fluffy tuft along the inner edge only
                rim = nss(.05, .09, np.abs(s.cat.ear_cut(sx).d(p))) * (1 - nss(.13, .22, np.abs(s.cat.ear_cut(sx).d(p)))) * (t > .08) * sk * (r @ F[:, 2] > -.05) * (sf > 0); c = mix(c, pf, rim * .6); earm = np.maximum(earm, m); c = mix(c, pk * (.86 + .16 * np.clip(t, 0, 1))[:, None], m); c = mix(c, pf, m * tuft * .8)
        # fur: fine strands combed along the body, broad soft variation, and shading where the body folds in on itself
        if head: st = fbm(p, (5.5, 4.0, 2.2), 1)
        else: st = np.where(o["leg"] > .5, fbm(p, (6, 1.6, 6), 1), fbm(p, (6, 5, 1.5), 1))
        g = sp.get("grain", 1.0); k = 1 + g * .15 * (st - .5) + g * .06 * (fbm(p, .5, 2) - .5)
        if sf > 0: k = k + sf * amt * (1 - earm) * ((.10 if s.cat.a["tufts"] else .17 if head else .22) * (strand - .5) + (.07 if s.cat.a["tufts"] else .13 if head else .20) * (lay - .42))
        sh = (.84 + .16 * nss(0, .95, ao)) * (.94 + .08 * nss(-.8, .8, n[:, 1])); c = c * k[:, None]
        warm = np.stack([sh ** .82, sh, sh ** .95], 1)          # shadows stay warm, never grey
        if sf > 0 and not head:                                  # a soft crease between the toes
            pw = s.cat.a["paw"]; dx = np.abs(np.abs(p[:, 0]) - s.cat.fx); db = np.abs(np.abs(p[:, 0]) - s.cat.bx); fr = p[:, 2] < 0; d = np.where(fr, dx, db); pz = np.where(fr, s.cat.F["pz"], s.cat.B["pz"]); e = np.minimum(d, np.abs(d - .45 * pw))
            c = c * (1 - .24 * nss(.055, .012, e) * nss(1.15, .8, p[:, 1] / pw) * nss(-.55, -.85, (p[:, 2] - pz) / pw))[:, None]
        return np.clip(c * warm, 0, 1)
