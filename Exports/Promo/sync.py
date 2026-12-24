# how many seconds the game's own recording started before the take: python sync.py <take>...   -> rec/snd/<take>.txt, with the brightest flashes
import sys,os,glob,numpy as np,OpenImageIO as oi
from concurrent.futures import ThreadPoolExecutor as P
D=os.path.dirname(os.path.abspath(__file__))+'/rec/'
def small(f): b=oi.ImageBuf(f); return oi.ImageBufAlgo.resize(b,roi=oi.ROI(0,32,0,18),filtername='box').get_pixels(oi.FLOAT)[2:-2,:,:3].ravel()
for k in sys.argv[1:]:
    T=np.array([float(x)/1000 for x in open(D+k+'/times.txt')]); F=sorted(glob.glob(D+k+'/0*.jpg'))[::3]; t=T[::3][:len(F)]
    G=sorted(glob.glob(D+'snd/'+k+'/*.png'))
    with P(6) as p: A=np.array(list(p.map(small,F))); B=np.array(list(p.map(small,G)))
    g=np.arange(len(B))/30; best=(9,0)
    for o in np.arange(-1,8,.02):
        i=np.round((t+o)*30).astype(int); m=(i>=0)&(i<len(B))
        if m.sum()<len(t)*.7: continue
        e=np.abs(A[m]-B[i[m]]).mean(); best=min(best,(e,round(float(o),2)))
    open(D+'snd/'+k+'.txt','w').write(str(best[1])); L=A.mean(1); j=np.abs(np.diff(L)); h=sorted(np.argsort(-j)[:8]); print(k,'offset',best[1],'err',round(float(best[0]),4),'jumps at',[round(float(t[x]),2) for x in h])
