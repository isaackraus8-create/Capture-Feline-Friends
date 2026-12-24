# stills of a video: blender -b -P fr.py -- video.mp4 out.jpg frame frame ...
import bpy,sys,os
A=sys.argv[sys.argv.index("--")+1:]; sc=bpy.context.scene; r=sc.render; sc.view_settings.view_transform="Standard"; r.resolution_x,r.resolution_y,r.resolution_percentage=1920,1080,50
st=sc.sequence_editor_create().strips; s=st.new_movie("v",os.path.abspath(A[0]),1,1); print("LEN",s.frame_duration,s.elements[0].orig_width,s.elements[0].orig_fps)
r.image_settings.file_format="JPEG"
for f in A[2:]:
    f=int(f); f=f if f>0 else s.frame_duration+f; sc.frame_set(f); r.filepath=os.path.abspath(A[1])+"_%05d.jpg"%f; bpy.ops.render.render(write_still=True)
