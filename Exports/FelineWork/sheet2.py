# python-in-blender: stacks renders/s_<Id>.png strips -> sheet2.py -- out.png ids...
import bpy,sys,numpy as np
a=sys.argv[sys.argv.index("--")+1:]; R=[]
for c in a[1:]:
    try: i=bpy.data.images.load(bpy.path.abspath(a[0].rsplit("/",1)[0]+"/s_"+c+".png"))
    except Exception: print("missing",c); continue
    R.append(np.array(i.pixels[:]).reshape(i.size[1],i.size[0],4)[::-1])
n=(len(R)+1)//2; H,Wd=R[0].shape[:2]; O=np.ones((n*H,2*Wd,4))
for k,r in enumerate(R): O[k//2*H:(k//2+1)*H,(k%2)*Wd:(k%2+1)*Wd]=r
O=O[::-1]; i=bpy.data.images.new("o",O.shape[1],O.shape[0]); i.pixels=O.ravel().tolist(); i.filepath_raw=a[0]; i.file_format="PNG"; i.save()
