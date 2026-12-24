# The second Secret cat of the Glowshroom Cavern (owner request 2026-12-24): Glowworm Grotto Cat. Same form as tokyo.py; accessories in acc8.py.
import cats, faces
from cats import cat as cat_, S, APX
F = faces.F; NAMES = {"GlowwormGrotto": "Glowworm Grotto Cat"}
cat_("GlowwormGrotto", S(APX, girth=.98, leg=1.06, chest=1.12, limb=1.04, paw=1.14, headw=1.08, cheek=1.1, ear=1.0, earround=.1, tail="up", taill=1.40, tailw=1.05, fluff=.45), "6a4a9c",
    [("back", "44307a", {}), ("belly", "8866ba", {}), ("bib", "cdb6ee", {}), ("spots", "b8ff3a", dict(n=54, r=.17)), ("muzzle", "cdb6ee", {}), ("socks", "2e2258", dict(y=1.6)), ("rings", "2e2258", dict(n=5, w=.30)), ("tailtip", "b8ff3a", dict(at=.86)), ("brow", "b8ff3a", dict(kind="drop", size=.48)), ("earback", "44307a", dict(frm=.3))],
    [("grottohorns", {}), ("grottoback", {}), ("tailball", dict(col="d4ff7a", r=.62)), ("fangs", dict(L=1.0))],
    eye=("b4f52a", "fbffd8"), pupil=.15, nose="2e2258", inner="b48ae0", innerfur="cdb6ee", whisker="f0e4ff")
faces.FACE["GlowwormGrotto"] = F("wedge", eyetilt=.36, eye=1.06, smile=.35)
IDS = list(NAMES)
