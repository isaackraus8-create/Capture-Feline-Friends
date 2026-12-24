# contact sheet of the finished frames: python fsheet.py <first> <last> <n> <cols> <width> <out name>
import sys,os,numpy as np,OpenImageIO as oi
D=os.path.dirname(os.path.abspath(__file__))+'/rec/'; a,b,n,c,w=map(int,sys.argv[1:6]); h=w*9//16; S=np.zeros((h*-(-n//c),w*c,3),np.uint8)
for i in range(n):
    f=a+round((b-a)*i/max(1,n-1)); r=oi.ImageBufAlgo.resize(oi.ImageBuf(D+'frames/%05d.jpg'%(f+1)),roi=oi.ROI(0,w,0,h)); y,x=i//c*h,i%c*w; S[y:y+h,x:x+w]=r.get_pixels(oi.UINT8)[...,:3]
o=oi.ImageOutput.create(D+sys.argv[6]); o.open(D+sys.argv[6],oi.ImageSpec(S.shape[1],S.shape[0],3,'uint8')); o.write_image(S); o.close()
