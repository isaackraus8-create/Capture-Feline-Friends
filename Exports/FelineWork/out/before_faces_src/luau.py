# prints the Luau table for ServerStorage.FelineData: id -> asset, contacts, tailtip, mouth, hs, pose
import json,sys,os
H=os.path.dirname(os.path.abspath(__file__)); w=set(sys.argv[sys.argv.index("--")+1:])
for l in open(H+"/assets.txt"):
    i,a=l.split()
    if w and i not in w: continue
    j=json.load(open(H+"/out/"+i+".json")); print('D %s={asset=%s,contacts="%s",tailtip=%s,mouth={%s},hs=%s,pose="%s"},'%(i,a,j["contacts"],j["tailtip"],",".join(map(str,j["mouth"])),round(j["hs"],2),j["pose"]))
