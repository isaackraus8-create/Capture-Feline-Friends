# The song of the opening film (Shared.ConfigIntro): cute, bouncy, happy; 120 beats a minute, so every cut falls on a beat.  python intro_music.py -> out/intro_song.wav
import os,wave,numpy as np
R=44100; B=.5; L=31.; N=int(L*R); rng=np.random.default_rng(7); OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out','intro_song.wav')
def bus(): return np.zeros((N+R*4,2))
drums,mus,lead=bus(),bus(),bus()
hz=lambda m:440*2**((m-69)/12); tt=lambda d:np.arange(int(d*R))/R; S=np.sin; W=2*np.pi
def put(b,t,s,g,pan=0.):
    i=int(round(t*R)); s=s[:max(0,len(b)-i)]; b[i:i+len(s),0]+=s*g*(1-pan*.5); b[i:i+len(s),1]+=s*g*(1+pan*.5)
def bell(m,d=1.1): t=tt(d);f=hz(m); return np.minimum(1,t*500)*(S(W*f*t)*np.exp(-4.5*t)+.35*S(W*2.76*f*t)*np.exp(-13*t)+.18*S(W*5.4*f*t)*np.exp(-26*t))
def marimba(m,d=.5): t=tt(d);f=hz(m); return np.minimum(1,t*350)*(S(W*f*t)*np.exp(-9*t)+.3*S(W*4*f*t)*np.exp(-24*t))
def pizz(m,d=.32): t=tt(d);f=hz(m); return np.minimum(1,t*450)*np.exp(-12*t)*sum(S(W*f*k*t)/k**1.3*np.exp(-k*3.5*t) for k in range(1,7))
def whistle(m,d):
    t=tt(d);f=hz(m)*(1-.03*np.exp(-30*t)); vib=1+.006*S(W*5.6*t)*np.minimum(1,t/.18); ph=W*np.cumsum(f*vib)/R
    return np.minimum(1,t/.03)*np.minimum(1,(d-t)/.06).clip(0)*(S(ph)+.12*S(2*ph))
def pad(m,d): t=tt(d);f=hz(m); return np.minimum(1,t/.15)*np.minimum(1,(d-t)/.25).clip(0)*(S(W*f*t)+.35*S(W*2.003*f*t)+.12*S(W*3*f*t))
def bass(m,d=.3): t=tt(d);f=hz(m); return np.minimum(1,t*200)*np.exp(-6*t)*np.minimum(1,(d-t)*40)*(S(W*f*t)+.3*S(2*W*f*t)+.1*S(3*W*f*t))
def hp(x): return np.diff(x,prepend=0)
def kick(): t=tt(.2); return S(W*(58*t+3*(1-np.exp(-40*t))))*np.exp(-15*t)*np.minimum(1,t*700)
def snap(): t=tt(.12); return hp(rng.standard_normal(len(t)))*np.exp(-42*t)*.4+.25*S(W*1400*t)*np.exp(-60*t)
def shake(k=60): t=tt(.08); return hp(hp(rng.standard_normal(len(t))))*np.minimum(1,t*120)*np.exp(-k*t)*.2
def wood(f=900): t=tt(.09); return S(W*f*t)*np.exp(-55*t)*np.minimum(1,t*900)
def pop(): t=tt(.12); return S(W*np.cumsum(420+900*t/.12)/R)*np.minimum(1,t*300)*np.exp(-26*t)
# chords and tune, two seconds a bar: C  G/B  Am  F | C  Em  F  G
CH=[(48,(60,64,67)),(47,(59,62,67)),(45,(60,64,69)),(53,(60,65,69)),(48,(60,64,67)),(52,(59,64,67)),(53,(60,65,69)),(55,(59,62,67))]
TUNE=[[(0,79),(.5,76),(1,79),(1.5,84),(2.5,83),(3,81),(3.5,79)],[(0,79),(.5,74),(1,79),(1.5,83),(3,81),(3.5,79)],[(0,81),(.5,76),(1,81),(1.5,84),(2.5,86),(3,84),(3.5,81)],[(0,81),(1,79),(1.5,77),(2,76),(3,74)],
 [(0,79),(.5,76),(1,79),(1.5,84),(2.5,86),(3,88)],[(0,88),(.5,86),(1,83),(2,79),(3,83)],[(0,84),(.5,81),(1,84),(1.5,89),(2.5,88),(3,86),(3.5,84)],[(0,83),(1,86),(2,91),(3,86),(3.5,83)]]
