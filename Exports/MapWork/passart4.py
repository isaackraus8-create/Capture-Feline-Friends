# The four passes' pictures (512 x 512) from out/ui/passes4_big.png (passes4.py) -> out/ui/pass_slots1.png, pass_slots2, pass_bells, pass_gold; a sheet in pass4_sheet.png
import bpy, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); i=bpy.data.images.load(H+"/out/ui/passes4_big.png"); w,h=i.size; q=np.array(i.pixels[:],np.float32).reshape(h,w,4)
N=512; y,x=np.mgrid[0:N,0:N]/N; d=np.hypot(x-.5,y-.5); t=np.clip(d/.7,0,1)[...,None]; an=np.arctan2(y-.5,x-.5); S=[]
def save(a,n): z=bpy.data.images.new("o",a.shape[1],a.shape[0]); z.pixels.foreach_set(np.dstack([a,np.ones(a.shape[:2])]).astype(np.float32).ravel()); z.filepath_raw=H+"/out/ui/"+n+".png"; z.file_format="PNG"; z.save()
for c,(n,a,b) in enumerate((("slots1",(.90,1,.88),(.36,.80,.62)),("slots2",(1,.93,.98),(.62,.45,.93)),("bells",(1,.95,.98),(1,.50,.62)),("gold",(.90,1,1),(.30,.68,.95)))):
    o=np.array(a)*(1-t)+np.array(b)*t; o=np.clip(o+(np.sin(an*12)>0)[...,None]*.09*(1-t),0,1)
    s=q[:,c*400:c*400+400].copy(); k=1.15; m=int(400*k); g=np.arange(m)/k; e=np.clip(g.astype(int),0,398); f=g-e; s[...,:3]*=s[...,3:]
    s=s[e]*(1-f)[:,None,None]+s[e+1]*f[:,None,None]; s=s[:,e]*(1-f)[None,:,None]+s[:,e+1]*f[None,:,None]; p=(N-m)//2
    o[p:p+m,p:p+m]=o[p:p+m,p:p+m]*(1-s[...,3:])+s[...,:3]; save(o,"pass_"+n); S.append(o)
save(np.concatenate(S,1),"pass4_sheet")
