# The game's logo and name over the first and the last shot (they pop in and sway a little, like the title in the game).
# Order: cut.py frames, noname.py all, title.py (each time on freshly cut frames).  The title: rec/title_black.jpg and title_white.jpg,
# the same Studio screenshot on black and on white, so the see-through edges can be calculated.
import sys,math,numpy as np,OpenImageIO as oi,cut3 as cut
from concurrent.futures import ThreadPoolExecutor
import os; RT=os.path.dirname(os.path.abspath(__file__))+'/rec/'
rd=lambda f:oi.ImageBuf(f).get_pixels(oi.FLOAT)[...,:3]
K,W=rd(RT+'title_black.jpg'),rd(RT+'title_white.jpg'); a=np.clip((1-(W-K).mean(2)-.04)/.92,0,1)[...,None]; P=np.concatenate([np.minimum(K,a),a],2).astype(np.float32); H,L=P.shape[:2]
SIZE,CX,CY,WAIT,POP=1.0,960,556,.25,.45
def one(j):
    n,t=j; u=(t-WAIT)/POP
    if u<=0: return
    q=min(u,1)-1; s=SIZE*(1+2.70158*q**3+1.70158*q**2); w=math.radians(.8-.8*math.cos(2*math.pi*max(0,t-WAIT-POP)/2.4)); c,z=math.cos(w)/s,math.sin(w)/s
    if s<.02: return
    yy,xx=np.mgrid[0:1080,0:1920]; x,y=xx-CX,yy-CY; u_,v_=c*x+z*y+L/2-.5,-z*x+c*y+H/2-.5
    x0,y0=np.floor(u_).astype(int),np.floor(v_).astype(int); fx,fy=(u_-x0)[...,None],(v_-y0)[...,None]; ok=((x0>=0)&(y0>=0)&(x0<L-1)&(y0<H-1))[...,None]; x0,y0=x0.clip(0,L-2),y0.clip(0,H-2)
    R=((P[y0,x0]*(1-fx)+P[y0,x0+1]*fx)*(1-fy)+(P[y0+1,x0]*(1-fx)+P[y0+1,x0+1]*fx)*fy)*ok
    N=cut.D+'frames/%05d.jpg'%(n+1); im=rd(N)*(1-R[...,3:])+R[...,:3]; B=oi.ImageBuf(oi.ImageSpec(1920,1080,3,'float')); B.set_pixels(oi.ROI(0,1920,0,1080),im.astype(np.float32)); B.specmod().attribute('CompressionQuality',95); B.set_write_format(oi.UINT8); B.write(N)
R=cut.rows()[0]; J=[(r[0]+j,j/60) for r in (R[0],R[-1]) for j in range(r[3])]
with ThreadPoolExecutor(4) as X: list(X.map(one,J))
print('titled',len(J))
