# The preview video's cut list (2026-12-23): 60 frames a second, one beat = 28 frames (128.57 bpm).  python cut.py frames <part> <parts> [first last] | list
# Rows: take in rec/, start in the take (seconds), beats, picture (H = with the game's interface, S = a show with film bars, M = the feeding show, W = without the player's name on the bed sign), volume of the game's own sound (the fishing is recorded quietly)
import sys,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+'/rec/'; BEAT=28
# Owner decisions (2026-12-23): the ferry and the fishing come early, a mix of the whole game (only a little of the newest zones), and a box opening stops at the burst: the cat inside is never shown.
# The first shot (hub) and the last (night) carry the game's logo and name, painted on by title.py (owner decision 2026-12-23: always at the beginning and the end).
# Last safe moments: common 3.96, legend 5.88, mythic 6.38, secret 7.65 (then its shadow shows), eternal 7.82, divine 8.8, crate 8.0
CUT=[('hub',1.6,7,'H',0),('chases',25.5,4,'H',0),('ferry2',5.0,9,'S',3.5),
 ('cove',1.5,2,'H',2),('cove',7.0,5,'H',2),('cove',12.4,6,'S',2.6),
 ('common',2.52,3,'S',1),('legend',4.0,4,'S',1),('mythic',4.46,4,'S',1),
 ('wheel',2.4,3,'W',0),('wheel',7.0,4,'H',0),('index',2.9,4,'H',0),
 ('early',5.6,2,'H',0),('early',14.3,2,'H',0),('hits',15.6,4,'H',0),('zones2',12.5,2,'H',0),('zones2',20.7,2,'H',0),('zones2',29.5,2,'H',0),
 ('secret',5.28,5,'S',1),('eternal',5.93,4,'S',1),
 ('night',2.6,3,'H',0),('crate',5.9,4,'S',1),('mutate',4.55,5,'M',2.5),
 ('zones',7.0,1,'H',0),('zones',15.9,1,'H',0),('zones',26.35,1,'H',0),('zones',35.4,1,'H',0),('zones',46.0,1,'H',0),('early',23.6,2,'H',0),
 ('hits',27.0,4,'H',0),('fishdiv',13.5,7,'S',2.6),('divine',6.45,5,'D',1),('night',5.35,7,'H',0)]
POPS=[('cove',14.19),('common',3.83),('legend',5.8),('mythic',6.28),('secret',6.97),('eternal',7.68),('mutate',5.53),('fishdiv',16.5),('divine',8.43)]   # the moments the music hits
CRASH=[1,2,12,23,32]                  # rows that begin with a cymbal
BOX={'H':(13,57,1331,749),'S':(111,98,1094,615),'M':(111,84,1094,615),'D':(155,113,1047,589),'W':(306,141,1038,584)}
def times(k): return np.array([float(x)/1000 for x in open(D+k+'/times.txt')])
def rows():
    b=0; o=[]
    for k,t,n,p,v in CUT:
        T=times(k); i=int(np.searchsorted(T,t)); o.append((b*BEAT,k,i,n*BEAT,p,v,T[i])); b+=n; assert i+n*BEAT<=len(T),(k,t)
    return o,b
if __name__=='__main__':
    R,b=rows()
    if sys.argv[1]=='list':
        print('beats',b,'seconds',b*BEAT/60)
        for r in R: print(r)
    else:
        import OpenImageIO as oi
        from concurrent.futures import ThreadPoolExecutor
        part,parts=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(D+'frames',exist_ok=True); oi.attribute('threads',2)
        def one(a):
            n,k,i,p=a; x,y,w,h=BOX[p]; B=oi.ImageBuf(D+k+'/%05d.jpg'%(i+1)); B=oi.ImageBufAlgo.cut(B,oi.ROI(x,x+w,y,y+h,0,1,0,3)); B=oi.ImageBufAlgo.resize(B,filtername='lanczos3',roi=oi.ROI(0,1920,0,1080)); B=oi.ImageBufAlgo.unsharp_mask(B,'gaussian',3,.35,0)
            B.specmod().attribute('CompressionQuality',95); B.set_write_format(oi.UINT8); B.write(D+'frames/%05d.jpg'%(n+1))
        J=[(s+j,k,i+j,p) for s,k,i,m,p,v,t in R for j in range(m) if len(sys.argv)<5 or int(sys.argv[4])<=s+j<int(sys.argv[5])][part::parts]
        with ThreadPoolExecutor(3) as P: list(P.map(one,J))
        print('frames',len(J))
