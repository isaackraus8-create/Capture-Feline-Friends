# blender -b -P stack.py -- out.png k a.png b.png ... : puts pictures (made k times smaller) under each other in 2 columns
import bpy, sys, os, numpy as np
a = sys.argv[sys.argv.index("--") + 1:]; k = int(a[1]); P = []
for f in a[2:]: i = bpy.data.images.load(os.path.abspath(f)); w, h = i.size; p = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(p); p = p.reshape(h, w, 4)[::-1][:h // k * k, :w // k * k]; P.append(p.reshape(h // k, k, w // k, k, 4).mean((1, 3)))
W = max(p.shape[1] for p in P); H = max(p.shape[0] for p in P); Q = [np.pad(p, ((0, H - p.shape[0]), (0, W - p.shape[1]), (0, 0)), constant_values=1) for p in P]; Q += [np.ones_like(Q[0])] * (len(Q) % 2); g = np.concatenate([np.concatenate(Q[i:i + 2], 1) for i in range(0, len(Q), 2)], 0)[::-1]
o = bpy.data.images.new("o", g.shape[1], g.shape[0]); o.pixels.foreach_set(g.astype(np.float32).ravel()); o.filepath_raw = os.path.abspath(a[0]); o.file_format = "PNG"; o.save()
