# How long the first fishing island takes, from the first cast to buying Toucan Tropics (owner wish 2026-12-23: about 20 minutes).
# Simulates casting, bites, the timing bar, the shows, selling trips and the 2x luck at night with the numbers of Config.Fishing.  python fishing_time.py
import random,statistics as st
RW=[("C",600,0),("U",250,.35),("R",90,.7),("E",30,1),("L",8,1.3),("M",2,1.6),("X",.5,1.9),("S",.08,2.2),("T",.015,2.5)]
BV=dict(C=10,U=25,R=70,E=200,L=650,M=2500,X=10e3,S=50e3,T=250e3)
MM=dict(C=[(.1,.4),(.2,.6),(.4,1.5),(.3,1.2),(.5,2)],U=[(.2,.7),(1,4),(.5,2.5),(1,5),(.3,1)],R=[(2,9),(.4,1.5),(.6,2),(20,90),(3,15)],E=[(2,8),(1,5),(2,10),(.2,.8)],L=[(50,300),(2,8),(5,25)],M=[(3,12),(4,16)],X=[(.5,2),(60,250)],S=[(5,20)],T=[(8,30)])
STR=dict(C=.5,U=.7,R=1,E=1.4,L=2,M=2.6,X=3,S=3.6,T=4.2); LP=dict(C=.7,U=.8,R=1,E=1.7,L=2.1,M=2.6,X=3.4,S=3,T=4.6)
def fish(l):
    w=[a*l**p for _,a,p in RW]; r=random.choices(RW,w)[0][0]; a,b=random.choice(MM[r]); return r,BV[r]*((a+(b-a)*random.random()**2.2)/((a+b)/2))**1.3
Lk=[1,1.5,2.2,3.2,4.5,6.5,9]; Bt=[(6,10),(5,9),(4.5,8),(4,7),(3.5,6),(3,5.5),(2.5,5)]
def run(cost,vm,goal,over=3.6,fail=.08,trip=22,sell=6,night=1/6):
    t=0;g=0;tier=0;held=0;n=0;marks=[]
    since=0
    while True:
        l=Lk[tier]*(2 if (t%360)>300 else 1); r,v=fish(l); a,b=Bt[tier]
        t+=1.4+random.uniform(a,b)+over
        if random.random()>=fail: held+=int(v*vm[tier]+.5); t+=STR[r]+LP[r]+1.2; n+=1; since+=1
        need=cost[tier+1] if tier<6 else goal
        if held+g>=need:
            t+=trip+sell; g+=held; held=0; g-=need; marks.append((round(t/60,1),n))
            if tier==6: return t/60,n,marks
            tier+=1
# Toucan Tropics: from the first cast there with the Starlight Rod to its last rod (owner wish 2026-12-23: as smooth as the first island)
TW=RW+[("D",.0015,2.8)]; TB=dict(BV,D=1e6); TS=dict(STR,D=4.6); TL=dict(LP,D=5.2)
TM=dict(C=[(.1,.3),(.1,.5),(.1,.4),(.2,.8),(.3,1.2)],U=[(.5,3),(.3,1.2),(.8,3),(.2,.7),(.4,2)],R=[(2,7),(2,12),(4,20),(5,30),(.3,1.2)],E=[(60,200),(.2,.8),(.5,2.5),(1,6)],L=[(30,120),(2,9),(8,35)],M=[(3,14),(20,80)],X=[(4,18),(40,180)],S=[(10,40)],T=[(8,32)],D=[(12,45)])
TLk=[9,10,11,12,13.5,15]; TBt=[(2.5,5),(2.4,4.7),(2.3,4.4),(2.2,4.1),(2.1,3.8),(2,3.5)]; TV=[64,128,256,512,1024,2048]
def tropics(cost,over=3.6,fail=.08,trip=22,sell=6):
    t=random.uniform(0,360); t0=t; g=0; n=0; marks=[]
    for k in range(6):
        while g<cost[k]:
            l=TLk[k]*(2 if (t%360)>300 else 1); r=random.choices(TW,[a*l**p for _,a,p in TW])[0][0]; a,b=random.choice(TM[r])
            t+=1.4+random.uniform(*TBt[k])+over
            if random.random()>=fail: g+=int(TB[r]*((a+(b-a)*random.random()**2.2)/((a+b)/2))**1.3*TV[k]*3+.5); t+=TS[r]+TL[r]+1.2; n+=1
        g-=cost[k]; t+=trip+sell; marks.append((t-t0)/60)
    return marks[-1],n,marks
if __name__=="__main__":
    random.seed(5); COST=[0,100,300,1000,3500,12e3,40e3]; UNLOCK=400e3; VALUE=[1,2,4,8,16,32,64]
    R=sorted(run(COST,VALUE,UNLOCK) for _ in range(3000)); q=lambda p:round(R[int(p*3000)][0],1)
    print("minutes: lucky 10%",q(.1)," middle",q(.5)," unlucky 10%",q(.9)," fish",st.median(x[1] for x in R)); print("minutes until each rod, then the island:",[round(st.median(x[2][k][0] for x in R),1) for k in range(7)])
    TROPICS=[1e6,4e6,13e6,45e6,140e6,400e6]
    R=sorted(tropics(TROPICS) for _ in range(3000)); print("Tropics, all six rods: lucky 10%",q(.1)," middle",q(.5)," unlucky 10%",q(.9)," fish",st.median(x[1] for x in R)); print("minutes until each rod:",[round(st.median(x[2][k] for x in R),1) for k in range(6)])
