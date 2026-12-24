# The waterfalls' two pictures (AmbienceController, Config.Ambience.WaterFall.Flow), white with alpha, tinted in the game:
# FlowStreaks (tiles down the fall) and FlowRing (ripples on the pool).  python falls_art.py -> out/FlowStreaks.png, out/FlowRing.png
import numpy as np,OpenImageIO as oi
def save(n,a):
    h,w=a.shape; p=np.ones((h,w,4),np.float32); p[...,3]=np.clip(a,0,1); o=oi.ImageOutput.create(f'out/{n}.png'); s=oi.ImageSpec(w,h,4,'uint8'); s.attribute('oiio:UnassociatedAlpha',1); o.open(f'out/{n}.png',s); o.write_image(p); o.close()
rg=np.random.default_rng(8); W,H,S=256,512,3; y,x=np.mgrid[0:H*S,0:W*S]/S; a=np.zeros(x.shape)
for i in range(34):  # long drops with round ends, painted flat like the rest of the game; wrapped at the top and bottom
    cx=10+236*((i*.618+.03*rg.random())%1); cy=rg.random()*H; L=rg.uniform(50,190); r=rg.uniform(3.5,9.5)*(1-.25*(L>140)); v=rg.uniform(.45,1)
    d=(y-cy+H/2)%H-H/2; t=np.clip(d/L+.5,0,1); rr=r*(.45+.55*t); dy=np.maximum(np.abs(d)-L/2,0); q=np.hypot(x-cx-1.5*np.sin((cy+d)*2*np.pi/H),dy)
    a=np.maximum(a,v*np.clip((rr-q)*1.2+.5,0,1)*(.35+.65*t))
a=a.reshape(H,S,W,S).mean((1,3)); e=np.clip(np.minimum(np.arange(W),W-1-np.arange(W))/10,0,1); save('FlowStreaks',a*e)
y,x=np.mgrid[0:768,0:768]/3-128+1/6; r=np.hypot(x,y); an=np.arctan2(y,x); w=9+3*np.sin(3*an+1); b=np.clip((w-np.abs(r-108-2*np.sin(4*an)))/2,0,1)*(.75+.25*np.sin(2*an)); save('FlowRing',b.reshape(256,3,256,3).mean((1,3)))
