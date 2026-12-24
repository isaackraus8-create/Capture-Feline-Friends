# Fewer lions (owner request 2026-12-23): these cats of the zone expansion had a lion's mane or ruff without being lions. Each gets another
# real breed's build, ears, tail and face, and keeps its colours and its story. Imported after newcats.py by toon.py.
import cats, faces
from cats import S, APX, MAJ, MOM
F = faces.F
def re(id, shape, face, coat=None, acc=None, drop=("mane",), dropacc=("ruff",), **kw):
    """the same cat on another body: `drop` and `dropacc` take away coat layers and accessories, `coat` and `acc` add new ones"""
    c = cats.CATS[id]; base = shape.pop("_base"); tier = next(n for n in ("MAJ", "APX", "MOM") if getattr(cats, n) is base)
    c.update(tier=tier, shape=shape, coat=[l for l in c["coat"] if l[0] not in drop] + list(coat or []), acc=[a for a in c["acc"] if a[0] not in dropacc] + list(acc or []), **kw); faces.FACE[id] = face

# ---- Jungle: a forest cat instead of a leafy lion
re("VerdantSpirit", S(APX, fluff=1.0, shag=.6, ear=1.25, tuft=1.8, tail="curl", taill=1.35, tailw=1.6, tailend="plume"), F("coon"))
# ---- Cavern
re("HollowGuardian", S(APX, leg=.84, girth=1.34, chest=1.26, limb=1.34, paw=1.36, headw=1.24, ear=.74, earround=.85, neckw=1.25, fluff=.5, tail="bob", taill=1.0, tailw=1.3, tailend="club"), F("pallas", eyetilt=.4, lid=.1, jaw=1.4))   # a manul of stone
re("CrystalSovereign", S(APX, leg=1.36, girth=.80, limb=.84, neck=1.22, ear=1.42, earround=0, headw=.92, tail="up", taill=1.55, tailw=.72, fluff=.2), F("wedge", muzzle=1.15),   # Siamese
   coat=[("points", "7a4ad8", dict(op=.85))], acc=[("shouldercrystals", dict(col="8a4af0", col2="ffffff", z=1.5)), ("tiara", dict(col="dfe0ff", gem="c89aff", z=1.5))], dropacc=("ruff", "crest"))
re("DivineCore", S(APX, leg=1.36, girth=.84, limb=.88, neck=1.18, ear=1.55, earround=.6, tail="up", taill=1.1, tailw=.8, fluff=.25), F("cheetah", eye=1.05),   # serval
   coat=[("spots", "ffb81c", dict(n=120, r=.30)), ("rings", "ffb81c", dict(n=6, w=.34))], drop=("mane", "motif", "socks"))
# ---- Volcanic
re("ForgottenVolcano", S(APX, leg=1.0, girth=1.22, chest=1.42, shoulder=1.1, limb=1.36, paw=1.38, headw=1.14, ear=.82, earround=.3, neckw=1.3, fluff=.4, tail="bob", taill=.95, tailw=1.0), F("tiger", eyetilt=.44, lid=.12, jaw=1.5, fl="none"),   # sabre-tooth
   acc=[("fangs", dict(L=2.3)), ("smoke", dict(col="6a5668", n=5, z=1.0))], dropacc=("ruff", "fangs", "tailruff"))
re("HellfireMonarch", S(APX, leg=1.28, girth=.92, chest=1.16, limb=1.02, ear=1.45, earround=0, tuft=2.4, tail="curl", taill=1.25, tailw=.8, fluff=.3), F("lynx", eyetilt=.46, cheekfur=.4, muzzle=1.05, fl="bars"),   # caracal
   acc=[("shoulders", dict(kind="flame", col="ff4a14", col2="ffd24a", n=4, L=2.0, W=.42, glow=2)), ("spinerow", dict(kind="flame", col="ff4a14", col2="ffd24a", n=7, L=1.5, W=.38, glow=3)), ("horns", dict(col="3a0c18", col2="ff7a2a", z=1.05))], dropacc=("ruff", "crown"))
