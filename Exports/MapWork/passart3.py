# The Auto Wheel pass's picture (512 x 512) from out/ui/auto_part.png (buttons.py) -> out/ui/pass_auto.png
import bpy, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); i=bpy.data.images.load(H+"/out/ui/auto_part.png"); w,h=i.size; s=np.array(i.pixels[:],np.float32).reshape(h,w,4)
N=512; y,x=np.mgrid[0:N,0:N]/N; d=np.hypot(x-.5,y-.5); t=np.clip(d/.7,0,1)[...,None]
o=np.array([1,.95,.80])*(1-t)+np.array([1.,.52,.74])*t
an=np.arctan2(y-.5,x-.5); r=(np.sin(an*12)>0)[...,None]*.09*(1-t); o=np.clip(o+r,0,1)
k=1.15; n=int(w*k); g=np.arange(n)/k; a=np.clip(g.astype(int),0,w-2); f=(g-a)
s=s.copy(); s[...,:3]*=s[...,3:]
s=s[a]*(1-f)[:,None,None]+s[a+1]*f[:,None,None]; s=s[:,a]*(1-f)[None,:,None]+s[:,a+1]*f[None,:,None]
c=(N-n)//2; o[c:c+n,c:c+n]=o[c:c+n,c:c+n]*(1-s[...,3:])+s[...,:3]
z=bpy.data.images.new("o",N,N); z.pixels.foreach_set(np.dstack([o,np.ones((N,N))]).astype(np.float32).ravel()); z.filepath_raw=H+"/out/ui/pass_auto.png"; z.file_format="PNG"; z.save()