SW=.06   # a little swing: the off-beats come late
def off(x): return x*B+(SW*B if x%1==.5 else 0)
for bar in range(14):                     # 0-28 s; the last chord after that
    t=bar*4*B; root,c=CH[bar%8]
    level=0 if bar<2 else 1 if bar==2 else 2 if bar<7 else 3 if bar<13 else 1   # 0: bells only; 3: the flight through the zones (from second 14)
    for m in c: put(mus,t,pad(m,4*B+.2),.035)
    for q in range(4):
        s=t+q*B
        if level>=1:
            put(mus,s,bass(root-12 if q%2==0 else root-5),.26)
            put(mus,s+off(.5),pizz(c[1]+0),.09,-.5); put(mus,s+off(.5),pizz(c[2]+0),.09,.5)
        if level>=2:
            if q%2==0: put(drums,s,kick(),.34)
            else: put(drums,s,snap(),.13,.1)
            for h in range(4): put(drums,s+h*B/4+(SW*B/2 if h%2 else 0),shake(60 if h!=2 else 30),.17 if h%2==0 else .08,.4)
        if level==3: put(drums,s+off(.5),wood(900 if q%2 else 1150),.07,-.4)
        for h in range(2 if level<3 else 4):
            put(mus,s+h*B/(2 if level<3 else 4),marimba(c[(q*2+h)%3]+12*(h%2)),.07 if level else .1,.6 if h%2 else -.6)
    for bt,m in TUNE[bar%8]:
        if level==0: put(lead,t+off(bt),bell(m),.2,.1)
        else:
            put(lead,t+off(bt),bell(m+(12 if level==3 and bar%2 else 0),.9),.17,.15)
            if level>=2: put(lead,t+off(bt),marimba(m),.16,-.15)
    if level==3:                          # a happy whistle an octave under the bells
        T=TUNE[bar%8]
        for i,(bt,m) in enumerate(T): put(lead,t+off(bt),whistle(m,min(.9,((T[i+1][0] if i+1<len(T) else 4)-bt)*B*.92)),.085,-.1)
# runs of little bells into the big moments
for at,ms in ((3.6,(72,76,79,84,88,91,96)),(12.9,(67,72,76,79,84,88,91,96)),(25,(72,74,76,79,81,84,88,91))):
    for i,m in enumerate(ms): put(lead,at+i*(1.1/len(ms)),bell(m,.8),.1,(i%3-1)*.6)
for at in (5,6,7,9,10,11,12,13,14): put(drums,at,pop(),.09)
t=28.
for i,m in enumerate((72,76,79,84,88,91,96)): put(lead,t+i*.09,bell(m,2.2),.15,(i%3-1)*.5)
for m in (48,60,64,67,72): put(mus,t,pad(m,2.2),.05)
put(mus,t,bass(36,.9),.25); put(drums,t,kick(),.3)
m=mus+lead*.9; d=int(.375*R); w=m.copy(); w[d:]+=.16*m[:-d,::-1]; w[2*d:]+=.07*m[:-2*d]
x=(w+drums)[:N]; x*=np.minimum(1,(L-np.arange(N)/R)/1.)[:,None]; x=np.tanh(x/np.quantile(np.abs(x),.9995)*.95)*.8
f=wave.open(OUT,'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((x*32767).astype('<i2').tobytes()); f.close()
print('rms per 2 s',[round(float(np.sqrt((x[i*2*R:(i+1)*2*R]**2).mean())),3) for i in range(15)],'peak',round(float(np.abs(x).max()),2))