re("DivineSunfire", S(APX, leg=1.22, girth=.88, limb=.9, neck=1.1, ear=1.42, earround=.1, tuft=.6, fluff=.6, tail="curl", taill=1.45, tailw=1.5, tailend="plume"), F("regal", eye=1.12),   # Somali
   acc=[("rayhalo", dict(col="ffb01c", col2="fff8c8", n=14))], dropacc=("ruff",))
# ---- Sky
re("GalaxyCloudCat", S(MAJ, fluff=1.0, shag=.6, ear=.86, girth=1.10, headw=1.16, cheek=1.25, leg=.82, tail="up", taill=1.0, tailw=1.9, tailend="plume"), F("persian", smile=.3),   # Persian
   coat=[("patches", ["5a3ac0", "3f6ae0", "a05ae8", "4a3ab0"], dict(f=.34, at=.56, axis=(.08, .16, .12))), ("speckle", "ffffff", dict(f=2.8, at=.80))], acc=[("collar", dict(col="5a3ac0", h=.32, pend="star", pcol="fff0b0", psize=1.3))], drop=("mane", "speckle"))
re("CelestialMonarch", S(MAJ, girth=1.04, leg=1.0, fluff=.7, ear=1.0, headw=1.08, cheek=1.1, tail="up", taill=1.25, tailw=1.5, tailend="plume"), F("round", muzzle=.85, eyetilt=.16),   # ragdoll
   coat=[("points", "26306e", dict(op=.85)), ("muzzle", "f8fdff", dict(blaze=1.0)), ("socks", "eef8ff", dict(y=1.6))], acc=[("cape", dict(col="26306e", trim="dfe6f8", clasp="7fb0ff", stars="fff0b0"))], drop=("mane", "muzzle", "socks", "tailtip"))
re("HeavensGuardian", S(APX, leg=1.0, girth=1.10, chest=1.22, limb=1.22, paw=1.40, headw=1.10, ear=.78, earround=.9, fluff=.7, tail="curl", taill=1.65, tailw=1.7), F("bengal", eyetilt=.36, jaw=1.1),   # snow leopard
   coat=[("rosettes", "f0b830", dict(n=62, r=.66, ring=.18)), ("rings", "f0b830", dict(n=8, w=.34))], drop=("mane", "motif", "glyph"), dropacc=("ruff", "tailruff"))
re("EternalSunSovereign", S(APX, leg=1.40, girth=.82, chest=1.22, waist=.76, limb=.86, headw=.94, ear=.78, earround=.9, tail="low", taill=1.5, tailw=.85, fluff=.25), F("cheetah", eyetilt=.34),   # cheetah
   coat=[("spots", "a8480f", dict(n=150, r=.26)), ("tears", "a8480f", {}), ("rings", "a8480f", dict(n=6, w=.34))], acc=[("rayhalo", dict(col="ffd24a", col2="fffbe0", n=16))], drop=("mane", "motif", "glyph"))
re("EternalCloudCreator", S(APX, girth=1.24, leg=.90, chest=1.14, limb=1.14, paw=1.24, fluff=1.0, shag=.7, ear=.68, earround=.7, headw=1.22, cheek=1.25, tail="curl", taill=1.3, tailw=2.0, tailend="puff"), F("fold", eyetilt=.14, smile=.3))   # longhaired fold
re("DivineSeraphim", S(APX, leg=1.30, girth=.80, limb=.84, neck=1.22, ear=1.32, earround=0, headw=.93, fluff=.6, tail="up", taill=1.5, tailw=1.9, tailend="plume"), F("regal", eye=1.14, eyetilt=.36),   # Turkish Angora
   dropacc=("ruff", "tailruff"))
