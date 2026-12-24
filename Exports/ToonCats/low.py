import legs, sys, glob, os, numpy as np
for f in sorted(glob.glob("out/*.glb")):
    G,J,p,A,I=legs.load(f); P=A["POSITION"]; u=legs.weld(P); y0=P[:,1].min(); h=P[:,1].max()-y0; o=[]
    for nm,q in (("F",legs.FRONT),("B",legs.BACK)):
        L,R,_,_=legs.sides(A,J,q); s=np.where((L>R)&(L>.15),1,np.where((R>L)&(R>.15),-1,0)); t=s[I]; br=np.where((t==1).any(1)&(t==-1).any(1))[0]
        par={}
        def fd(a):
            while par.setdefault(a,a)!=a: a=par[a]
            return a
        for k in br: a,b,c=u[I[k]]; par[fd(a)]=fd(b); par[fd(b)]=fd(c)
        C={}
        for k in br: C.setdefault(fd(u[I[k]][0]),[]).append(k)
        for c in C.values():
            y=(P[I[c],1]-y0)/h
            if y.min()<.17: o.append("%s%d[%.2f-%.2f]"%(nm,len(c),y.min(),y.max()))
        m=(L>.02)&(R>.02)&((P[:,1]-y0)/h<.17)
        if m.any(): o.append("%s mixed %d (%.2f-%.2f)"%(nm,m.sum(),((P[m,1]-y0)/h).min(),((P[m,1]-y0)/h).max()))
    if o: print(os.path.basename(f)[:-4]," ".join(o))
