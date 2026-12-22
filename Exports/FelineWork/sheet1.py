# blender -b -P sheet1.py : Clover Kitten before / now / the owner's sheet, side by side (faces on top, side view below) -> Screenshots/clover_progress.png
import bpy, os, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); N=600
def load(p): im=bpy.data.images.load(p); w,h=im.size; return np.array(im.pixels[:]).reshape(h,w,-1)[::-1,:,:3]
def fit(a,h,w): i=((np.arange(h)+.5)*a.shape[0]/h).astype(int); j=((np.arange(w)+.5)*a.shape[1]/w).astype(int); return a[i][:,j]
r=load(H+"/renders/ref_faces.png"); s=r.shape[0]; f=[load(H+"/renders/cmp_a.png")[:,:N],load(H+"/renders/f2.png"),fit(r[:,:s],N,N)]; o=load(H+"/renders/p0.png"); p=load(H+"/renders/p1.png"); w=p.shape[1]//2
a=np.concatenate([np.concatenate(f,1),np.concatenate([fit(o[:,:w],N,N),fit(p[:,:w],N,N),fit(p[:,w:],N,N)],1)],0)[::-1]; a=np.concatenate([a,np.ones(a.shape[:2]+(1,))],2); im=bpy.data.images.new("o",a.shape[1],a.shape[0]); im.pixels=a.ravel().tolist(); im.filepath_raw=os.path.abspath(H+"/../../Screenshots/clover_progress.png"); im.file_format="PNG"; im.save()
