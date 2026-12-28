# Cut list of the vertical TikTok promo (2026-12-25), 9:16.  Filmed on stage5.luau with the camera lying on its side.  python cut5.py frames [takes] | list
# Rows: take, first frame, beats, speed, volume.  No title at the start (owner decision): the first picture is a cat.  Logo and name only over the last shot (title5.py).
import sys,os,subprocess,numpy as np
D=os.environ.get('TAKES','C:/Users/micha/AppData/Local/Temp/claude/s/622067788846/scratchpad/takesV').rstrip('/')+'/'; BEAT=28
FF='C:/Users/micha/AppData/Local/Overwolf/Extensions/ncfplpkmiejjaklknfnkgcpapnhkggmlcppckhcb/319.0.2/obs/bin/64bit/ffmpeg.exe'
CUT=[('fly',3,7,1,0),('yarn',8,6,1,0),('snow',3,6,1,0),('bath',85,4,1,0),('tail',30,6,1,0),('mama',3,5,1,0),('swim',100,4,1,0),('desert',90,6,1,0),('wheel',3,3,1,0),
 ('king',20,5,1,0),('snail',80,5,1,0),('xmas',3,5,1,0),('wash',30,4,1,0),('moon',30,6,1,0),('lucky',72,4,1,0),('spa',70,4,1,0),('peg',3,6,1,0),('nap',106,3,1,0),('bed',30,6,1,0),
 ('night',20,8,1,0)]
LOVE=[('fly',145),('yarn',150),('snow',150),('tail',165),('king',120),('snail',180),('xmas',60),('moon',165),('peg',165)]
def times(k): return np.array([float(x)/1000 for x in open(D+k+'/times.txt')])
def rows():
    b=0; o=[]
    for k,f,n,sp,v in CUT:
        T=times(k); assert f-1+n*BEAT<=len(T),(k,f,n,len(T)); o.append((b*BEAT,k,f-1,n*BEAT,(sp,None),v,T[f-1])); b+=n
    return o,b
if __name__=='__main__':
    R,b=rows()
    if sys.argv[1]=='list': print('beats',b,'seconds',round(b*BEAT/60,1))
    else:
        from concurrent.futures import ThreadPoolExecutor
        os.makedirs(D+'frames',exist_ok=True)
        def one(r):
            s,k,i,m=r[:4]; subprocess.run([FF,'-nostdin','-v','error','-y','-threads','2','-start_number',str(i+1),'-i',D+k+'/%05d.jpg','-frames:v',str(m),'-vf','crop=1340:754:9:58,transpose=2,scale=1080:1920:flags=lanczos,unsharp=5:5:.45:5:5:0','-q:v','2','-start_number',str(s+1),D+'frames/%05d.jpg'],check=True)
        with ThreadPoolExecutor(4) as P: list(P.map(one,[r for r in R if len(sys.argv)<3 or r[1] in sys.argv[2:]]))
        print('frames',b*BEAT)
