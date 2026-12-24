import sys,os
sys.argv=['x','--']; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,os.path.join(HERE,'..','FelineWork')]
import re
src=open(os.path.join(HERE,'toon.py'),encoding='utf8').read()
import toon
from collections import defaultdict
d=defaultdict(list)
for c in open(os.path.join(HERE,'ids.txt')).read().split():
    r=toon.cats.CATS[c]["shape"]; a=toon.design(c); d[a["hair"]].append("%s(f%.2f s%.2f %s m%.1f)"%(c,r.get("fluff",.4),r.get("shag",0),a["tailend"],a["mane"]))
for k in sorted(d): print("HAIR",k,len(d[k]),"; ".join(d[k]))
