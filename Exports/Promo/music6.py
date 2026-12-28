# Sound of cut6.py's videos: one tune each, plus pops, twinkles and the game's own cat and water sounds.
# python music6.py <video>  -> <video>_mix.wav and <video>_game.wav (no music) in the takes folder
import os,sys,wave,numpy as np
import cut6 as cut
V=sys.argv[1]; D=cut.D; R=44100; B=28/60; ROWS,NB=cut.rows(V); L=NB*B; N=int(L*R); rng=np.random.default_rng(6); SND=cut.H+'/../MapWork/out/'
drums,mus,lead,game=[np.zeros((N+R*4,2)) for _ in range(4)]
hz=lambda m:440*2**((m-69)/12); tt=lambda d:np.arange(int(d*R))/R; S=np.sin; W=2*np.pi
def put(b,t,s,g,pan=0.):
    i=int(round(max(0,t)*R)); s=s[:max(0,len(b)-i)]; b[i:i+len(s),0]+=s*g*(1-pan*.5); b[i:i+len(s),1]+=s*g*(1+pan*.5)
def mallet(m,d=.7): t=tt(d);f=hz(m); return np.minimum(1,t*400)*(S(W*f*t)*np.exp(-6*t)+.3*S(W*4*f*t)*np.exp(-18*t)+.15*S(W*2*f*t)*np.exp(-9*t))
def pluck(m,d=.3): t=tt(d);f=hz(m); return np.minimum(1,t*500)*np.exp(-11*t)*sum(S(W*f*k*t)/k*np.exp(-k*3*t) for k in range(1,7))
def flute(m,d=.4): t=tt(d);f=hz(m); return np.minimum(1,t*30)*np.minimum(1,(d-t)*14)*(S(W*f*t+.25*S(W*5.5*t))+.22*S(2*W*f*t))*.6
def pad(m,d): t=tt(d);f=hz(m); return np.minimum(1,t/.06)*np.minimum(1,(d-t)/.12).clip(0)*sum(S(W*f*k*t*(1+.0016*(k%3-1))+k)/k**1.5 for k in range(1,6))
def bass(m,d=.23): t=tt(d);f=hz(m); return np.tanh(2*np.minimum(1,t*300)*np.exp(-5*t)*np.minimum(1,(d-t)*60)*(S(W*f*t)+.45*S(2*W*f*t)+.2*S(3*W*f*t)))
def kick(): t=tt(.26); return np.tanh(1.8*S(W*(50*t+6*(1-np.exp(-32*t))))*np.exp(-12*t)*np.minimum(1,t*900))
hp=lambda x:np.diff(x,prepend=0)
def clap(): t=tt(.22); return hp(rng.standard_normal(len(t)))*.35*(sum(np.exp(-90*np.abs(t-a))*(t>=a) for a in (0,.011,.022))+.5*np.exp(-22*t))
def hat(k=75): t=tt(.13); return hp(hp(rng.standard_normal(len(t))))*np.exp(-k*t)*.25
def splash(d=1.1):
    t=tt(d); n=rng.standard_normal(len(t)); n=np.convolve(n,np.ones(9)/9,'same'); return n*np.minimum(1,t*60)*np.exp(-4.2*t)*1.3
def pop(): t=tt(.12); return S(W*np.cumsum(420+900*t/.12)/R)*np.minimum(1,t*300)*np.exp(-26*t)
def wav(n,p=1.):
    f=wave.open(SND+n+'.wav'); r=f.getframerate(); x=np.frombuffer(f.readframes(f.getnframes()),'<i2')/32768; y=np.interp(np.arange(0,len(x)/r/p,1/R)*r*p,np.arange(len(x)),x); return y/np.abs(y).max()
def at(k,t):   # where a moment of a clip lies in the video
    for b,q,s,n in ROWS:
        if q==k and s<=t<s+n*B: return b*B+t-s
    raise SystemExit(('not in the cut',k,t))
# chords, tune (beat, note) per bar, lead voice, energy per clip (default e): 1 light, 2 full, 3 everything
C={'House':dict(ch=[(48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67))],lead=mallet,e=2,E={'hbath':1,'hbed':1},swing=.08,
    tune=[[(0,79),(1,76),(1.5,79),(2,84),(3,83)],[(0,81),(1,76),(1.5,81),(2,84),(3,81)],[(0,77),(.5,81),(1,84),(2,81),(3,77)],[(0,79),(1,83),(1.5,81),(2,79),(3,74)]]),
 'Fishing':dict(ch=[(41,(60,65,69)),(46,(58,62,65)),(48,(60,64,67)),(41,(60,65,69))],lead=flute,e=2,E={'fcast':1,'fc1':3},swing=0,
    tune=[[(0,77),(.5,81),(1.5,84),(2.5,81),(3,77)],[(0,82),(.5,86),(1.5,84),(2.5,82),(3,79)],[(0,79),(.5,84),(1.5,88),(2.5,84),(3,82)],[(0,81),(1,84),(2,81),(2.5,79),(3,77)]]),
 'Zones':dict(ch=[(50,(62,66,69)),(45,(61,64,69)),(47,(62,66,71)),(43,(62,67,71))],lead=mallet,e=3,E={'fin':2},swing=0,
    tune=[[(0,78),(.5,81),(1,86),(1.5,85),(2,86),(3,81)],[(0,76),(.5,81),(1,85),(1.5,83),(2,85),(3,81)],[(0,78),(.5,83),(1,86),(1.5,85),(2,90),(3,86)],[(0,83),(.5,86),(1,83),(2,81),(2.5,79),(3,76)]])}[V]
