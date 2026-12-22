# Tiny signed-distance sculpting for the Blender cat builders: shapes are smooth-unioned (a fillet of radius k
# at every join, like clay blended with a thumb), then meshed with naive surface nets.
# Coordinates are studs (x side, y up, z back); meshes come out in Blender units via R().
import numpy as np
import math


def _rot(pitch=0.0, yaw=0.0, roll=0.0):
    p, y, r = math.radians(pitch), math.radians(yaw), math.radians(roll)
    cx, sx = math.cos(p), math.sin(p)
    cy, sy = math.cos(y), math.sin(y)
    cz, sz = math.cos(r), math.sin(r)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Ry @ Rx @ Rz


class Ell:
    """Ellipsoid: centre, full size (width x, height y, length z), rotation (pitch, yaw, roll) degrees."""
    def __init__(self, c, size, rot=(0, 0, 0)):
        self.c = np.array(c, float)
        self.r = np.array(size, float) / 2
        self.M = _rot(*rot)
        self.ext = float(self.r.max())

    def bbox(self):
        return self.c - self.ext, self.c + self.ext

    def d(self, P):
        q = (P - self.c) @ self.M          # into the ellipsoid's frame (rows are points)
        k0 = np.linalg.norm(q / self.r, axis=-1)
        k1 = np.linalg.norm(q / (self.r * self.r), axis=-1)
        return k0 * (k0 - 1.0) / np.maximum(k1, 1e-6)


class Cone:
    """Round cone (capsule when ra == rb) from a to b with radii ra, rb. squash (sx, sy, sz) scales space first:
    a flattened ear is a cone squashed through its thickness."""
    def __init__(self, a, b, ra, rb, frame=None, squash=None):
        self.a = np.array(a, float); self.b = np.array(b, float)
        self.ra, self.rb = float(ra), float(rb)
        self.frame = frame
        self.sq = None if squash is None else np.array(squash, float)

    def bbox(self):
        r = max(self.ra, self.rb)
        lo = np.minimum(self.a, self.b) - r
        hi = np.maximum(self.a, self.b) + r
        if self.sq is not None:
            pad = r * float(np.max(self.sq))
            lo, hi = np.minimum(self.a, self.b) - pad, np.maximum(self.a, self.b) + pad
        return lo, hi

    def d(self, P):
        a, b = self.a, self.b
        if self.sq is not None:
            # squash about a, in the frame (u, v, w): w is the thin direction
            F = self.frame
            q = (P - a) @ F
            q = q / self.sq
            P = q @ F.T + a
        ba = b - a
        l2 = float(ba @ ba)
        rr = self.ra - self.rb
        a2 = l2 - rr * rr
        il2 = 1.0 / l2
        pa = P - a
        y = pa @ ba
        z = y - l2
        xv = pa * l2 - np.outer(y, ba)
        x2 = np.einsum('ij,ij->i', xv, xv)
        y2 = y * y * l2
        z2 = z * z * l2
        k = np.sign(rr) * rr * rr * x2
        out = (np.sqrt(x2 * a2 * il2) + y * rr) * il2 - self.ra
        m1 = np.sign(z) * a2 * z2 > k
        out = np.where(m1, np.sqrt(x2 + z2) * il2 - self.rb, out)
        m2 = np.sign(y) * a2 * y2 < k
        out = np.where(m2, np.sqrt(x2 + y2) * il2 - self.ra, out)
        if self.sq is not None:
            out = out * float(np.min(self.sq))
        return out


def frame(axis, forward=(0, 0, -1)):
    """Columns u, v (= axis), w: w is the side facing `forward` (the ear's thin direction)."""
    v = np.array(axis, float); v /= np.linalg.norm(v)
    f = np.array(forward, float)
    u = np.cross(v, f); u /= np.linalg.norm(u)
    w = np.cross(u, v)
    return np.stack([u, v, w], axis=1)


def smin(a, b, k):
    if k <= 0:
        return np.minimum(a, b)
    h = np.maximum(k - np.abs(a - b), 0.0) / k
    return np.minimum(a, b) - h * h * k * 0.25


def smax(a, b, k):
    return -smin(-a, -b, k)


