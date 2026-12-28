# The six cats of the limited Santa Crate (owner request 2026-12-25), one a rarity from Legendary on, each more splendid than the last.
# Same form as tokyo.py; accessories in acc9.py. They hatch only from the crate (Config.ExclusiveCats), so they have no gem coats.
import cats, faces
from cats import cat as cat_, S, ADT, MAJ, APX
F = faces.F; NAMES = {}; GOLD = "f2c14e"
def new(id, name, shape, face, base, coat, acc, **kw): NAMES[id] = name; cat_(id, shape, base, coat, acc, **kw); faces.FACE[id] = face
M = lambda c, **k: ("muzzle", c, k); B = lambda c, **k: ("belly", c, k); BK = lambda c, **k: ("back", c, k); SO = lambda c, y=1.7: ("socks", c, dict(y=y)); TT = lambda c, at=.82: ("tailtip", c, dict(at=at))
new("GingerbreadCat", "Gingerbread Cat", S(ADT, girth=1.08, leg=.88, headw=1.12, cheek=1.18, ear=.88, earround=.5, tail="curl", taill=1.05, tailw=1.05, fluff=.2), F("round", smile=.85, eyetilt=.0, muzzle=.8), "c47a3a",
    [BK("a9622a"), M("e8b274"), ("icing", "fffaf0", {}), ("cheekspot", "ff9a8a", {}), TT("fffaf0", .88)],
    [("gumdrops", {}), ("gingerman", {}), ("bigbow", dict(col="d8303c", z=1.05))], eye=("5a3018", "d89a5a"), pupil=.56, nose="7a3a24", inner="e8a070", innerfur="f4d0a0")
new("PeppermintCat", "Peppermint Twist Cat", S(MAJ, girth=1.0, leg=1.0, headw=1.10, cheek=1.12, ear=.96, earround=.2, tail="up", taill=1.25, tailw=.85, fluff=.15), F("pixie", smile=.8, eyetilt=.10, eye=1.08), "fffafa",
    [("candy", "e8303e", dict(n=1.0, w=.46)), M("ffffff"), SO("3fae5a", 1.1), ("cheekspot", "ff9ab0", {})],
    [("canehorns", {}), ("pepperruff", {}), ("lollitail", {})], eye=("2fa058", "c8ffc0"), pupil=.44, nose="ff6a7a", inner="ff9aaa", innerfur="ffffff", lash=1.2)
new("EvergreenCat", "Christmas Tree Cat", S(MAJ, girth=1.04, leg=1.02, chest=1.06, headw=1.08, cheek=1.12, ear=.92, earround=.1, tail="up", taill=1.25, tailw=1.0, fluff=.4), F("coon", smile=.6, eyetilt=.14, eye=1.06), "4f9a5c",
    [BK("2f7a48"), B("dff4dc"), M("eefaea"), ("facelines", "1f5a38", {}), ("rings", "2f7a48", dict(n=6, w=.34)), SO("ffffff", 1.6), ("cheekspot", "ffffff", {}), ("eartip", "ffffff", {})],
    [("firboughs", {}), ("treehat", {}), ("lighttail", {}), ("ornorbit", dict(n=5, z=.58))], eye=("e8a21c", "fff0a0"), pupil=.36, nose="c8444a", inner="a8d89a", innerfur="f0ffe8")
new("MidnightReindeer", "Midnight Reindeer Cat", S(APX, girth=.98, leg=1.14, chest=1.12, neck=1.06, headw=1.02, ear=1.02, earround=.1, tail="up", taill=1.15, tailw=1.15, tailend="plume", fluff=.55), F("wedge", eyetilt=.34, eye=1.06, smile=.4), "2c3a78",
    [BK("1a2454"), ("speckle", "e8f0ff", dict(f=2.6, at=.75)), B("c8d4f4"), ("bib", "eef4ff", {}), M("eef4ff"), SO("f2c14e", 1.05), ("earback", "1a2454", dict(frm=.3)), ("brow", "ffe48a", dict(kind="star", size=.52)), TT("eef4ff", .70)],
    [("lightantlers", {}), ("sleighharness", {}), ("rednose", {}), ("ornorbit", dict(cols=("bfe8ff", "ffffff"), n=6, z=.55, r=6.6, kind="flake")), ("anklets", dict(col=GOLD, h=.34)), ("fangs", dict(L=.9))], eye=("ffc83a", "fff8c8"), pupil=.14, nose="e02a3a", inner="8a9ad8", innerfur="dfe8ff", whisker="eef4ff")
new("EternalSantaClaws", "Eternal Santa Claws", S(APX, girth=1.10, leg=1.0, chest=1.18, limb=1.08, paw=1.16, headw=1.08, cheek=1.12, ear=.90, earround=.1, tail="curl", taill=1.45, tailw=1.2, tailend="plume", fluff=.6), F("regal", eyetilt=.30, eye=1.04, smile=.5) if "regal" in faces.T else F("coon", eyetilt=.30, eye=1.04, smile=.5), "f6f8ff",
    [("suit", "d8202e", {}), M("ffffff"), ("facelines", "c8d6f0", {}), ("rings", "d8202e", dict(n=6, w=.42)), SO("2a2028", 1.75), TT("ffffff", .82), ("cheekspot", "ffb0a8", {})],
    [("santacoat", {}), ("santahat", {}), ("beard", {}), ("giftsack", {}), ("ornorbit", dict(cols=("e8303c", "3fae5a", "4f8aff", "b06aff"), n=4, z=.62, r=7.2, kind=("gift", "star")))], eye=("2f9ae8", "e0fbff"), pupil=.15, nose="d86a70", inner="ffb0a8", innerfur="ffffff", whisker="ffffff")
new("DivineNorthStar", "Divine North Star", S(APX, girth=.94, leg=1.16, chest=1.12, waist=.86, neck=1.08, headw=1.0, ear=1.24, earround=0, tail="curl", taill=1.6, tailw=1.15, tailend="plume", fluff=.6), F("wedge", muzzle=1.0, eyetilt=.40, eye=1.10, smile=.45), "fbfdff",
    [BK("cfe8ff"), M("ffffff"), B("ffffff"), ("motif", "ffd24a", dict(kind="star", at=((.60, .62, .9), (.84, .56, .7)), size=.9)), ("brow", "ffc83a", dict(kind="star", size=.62)), ("tears", "8fd4ff", {}), SO("ffd86a", 1.15), TT("8fd8ff", .62), ("earback", "9ad8ff", dict(frm=.45))],
    [("starhalo", {}), ("icewings", {}), ("crystalmane", {}), ("comettail", {}), ("tiara", dict(col=GOLD, gem="6fd8ff", z=1.3)), ("anklets", dict(col=GOLD, gem="6fd8ff", h=.42)), ("ornorbit", dict(cols=("a8ecff", "ffe06a"), n=6, z=.58, r=7.4, kind=("flake", "star")))], eye=("2f8aff", "d8fbff"), pupil=.12, nose="ff9ab0", inner="ffc0d0", innerfur="ffffff", whisker="ffffff", lash=1.4)
IDS = list(NAMES)