# ---- Galaxy
re("SupernovaSovereign", S(MAJ, leg=1.30, girth=.86, limb=.9, neck=1.14, ear=1.48, earround=.5, tail="up", taill=1.1, tailw=.85, fluff=.3), F("pixie", muzzle=.9, eyetilt=.32),   # savannah cat
   coat=[("spots", ["ff9a3a", "ffd86a", "ff6ab0"], dict(n=110, r=.30, axis=(0, .15, .15)))], acc=[("shoulders", dict(kind="ray", col="ff6ab0", col2="ffe8a0", n=4, L=1.7, W=.36, glow=2)), ("spinerow", dict(kind="ray", col="ffb03a", col2="ffffff", n=5, L=1.0, W=.32, glow=2))], drop=("mane", "motif"), dropacc=("ruff", "maneorbs"))
re("ForgottenUniverse", S(APX, leg=1.30, girth=.80, limb=.82, neck=1.2, ear=1.70, earround=0, headw=.92, fluff=0, tail="curl", taill=1.5, tailw=.5), F("wedge", eyetilt=.52, eye=1.1))   # sphynx
re("VoidEmperor", S(APX, girth=1.12, chest=1.24, limb=1.16, paw=1.24, ear=1.36, earround=0, tuft=2.4, fluff=1.0, shag=.6, tail="low", taill=1.4, tailw=1.9, tailend="plume"), F("coon", eyetilt=.46, lid=.1),   # black smoke Maine Coon
   acc=[("horns", dict(col="1c1030", col2="b45aff", z=1.0)), ("spinerow", dict(kind="flame", col="4a2590", col2="b87aff", n=6, L=1.3, W=.36, glow=2))], dropacc=("ruff", "crown"))
re("EternalBigBang", S(APX, girth=1.02, leg=1.16, limb=1.0, ear=1.2, earround=.2, headw=1.06, cheek=1.15, fluff=.6, tail="bob", taill=1.15, tailw=1.7, tailend="pom"), F("round", eyetilt=.24, muzzle=.9),   # Japanese bobtail, a calico of colours
   coat=[("patches", ["ff5ab8", "4f8aff", "9a4af0", "ffc03a"], dict(f=.34, at=.55, axis=(.10, .17, .12))), ("speckle", "ffffff", dict(f=2.4, at=.80))], acc=[("rayhalo", dict(col="ff7ac8", col2="fff4c0", n=18)), ("shoulders", dict(kind="star", col="ffd86a", col2="ffffff", n=3, L=1.0, W=.40, glow=2))], drop=("mane", "speckle", "motif"), dropacc=("ruff", "tailruff", "maneorbs"))
re("EternalCelestialCreator", S(APX, leg=1.02, girth=1.04, chest=1.18, limb=1.16, paw=1.22, headw=1.06, ear=.80, earround=.9, tail="curl", taill=1.7, tailw=1.35, fluff=.5), F("bengal", eyetilt=.40),   # clouded leopard
   coat=[("rosettes", "3a2f8c", dict(n=40, r=.95, ring=.20)), ("rosfill", "8a7af0", dict(op=.7)), ("rings", "3a2f8c", dict(n=7, w=.34))], drop=("mane", "constel"))
re("DivineUniverse", S(APX, leg=1.22, girth=1.06, chest=1.22, limb=1.2, paw=1.4, headw=1.06, ear=1.40, earround=0, tuft=2.8, cheekfur=1.5, fluff=.7, tail="curl", taill=1.25, tailw=1.3, tailend="plume"), F("lynx", eye=1.06),   # a lynx full of galaxies
   acc=[("spinerow", dict(kind="ray", col="ff5ac0", col2="fff0b8", n=6, L=1.3, W=.36, glow=3))])

# ---- the Mother Cats: five different kinds of cat
re("Mother_Jungle", S(MOM, ear=.84, earround=.9, girth=1.08, chest=1.14, limb=1.12, paw=1.2, tail="curl", taill=1.4, tailw=1.0, fluff=.4), F("bengal", eye=1.02, jaw=1.15, muzzle=1.1),   # jaguar
   coat=[("rosettes", "2f6a34", dict(n=64, r=.72, ring=.20)), ("rosfill", "8fc45a", dict(op=.85)), ("rings", "2f6a34", dict(n=6, w=.38))], drop=("mane", "motif", "glyph"), acc=[("flowerear", dict(r=.8, col="ff8fc0", center="ffd24a"))], dropacc=("ruff", "browgem"))
