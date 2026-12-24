# Cut list of the 2026-12-24 preview (all rarities open fast at the start).  Frames, 60 a second, one beat = 28 frames.  python cut3.py frames <part> <parts> | list
# D: the takes (film.sh), outside OneDrive.  Rows: take, first frame, beats, speed, volume of the game's own sound, picture box.
# Text only in the first and last shot (title3.py paints logo and name).  Every opening stops before the cat is seen.
import sys,os,numpy as np
D=os.environ.get('TAKES','C:/Users/micha/AppData/Local/Temp/claude/s/622067788846/scratchpad/takes').rstrip('/')+'/'; BEAT=28
W=dict(line.split() for line in open(D+'wheel.txt')) if os.path.exists(D+'wheel.txt') else {}   # first frame of every wheel tier
N=(13,58,1331,749); R_=(40,56,1278,719)   # below the Roblox buttons; the rare box without its film bars
CUT=[('hub',108,7,1,0),
 # one clean shot per rarity: starts after the black-and-white blow frames, ends on the last frame where the box is seen (owner decision 2026-12-24)
 ('common',138,1,1,0),('uncommon',197,1,1,0),('rare',190,1,2,0,R_),('epic',250,1,1,0),('legendary',488,1,1,1),('mythic',554,1,1,1),('cosmic',606,1,1,1),('secret',664,1,1,1),('eternal',760,1,1,1),('divine',572,2,1,1),
 ('flyin',88,6,2.5,0),('bed',66,4,1,0),('ferry',148,10,1,1),
 ('fish',150,3,1,1),('fish',500,2,1,1),('fish',855,3,1,1),('fish',1000,2,1,1),('fish',1310,2,1,1),
 ('chase',815,8,1,0)]+[('wheel',int(W.get(str(t),1)),1,1,0) for t in (1,2,4,5,7,9,10,12,14)]+[('wheel',int(W.get('15',1)),3,1,0),
 ('zonesA',1010,1,1,0),('zonesA',1300,1,1,0),('zonesA',1590,1,1,0),('zonesB',150,1,1,0),('zonesB',440,1,1,0),('zonesB',722,1,1,0),('zonesB',1015,1,1,0),('zonesB',1300,1,1,0),('zonesB',1540,2,1,0),
 ('chase',1470,4,1,0),('dusk',130,2,2,0),
 ('divine',378,2,1,1),('divine',640,4,1,1),('divine',776,8,1,1),('night',100,8,1,0)]
POPS=[('flyin',88),('fish',1003),('night',100)]                    # hush and riser before, everything after
HITS=[('common',138),('uncommon',197),('rare',190),('epic',250),('legendary',489),('mythic',555),('cosmic',607),('secret',680),('eternal',761),('ferry',372),('fish',885),('divine',722),('divine',818)]
CRASH=[1,13,19,29,38,42]             # rows that begin with a cymbal
def times(k): return np.array([float(x)/1000 for x in open(D+k+'/times.txt')])
def rows():
    b=0; o=[]
    for r in CUT:
        k,f,n,sp,v=r[:5]; T=times(k); assert f-1+(n*BEAT-1)*sp<len(T),r; o.append((b*BEAT,k,f-1,n*BEAT,(sp,r[5] if len(r)>5 else N),v,T[f-1])); b+=n
    return o,b
if __name__=='__main__':
    R,b=rows()
    if sys.argv[1]=='list':
        print('beats',b,'seconds',round(b*BEAT/60,1)); [print(i,r[:4]) for i,r in enumerate(R)]
    else:
        import OpenImageIO as oi
        from concurrent.futures import ThreadPoolExecutor
        part,parts=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(D+'frames',exist_ok=True); oi.attribute('threads',2)
        def one(a):
            n,k,i,(x,y,w,h)=a; B=oi.ImageBuf(D+k+'/%05d.jpg'%(i+1)); B=oi.ImageBufAlgo.cut(B,oi.ROI(x,x+w,y,y+h,0,1,0,3)); B=oi.ImageBufAlgo.resize(B,filtername='lanczos3',roi=oi.ROI(0,1920,0,1080)); B=oi.ImageBufAlgo.unsharp_mask(B,'gaussian',3,.35,0)
            B.specmod().attribute('CompressionQuality',95); B.set_write_format(oi.UINT8); B.write(D+'frames/%05d.jpg'%(n+1))
        J=[(s+j,k,i+int(j*sp),bx) for s,k,i,m,(sp,bx),v,t in R for j in range(m)][part::parts]
        with ThreadPoolExecutor(3) as P: list(P.map(one,J))
        print('frames',len(J))
