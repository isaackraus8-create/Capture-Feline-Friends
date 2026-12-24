import bpy, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); i=bpy.data.images.load(H+"/out/ui/pass_part.png"); w,h=i.size; q=np.array(i.pixels[:],np.float32).reshape(h,w,4); a=[q[:,:384],q[:,384:768]]; print(w,h)
N=512; y,x=np.mgrid[0:N,0:N]/N; d=np.hypot(x-.5,y-.5); t=np.clip(d/.7,0,1)[...,None]
o=np.array([1,.93,.72])*(1-t)+np.array([.62,.45,.93])*t
an=np.arctan2(y-.5,x-.5); r=(np.sin(an*12)>0)[...,None]*.09*(1-t); o=np.clip(o+r,0,1)
def put(s,cx,cy,k):
    n=int(384*k); yy=(np.arange(n)/k).astype(int); s=s[yy][:,yy]; X=int(cx-n/2); Y=int(cy-n/2)
    x0,y0=max(0,X),max(0,Y); x1,y1=min(N,X+n),min(N,Y+n); s=s[y0-Y:y1-Y,x0-X:x1-X]; al=s[...,3:]; o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-al)+s[...,:3]*al
# the names come out in the order of the sheet: find the bolt (more yellow)
b=a[0] if (a[0][...,0]*a[0][...,3]).sum()/a[0][...,3].sum()-(a[0][...,2]*a[0][...,3]).sum()/a[0][...,3].sum() > (a[1][...,0]*a[1][...,3]).sum()/a[1][...,3].sum()-(a[1][...,2]*a[1][...,3]).sum()/a[1][...,3].sum() else a[1]
c=a[1] if b is a[0] else a[0]
put(c,225,270,1.0); put(b,385,170,.7)
z=bpy.data.images.new("o",N,N); z.pixels.foreach_set(np.dstack([o,np.ones((N,N))]).astype(np.float32).ravel()); z.filepath_raw=H+"/out/ui/pass_hatch.png"; z.file_format="PNG"; z.save()
