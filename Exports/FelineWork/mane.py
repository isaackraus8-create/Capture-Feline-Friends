# The feline builder: a real mane (owner's note 2026-12-22, from safari photos of lions). Big sweeping locks of hair, each a solid curved blade, rooted in rows
# around the face and all down the neck: they stand out round the face like rays, then fall back over the neck, onto the shoulders and down the chest.
import math, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from anatomy import A, unit, nss, Flow
from sdf import Sculpt
from coat import rgb
SOFT = ((0, .55, .08), (.24, 1, .42), (.54, .95, .40), (.82, .55, .24), (1, 0, .02))        # a lighter lock for the body coat
ST = (0, .13, .28, .44, .60, .75, .89, 1); WD = (.50, .86, 1, 1, .93, .76, .44, 0); TH = (.10, .36, .50, .52, .46, .34, .18, .02)      # along a lock: stations, width, thickness

def hull(c):
    """the smooth outline the locks lie on: the head's mass and the body's, as one"""
    sc = Sculpt(A(-7, c.hy - 6, c.H[2] - 6), A(7, c.H[1] + 6, c.zf + 9), .16, minpad=1.8); F = c.headmass(); B = c.longbody()[0][0]
    for x, k in F.sh: sc.add(x, k if k else 0)
    for x, k in B.sh: sc.add(x, max(k, 1.0))
    v, q = sc.mesh(); v = np.array(v, float)
    f = np.array([t for a in q for t in ((a[0], a[1], a[2]), (a[0], a[2], a[3]))]); return v, f