class Sculpt:
    def __init__(self, lo, hi, h, minpad=1.0, shift=(0, 0, 0)):
        """minpad: every shape is evaluated this far round its box (at least the largest blend radius used
        later), so a later smooth join never meets the edge of an earlier shape's block.
        shift: moves every shape added (studs)."""
        self.minpad = minpad
        self.shift = np.array(shift, float)
        self.lo = np.array(lo, float)
        self.h = h
        self.n = np.ceil((np.array(hi, float) - self.lo) / h).astype(int) + 1
        self.D = np.full(tuple(self.n), 1e3, dtype=np.float32)

    def _block(self, shape, pad):
        lo, hi = shape.bbox()
        lo = lo + self.shift; hi = hi + self.shift
        pad = max(pad, self.minpad)
        i0 = np.clip(np.floor((lo - pad - self.lo) / self.h).astype(int), 0, self.n - 1)
        i1 = np.clip(np.ceil((hi + pad - self.lo) / self.h).astype(int) + 1, 0, self.n)
        sl = tuple(slice(i0[k], i1[k]) for k in range(3))
        ax = [self.lo[k] + self.h * np.arange(i0[k], i1[k]) for k in range(3)]
        X, Y, Z = np.meshgrid(*ax, indexing='ij')
        P = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1) - self.shift
        return sl, P, X.shape

    def add(self, shape, k=0.0):
        sl, P, shp = self._block(shape, 1.6 * k + 0.25)
        if P.size == 0:
            return self
        d = shape.d(P).reshape(shp).astype(np.float32)
        self.D[sl] = smin(self.D[sl], d, k)
        return self

    def cut(self, shape, k=0.0):
        sl, P, shp = self._block(shape, 1.6 * k + 0.25)
        if P.size == 0:
            return self
        d = shape.d(P).reshape(shp).astype(np.float32)
        self.D[sl] = smax(self.D[sl], -d, k)
        return self

    def mesh(self):
        """Naive surface nets: one vertex per sign-changing cell, a quad across every sign-changing edge."""
        D = self.D
        nx, ny, nz = D.shape
        inside = D < 0
        sums = np.zeros((nx - 1, ny - 1, nz - 1, 3), np.float64)
        cnt = np.zeros((nx - 1, ny - 1, nz - 1), np.int32)
        faces = []
        idx_of = None
        for axis in range(3):
            s0 = [slice(None)] * 3; s1 = [slice(None)] * 3
            s0[axis] = slice(0, -1); s1[axis] = slice(1, None)
            d0 = D[tuple(s0)]; d1 = D[tuple(s1)]
            cross = (d0 < 0) != (d1 < 0)
            e = np.argwhere(cross)
            if len(e) == 0:
                continue
            a = d0[cross]; b = d1[cross]
            t = a / (a - b)
            pos = e.astype(np.float64)
            pos[:, axis] += t
            # this edge touches up to 4 cells (the other two axes at -1 and 0)
            o1, o2 = [k for k in range(3) if k != axis]
            cdim = (nx - 1, ny - 1, nz - 1)
            for da in (-1, 0):
                for db in (-1, 0):
                    c = e.copy(); c[:, o1] += da; c[:, o2] += db
                    ok = (c[:, o1] >= 0) & (c[:, o2] >= 0) & (c[:, o1] < cdim[o1]) & (c[:, o2] < cdim[o2])
                    cc = c[ok]
                    np.add.at(sums, (cc[:, 0], cc[:, 1], cc[:, 2]), pos[ok])
                    np.add.at(cnt, (cc[:, 0], cc[:, 1], cc[:, 2]), 1)
            faces.append((axis, e, a < 0))
        act = cnt > 0
        idx = -np.ones(cnt.shape, np.int64)
        idx[act] = np.arange(int(act.sum()))
        verts = sums[act] / cnt[act][:, None]
        verts = self.lo + verts * self.h
        quads = []
        for axis, e, flip in faces:
            o1, o2 = [k for k in range(3) if k != axis]
            good = (e[:, o1] >= 1) & (e[:, o2] >= 1) & (e[:, o1] < D.shape[o1] - 1) & (e[:, o2] < D.shape[o2] - 1) & (e[:, axis] < D.shape[axis] - 1)
            e2 = e[good]; fl = flip[good]
            def cell(da, db):
                c = e2.copy(); c[:, o1] += da; c[:, o2] += db
                return idx[c[:, 0], c[:, 1], c[:, 2]]
            q = np.stack([cell(-1, -1), cell(0, -1), cell(0, 0), cell(-1, 0)], axis=1)
            q[fl] = q[fl][:, ::-1]
            if axis == 1:
                q = q[:, ::-1]
            q = q[(q >= 0).all(axis=1)]
            quads.append(q)
        quads = np.concatenate(quads) if quads else np.zeros((0, 4), np.int64)
        return verts, quads