re("Mother_Cavern", S(MOM, ear=1.32, earround=0, tuft=2.6, girth=1.0, leg=1.14, paw=1.3, cheekfur=1.5, fluff=.7, tail="bob", taill=1.2, tailw=1.2, tailend="club"), F("lynx", eye=1.05),   # lynx
   coat=[("facets", "ffffff", dict(op=.35, n=280)), ("spots", "9a8ac8", dict(n=80, r=.24))], drop=("mane", "motif", "socks"), acc=[("cheekcrystals", dict(col="8a4af0", col2="f4e0ff", z=1.2)), ("backcrystals", dict(col="8a4af0", col2="f4e0ff", us=(.25, .95), n=4, z=1.0))])
re("Mother_Volcanic", S(MOM, ear=.80, earround=.75, girth=1.14, chest=1.22, limb=1.18, paw=1.24, headw=1.10, tail="curl", taill=1.2, tailw=1.0, fluff=.45), F("tiger", eye=1.0, eyetilt=.34),   # tiger
   coat=[("tabby", "ff7a1c", dict(n=7, w=.34)), ("facelines", "ff7a1c", dict(w=1.4)), ("rings", "ffa02a", dict(n=6, w=.36))], drop=("mane", "glyph", "veins", "tail"), acc=[("spinerow", dict(kind="flame", col="ff5a1a", col2="ffd04a", n=6, L=1.1, W=.34, glow=2))])
re("Mother_Sky", S(MOM, ear=.94, earround=.4, girth=1.12, leg=.94, headw=1.14, cheek=1.2, fluff=1.0, shag=.7, tail="up", taill=1.2, tailw=2.0, tailend="plume"), F("persian", muzzle=.68, eye=1.1, smile=.4),   # Persian
   coat=[("socks", "d4dcf8", dict(y=1.7))], drop=("mane", "glyph"), acc=[("tailruff", dict(kind="cloud", col="ffffff", col2="d4c6f8", n=3, L=.8, W=.62, frm=.55))])
re("Mother_Galaxy", S(MOM, ear=1.42, earround=0, girth=.86, leg=1.26, limb=.92, neck=1.2, headw=.94, tail="up", taill=1.5, tailw=.75, fluff=.25), F("wedge", eye=1.12, eyetilt=.42, muzzle=1.1),   # Oriental shorthair
   drop=("mane",), acc=[("usekh", dict(cols=("5a34c0", "f2d078", "ff7ac8", "f2d078"), gem="fff4d0"))], dropacc=("ruff", "orbit"))
IDS = "VerdantSpirit HollowGuardian CrystalSovereign DivineCore ForgottenVolcano HellfireMonarch DivineSunfire GalaxyCloudCat CelestialMonarch HeavensGuardian EternalSunSovereign EternalCloudCreator DivineSeraphim SupernovaSovereign ForgottenUniverse VoidEmperor EternalBigBang EternalCelestialCreator DivineUniverse Mother_Jungle Mother_Cavern Mother_Volcanic Mother_Sky Mother_Galaxy".split()
# ---- seven cats that were called lions (names changed too, owner's OK 2026-12-23); one lion stays in each zone
NAMES = dict(WorldtreeLion="Eternal Worldtree Margay", AbyssalNebulaLion="Abyssal Nebula Rex", CinderLion="Cinder Shorthair", VolcanicManeBeast="Volcanic Bobcat", PhoenixLion="Eternal Phoenix Cat", StormcloudLion="Stormcloud Manul", CometLion="Comet Cheetah")
re("WorldtreeLion", S(APX, leg=1.06, girth=.92, chest=1.1, limb=1.02, paw=1.3, headw=1.0, ear=.98, earround=.8, tail="curl", taill=1.65, tailw=1.15, fluff=.5), F("bengal", eye=1.18, eround=.7, eyetilt=.3),   # margay, with little branches for antlers
   coat=[("rosettes", "4a2f1a", dict(n=54, r=.74, ring=.20)), ("rosfill", "8fe06a", dict(op=.55)), ("rings", "4a2f1a", dict(n=7, w=.36))], acc=[("ruff", dict(kind="branch", col="6f4a2a", col2=("7fdc5a", "a8f070"), n=4, L=2.2, W=.40, neck=False, m=4)), ("vine", dict(col="6f4a2a", leaf="7fdc5a", flowers=("fff0f8", "ffc0dc"), n=8))], drop=("mane", "layers", "glyph"))
