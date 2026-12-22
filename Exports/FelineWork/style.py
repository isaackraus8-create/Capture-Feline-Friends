# The look the owner approved on 2026-12-22 (Clover Kitten's sheet, then the Cat Meadow Mother Cat), given to every cat: a big round head with a small soft
# muzzle, a slim neck tucked under it, sculpted locks of fur (anatomy.py ruff/pelt, "plush"), a smooth back and shoulders. Each cat keeps its own species:
# everything here is relative to how far its design in cats.py departs from its age tier. Cats with "tufts" in cats.py are already styled by hand.
#            head  leg  muzzle width jaw  eyeh tilt  neck  neckw hindz stance slope
TIER = dict(KIT=(1.20, .88, .70, .74, .87, 1.08, .20, .92, .72, .85, 1.30, .60), YNG=(1.24, .95, .77, .78, .89, 1.06, .25, 1.00, .73, .72, 1.22, .55), ADT=(1.27, .98, .84, .83, .91, 1.02, .30, 1.06, .74, .62, 1.17, .50),
            MAJ=(1.29, .98, .89, .87, .93, .98, .34, 1.08, .77, .60, 1.15, .48), APX=(1.30, .98, .92, .89, .95, .95, .37, 1.10, .79, .60, 1.13, .45), MOM=(1.32, .99, .88, .87, .93, .99, .35, 1.09, .75, .60, 1.17, .50))
def clamp(x, a, b): return min(max(x, a), b)
def short(s):
    """A short-haired cat (the owner's favourites): sleek coat, no mane, no brush of a tail"""
    return s.get("fluff", .4) <= .55 and not s.get("mane") and not s.get("shag") and s.get("tailend", "taper") not in ("plume", "puff", "tuft")
def apply(s, base, tier):
    """s: the cat's shape, base: its tier's plain shape"""
    if s.get("tufts"): return s
    T = TIER[tier]; o = dict(s); r = lambda k, d=1.0, p=1.0: (s.get(k, d) / base.get(k, d)) ** p; fluff = s.get("fluff", .4); end = s.get("tailend", "taper")
    o.update(head=T[0] * clamp(r("head"), .94, 1.06), leg=s.get("leg", 1) * T[1], muzzle=clamp(T[2] * r("muzzle", 1, .6), .60, 1.08), muzzlew=clamp(T[3] * r("muzzlew", 1, .7), .68, 1.0), jaw=T[4] * clamp(r("jaw"), .94, 1.1), eyeh=T[5] * r("eyeh", 1, .5),
             eyetilt=T[6] + .5 * (s.get("eyetilt", .27) - base.get("eyetilt", .27)), neck=T[7] * r("neck", 1, .7), neckw=T[8] * clamp(r("neckw", 1, .7), .9, 1.12), hindz=T[9], stance=T[10], slope=T[11])
    o.update(headw=1.08 * clamp(s.get("headw", 1), .90, 1.22) ** .6, cheek=.88 * clamp(s.get("cheek", 1), .9, 1.25) ** .5, cheekfur=0, skull=.955, skulld=1.05, brow=1.0, nose=1.10 * r("nose", 1, .6), earz=.85, earlean=.20, earturn=.5, earthick=.76, eye=1.0 * r("eye", 1, .7),
             shoulder=0, girth=s.get("girth", 1) * .97, waist=s.get("waist", 1) * .93, limb=s.get("limb", 1) * .97, fluff=.1 if fluff > .1 else 0, shag=0, soft=1.0, tufts=1.0, plush=.25 if fluff < .05 else .42 if short(s) else clamp(.60 + .62 * fluff, .6, 1.22))
    if o["plush"] >= .5 and s.get("mane", 0) is not None: m = s.get("mane", 0); o["long"] = 1.0 if m >= .8 else clamp(.10 + .22 * (fluff - .4) / .6 + .30 * m, .10, .50)      # how long the coat is: .1-.3 a fluffy cat, .5 a Persian, 1 a lion's mane
    if s.get("lion"): o.update(muzzle=.98, muzzlew=1.12, nose=1.22, jaw=T[4] * 1.06, eye=1.0, headw=1.10, eyetilt=.24, chest=s.get('chest', 1) * 1.06, paw=s.get('paw', 1) * 1.05)      # the owner's lion sheet (Screenshots/lion_target_sheet.webp)
    if end == "plume": o["tailw"] = clamp(s.get("tailw", 1) * .84, .85, 1.45)
    elif end == "taper": o["tailw"] = s.get("tailw", 1) * 1.08
    return o
