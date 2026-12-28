# Three vertical TikToks (2026-12-28): house, fishing, zones.  Scenes: stage6.luau, filmed with film6.py (upright 60 fps clips in TAKES).
# python cut6.py logo | <video>      Rows: clip, start in seconds, beats (28 frames each).  Logo rows: art, from beat, to beat, width, centre y.
import sys,os,subprocess
D=os.environ['TAKES'].rstrip('/')+'/'; BEAT=28; H=os.path.dirname(os.path.abspath(__file__))
FF='C:/Users/micha/AppData/Local/Overwolf/Extensions/ncfplpkmiejjaklknfnkgcpapnhkggmlcppckhcb/319.0.2/obs/bin/64bit/ffmpeg.exe'
Z='meadow2 desert snow3 lagoon crystal castle jungle cavern volcano sky galaxy tokyo'.split()
V={
 'House':dict(cut=[('hyard',1.2,8),('hcall2',.1,5),('hfive',.02,4),('hpan',.3,4),('hbowl',.1,4),('hbath',1.75,5),('hpet',2.0,4),('htree',.1,4),('hbed',.05,13)],logo=[('stack',3,8,820,470),('stack',44.5,51,860,480)]),
 'Fishing':dict(cut=[('fcat',1.75,7),('ferry',.6,5),('ferry',4.75,8),('fcast',.3,4),('fc1',4.0,3),('fc1',6.35,9),('fmut',.1,16)],logo=[('stack',6.5,11.5,780,460),('stack',46,52,760,440)]),
 'Zones':dict(cut=[('run_'+z,.86,3) if i else ('run_'+z,.86-28/60,4) for i,z in enumerate(Z)]+[('fin',.86,12)],logo=[('wide',2.6,8,940,290),('stack',43,49,760,440)]),
}
def rows(v):
    b=0; o=[]
    for k,t,n in V[v]['cut']: o.append((b,k,t,n)); b+=n
    return o,b
def logo():  # see-through logo out of the same picture on black and on white
    import numpy as np,OpenImageIO as oi
    rd=lambda f:oi.ImageBuf(f).get_pixels(oi.FLOAT)[...,:3]
    K,W=rd(D+'logo/00001.jpg'),rd(D+'logo/00002.jpg')
    if K[5,600].mean()>W[5,600].mean(): K,W=W,K
    a=np.clip((1-(W-K).mean(2)-.04)/.92,0,1)[...,None]; P=np.concatenate([np.clip(K/np.maximum(a,.02),0,1),a],2).astype(np.float32); P[:60,:200]=0; P[P[...,3]<.02]=0
    def box(Q): y,x=np.where(Q[...,3]>.1); return Q[max(0,y.min()-4):y.max()+5,max(0,x.min()-4):x.max()+5]
    def save(Q,n):
        h,w=Q.shape[:2]; B=oi.ImageBuf(oi.ImageSpec(w,h,4,'float')); B.set_pixels(oi.ROI(0,w,0,h),np.ascontiguousarray(Q)); B.set_write_format(oi.UINT8); B.write(H+'/rec/'+n); print(n,w,h)
    save(box(P),'logo_steal_stack.png'); m,t=box(P[:405]),box(P[405:]); h=max(m.shape[0],t.shape[0]); C=np.zeros((h,m.shape[1]+t.shape[1]+24,4),np.float32)
    C[(h-m.shape[0])//2:][:m.shape[0],:m.shape[1]]=m; C[(h-t.shape[0])//2:][:t.shape[0],m.shape[1]+24:]=t; save(C,'logo_steal_wide.png')
def make(v):
    R,b=rows(v); L=V[v]['logo']; c=[FF,'-nostdin','-v','error','-y']
    for _,k,t,n in R: c+=['-ss','%.4f'%t,'-t','%.4f'%(n*BEAT/60+.3),'-i',D+k+'.mp4']
    for l in L: c+=['-loop','1','-framerate','60','-t','%.3f'%(b*BEAT/60),'-i',H+'/rec/logo_steal_%s.png'%l[0]]
    f=''.join("[%d:v]fps=60,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop=30,trim=end_frame=%d,setsar=1[c%d];"%(i,r[3]*BEAT,i) for i,r in enumerate(R))
    f+=''.join('[c%d]'%i for i in range(len(R)))+'concat=n=%d:v=1[v0];'%len(R)
    for i,(a,s,e,w,y) in enumerate(L):
        s,e=s*BEAT/60,e*BEAT/60; last=e>b*BEAT/60-.1; u='clip((t-%.4f)/.42,0,1)'%s; o='1' if last else 'clip((%.4f-t)/.2,0.01,1)'%e
        k='max(0.02,(1+2.70158*pow(%s-1,3)+1.70158*pow(%s-1,2)))*%s*(1+.012*sin((t-%.3f)*5))'%(u,u,o,s)
        f+="[%d:v]format=rgba,scale=w='trunc(%d*%s/2)*2':h=-2:eval=frame:flags=bicubic[l%d];[v%d][l%d]overlay=x='(W-w)/2':y='%d-h/2':eval=frame:enable='between(t,%.4f,%.4f)'[v%d];"%(len(R)+i,w,k,i,i,i,y,s,e if not last else 999,i+1)
    f+='[v%d]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]'%len(L)
    subprocess.run(c+['-filter_complex',f,'-map','[o]','-frames:v',str(b*BEAT),'-c:v','libx264','-threads','5','-preset','medium','-b:v','14M','-maxrate','20M','-bufsize','24M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',D+'v_%s.mp4'%v],check=True)
    subprocess.run([FF,'-nostdin','-v','error','-y','-i',D+'v_%s.mp4'%v,'-vf',"select='not(mod(n-14\\,28))',scale=150:-2,tile=12x5",'-frames:v','1',D+'_%s.jpg'%v],check=True); print(v,b,'beats',round(b*BEAT/60,1),'s')
if __name__=='__main__': logo() if sys.argv[1]=='logo' else make(sys.argv[1])
