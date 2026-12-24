# Artwork for the windows and the loading screen (2026-12-22): ear.png (white, tinted in UIKit), awningA/B.png (tiles: the coloured and
# the white stripes), paws.png (tile), mascot.png. blender -b --factory-startup -P ui_art.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons
from icons import *
WH = dict(col="E4DAEA", hi="FFFFFF", lo="A78BBE")
def save(a, name): a = a.astype(np.float32)[::-1]; i = bpy.data.images.new(name, a.shape[1], a.shape[0], alpha=True); i.alpha_mode = "STRAIGHT"; i.pixels.foreach_set(np.ascontiguousarray(a).ravel()); i.filepath_raw = os.path.join(HERE, "out", "ui", name + ".png"); i.file_format = "PNG"; i.save(); print("ART", name, a.shape, flush=True)
def bigear(m): m.add(earmesh(), M=mat((0, 0, 0)), smooth=True, **WH)
def earmesh():
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1)
    for v in bm.verts:
        z = (v.co.z + 1) / 2; k = (1 - z) ** .78 * 1.12 + .10 if z < 1 else .1; r = math.hypot(v.co.x, v.co.y) or 1; q = min(1, math.sqrt(max(0, 1 - v.co.z ** 2)) * 1.6); v.co = V((v.co.x / r * k * q, v.co.y / r * k * q * .5, z * 1.9))
    return bm
def mascot(m):
    frommodel(b_common, .0, .92)(m); sc_ = mat((0, -.15, 4.35), (0, 0, 0)); t = Model("t", 3); catface(t); k = Matrix.Translation((0, -.35, 4.15)) @ Matrix.Scale(1.42, 4)
    for n, L in t.L.items():
        D = m.L.setdefault(n, dict(v=[], f=[], c=[], s=[])); b = len(D["v"]); D["v"] += [tuple(k @ V(p)) for p in L["v"]]; D["f"] += [[i + b for i in x] for x in L["f"]]; D["c"] += L["c"]; D["s"] += L["s"]; m.flags.setdefault(n, {})
    K = dict(col="FFC78A", hi="FFE7C4", lo="E0925A")
    for a in (-1, 1): m.ball((.42, .5, .36), (a * 1.05, -1.62, 2.86), sub=3, **K); [m.tube([(a * 1.05 + d, -2.06, 2.98), (a * 1.05 + d, -2.1, 2.78)], .035, 4, col="E0925A") for d in (-.12, .12)]
def awning():
    y, x = np.mgrid[0:256, 0:256] / 256.0; y = y; out = []
    for k in (0, 1):
        u = (x * 2 - k); ins = (u >= 0) & (u < 1); c = u - .5; end = .62 + .30 * np.sqrt(np.clip(1 - (c / .5) ** 2, 0, 1)); al = np.clip((end - y) * 60, 0, 1) * ins
        s = .90 + .14 * np.cos(c * PI) - .10 * np.abs(c * 2) ** 6; s = s * (1.0 - .22 * np.clip((y - .1) / .5, 0, 1) ** 2); fold = np.clip((y - .60) * 40, 0, 1); s = s * (1 - fold) + fold * (1.02 - .10 * np.abs(c * 2) ** 3); s = s - .30 * np.exp(-((y - .60) / .018) ** 2); s = s - .16 * np.clip(1 - (end - y) / .05, 0, 1) * (end > y); s = s + .10 * np.exp(-((y - .10) / .07) ** 2)
        s = np.clip(s, 0, 1); w = 1 - s; out.append(np.dstack([1 - w * .8, 1 - w * 1.05, 1 - w * .7, al]).clip(0, 1))
    save(out[0], "awningA"); save(out[1], "awningB")
def paws():
    S = 256; y, x = np.mgrid[0:S, 0:S] / S; A = np.zeros((S, S))
    for cx, cy, r, s in ((.25, .27, -.35, .20), (.75, .77, .35, .20), (.77, .24, .2, .13), (.24, .76, -.2, .13)):
        dx, dy = x - cx, y - cy; c_, s_ = math.cos(r), math.sin(r); u, v = (dx * c_ + dy * s_) / s, (-dx * s_ + dy * c_) / s
        for a, b, w, h in ((0, .28, .42, .33), (-.52, -.12, .16, .22), (-.2, -.44, .16, .23), (.2, -.44, .16, .23), (.52, -.12, .16, .22)): A = np.maximum(A, np.clip((1 - np.sqrt(((u - a) / w) ** 2 + ((v - b) / h) ** 2)) * 14 * h, 0, 1))
    save(np.dstack([np.ones((S, S, 3)), A]), "paws")
def arrow(m): # points right; pawprint on its tail
    block(m, [(-1.5, -.42), (.1, -.42), (.1, -1.15), (.35, -1.3), (1.6, -.14), (1.6, .14), (.35, 1.3), (.1, 1.15), (.1, .42), (-1.5, .42), (-1.68, .22), (-1.68, -.22)], .7, (0, .35, 0), FRONT, bevel=.2, **G3("pink")); pawp(m, .5, (.55, -.42, 0), h=.08, n=8, **CREAM)
if __name__ == "__main__":
    if "--arrow" in ARGS: icons.ORDER = [("Arrow", arrow)]; render(px=256, ss=2, cols=1, out="arrow"); raise SystemExit
    if "--ear" not in ARGS: awning(); paws()
    icons.ORDER = [("Ear", bigear)]; render(px=256, ss=2, cols=1, out="ear")
    if "--ear" not in ARGS: icons.ORDER = [("Mascot", mascot)]; render(px=512, ss=2, cols=1, out="mascot")