def grow(fl):
    """fl: tufts.Fluff (its lists take the locks)"""
    c, spec = fl.c, fl.spec; h, H = c.hs, c.H; w = c.a["headw"]; Q = c.hy / 7.8; rnd = np.random.RandomState(12); v, f = hull(c)
    if abs(v).max() < 3: v = v[:, [0, 2, 1]] * 10
    tr = BVHTree.FromPolygons([Vector(p) for p in v], f.tolist()); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); ctr = v[f].mean(1)
    if (g * (ctr - A(0, H[1] - h, H[2] + h))).sum() < 0: g = -g
    vn = np.zeros_like(v); [np.add.at(vn, f[:, k], g) for k in range(3)]; vn /= np.maximum(np.linalg.norm(vn, axis=1), 1e-9)[:, None]
    def near(p):
        l, _, i, _ = tr.find_nearest(Vector(p)); l = A(*l); ww = 1 / (np.linalg.norm(v[f[i]] - l, axis=1) + 1e-3); return l, unit(ww @ vn[f[i]])
    base = np.array(rgb(spec["base"])); mc = [x for x in spec["coat"] if x[0] == "mane"]; m1 = mc[0][1] if mc else spec["base"]; m1 = np.array(rgb(m1[0] if isinstance(m1, list) else m1)); lum = float(m1 @ A(.3, .6, .1)); pale = nss(.45, .85, lum); lo = m1 * (A(.60, .46, .38) * (1 - pale) + A(.90, .84, .80) * pale if m1[0] >= m1[2] else A(.55, .52, .66) * (1 - pale) + A(.80, .87, .97) * pale); hi = m1 * .30 + base * .72; lo, hi = (lo * .5 + m1 * .5, m1 * .80 + base * .22) if c.a.get('lion') else (lo, hi); gold = base * 1.0; mz = [x for x in spec['coat'] if x[0] == 'muzzle']; cream = np.array(rgb(mz[0][1])) if mz else base; big = c.a['long'] > .6; Wf = 1.0 if big else .78
    def fur(x, y, z):                                         # the coat's own colour somewhere on the face
        l, nn, _ = fl.near(True, H + A(x, y, z) * h); return fl.coat.colour(l[None], nn[None], True, np.ones(1))[0]
    gold = fur(1.25, .75, -2.2) if big else base; cream = fur(1.0, -1.1, -2.4) * A(.95, .915, .87) if big else base
    def field(p):
        r = A(p[0], p[1] - H[1] + .1 * h, 0); n_ = np.linalg.norm(r); r = r / max(n_, .3); z = (p[2] - H[2]) / h; fr = nss(1.5, .1, z)
        if p[1] < H[1] - 1.7 * h and p[2] < c.zf + .4: return A(.16 * np.sign(p[0]) - .10 * p[0], -1, -.05) if c.a['long'] > .6 else A(.20 * p[0], -1, -.05)
        return r * (1.05 * fr + .12) + A(0, -(.12 + .95 * (1 - fr)), .80)
    def over(q, head=True):                                              # on the face or on the mane, whichever is outside
        a, na = fl.near(head, q)[:2]; b_, nb = near(q); return (b_, nb) if (b_ - a) @ na > .02 else (a, na)
    def lock(p, L, W, lift, bend, free, dark, skin=False, to=None, tint=None, floor=None):
        rows, o, dark = path(p, L, W, lift, bend, free, dark, skin, to)
        for _ in range(8):                                        # no lock hangs lower than the mane's hem
            if floor is None or rows[-1][0][1] > floor: break
            L *= .86; rows, o, dark = path(p, L, W, lift, bend, free, dark, skin, to)
        if floor is not None and rows[-1][0][1] < floor - .5: return
        stitch(rows, o, L, dark, tint)
    def path(p, L, W, lift, bend, free, dark, skin, to):
        nr = (lambda q: fl.near(skin == 'head', q)[:2]) if skin in ('tail', 'head') else (lambda q: over(q, skin != 'body')) if skin else near; dark = dark or 0; o, n = nr(p); d = field(o) if to is None else np.array(to, float); d = unit(d - n * (d @ n)); d = unit(d + np.cross(n, d) * bend); pos, at, fd = o, 0, d; rows = []
        for t, wd, th in (zip(ST, WD, TH) if big else SOFT):
            for _ in range(3 if t > at else 0):
                if big and n[1] < -.25 and pos[1] < H[1] - 2.2 * h:       # past the lower edge: it simply hangs
                    fd = unit(fd * .7 + A(0, -.30, 0) + unit(n * A(1, 0, 1)) * .05); pos = pos + fd * L * (t - at) / 3; continue
                pos, n = nr(pos + fd * L * (t - at) / 3); e = field(pos) if to is None else np.array(to, float); e = unit(e - n * (e @ n)); fd = unit(fd * .72 + e * .28 - n * (fd @ n)); fd = unit(fd - np.cross(n, fd) * bend * .16)      # a lazy S: it swings back
            at = t; q = pos + n * (.05 + (.16 if o[2] < c.zf + .4 and o[1] < H[1] - 1.7 * h else 0) + lift * L * t ** 1.5 - (.30 if skin else .12) * (t == 0) - (.10 if skin else 0) * (0 < t < .2) - (0 if big else .05 * nss(.3, .1, t))); u = max(0, (t - .45) / .55); q = q + (n * .55 + fd * .25 + A(0, -.10, 0)) * free * L * u ** 1.8; rows.append((q, unit(n * (1 - .5 * free * u) - fd * .5 * free * u), unit(np.cross(n, fd)), wd * W, th * W, t))
        return rows, o, dark
    def stitch(rows, o, L, dark, tint):
        own = big; V, N, P, T, K, S = [], [], [], [], [], []; idn = rnd.uniform(0, 60); hd = o[1] > H[1] - 2.3 * h and o[2] < H[2] + 2.4 * h; root = A(0, H[1], H[2] + 1.6 * h) if hd else o; tone = rnd.uniform(-.10, .10)
        if not big:                                               # a fluffy cat's lock has the colour of the coat it grows from
            nv = rows[1][1]; g_ = len(rows) // 2; pp = np.array([o + a_ * rows[1][2] * .35 + b_ * unit(rows[2][0] - rows[1][0]) * .3 for a_ in (-1, 0, 1) for b_ in (-1, 0, 1)] + [rows[g_][0] - rows[g_][1] * .1, rows[g_ + 1][0] - rows[g_ + 1][1] * .1]); cs = fl.coat.colour(pp, np.tile(nv, (11, 1)), bool(hd), np.ones(11)); c0 = np.median(cs[3:6], 0); c1 = c0 * .7 + cs[9:].mean(0) * .3      # (the middle colour round about: no single lock takes a spot's colour)
            # each corner takes the coat's colour under it, so stripes and patches run on from lock to lock
            vp = np.array([fl.near(bool(hd), q_ + s_ * e2 * w_ * .8)[0] for q_, _, s_, w_, _, t_ in rows for e2 in ((-1, 0, 1) if t_ < 1 else (0,))]); vc = fl.coat.colour(vp, np.tile(nv, (len(vp), 1)), bool(hd), np.ones(len(vp))); vc = vc * .72 + c0 * .28
            if hd and not base[2] > base[1]:                      # (never the ear's pink)
                pk = (vc[:, 0] - vc[:, 1] > .045) & (vc[:, 2] > vc[:, 1] - .035); vc[pk] = fur(1.7, .2, -.6)
            vi = iter(vc)
        for q, nn, sd, wd, th, t in rows:
            k = min(1, dark + .55 * t + tone); col = hi + (m1 - hi) * nss(0, .5, k); col = col + (lo - col) * nss(.55, 1.25, k); col = col if tint is None else tint * (1 + .06 * t + .4 * tone)
            for e in ((-1, 0, 1) if t < 1 else (0,)):
                V.append(q + sd * e * wd + nn * (th if e == 0 else 0)); N.append(unit(nn + sd * e * (.55 if big else .22))); P.append(root if own else q - nn * .1); T.append((1.0 + .05 * (e == 0) + .05 * nss(.3, 1, t)) if tint is not None else (.80 + .26 * nss(0, .5, t)) * (1.12 if e == 0 else .74 + .15 * pale) if own else (.91 + .13 * nss(0, .7, t)) * (1.02 if e == 0 else .96)); K.append(col if own else next(vi) * (1 + .04 * t + .35 * tone)); S.append((e * min(1, wd * 1.4) + idn, t * L, 1 if big else .6))
        m = len(rows) - 1; tip = 3 * m; F = []
        for r in range(0, 3 * (m - 1), 3): F += [(r, r + 1, r + 4), (r, r + 4, r + 3), (r + 1, r + 2, r + 5), (r + 1, r + 5, r + 4)]
        F += [(tip - 3, tip - 2, tip), (tip - 2, tip - 1, tip)]; nt = len(F); u = len(V)
        for j in [j for r in range(1, m) for j in (3 * r, 3 * r + 2)] + [tip]: V.append(V[j]); N.append(unit(-N[j] + UP * .1)); P.append(P[j]); T.append(.66 if own else .94); K.append(K[j]); S.append(S[j])
        for j in range(m - 2): e = u + 2 * j; F += [(e + 1, e, e + 2), (e + 1, e + 2, e + 3)]
        e = u + 2 * (m - 2); F += [(e + 1, e, e + 2)]; V = np.array(V); F = np.array(F); gg = np.cross(V[F[:nt, 1]] - V[F[:nt, 0]], V[F[:nt, 2]] - V[F[:nt, 0]]).sum(0)
        if gg @ rows[2][1] < 0: F = F[:, ::-1]
        i = fl.n; fl.V.append(V); fl.F.append(F + i); fl.N.append(np.array(N)); fl.P.append(np.array(P)); fl.T.append(np.array(T)); fl.K.append(np.array(K)); fl.H.append(np.full(len(V), hd)); fl.S[fl.n] = np.array(S, float); fl.n += len(V)
    ln = c.a["manelen"] ** .6; UP = A(0, 1, 0); ears = [c.EARS[sx][0] for sx in (1, -1)]; done = []
    def out(p, L, W, lift, free, dark, skin=False):
        hem = rnd.uniform(-.55, .95) * Q
        for sx in ((1, -1) if p[0] > .15 else (1,)): lock(p * A(sx, 1, 1), L, W, lift, bend * sx, free, dark, skin=skin, floor=(c.hy * .70 + hem + .55 * max(0, p[2] - c.zf) if big else max(c.hy * .66 + hem, H[1] - 2.75 * h + hem * .5 if skin is True and p[0] > .6 * h else 0) + (0 if big else .55 * max(0, p[2] - c.zf))))
    # the rays round the face, two rings
    for z, n, L, lift, free, dark, off in () if not big else ((1.15, 15, 2.45, .12, .42, .42, .5), (.66, 16, 2.25, .15, .55, .18, 0), (.20, 17, 1.75, .14, .50, -.10, .5)):
        for i in range(n):
            a = math.pi * 2 * (i + off) / n
            if a > math.pi + .01: continue
            d = A(math.sin(a), math.cos(a), 0); hit = None
            for t in np.linspace(5, 1.9, 60):                      # from outside in to the skin at this depth
                p = A(0, H[1] - .1 * h, H[2] + z * h) + d * t * h; l, nn = near(p)
                if (p - l) @ nn < 0: hit = l; break
            if hit is None or (d[1] < 0 and hit[0] < .9 * Q): continue
            bend = rnd.uniform(-.30, .30); out(hit, .92 * L * h * ln * (1 - .10 * nss(.2, -1, d[1])) * rnd.uniform(.86, 1.16), .68 * h, lift, free * (1 - .65 * nss(.1, -.7, d[1])), dark)
    if big:                                                   # the crest: it starts at the hairline between the ears and sweeps up and back
        for x, y, z, L, dx in ((0, 2.10, -.30, 1.75, 0), (.42, 2.05, -.28, 1.55, .35), (.85, 1.95, -.20, 1.45, .6), (.22, 2.15, .15, 2.0, .15), (.66, 2.1, .2, 1.9, .4), (1.05, 1.9, .3, 1.8, .7)):
            for sx in ((1, -1) if x else (1,)): lock(H + A(x * sx * w, y, z) * h, L * h * rnd.uniform(.9, 1.1), .46 * h, .16, rnd.uniform(-.15, .15), .66, .05 + .2 * (z > 0), skin=True, to=(dx * sx, 1.0, .60))
        for sx in (1, -1):                                    # golden tufts over the hairline, and the cheeks' own fur lying over the mane
            for x, y, z, L, W, to in ((.0, 1.72, -1.05, .85, .26, (0, 1, .35)), (.34, 1.68, -1.0, .75, .24, (.25, 1, .3)), (1.55, .95, -.55, .80, .26, (1, .35, .5)), (1.90, .15, -.55, 1.00, .32, (1, -.05, .55)), (1.95, -.40, -.60, 1.25, .36, (1, -.30, .55)), (1.80, -.90, -.75, 1.40, .40, (1, -.55, .55)), (1.45, -1.30, -.85, 1.20, .38, (.9, -.9, .5)), (1.95, -.65, -.15, 1.25, .36, (1, -.45, .7)), (1.75, -1.15, -.25, 1.2, .38, (.9, -.8, .7))):
                if x or sx > 0: lock(H + A(x * sx * w, y, z) * h, L * h, W * h, .12, rnd.uniform(-.1, .1), .34, None, skin=True, to=(to[0] * sx, to[1], to[2]), tint=gold if y > -.5 else cream)
        for y, x, L in ((-.35, .0, 1.15), (.10, .42, 1.2), (.55, .0, 1.2), (.85, .5, 1.2), (1.25, .0, 1.3), (1.9, .34, 1.3), (2.5, .0, 1.3), (3.1, .25, 1.3)):     # the pale bib, hanging to a point between the two halves of the mane
            for sx in ((1, -1) if x else (1,)): lock(A(x * sx * Q, c.hy + y * Q, c.zf - 5), L * h, .42 * h, .10, rnd.uniform(-.12, .12), .22, 0, skin='body', to=(-.10 * sx * x, -1, -.1), tint=cream)
    # and the rest of the mane, evenly scattered over the neck, shoulders and chest
    ar = np.linalg.norm(g, axis=1); i = rnd.choice(len(f), 9000, p=ar / ar.sum()); r = rnd.rand(9000, 2); r = np.where(r.sum(1, keepdims=True) > 1, 1 - r, r); p = v[f[i, 0]] + (v[f[i, 1]] - v[f[i, 0]]) * r[:, :1] + (v[f[i, 2]] - v[f[i, 0]]) * r[:, 1:]; got = np.zeros((0, 3))
    if not big: from pelt import pelt; pelt(fl, lock, rnd)
    for q in p[p[:, 0] > -.01] if big else ():
        z = (q[2] - H[2]) / h; chest = q[1] < H[1] - 1.9 * h and q[2] < c.zf + .4
        if not big:                                               # a fluffy cat: soft locks behind the cheeks, down the nape and on the bib; the rest of the coat is smooth
            if not chest and (z < .75 or q[1] > H[1] + 1.25 * h or q[1] < H[1] - 3.7 * h or z > 4.2 or (q[1] < H[1] - 2.4 * h and q[0] > 1.5 * Q)): continue
            if chest and (q[0] > 1.7 * Q or q[1] > H[1] - 2.6 * h): continue
        if big and not chest and z < 1.45: continue
        if big and chest and q[1] < c.hy + .9 * Q and q[0] < 1.5 * Q: continue
        if big and chest and q[0] < .30 * Q + .95 * Q * nss(H[1] - 2.0 * h, c.hy, q[1]): continue          # the mane parts over a pale chest
        if q[1] < c.hy + (.25 if big else -.6) * Q or q[2] > c.zf + 2.6 * Q: continue
        sp = (.86 if big else .84) * h
        if q[0] < .35 * sp: q = q * A(0, 1, 1)
        elif q[0] < .5 * sp: continue
        if len(got) and (np.linalg.norm(got - q, axis=1) < sp).any(): continue
        got = np.concatenate([got, [q]]); bend = rnd.uniform(-.30, .30); low = nss(c.hy + 2.5 * Q, c.hy, q[1])
        if big: out(q, (2.15 - .45 * low) * h * ln * rnd.uniform(.80, 1.20), .70 * h * rnd.uniform(.85, 1.15), (.10 if not chest else .05), (.34 if not chest else .12), .45 if not chest else .30)
        else: out(q, (1.65 + .9 * c.a["long"]) * (.72 if chest else 1) * h * rnd.uniform(.85, 1.15), .58 * h * rnd.uniform(.9, 1.1), .08, .22 if not chest else .14, 0, skin='body' if chest or q[1] < H[1] - 2.2 * h else True)
    # the tail's tuft: locks growing round its end and closing to a soft point
    if c.a["tailend"] == "tuft" and big:
        T = np.array(c.tailpts); R = np.array(c.tailrad); tl = R[-1] * 6.6
        for ring, (back, n, bulge, dk) in enumerate(((5, 7, 1.0, .75), (2, 6, .85, 1.0))):
            p0 = T[-1 - back]; d = unit(T[-1] - T[-4]); u = unit(np.cross(d, (1, 0, 0)))
            for k in range(n):
                a = 2 * math.pi * (k + .5 * ring) / n; o_ = A(1, 0, 0) * math.cos(a) + u * math.sin(a); V, N, P, TT, K, S = [], [], [], [], [], []; sd = unit(np.cross(o_, d))
                for t, wd, th in zip(ST, WD, TH):
                    q = p0 + d * tl * (t * (1 + .12 * (k % 2))) + o_ * R[-1] * (.85 + 1.75 * bulge * math.sin(math.pi * min(1, t * 1.05)) ** .9 - .80 * t); kk = min(1, dk + .3 * t); col = m1 + (lo - m1) * nss(.4, 1.2, kk)
                    for e in ((-1, 0, 1) if t < 1 else (0,)): V.append(q + sd * e * wd * R[-1] * 1.35 + o_ * (th * R[-1] * .9 if e == 0 else 0)); N.append(unit(o_ + sd * e * .55)); P.append(T[-1]); TT.append(1.04 if e == 0 else .84 + .07 * pale); K.append(col); S.append((e * min(1, wd * 1.4) + 7.3 * k, t * tl, 1))
                m = len(ST) - 1; tip = 3 * m; F = []
                for r_ in range(0, 3 * (m - 1), 3): F += [(r_, r_ + 1, r_ + 4), (r_, r_ + 4, r_ + 3), (r_ + 1, r_ + 2, r_ + 5), (r_ + 1, r_ + 5, r_ + 4)]
                F += [(tip - 3, tip - 2, tip), (tip - 2, tip - 1, tip)]; V = np.array(V); F = np.array(F)
                if np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]).sum(0) @ o_ < 0: F = F[:, ::-1]
                i = fl.n; fl.V.append(V); fl.F.append(F + i); fl.N.append(np.array(N)); fl.P.append(np.array(P)); fl.T.append(np.array(TT)); fl.K.append(np.array(K)); fl.H.append(np.zeros(len(V), bool)); fl.S[fl.n] = np.array(S, float); fl.n += len(V)
    print("LOCKS", len(fl.V), "tris", sum(len(x) for x in fl.F))