E=np.zeros(NB)
for b,k,_,n in ROWS: E[b:b+n]=C['E'].get(k,C['e'])
KT=[]; end=NB-4
for b in range(end):
    t=b*B; e=E[b]; q=b%4; root,c=C['ch'][(b//4)%4]
    if q==0:
        for m in c: put(mus,t,pad(m,B*4+.05),.05)
    if e>=2 or q%2==0: put(drums,t,kick(),.32); KT.append(t)
    if e>=2 and q%2: put(drums,t,clap(),.14)
    n=4 if e>=3 else 2
    for h in range(n): put(drums,t+(h/n+(C['swing'] if h%2 else 0))*B,hat(28 if h*2==n else 75),.09 if h%2 else .15,.35)
    for h in range(2 if e>=2 else 1): put(mus,t+h*B/2,bass(root-12+12*h),.23)
    for h in range(4 if e>=2 else 2): put(mus,t+h*B/(4 if e>=2 else 2),pluck(c[(b*4+h*2)%3]+(12 if h%2 else 0)),.06,-.6 if h%2 else .5)
    for bt,m in C['tune'][(b//4)%4]:
        if int(bt)==q:
            put(lead,t+(bt-q)*B,C['lead'](m),.22,.15)
            if e>=3 or V=='Fishing': put(lead,t+(bt-q)*B,pluck(m,.4),.09,-.2)
t=end*B; key={'House':60,'Fishing':65,'Zones':62}[V]
for i,m in enumerate((0,4,7,12,16,19,24,28)): put(lead,t+i*B/4,mallet(key+m-(12 if key>62 else 0),1.8),.2,(i%3-1)*.5)
for m in (-12,0,4,7): put(mus,t,pad(key+m,B*4),.06)
put(drums,t,kick(),.3)
tw=lambda t,g=.1:[put(game,t+i*.06,mallet(m,.9),g,(i%3-1)*.5) for i,m in enumerate((84,88,91,96))]
for b,*_ in ROWS[1:]: put(game,b*B,pop(),.15)
for l in cut.V[V]['logo']: tw(l[1]*B,.12)
s=lambda n,t,g,p=1.,pan=0.:put(game,t,wav(n,p),g,pan)
def eat(t,g):   # five bites of the game's real eating sound (CatCrunch), recorded from the game; never the old made-up house_nom and house_catcrunch (owner, 2026-12-28)
    put(game,t,wav('../../Promo/rec/eat_real'),g)
if V=='House':
    s('house_mew',.25,.2,1.05,-.4); s('house_trill',.95,.18,1,.4); s('house_mew',1.9,.17,1.15,.3); s('house_mew',at('hcall2',.5),.2); s('house_trill',at('hfive',.35),.2,1.05); tw(at('hfive',.8))
    s('house_trick',at('hpan',1.0),.12); eat(at('hbowl',.12),.42); s('house_water',at('hbath',1.8),.2); s('house_scrub',at('hbath',2.3),.13); s('house_scrub',at('hbath',3.1),.13)
    s('house_purr',at('hpet',2.05),.3); s('house_mew',at('htree',.5),.17,1.1); s('house_mew',at('hbed',1.3),.16,.9); s('house_purr',at('hbed',3.2),.25)
elif V=='Fishing':
    put(game,at('fcat',2.65),splash(.7),.25); s('house_mew',at('fcat',3.4),.22,1.08); tw(at('fcat',3.6)); s('house_water',at('ferry',.7),.16); s('show_whoosh',at('ferry',4.8),.2); put(game,at('ferry',7.3),splash(1.4),.4)
    s('house_water',at('fcast',.4),.14); s('show_whoosh',at('fc1',6.4),.14); tw(at('fc1',9.8),.13); eat(at('fmut',.5),.52); tw(at('fmut',2.33),.16); s('house_mew',at('fmut',3.1),.22,1.05); s('house_purr',at('fmut',5),.25)
else:
    s('house_mew',.1,.2,1.05)
    for i,(b,k,_,n) in enumerate(ROWS[1:-1]): s('show_whoosh',b*B-.12,.07,1.2); (i%3==1 and s('house_trill' if i%2 else 'house_mew',b*B+.25,.13,1+.04*(i%4),.3*(-1)**i))
    s('house_mew',at('fin',2.0),.2); tw(at('fin',2.9)); s('house_purr',at('fin',3.8),.25)
g=np.ones(len(mus)); tk=np.arange(int(.3*R))/R
for k in KT: i=int(k*R); n=min(len(tk),len(g)-i); g[i:i+n]=np.minimum(g[i:i+n],1-.55*np.exp(-9*tk[:n]))
mus*=g[:,None]; lm=mus+lead; d=int(B*.75*R); w=lm.copy(); w[d:]+=.18*lm[:-d,::-1]
def finish(x,name,lim):
    x=x[:N]*np.minimum(1,(L-np.arange(N)/R)/.8)[:,None]; x=np.tanh(x/np.quantile(np.abs(x),.9995)*1.05)*lim
    f=wave.open(D+V+name,'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((x*32767).astype('<i2').tobytes()); f.close(); print(V+name,'rms',round(float(np.sqrt((x**2).mean())),3),'peak',round(float(np.abs(x).max()),3))
finish(w+drums+game*1.25,'_mix.wav',.6); finish(game,'_game.wav',.4)
