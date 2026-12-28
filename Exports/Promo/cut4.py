# Cut list of the cute cats promo (2026-12-25).  Same intro and outro as cut3.py; the shots are filmed on the stage of stage4.luau.  python cut4.py frames <part> <parts> [takes] | list
# D: the takes (film.sh), outside OneDrive.  Rows: take, first frame, beats, speed, volume of the game's own sound, picture box.
# Text only in the first and last shot (title4.py paints logo and name).
import sys,os,numpy as np
D=os.environ.get('TAKES','C:/Users/micha/AppData/Local/Temp/claude/s/622067788846/scratchpad/takes').rstrip('/')+'/'; BEAT=28
N=(13,58,1331,749); R_=(40,56,1278,719)   # below the Roblox buttons; the rare box without its film bars
CUT=[('hub',108,7,1,0),
 ('fly',62,6,1,0),('yarn',3,7,1,0),('snow',3,6,1,0),('bath',70,5,1,0),('tail',3,7,1,0),('mama',3,5,1,0),('swim',150,5,1,0),('desert',60,7,1,0),('wheel',3,3,1,0),
 ('king',60,6,1,0),('snail',120,6,1,0),('xmas',3,6,1,0),('wash',30,4,1,0),('moon',3,7,1,0),('lucky',3,5,1,0),('spa',60,4,1,0),('peg',190,7,1,0),('nap',140,4,1,0),('bed',40,8,1,0),
 ('night',100,8,1,0)]
LOVE=[('fly',180),('yarn',150),('snow',150),('tail',180),('king',150),('snail',190),('xmas',60),('moon',165),('peg',310)]   # a little twinkle (hearts, laughs, landings)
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
        J=[(s+j,k,i+int(j*sp),bx) for s,k,i,m,(sp,bx),v,t in R for j in range(m) if len(sys.argv)<5 or k in sys.argv[4:]][part::parts]
        with ThreadPoolExecutor(3) as P: list(P.map(one,J))
        print('frames',len(J))
