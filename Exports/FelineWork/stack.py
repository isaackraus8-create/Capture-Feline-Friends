# blender -b -P stack.py -- out.png a.png b.png ... : pictures of the same width under each other
import bpy,sys,numpy as np
a=sys.argv[sys.argv.index("--")+1:]; R=[]
for p in a[1:]: i=bpy.data.images.load(p); R.append(np.array(i.pixels[:]).reshape(i.size[1],i.size[0],4))
O=np.concatenate(R[::-1],0); i=bpy.data.images.new("o",O.shape[1],O.shape[0]); i.pixels=O.ravel().tolist(); i.filepath_raw=a[0]; i.file_format="PNG"; i.save()
