# review crops: blender -b -P zoom.py -- image x0 y0 x1 y1 out
import bpy,sys,numpy as np
a=sys.argv[sys.argv.index("--")+1:]; i=bpy.data.images.load(a[0]); w,h=i.size; p=np.array(i.pixels[:],np.float32).reshape(h,w,4)[::-1]; x0,y0,x1,y1=map(int,a[1:5]); q=p[y0:y1,x0:x1][::-1]; o=bpy.data.images.new("o",q.shape[1],q.shape[0]); o.pixels=q.ravel(); o.filepath_raw=a[5]; o.file_format="PNG"; o.save()
