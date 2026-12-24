# blender -b -P sheet.py -- out.png Id... : renders side by side (three-quarter, side and face views), 2 cats per row
import bpy, sys, numpy as np
a = sys.argv[sys.argv.index("--") + 1:]; rows = []; row = []
def load(c):
    i = bpy.data.images.load("//renders/%s.png" % c if False else __import__("os").path.abspath("renders/%s.png" % c)); w, h = i.size; p = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(p); p = p.reshape(h, w, 4)[::-1]; bpy.data.images.remove(i)
    v = [p[:, k * h:(k + 1) * h] for k in (0, 1, 3)]; q = np.concatenate(v, 1); q = q[:q.shape[0] // 2 * 2, :q.shape[1] // 2 * 2]; return (q[::2, ::2] + q[1::2, ::2] + q[::2, 1::2] + q[1::2, 1::2]) / 4
for c in a[1:]: row.append(load(c)); (len(row) == 2) and (rows.append(np.concatenate(row, 1)), row.clear())
if row: rows.append(np.concatenate([row[0], np.ones_like(row[0])], 1))
g = np.concatenate(rows, 0)[::-1]; o = bpy.data.images.new("o", g.shape[1], g.shape[0]); o.pixels.foreach_set(g.astype(np.float32).ravel()); o.filepath_raw = __import__("os").path.abspath(a[0]); o.file_format = "PNG"; o.save()
