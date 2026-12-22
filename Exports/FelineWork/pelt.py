# The feline builder: the coat of a long-haired house cat (owner's sheet Screenshots/long_haired_target_sheet.webp): soft locks lying in layers over the whole coat,
# combed the way the hair falls: back along the spine, down the flanks, chest and legs, out from the cheeks; longest on the chest, belly, breeches and tail.
# The face and the paws stay smooth.
import numpy as np
from anatomy import A, nss, unit

def pelt(fl, lock, rnd):
    c = fl.c; h, H, hy = c.hs, c.H, c.hy; Q = hy / 7.8; M = .82 + .55 * min(c.a["long"], .5); T = np.array(c.tailpts); R = np.array(c.tailrad); td = np.gradient(T, axis=0); ears = np.array([c.EARS[sx][0] for sx in (1, -1)], float); n0 = len(fl.V)
    def body(p, n):
        """-> length, half width, spacing, free, flow (in studs)"""
        o = fl.coat.ctx(p[None], n[None], False); leg = o["leg"][0] > .5; y = p[1] / hy; z = p[2]; i = ((T - p) ** 2).sum(1).argmin()
        if o["tail"][0] > .5 and not (leg and y < .42):
            t = i / len(T); r = max(R[i], .45 * Q); return (min(2.6 * Q, 1.75 * r + .6 * Q) * (.75 + .35 * nss(.05, .4, t)), .44 * r + .10 * Q, .56 * r + .22 * Q, .22 + .28 * nss(.1, .5, t), unit(td[i]) + .30 * unit(p - T[i]) + A(0, -.12, 0))
        if leg:
            if y < .30: return (.62 * Q, .20 * Q, .50 * Q, .30, A(0, -1, .6)) if n[2] > .45 and y > .16 else None
            back = nss(.0, .6, n[2]); up = nss(.35, .6, y); return ((1.10 + .35 * back + .3 * up) * Q, .40 * Q, (1.04 - .22 * back) * Q, .14 + .26 * back, A(0, -1, .30 + .3 * back)) if y > .42 or back > .3 else None
        t = (p - c.NB) @ (c.NT - c.NB) / ((c.NT - c.NB) @ (c.NT - c.NB))
        if c.collared and -.10 < t - .52 < .30 and z < c.zf + 2.2 * Q and p[1] > hy + .8 * Q: return None      # room for the collar
        if n[2] < -.05 and z < c.zf + .5 * Q: return None if c.collared and abs(p[0]) < .60 * Q and p[1] > hy + .1 * Q else (1.95 * Q, .52 * Q, .80 * Q, .26, A(.10 * np.sign(p[0]), -1, .02))      # chest
        if n[1] < -.35: return (1.25 * Q, .42 * Q, .80 * Q, .36, A(0, -.6, 1))                                # belly
        side = nss(.95, .2, n[1]); low = nss(hy - .2 * Q, hy - 1.6 * Q, p[1]); return ((1.85 + .15 * low) * Q, .52 * Q, 1.00 * Q, .17 + .20 * low, A(.05 * np.sign(p[0]), -.10 - .95 * side, 1))
    def head(p, n):
        q = (p - H) / h; x = abs(q[0]); s = np.sign(q[0])
        if np.linalg.norm(ears - p, axis=1).min() < 1.15 * h or (q[1] > 1.95 and x > .55): return None
        if q[2] > -.15 or (q[1] > 1.2 and q[2] > -.75 and x < .7):                                             # crown, back of the head, sides behind the cheeks
            d = nss(-.6, 1.6, q[2]); return ((1.30 + .40 * d) * h, .40 * h, (.68 + .06 * d) * h, .26 + .14 * nss(.4, 1.8, x), A(q[0] * .30 + s * .75 * nss(.9, 1.8, x), .70 - 1.70 * d - .3 * nss(.6, 1.8, x), 1 - .35 * d))
        if x > 1.22 and q[1] < 1.1 and q[2] > (-1.40 if q[1] < -.75 else -.72): return ((1.15 + .50 * nss(.5, -.8, q[1])) * h, .33 * h, .50 * h, .56, A(s, .02 - .45 * nss(.6, -1.2, q[1]), .75))      # cheeks
    for hd, rule in ((True, head), (False, body)):
        v, f = fl.m[hd]; a, b, d = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; ar = np.linalg.norm(np.cross(b - a, d - a), axis=1); N_ = 5200; i = rnd.choice(len(f), N_, p=ar / ar.sum()); r = rnd.rand(N_, 2); r = np.where(r.sum(1, keepdims=True) > 1, 1 - r, r); P_ = a[i] + (b - a)[i] * r[:, :1] + (d - a)[i] * r[:, 1:]; got = np.zeros((0, 3)); gs = np.zeros(0)
        for p in P_[P_[:, 0] > 0]:
            _, n, _ = fl.near(hd, p); u = rule(p, n)
            if u is None: continue
            L, wd, sp, free, flow = u
            if len(got) and (np.linalg.norm(got - p, axis=1) < np.minimum(gs, sp)).any(): continue
            if p[0] < .30 * sp: p = p * A(0, 1, 1)
            elif p[0] < .48 * sp: continue
            o, on, dd = fl.near(not hd, p)
            if (p - o) @ on < .05 and dd < 3: continue            # hidden inside the other piece
            got = np.concatenate([got, [p]]); gs = np.append(gs, sp); L *= M * rnd.uniform(.85, 1.18); bend = rnd.uniform(-.20, .20)
            for sx in ((1, -1) if p[0] > 0 else (1,)): lock(p * A(sx, 1, 1), L, wd * rnd.uniform(.92, 1.1), .06, bend * sx, free, 0, skin="head" if hd else "tail", to=np.array(flow) * A(sx, 1, 1))
    print("PELT", len(fl.V) - n0)
