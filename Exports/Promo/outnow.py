# TikTok "OUT NOW" (2026-12-28): the template of a reference video (picture opens like an eye, OUT NOW in inverted colours in the middle
# all the time, reveals and zones cut on the beat, hard cut to black), to the owner's own audio (screen recording).
# TAKES=<folder> python outnow.py <screen recording with the audio>    Scenes: stage7.luau, filmed with film6.py.  House, ferry and fish come out of the TikToks before.
import sys,os,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
D=os.environ['TAKES'].rstrip('/')+'/'; H=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); O=H+'/../../Previews/'
FF='C:/Users/micha/AppData/Local/Overwolf/Extensions/ncfplpkmiejjaklknfnkgcpapnhkggmlcppckhcb/319.0.2/obs/bin/64bit/ffmpeg.exe'
W,HH,FPS=1080,1920,60
A0,BAR,START=1.015,1.62133,.46     # first accent in the video, bar (148 BPM, 4 beats), where the sound starts in the recording
T=lambda u:A0+BAR+u*BAR/2          # half bar u (0 = second accent) in seconds
HO,FI=O+'TikTok_House_NoMusic.mp4',O+'TikTok_Fishing_NoMusic.mp4'
C=[('open',.35,None,0),            # clip, start in it, half bars, how much the picture is enlarged downwards (old clips: faces out of the words)
 ('chase',.93,2,0),('bl',7.27,2,0),('r_desert',.35,1,0),('r_lagoon',.35,1,0),(FI,6.6,2,0),('r_snow',.35,1,0),('r_crystal',.35,1,0),
 ('bc',11.2,2,0),('r_castle',.35,1,0),('r_jungle',.35,1,0),(FI,15.18,2,0),(HO,4.55,1,.12),(HO,8.5,1,.28),(HO,18.75,1,.12),('r_tokyo',.35,1,0),
 ('bd',15.52,2,0),('r_cavern',.5,.5,0),('r_volcano',.5,.5,0),('r_sky',.5,.5,0),('r_galaxy',.5,.5,0),('fin',.05,4,0)]
f=lambda t:int(round(t*FPS)); seg=[]; u=0
for k,s,n,z in C:
    if n is None: seg.append((k,s,0,f(T(0)),z))
    else: seg.append((k,s,f(T(u)),f(T(u+n)),z)); u+=n
LAST=seg[-1][3]; END=f(26.085-START)
def raw(a,pix,w,h):
    n=w*h*(3 if pix=='rgb24' else 1); return np.frombuffer(subprocess.run([FF,'-nostdin','-v','error']+a+['-f','rawvideo','-pix_fmt',pix,'-'],capture_output=True,check=True).stdout,np.uint8).reshape(h,w,-1)
