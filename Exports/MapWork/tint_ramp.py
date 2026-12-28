# the picture behind the colours players choose for furniture (kit.TINT): from see-through to white
import bpy, os, numpy as np
w, h = 256, 16; a = np.ones((h, w, 4), np.float32); a[:, :, 3] = np.clip((np.arange(w) / (w - 1) - .03) / .94, 0, 1)
i = bpy.data.images.new("t", w, h, alpha=True); i.alpha_mode = "STRAIGHT"; i.pixels.foreach_set(a.ravel()); i.filepath_raw = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "tint_ramp.png"); i.file_format = "PNG"; i.save()
