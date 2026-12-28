import json,sys
old={}
for f in "bc": old.update(json.load(open(f"out/home_{f}.json")))
new=json.load(open("out/home_d.json"))
def bb(m):
    lo=[1e9]*3;hi=[-1e9]*3
    for l in m.values():
        for i in range(3): lo[i]=min(lo[i],l["mid"][i]-l["size"][i]/2);hi[i]=max(hi[i],l["mid"][i]+l["size"][i]/2)
    return lo,hi
for n in new:
    if n in old:
        a,b=bb(old[n]),bb(new[n]);d=[round((b[1][i]-b[0][i])-(a[1][i]-a[0][i]),2) for i in range(3)]
        c=[round((b[1][i]+b[0][i])/2-(a[1][i]+a[0][i])/2,2) for i in (0,2)]
        print(n,d,c,"<<<" if d[0]>.01 or d[2]>.01 else "")
