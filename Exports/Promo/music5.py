# The sound of cut5.py's video: the same tune as music4.py, full from the first beat, with small pops and twinkles.  python music5.py -> mix.wav, game.wav (only pops and twinkles) in the takes folder
import os,wave,numpy as np
import cut5 as cut
D=cut.D;  R=44100; B=28/60; ROWS,NB=cut.rows(); L=NB*B; N=int(L*R); rng=np.random.default_rng(4)
def bus(): return np.zeros((N+R*4,2))
drums,mus,lead,fx,game=bus(),bus(),bus(),bus(),bus()
hz=lambda m:440*2**((m-69)/12); tt=lambda d:np.arange(int(d*R))/R; S=np.sin; W=2*np.pi
def put(b,t,s,g,pan=0.):
    i=int(round(t*R)); s=s[:max(0,len(b)-i)]; b[i:i+len(s),0]+=s*g*(1-pan*.5); b[i:i+len(s),1]+=s*g*(1+pan*.5)
def mallet(m,d=.7): t=tt(d);f=hz(m); return np.minimum(1,t*400)*(S(W*f*t)*np.exp(-6*t)+.3*S(W*4*f*t)*np.exp(-18*t)+.15*S(W*2*f*t)*np.exp(-9*t))
def pluck(m,d=.3): t=tt(d);f=hz(m); return np.minimum(1,t*500)*np.exp(-11*t)*sum(S(W*f*k*t)/k*np.exp(-k*3*t) for k in range(1,7))
def pad(m,d): t=tt(d);f=hz(m); return np.minimum(1,t/.06)*np.minimum(1,(d-t)/.12).clip(0)*sum(S(W*f*k*t*(1+.0016*(k%3-1))+k)/k**1.5 for k in range(1,6))
def bass(m,d=.23): t=tt(d);f=hz(m); return np.tanh(2*np.minimum(1,t*300)*np.exp(-5*t)*np.minimum(1,(d-t)*60)*(S(W*f*t)+.45*S(2*W*f*t)+.2*S(3*W*f*t)))
def kick(): t=tt(.26); return np.tanh(1.8*S(W*(50*t+6*(1-np.exp(-32*t))))*np.exp(-12*t)*np.minimum(1,t*900))
def hp(x): return np.diff(x,prepend=0)
def clap(): t=tt(.22); n=hp(rng.standard_normal(len(t))); e=sum(np.exp(-90*np.abs(t-a))*(t>=a) for a in (0,.011,.022))+.5*np.exp(-22*t); return n*e*.35
def hat(d=.05,k=75): t=tt(d); return hp(hp(rng.standard_normal(len(t))))*np.exp(-k*t)*.25
def crash(d=1.8): t=tt(d); return hp(rng.standard_normal(len(t)))*np.exp(-2.8*t)*.4
def boom(): t=tt(1.0); return np.tanh(1.6*S(W*(38*t+7*(1-np.exp(-14*t))))*np.exp(-4.5*t))
def riser(d):
    t=tt(d); u=t/d; n=rng.standard_normal(len(t)); return (hp(n)*.3*u**2+.16*S(W*np.cumsum(260+900*u**2)/R)*u**1.5)*np.minimum(1,(d-t)*60)
CH=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))]
TUNE=[[(0,76),(.5,79),(1,84),(2,83),(2.5,79),(3,76)],[(0,74),(.5,79),(1,83),(2,81),(3,79)],[(0,76),(.5,81),(1,84),(2,88),(2.5,84),(3,81)],[(0,81),(1,79),(1.5,77),(2,76),(3,74)]]
def spot(k,f):   # where a frame of a take lies in the video
    for s,q,i,m,p,v,T in ROWS:
        if q==k and i<=f-1<i+m*p[0]: return (s+(f-1-i)/p[0])/60
    raise SystemExit(('not in the cut',k,f))
