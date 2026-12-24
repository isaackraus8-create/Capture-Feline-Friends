import sys,os
sys.argv=['x','--']; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,os.path.join(HERE,'..','FelineWork')]
import toon, numpy as np
for c in ("WildflowerCat","RoyalPersian","MossKitten"):
    k=toon.Toon(toon.design(c)); g=k.a; f=k.fur, k.maneshape
    print("P",c,"c",g["girth"]*g["chest"],"h",g["girth"]*g["hips"],"hy",k.hy,"zf",k.zf,"zb",k.zb,"NB",k.NB,"NT",k.NT,"hs",k.hs,"H",k.H,"fx",k.fx)
    k.fur=lambda:[]; k.maneshape=lambda:[]
    v,q=k.body_sculpt().mesh(); v=np.array(v)
    for z in np.linspace(k.zf-1,k.zb+1,7):
        s=v[np.abs(v[:,2]-z)<.12]; m=s[np.abs(s[:,0])<.25]; print("P z%.1f"%z,"mid y %.2f..%.2f"%(m[:,1].min(),m[:,1].max()),"width %.2f"%(np.abs(s[s[:,1]>k.hy-.5][:,0]).max()))