re("AbyssalNebulaLion", S(MAJ, leg=1.32, girth=.82, limb=.84, neck=1.14, ear=1.55, earround=.3, headw=.92, tail="curl", taill=1.5, tailw=.7, fluff=.2), F("pixie", eyetilt=.36),   # Cornish Rex
   coat=[("waves", ["3f8af0", "a05af0", "ff8ae0"], dict(n=7, w=.20, amp=1.1, axis=(0, .15, .15))), ("speckle", "ffffff", dict(f=2.4, at=.80))], acc=[("collar", dict(col="7a4ae0", h=.32, pend="star", pcol="a8e8ff", psize=1.4)), ("tailball", dict(col="8fc8ff", r=.42))], drop=("mane", "speckle"), dropacc=("ruff", "tailruff"))
re("CinderLion", S(MAJ, leg=.86, girth=1.12, limb=1.04, headw=1.16, cheek=1.25, ear=.80, earround=.5, tail="up", taill=.85, tailw=1.15, fluff=.45), F("round", eyetilt=.14),   # British shorthair
   coat=[("socks", "ff8a2a", dict(y=1.0)), ("speckle", "ffb03a", dict(f=2.6, at=.86))], acc=[("collar", dict(col="3a2a2a", h=.34, pend="drop", pcol="ff8a2a", psize=1.3))], drop=("mane",))
re("VolcanicManeBeast", S(MAJ, leg=1.10, girth=1.06, chest=1.16, limb=1.14, paw=1.3, ear=1.16, earround=.1, tuft=1.5, cheekfur=1.5, tail="bob", taill=1.05, tailw=1.0, tailend="club", fluff=.6), F("lynx", eyetilt=.34, jaw=1.2),   # bobcat
   coat=[("spots", "2a1614", dict(n=80, r=.30)), ("facelines", "ff8a2a", dict(w=1.2))], acc=[("spinerow", dict(kind="flame", col="ff5a1a", col2="ffd24a", n=7, L=1.5, W=.42, glow=3)), ("anklets", dict(col="ff7a1c", mat="Glow", h=.22))], drop=("mane",))
re("PhoenixLion", S(APX, leg=1.26, girth=.86, limb=.88, neck=1.2, ear=1.28, earround=0, headw=.94, fluff=.6, tail="curl", taill=1.55, tailw=1.5, tailend="plume"), F("regal", eyetilt=.42, muzzle=1.05),   # a slender longhair, all feathers
   acc=[("earfeathers", dict(col="ff7a1c", col2="ffe06a"))], drop=("mane",))
re("StormcloudLion", S(MAJ, leg=.72, girth=1.22, limb=1.1, paw=1.16, headw=1.26, ear=.66, earround=.8, cheekfur=1.5, fluff=1.0, shag=.6, tail="curl", taill=1.0, tailw=1.7, tailend="club"), F("pallas", eyetilt=.14, lid=.08),   # manul
   coat=[("tabby", "5a6a90", dict(n=5, w=.28)), ("rings", "5a6a90", dict(n=5, w=.36))], drop=("mane", "motif"))
re("CometLion", S(MAJ, leg=1.36, girth=.82, chest=1.18, waist=.78, limb=.86, headw=.92, ear=.80, earround=.9, tail="up", taill=1.6, tailw=.95, fluff=.3), F("cheetah"),   # cheetah
   coat=[("spots", "5f8ac8", dict(n=130, r=.27)), ("tears", "4a6aa8", {})], drop=("mane",))
IDS += list(NAMES)
