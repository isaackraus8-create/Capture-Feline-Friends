# The cat of the Sleepy Box (owner request 2026-12-29): only from that box. Same form as xmas.py; accessories in acc10.py.
import cats, faces
from cats import cat as cat_, S, KIT
F = faces.F; NAMES = {"SleepyheadKitten": "Sleepyhead Kitten"}
cat_("SleepyheadKitten", S(KIT, girth=1.06, headw=1.08, cheek=1.16, ear=.92, earround=.35, tail="up", taill=1.25, tailw=1.0, fluff=.4), "b9c4fb",
    [("back", "93a4f0", {}), ("belly", "fff8ee", {}), ("muzzle", "fff8ee", {}), ("cheekspot", "ff9cc0", {}), ("socks", "fff8ee", dict(y=1.1)), ("earback", "8496ea", dict(frm=.3)), ("tailtip", "fff8ee", dict(at=.80))],
    [("cape", dict(col="4c6be6", trim="fff3dc", us=(-.02, 1.0), drop=1.2, stars="ffd04a")), ("nightcap", dict(z=.95)), ("pillow", dict(u=.74, z=1.12)), ("moontail", dict(z=.95)), ("dreams", {})],
    eye=("4a5fd8", "bfe0ff"), pupil=.70, nose="ff8fb4", inner="ffb4d0", innerfur="fff4f8", lash=1.1, drowsy=True)
faces.FACE["SleepyheadKitten"] = F("round", eye=1.05, eyeh=.92, eyetilt=-.02, smile=.7, muzzle=.75, eround=.8)
IDS = list(NAMES)