R0,R1=800,1120                     # the rows of the words
src=['-i',H+'/rec/outnow_words.png']   # (words.ps1)
M=raw(src,'gray',W,R1-R0).astype(np.float32)/255
S=raw(src+['-vf','format=gray,gblur=sigma=14'],'gray',W,R1-R0).astype(np.float32)/255
print('words',np.where(M[...,0].max(0)>.5)[0][[0,-1]],np.where(M[...,0].max(1)>.5)[0][[0,-1]]+R0)
def words(p):   # the inverted picture inside the letters: calmer (half of it blurred), brighter and more colourful; a soft shadow keeps them readable
    b=p[R0:R1].astype(np.float32); c=b.reshape((R1-R0)//40,40,W//40,40,3).mean((1,3)); c=(c+np.roll(c,1,1)+np.roll(c,-1,1))/3
    x=(np.arange(W)+.5)/40-.5; x0=np.clip(np.floor(x).astype(int),0,W//40-2); fx=np.clip(x-x0,0,1)[None,:,None]; y=(np.arange(R1-R0)+.5)/40-.5; y0=np.clip(np.floor(y).astype(int),0,(R1-R0)//40-2); fy=np.clip(y-y0,0,1)[:,None,None]
    e=c[:,x0]*(1-fx)+c[:,x0+1]*fx; e=e[y0]*(1-fy)+e[y0+1]*fy; i=255-(b*.45+e*.55); g=i.mean(2,keepdims=True); i=g+(i-g)*1.5; lum=e.mean(2,keepdims=True)
    up=np.clip((205-lum)/25,0,1); i=np.clip(i+up*70-(1-up)*30,0,255); need=np.clip(1-(i.mean(2,keepdims=True)-lum)/70,0,1)*up; i=i+(255-i)*need*.5
    b=b*(1-.45*S*up); p[R0:R1]=np.clip(b*(1-M)+i*M+.5,0,255).astype(np.uint8)
def eye(p,n):   # opens from the middle of the screen (owner request)
    k=min(1,n/24); k=1-(1-k)**3; h=int(240+(HH//2-240)*k); p[:HH//2-h]=0; p[HH//2+h:]=0
def one(a):
    q,(k,s,f0,f1,z)=a; n=f1-f0; src=k if '/' in k else D+k+'.mp4'
    zoom='(1+%.3f+.05*exp(-9*t))'%z if q else '1'
    vf="fps=60,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop=20,scale=w='trunc(%d*%s/2)*2':h='trunc(%d*%s/2)*2':eval=frame:flags=bicubic,crop=%d:%d:(iw-ow)/2:%s"%(W,zoom,HH,zoom,W,HH,'0' if z else '(ih-oh)/2')
    r=subprocess.Popen([FF,'-nostdin','-v','error','-ss','%.4f'%s,'-i',src,'-vf',vf,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    w=subprocess.Popen([FF,'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,HH),'-r','60','-i','-','-c:v','libx264','-threads','3','-preset','ultrafast','-crf','8','-pix_fmt','yuv444p',D+'p%02d.mp4'%q],stdin=subprocess.PIPE)
    got=0
    for i in range(n):
        b=r.stdout.read(W*HH*3)
        if len(b)<W*HH*3: break
        p=np.frombuffer(b,np.uint8).reshape(HH,W,3).copy(); words(p)
        if q==0: eye(p,i)
        w.stdin.write(p.tobytes()); got+=1
    w.stdin.close(); w.wait(); r.stdout.close(); r.wait(); return '%-10s %4d..%4d %.3f s  %s'%(os.path.basename(k)[:10],f0,f1,f0/FPS,'ok' if got==n else 'SHORT %d of %d'%(got,n))
if "mix" not in sys.argv:
    with ThreadPoolExecutor(5) as X: print("\n".join(X.map(one,enumerate(seg))))
open(D+'p.txt','w').write(''.join("file 'p%02d.mp4'\n"%i for i in range(len(seg))))
c=[FF,'-nostdin','-v','error','-y','-f','concat','-safe','0','-i',D+'p.txt']; L=[('stack',.61,T(0),720,470),('stack',T(u-3),LAST/FPS,740,470)]
for l in L: c+=['-loop','1','-framerate','60','-t','%.3f'%(END/FPS),'-i',H+'/rec/logo_steal_%s.png'%l[0]]
g='[0:v]setpts=N/60/TB,tpad=stop_mode=add:color=black:stop=%d[v0];'%(END-LAST)
for i,(a,s,e,w,y) in enumerate(L):
    m='clip((t-%.4f)/.36,0,1)'%s; k='max(0.02,(1+2.70158*pow(%s-1,3)+1.70158*pow(%s-1,2)))*(1+.012*sin((t-%.3f)*5))'%(m,m,s)
    g+="[%d:v]format=rgba,scale=w='trunc(%d*%s/2)*2':h=-2:eval=frame:flags=bicubic[l%d];[v%d][l%d]overlay=x='(W-w)/2':y='%d-h/2':eval=frame:enable='gte(t,%.4f)*lt(t,%.4f)'[v%d];"%(i+1,w,k,i,i,i,y,s,e-.004,i+1)
g+='[v%d]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]'%len(L)
dur=END/FPS
subprocess.run(c+['-ss','%.3f'%START,'-t','%.3f'%dur,'-i',sys.argv[1],'-filter_complex',g,'-map','[o]','-map','%d:a'%(len(L)+1),'-af','afade=t=out:st=%.3f:d=0.12'%(dur-.12),'-frames:v',str(END),
 '-c:v','libx264','-preset','medium','-b:v','14M','-maxrate','20M','-bufsize','24M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-movflags','+faststart',O+'TikTok_OutNow.mp4'],check=True)
print('length',dur,'last cut',LAST/FPS)
