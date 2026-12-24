# Joins rec/frames with a sound file at 60 frames a second:  blender -b -P video2.py -- out.mp4 sound.wav
import bpy,sys,os,glob
A=sys.argv[sys.argv.index("--")+1:]; D=os.path.dirname(os.path.abspath(__file__))+"/rec/"; F=[os.path.basename(f) for f in sorted(glob.glob(D+"frames/*.jpg"))]
sc=bpy.context.scene; r=sc.render; sc.view_settings.view_transform="Standard"; r.fps=60; r.fps_base=1; r.resolution_x,r.resolution_y,r.resolution_percentage=1920,1080,100
st=sc.sequence_editor_create().strips; s=st.new_image("v",D+"frames/"+F[0],1,1)
for f in F[1:]: s.elements.append(f)
s.frame_final_duration=len(F); sc.frame_end=len(F); st.new_sound("a",os.path.abspath(A[1]),2,1)
f=r.image_settings
if hasattr(f,"media_type"): f.media_type="VIDEO"
f.file_format="FFMPEG"; e=r.ffmpeg; e.format="MPEG4"; e.codec="H264"; e.constant_rate_factor="NONE"; e.video_bitrate=10500; e.maxrate=16000; e.minrate=0; e.buffersize=20000; e.ffmpeg_preset="GOOD"; e.gopsize=60; e.audio_codec="AAC"; e.audio_bitrate=192; e.audio_mixrate=44100; e.audio_channels="STEREO"
r.filepath=os.path.abspath(A[0]); bpy.ops.render.render(animation=True); print("DONE",len(F),os.path.getsize(r.filepath)/1e6,"MB")
