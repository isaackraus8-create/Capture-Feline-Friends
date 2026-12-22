# Writes CatRedesign.md (inventory + design of every cat) from cats.py
import re,os,sys
H=os.path.dirname(os.path.abspath(__file__)); src=open(H+'/cats.py',encoding='utf8').read()
W=dict(Common=(.3,1.5),Uncommon=(2,5),Rare=(4,7),Epic=(6,10),Legendary=(9,14),Mythic=(13,18),Cosmic=(17,24),Secret=(20,30),Eternal=(30,45),Divine=(45,70)); order=list(W)
F=dict(CatMeadow=(1,6.126),SunnyDesert=(8,6.5),SnowyPeaks=(40,7),CoralLagoon=(150,7.5),CrystalGarden=(400,8),CatCastle=(1000,8.5))
R=dict(KIT="Kitten",YNG="Young",ADT="Adult",MAJ="Majestic",APX="Apex",MOM="Mother")
RAR=dict(l.split() for l in open(H+'/rarity.txt'))
fmt=lambda x:("%.0f"%x if x<1e4 else "%.0fK"%(x/1e3) if x<1e6 else "%.1fM"%(x/1e6) if x<1e9 else "%.1fB"%(x/1e9))
sp=dict(JellyfishCat="ocelot-build with a jellyfish bell coat",OceanOpalCat="Turkish Angora, opal coat",CosmicCrystalCat="clouded leopard, galaxy coat",EverprismCat="cheetah-lion mix cut from prism crystal",DuchessCat="ragdoll",SnowballCat="Persian cross",CelestiteCat="winged Oriental longhair",MidnightKing="royal maned wildcat",CloverKitten="silver-tabby domestic kitten",OpalCat="Turkish Angora",AbyssShadow="lean deep-sea panther",PearlSpirit="Persian longhair",MermaidAngel="maned mermaid cat",OnyxShadow="black tiger",PrismSpirit="serval",RadiantAngel="crystal-winged lioness",SnowAngel="white longhair",CelestialSovereign="maned star leopard",TimelessEmpress="winged longhair empress",PhantomShadow="longhaired panther",GhostSpirit="pale longhair",HolyAngel="white lion")
def items(block):
    body=re.findall(r'^cat\("(\w+)", (?:S\((\w+)|dict\().*?(?:\n)(.*?)(?=^cat\(|^# ----|\Z)',src,re.S|re.M); return body
lines=src.split('\n'); rows={}; cur=None
for l in lines:
    m=re.match(r'^# -+ (.*)',l)
    if m: cur=m.group(1)
    m=re.match(r'^cat\("(\w+)", (?:S\((\w+))?',l)
    if m:
        c=re.search(r'\),\s*#\s*(.*)$',l); rows[m.group(1)]=(cur,R.get(m.group(2),""),c.group(1) if c else "")
blocks={m.group(1):m.group(0) for m in re.finditer(r'^cat\("(\w+)".*?(?=^cat\(|^# |\Z)',src,re.S|re.M)}
nice=dict(collar="collar",earring="earring",scarf="scarf",crown="crown",cape="cape",wings="wings",halo="halo",tiara="tiara",orbit="orbiting pieces",fins="fins",tailfin="tail fin",anklets="anklets",pearls="pearls",wreath="flower wreath",flowerear="ear flower",browgem="forehead gem",backcrystals="back crystals",shouldercrystals="shoulder crystals",legcrystals="leg crystals",tailcrystal="crystal tail tip",cheekcrystals="cheek crystals",crest="crystal crest",earcrystals="crystal ear tips",icicles="icicles",armor="armour",fangs="sabre teeth",glowdots="glowing spots",smoke="shadow wisps",lantern="anglerfish lantern",tentacles="tail tentacles",strands="kelp-like fronds",studs="gems in the coat",nemes="royal headcloth",usekh="broad collar",stinger="stinger",dangles="gold pendants",tailball="glowing tail tip",tailleaf="leafy tail tip",tuftleaves="leafy ear tufts",bow="bow",shell="shell",starfish="starfish",coralhorns="coral branches",antenna="antennae")
pat=dict(tabby="stripes",spots="spots",rosettes="rosettes",waves="flowing waves",facets="gem facets",veins="glowing veins",points="colour points",layers="stone layers",patches="patches",motif="flank pictures",tears="tear lines",speckle="speckles",mane="mane")
def desc(i):
    b=blocks[i]; p=[v for k,v in pat.items() if '("%s"'%k in b]; a=[v for k,v in nice.items() if re.search(r'\("%s", '%k,b)]; return ", ".join(p) or "plain coat", ", ".join(dict.fromkeys(a)) or "none"
spc=lambda s: re.sub(r'(?<=[a-z])(?=[A-Z])',' ',s)
out=["# Cat redesign: inventory and designs","","84 cats in the collection and 6 Mother Cats. Names, rarities, biomes, weights and Bells are unchanged. Weight and Bells per second are the game's own formulas (lightest – heaviest of the rarity).","","Built by `Exports/FelineWork` (Blender, headless). Every cat has its own body: the *age tier* sets how grown it is, then the species changes legs, head, ears, fur, tail and proportions.",""]
for z,(f,st) in F.items():
    out+=["## "+spc(z),"","| Cat | Rarity | Weight (kg) | Bells/s | Tier | Based on | Markings | Accessories |","|---|---|---|---|---|---|---|---|"]
    ids=[i for i in RAR if RAR[i].split('|')[0]==z]; ids.sort(key=lambda i:(RAR[i].split('|')[2]=='true',order.index(RAR[i].split('|')[1])))
    for i in ids:
        r=RAR[i].split('|')[1]; lo,hi=W[r]; b=f*st**order.index(r); d=desc(i); t=dict(CloverKitten="Kitten",MidnightKing="Apex").get(i,rows[i][1]); s=rows[i][2] or sp[i]
        out.append("| %s%s | %s | %g – %g | %s – %s | %s | %s | %s | %s |"%(spc(i)," (retired)" if RAR[i].split('|')[2]=='true' else "",r,lo,hi,fmt(b),fmt(b*hi/lo),t,s,*d))
    d=desc("Mother_"+z); out+=["","**Mother Cat:** %s; %s; wears %s."%(rows["Mother_"+z][2],*d),""]
out+=["Retired cats no longer drop and are hidden from the Index, but players may still own them, so they are redesigned too.",""]
open(H+'/../../CatRedesign.md','w',encoding='utf8').write("\n".join(out)); print("DOC",len(out))
