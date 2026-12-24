# blender -b -P contact.py -- out.png cols px Id... : one small three-quarter picture per cat, in reading order
import bpy, sys, os, numpy as np
a = sys.argv[sys.argv.index("--") + 1:]; n, px = int(a[1]), int(a[2]); T = []
for c in a[3:]:
    i = bpy.data.images.load(os.path.abspath("renders/%s.png" % c)); w, h = i.size; p = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(p); p = p.reshape(h, w, 4)[::-1][:, :h]; bpy.data.images.remove(i); k = max(1, h // px); q = p[:h // k * k, :h // k * k].reshape(h // k, k, h // k, k, 4).mean((1, 3)); T.append(q[:px, :px] if q.shape[0] >= px else np.pad(q, ((0, px - q.shape[0]), (0, px - q.shape[1]), (0, 0)), constant_values=1))
while len(T) % n: T.append(np.ones_like(T[0]))
g = np.concatenate([np.concatenate(T[i:i + n], 1) for i in range(0, len(T), n)], 0)[::-1]; o = bpy.data.images.new("o", g.shape[1], g.shape[0]); o.pixels.foreach_set(g.astype(np.float32).ravel()); o.filepath_raw = os.path.abspath(a[0]); o.file_format = "PNG"; o.save()
