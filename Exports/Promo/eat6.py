# rec/eat_real.wav: a kitten's five light bites out of the game's real eating sound (CatCrunch).  python eat6.py <recording: raw 32-bit floats, 8 channels, 48 kHz, sound starts at 3.6 s>
import sys,os,wave,numpy as np
m=np.fromfile(sys.argv[1],'<f4').reshape(-1,8)[:,:2].mean(1); R=48000; s=int((3.6+6.7)*R); x=m[s:s+int(2.1*R)].astype(float)
x=np.interp(np.arange(0,len(x)-1,1.22),np.arange(len(x)),x)                       # a small cat: higher and quicker
F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); F*=1/(1+(520/np.maximum(f,1))**6)/(1+(f/8000)**4); x=np.fft.irfft(F,len(x))   # no deep thumps
w=int(.02*R); e=np.sqrt(np.convolve(x*x,np.ones(w)/w,'same')); E=e.copy(); P=[]
for _ in range(5): i=int(E.argmax()); P.append(i); E[max(0,i-int(.12*R)):i+int(.12*R)]=0
P.sort(); o=np.zeros(int(1.4*R)); n=int(.17*R); t=np.arange(n)/R; env=np.minimum(1,t/.012)*np.clip((.17-t)/.08,0,1)
for k,p in enumerate(P):
    a=max(0,p-int(.045*R)); b=x[a:a+n]*env[:len(x[a:a+n])]; b=np.tanh(1.6*b/np.abs(b).max()); j=int((.02+k*.245+(.015 if k%2 else 0))*R); o[j:j+len(b)]+=b*(1,.8,.95,.75,.9)[k]
o*=.95/np.abs(o).max(); P=np.abs(np.fft.rfft(o))**2; f=np.fft.rfftfreq(len(o),1/R); print('energy below 500 Hz %.2f, 500-2000 %.2f, above %.2f'%tuple(P[(f>=a)&(f<b)].sum()/P.sum() for a,b in ((0,500),(500,2000),(2000,3e4))))
q=wave.open(os.path.dirname(os.path.abspath(__file__))+'/rec/eat_real.wav','wb'); q.setnchannels(1); q.setsampwidth(2); q.setframerate(R); q.writeframes((o*32767).astype('<i2').tobytes()); q.close()
