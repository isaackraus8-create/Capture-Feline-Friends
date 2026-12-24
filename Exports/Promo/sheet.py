# blender -b -P sheet.py -- out.png cols width files... : pictures side by side
import bpy, sys, numpy as np
a = sys.argv[sys.argv.index("--") + 1:]; c, w = int(a[1]), int(a[2]); T = []
for f in a[3:]: i = bpy.data.images.load(__import__("os").path.abspath(f)); i.scale(w, round(w * i.size[1] / i.size[0])); T.append(np.array(i.pixels[:], np.float32).reshape(i.size[1], i.size[0], 4))
h = max(t.shape[0] for t in T); T = [np.pad(t, ((h - t.shape[0], 0), (0, 0), (0, 0)), constant_values=1) for t in T]
while len(T) % c: T.append(np.ones_like(T[0]))
A = np.concatenate([np.concatenate(T[k:k + c], 1) for k in range(0, len(T), c)][::-1], 0); o = bpy.data.images.new("o", A.shape[1], A.shape[0]); o.pixels.foreach_set(A.ravel()); o.filepath_raw = __import__("os").path.abspath(a[0]); o.file_format = "PNG"; o.save()
