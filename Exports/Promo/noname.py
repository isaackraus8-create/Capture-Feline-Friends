# Paints the player's name off the bed sign (Plot1) in the overview shots: the camera path is known, so the sign's place in every frame is calculated.
# python noname.py <first test frame or 'all'> : run right after cut.py frames
import sys,numpy as np,OpenImageIO as oi,cut
C=np.array([-59.622,7.2,49.2212]); R=np.array([[.655686,0,-.755034],[0,1,0],[.755034,0,.655686]])
uv=lambda u,v:C+R@np.array([.41,2.5-5*v,5.5-11*u])
A=lambda *a:np.array(a,float)
SH={'hub':(4.894-5.0,5.0,A(-34,30,190),A(22,15,152),A(0,6,80),A(0,9,20)),'night':(4.586-.008,4.0,A(0,34,205),A(0,20,172),A(0,8,95),A(0,10,60))}
def proj(k,t,p):
    t0,d,a,b,c,e=SH[k]; s=min(1,max(0,(t-t0)/d)); eye=a+(b-a)*s; f=c+(e-c)*s-eye; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); q=p-eye; z=q@f; g=406/np.tan(np.radians(33))
    x,y=679+q@r/z*g,406-q@u/z*g; X,Y,w,h=cut.BOX['H']; return (x-X)*1920/w,(y-Y)*1080/h
def run(n,k,t):
    N=cut.D+'frames/%05d.jpg'%(n+1); im=oi.ImageBuf(N).get_pixels(oi.FLOAT)[...,:3].copy()
    q=np.array([proj(k,t,uv(u,v)) for u,v in ((.07,.10),(.93,.10),(.93,.52),(.07,.52))])
    x0,y0=np.floor(q.min(0)).astype(int)-2; x1,y1=np.ceil(q.max(0)).astype(int)+3; yy,xx=np.mgrid[y0:y1,x0:x1]; m=np.full(xx.shape,9.)
    for i in range(4):
        a,b=q[i],q[(i+1)%4]; e=b-a; m=np.minimum(m,(e[0]*(yy+.5-a[1])-e[1]*(xx+.5-a[0]))/np.hypot(*e))
    m=np.clip(m+.5,0,1)[...,None]; reg=im[y0:y1,x0:x1]
    col=np.array([np.median(np.concatenate([im[int(round(y))-1:int(round(y))+1,int(round(x))-1:int(round(x))+1].reshape(-1,3) for x,y in [proj(k,t,uv(u,v)) for v in (.12,.3,.5) for u in s]]),0) for s in ((.06,.09),(.91,.94))])
    w=np.clip((xx-q[0,0])/(q[1,0]-q[0,0]),0,1)[...,None]; im[y0:y1,x0:x1]=reg*(1-m)+m*(col[0]*(1-w)+col[1]*w)
    B=oi.ImageBuf(oi.ImageSpec(1920,1080,3,'float')); B.set_pixels(oi.ROI(0,1920,0,1080),im.astype(np.float32)); B.specmod().attribute('CompressionQuality',95); B.set_write_format(oi.UINT8); B.write(N)
J=[(s+j,k,float(cut.times(k)[i+j])) for s,k,i,m,p,v,t in cut.rows()[0] if k in SH and t!=0 and not(k=='night' and t<4) for j in range(m)]
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    if sys.argv[1]!='all': J=[j for j in J if j[0] in map(int,sys.argv[1:])]
    with ThreadPoolExecutor(4) as X: list(X.map(lambda j:run(*j),J))
    print('painted',len(J))
