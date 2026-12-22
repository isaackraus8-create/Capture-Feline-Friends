# blender -b -P montage.py -- out.png Id Id ... : stacks the finished 4-view sheets (half size), two per row
import bpy, sys, os, numpy as np
a = sys.argv[sys.argv.index("--") + 1:]; rows = []; H = os.path.dirname(os.path.abspath(__file__))
for c in a[1:]:
    i = bpy.data.images.load(os.path.join(H, "renders", c + ".png")); w, h = i.size; p = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(p); p = p.reshape(h, w, 4); p = (p[::2, ::2] + p[1::2, ::2] + p[::2, 1::2] + p[1::2, 1::2]) / 4; rows.append(p)
while len(rows) % 2: rows.append(np.zeros_like(rows[0]))
r = [np.concatenate(rows[k:k + 2], 1) for k in range(0, len(rows), 2)]; s = np.concatenate(r[::-1], 0); i = bpy.data.images.new("m", s.shape[1], s.shape[0]); i.pixels.foreach_set(s.ravel()); i.filepath_raw = os.path.join(H, a[0]); i.file_format = "PNG"; i.save()
