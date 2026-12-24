# The cat of the seven-day gift (owner request 2026-12-23): Merry-Go-Meow, a porcelain carousel cat. Same form as tokyo.py; accessories in acc7.py.
import cats, faces
from cats import cat as cat_, S, MAJ
F = faces.F; NAMES = {"CarouselCat": "Merry-Go-Meow"}; PASTEL = ["ff9cc4", "ffc9a0", "fff0a8", "b0f0c0", "a0dcff", "c8b0ff"]
cat_("CarouselCat", S(MAJ, girth=1.0, leg=1.06, length=1.04, chest=1.06, headw=1.08, cheek=1.12, ear=1.0, earround=.15, tail="curl", taill=1.30, tailw=1.35, tailend="plume", fluff=.5), "fffaf4",
    [("back", "e6d8ff", {}), ("belly", "ffffff", {}), ("muzzle", "ffffff", {}), ("cheekspot", "ff9cc4", {}), ("earback", "d8c4ff", dict(frm=.3)), ("tail", PASTEL, dict(axis=(0, .13, .12))), ("socks", "f7cf6a", dict(y=1.35)),
     ("motif", "ff9cc4", dict(kind="star", at=((.86, .55),), size=1.0))],
    [("cape", dict(col="7a6cf0", trim="f2c14e", us=(-.02, 1.0), drop=1.15, stars="fff0a8")), ("frill", dict(cols=("ff9cc4", "fff4e6", "b79bff"), n=15, L=1.35)), ("bellcollar", dict(col="ff5f9e", z=1.0)), ("ponyplume", {}), ("carousel", {})],
    eye=("6a4af0", "ffb0e0"), pupil=.46, nose="ff8aa8", inner="ffb0cc", innerfur="ffffff", lash=1.4)
faces.FACE["CarouselCat"] = F("pixie", eye=1.22, eyeh=1.12, eyetilt=.10, smile=.7, muzzle=.72, eround=.8)
IDS = list(NAMES)
