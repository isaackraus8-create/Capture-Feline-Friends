# The bundles' product icons (512 x 512) from out/ui/packs_*_big.png (packs.py) -> out/ui/packs/<bells|gold|speed><1..6>.png, a sheet in packs/sheet.png
import bpy, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+"/out/ui/packs",exist_ok=True)
N=512; y,x=np.mgrid[0:N,0:N]/N; d=np.hypot(x-.5,y-.5); t=np.clip(d/.7,0,1)[...,None]; an=np.arctan2(y-.5,x-.5); R=[]
def save(a,n): z=bpy.data.images.new("o",a.shape[1],a.shape[0]); z.pixels.foreach_set(np.dstack([a,np.ones(a.shape[:2])]).astype(np.float32).ravel()); z.filepath_raw=H+"/out/ui/packs/"+n+".png"; z.file_format="PNG"; z.save()
for n,a,b in (("bells",(1,.95,.98),(1,.50,.62)),("gold",(.90,1,1),(.30,.68,.95)),("speed",(1,.96,1),(.62,.45,.93))):
    i=bpy.data.images.load(H+"/out/ui/packs_%s_big.png"%n); w,h=i.size; q=np.array(i.pixels[:],np.float32).reshape(h,w,4); S=[]
    for c in range(6):
        o=np.array(a)*(1-t)+np.array(b)*t; o=np.clip(o+(np.sin(an*12)>0)[...,None]*.09*(1-t),0,1); s=q[:,c*400:c*400+400].copy(); s[...,:3]*=s[...,3:]; p=(N-400)//2
        o[p:p+400,p:p+400]=o[p:p+400,p:p+400]*(1-s[...,3:])+s[...,:3]; save(o,n+str(c+1)); S.append(o)
    R.append(np.concatenate(S,1))
save(np.concatenate(R[::-1],0)[::2,::2],"sheet")
