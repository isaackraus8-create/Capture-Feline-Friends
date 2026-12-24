# contact sheet of a take: python sheet2.py <take> [t0 t1] [n] [cols] [width]   (seconds, from times.txt)
import sys,os,numpy as np,OpenImageIO as oi
D=os.path.dirname(os.path.abspath(__file__)); k=sys.argv[1]; d=os.path.join(D,'rec',k); T=[float(x)/1000 for x in open(d+'/times.txt')]
a=[float(x) for x in sys.argv[2:]]+[None]*5; t0=a[0] or 0; t1=a[1] or T[-1]; n=int(a[2] or 20); c=int(a[3] or 5); w=int(a[4] or 380); h=round(w*812/1358)
S=np.zeros((h*-(-n//c),w*c,3),np.uint8)
for i in range(n):
    t=t0+(t1-t0)*i/max(1,n-1); j=min(range(len(T)),key=lambda q:abs(T[q]-t)); b=oi.ImageBuf(d+'/%05d.jpg'%(j+1)); r=oi.ImageBufAlgo.resize(b,roi=oi.ROI(0,w,0,h)); y,x=i//c*h,i%c*w; S[y:y+h,x:x+w]=r.get_pixels(oi.UINT8)[...,:3]
o=oi.ImageOutput.create(D+'/rec/_s.jpg'); o.open(D+'/rec/_s.jpg',oi.ImageSpec(S.shape[1],S.shape[0],3,'uint8')); o.write_image(S); o.close(); g=np.diff(T); print(k,len(T),'frames',round(T[-1],1),'s, gaps over 40 ms:',int((g>.04).sum()))
