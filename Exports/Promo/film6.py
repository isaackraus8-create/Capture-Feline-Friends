# Films scenes that the stage (stage6.luau) plays one after another with S.seq: a magenta cover between them marks the cuts.
# python film6.py <seconds> name1 name2 ...  -> <TAKES>/<name>.mp4 (upright 1080x1920, steady 60 fps) and a contact sheet _sheet.jpg.  The raw pictures are deleted.
import sys,os,subprocess,shutil,re,numpy as np
D=os.environ['TAKES'].rstrip('/')+'/'; H=os.path.dirname(os.path.abspath(__file__)); RAW=D+'raw'
FF='C:/Users/micha/AppData/Local/Overwolf/Extensions/ncfplpkmiejjaklknfnkgcpapnhkggmlcppckhcb/319.0.2/obs/bin/64bit/ffmpeg.exe'
def idle(): return int(re.search(r'idle (\d+)',subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',H+'/idle.ps1','-need','0','-max','0'],capture_output=True,text=True).stdout).group(1))
sec=float(sys.argv[1]); names=sys.argv[2:]
if idle()<12: sys.exit('IN USE, not filmed')
shutil.rmtree(RAW,ignore_errors=True); os.makedirs(D,exist_ok=True)
print(subprocess.run([H+'/Rec.exe',RAW,str(sec),'286','196','1358','812'],capture_output=True,text=True).stdout.strip())
if idle()<sec: shutil.rmtree(RAW); sys.exit('SPOILED (somebody used the computer), deleted')
T=[float(x)/1000 for x in open(RAW+'/times.txt')]
raw=subprocess.run([FF,'-nostdin','-v','error','-i',RAW+'/%05d.jpg','-vf','crop=1340:754:9:58,scale=6:6:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,36,3).astype(int); mag=((a[...,0]>200)&(a[...,1]<60)&(a[...,2]>200)).mean(1)>.6
seg=[]; i=0; seen=False
while i<len(mag):
    if mag[i]: seen=True; i+=1; continue
    j=i
    while j<len(mag) and not mag[j]: j+=1
    if seen and T[j-1]-T[i]>.5 and j<len(mag): seg.append((i+1,j-1))
    i=j
print('found',len(seg),'scenes for',len(names),'names')
from concurrent.futures import ThreadPoolExecutor
def cut(q):  # (four scenes at a time)
    r,(n,(i,j))=q; lst=D+'l%d.txt'%r
    with open(lst,'w') as f:
        for k in range(i,j): f.write("file '%s/%05d.jpg'\nduration %.4f\n"%(RAW,k+1,T[k+1]-T[k]))
    subprocess.run([FF,'-nostdin','-v','error','-y','-threads','3','-f','concat','-safe','0','-i',lst,'-vf','fps=60,crop=1340:754:9:58,transpose=2,scale=1080:1920:flags=lanczos,unsharp=5:5:.45:5:5:0,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','14',D+n+'.mp4'],check=True)
    subprocess.run([FF,'-nostdin','-v','error','-y','-i',D+n+'.mp4','-vf','fps=2.5,scale=150:-2,tile=12x1','-frames:v','1',D+'_r%d.png'%r],check=True); os.remove(lst)
    d=T[j]-T[i]; return '%s %.2f s %d fps'%(n,d,(j-i)/d)
Q=list(enumerate(zip(names,seg),1))
with ThreadPoolExecutor(4) as X: rows=list(X.map(cut,Q))
print('\n'.join(rows))
if rows:
    c=[FF,'-nostdin','-v','error','-y']
    for k in range(len(rows)): c+=['-i',D+'_r%d.png'%(k+1)]
    subprocess.run(c+(['-filter_complex','vstack=%d'%len(rows)] if len(rows)>1 else [])+['-frames:v','1',D+'_sheet.jpg'],check=True)
    for k in range(len(rows)): os.remove(D+'_r%d.png'%(k+1))
shutil.rmtree(RAW)
