# Cuts the preview video from real in-game footage (clips/).  blender -b -P video.py -- out.mp4 [music.wav]
# Rows: clip, first frame, frames (15 = one beat at 120 bpm), extra zoom (1.2 hides the black film bars of the game's shows)
import bpy, sys, os
A = sys.argv[sys.argv.index("--") + 1:]; D = os.path.dirname(os.path.abspath(__file__))
CUT = [("logo", 54, 105, 1), ("zones1", 392, 45, 1), ("zones1", 598, 45, 1), ("zones1", 806, 45, 1), ("zones2", 158, 45, 1), ("zones2", 366, 45, 1), ("zones2", 585, 45, 1),
       ("chase", 30, 30, 1), ("chase", 126, 90, 1), ("box", 101, 105, 1.2), ("box", 264, 30, 1.2), ("parade", 287, 300, 1), ("wheel", 85, 30, 1), ("bed", 76, 75, 1),
       ("ride", 62, 135, 1.2), ("fishing", 345, 90, 1.2, 120), ("logo", 430, 120, 1)]
sc = bpy.context.scene; r = sc.render; sc.view_settings.view_transform = "Standard"; r.fps = 30; r.fps_base = 1; r.resolution_x, r.resolution_y, r.resolution_percentage = 1920, 1080, 100
st = sc.sequence_editor_create().strips; at = 1; ch = 1
for k, (name, first, n, zoom, *side) in enumerate(CUT):
    s = st.new_movie("%02d_%s" % (k, name), os.path.join(D, "clips", name + ".mp4"), 1 + k % 2, at); s.frame_start = at - first + 1
    s.frame_final_start = at; s.frame_final_end = at + n; w = s.elements[0].orig_width; s.transform.scale_x = s.transform.scale_y = 1920 / w * zoom; s.transform.offset_x = side[0] if side else 0; s.transform.filter = "CUBIC_MITCHELL"; print("CUT", at, name, n); at += n
sc.frame_start, sc.frame_end = 1, at - 1; print("TOTAL", at - 1, (at - 1) / 30)
f = r.image_settings
if hasattr(f, "media_type"): f.media_type = "VIDEO"
f.file_format = "FFMPEG"; e = r.ffmpeg; e.format = "MPEG4"; e.codec = "H264"; e.constant_rate_factor = "HIGH"; e.ffmpeg_preset = "GOOD"; e.gopsize = 30
if len(A) > 1: st.new_sound("music", A[1], 4, 1); e.audio_codec = "AAC"; e.audio_bitrate = 192; e.audio_mixrate = 44100
else: e.audio_codec = "NONE"
r.filepath = A[0]; bpy.ops.render.render(animation=True); print("DONE", os.path.getsize(A[0]))