LOVE=[spot(*x) for x in cut.LOVE]
starts=[s/60/B for s,*_ in ROWS]; dur=[r[3]/28 for r in ROWS]
E=np.full(NB,2.)                      # energy of every beat: 0 only the pad, 1 light drums, 2 full, 3 everything
for j,r in enumerate(ROWS):
    a=int(round(starts[j])); E[a:a+int(dur[j])]={'bath':1,'desert':1,'wash':1,'spa':1,'nap':0,'bed':0,'wheel':3,'tail':3,'moon':3,'peg':3}.get(r[1],2)
E[int(round(starts[-1]))+4:]=2.
KT=[]; end=NB-4
for b in range(NB):
    t=b*B; e=E[b]; q=b%4; root,c=CH[(b//4)%4]
    if b>=end: break
    if q==0 or E[b]!=E[b-1]:
        for m in c: put(mus,t,pad(m,B*(4-q)+.05),.05)
    if e>=1 and (e>=2 or q%2==0): put(drums,t,kick(),.34); KT.append(t)
    if e>=2 and q%2==1: put(drums,t,clap(),.15)
    if e>=1:
        for h in range(2 if e<3 else 4): put(drums,t+h*B/(2 if e<3 else 4),hat(.05 if h*2!=(2 if e<3 else 4) else .13,75 if h*2!=(2 if e<3 else 4) else 28),.16 if h%2==0 else .09,.35)
        for h in (range(2) if e>=2 else (0,)): put(mus,t+h*B/2,bass(root-12+(12 if h else 0)),.24)
    for h in range(4 if e>=2 else 2):
        put(mus,t+h*B/(4 if e>=2 else 2),pluck(c[(b*4+h*2)%3]+(12 if h%2 else 0)),.05 if e>0 else .075,-.6 if h%2 else .5)
    if e>=1:
        for bt,m in TUNE[(b//4)%4]:
            if int(bt)==q: put(lead,t+(bt-q)*B,mallet(m),.24,.15); (e>=3 and put(lead,t+(bt-q)*B,pluck(m,.4),.09,-.2))
    if e>=2 and q==3 and b+1<NB and b%8==7:
        for h in range(4): put(drums,t+h*B/4,clap(),.1+.05*h)
t=end*B
for i,m in enumerate((60,64,67,72,76,79,84,88)): put(lead,t+i*B/4,mallet(m,1.8),.2,(i%3-1)*.5)
for m in (48,60,64,67,72): put(mus,t,pad(m,B*4),.06)
put(drums,t,kick(),.3); put(fx,t,crash(),.07)
def pop(): t=tt(.12); return S(W*np.cumsum(420+900*t/.12)/R)*np.minimum(1,t*300)*np.exp(-26*t)
for s in starts[1:]: put(game,s*B,pop(),.22)
for p in LOVE:
    for i,x in enumerate((84,88,91,96)): put(game,p+i*.06,mallet(x,.9),.1,(i%3-1)*.5)
put(fx,starts[-1]*B-1.4,riser(1.4),.07); put(fx,starts[-1]*B,crash(),.1)
g=np.ones(len(mus)); tk=np.arange(int(.3*R))/R        # the music breathes with the kick
for k in KT: i=int(k*R); n=min(len(tk),len(g)-i); g[i:i+n]=np.minimum(g[i:i+n],1-.55*np.exp(-9*tk[:n]))
mus*=g[:,None]
lm=mus+lead; d=int(B*.75*R); w=lm.copy(); w[d:]+=.18*lm[:-d,::-1]
def finish(x,name,lim=.86):
    x=x[:N].copy(); x*=np.minimum(1,(L-np.arange(N)/R)/.8)[:,None]; x=np.tanh(x/np.quantile(np.abs(x),.9995)*1.05)*lim
    f=wave.open(D+name,'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((x*32767).astype('<i2').tobytes()); f.close(); print(name,'rms',round(float(np.sqrt((x**2).mean())),3),'peak',round(float(np.abs(x).max()),3))
M=w+drums+fx; finish(M+game,'mix.wav',.58); finish(game,'game.wav',.35)
