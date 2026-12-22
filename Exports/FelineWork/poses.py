# The resting poses the game plays (Config.CatMotion.Long), bone -> (pitch, yaw, roll) in radians; "*" = both sides, the right one mirrored.
# The cat faces -Z, + yaw = to its left, + pitch = nose up / leg forward. Used by posesim.py (pictures) and pose.py (ground heights).
import math, numpy as np
def R(p, y=0, r=0):
    cp, sp, cy, sy, cr, sr = math.cos(p), math.sin(p), math.cos(y), math.sin(y), math.cos(r), math.sin(r)
    return np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]])
def euler(M): return (math.asin(max(-1, min(1, -M[1, 2]))), math.atan2(M[0, 2], M[2, 2]), math.atan2(M[1, 0], M[1, 1]))      # YXZ
def lie(rl): return {"Root": (rl, 0, 0), "UpperArm*": (-1.19 - rl, 0, 0), "Forearm*": (2.82, 0, 0), "PawF*": (-1.63, 0, 0), "Thigh*": (1.15 - rl, 0, 0), "Shin*": (-1.92, 0, 0), "Hock*": (2.425, 0, 0), "PawB*": (-1.655, 0, 0)}
SLEEP = {
    # curled up in a ball: the back a round arc, nose to the haunch, the tail wrapped round to the face
    "Curl": dict(over={"Root": (0, -1.05, 0), "Spine": (0, .62, 0), "Chest": (0, .72, 0), "Neck": (0, .62, 0), "Head": (.42, .50, .28), "EarL": (-.2, 0, .15), "EarR": (-.2, 0, -.15)}, nk=.10, tail=(-.55, -.62), first=-.7),
    # stretched out on its side, legs loose in front of it
    "Side": dict(own={"Root": (0, 0, 1.52), "Spine": (0, .0, 0), "Chest": (-.12, 0, 0), "Neck": (-.30, 0, 0), "Head": (-.10, .06, 0), "Tail1": (.25, -.42, 0), "Tail2": (.1, .05, 0), "Tail3": (-.1, .12, 0), "Tail4": (-.2, .1, 0), "Tail5": (-.2, .1, 0), "UpperArmL": (.62, 0, 0), "ForearmL": (-.35, 0, 0), "PawFL": (-.45, 0, 0), "UpperArmR": (.28, 0, 0), "ForearmR": (-.55, 0, 0), "PawFR": (-.5, 0, 0), "ThighL": (.42, 0, 0), "ShinL": (-.25, 0, 0), "HockL": (.35, 0, 0), "PawBL": (-.5, 0, 0), "ThighR": (.10, 0, 0), "ShinR": (-.1, 0, 0), "HockR": (.2, 0, 0), "PawBR": (-.5, 0, 0), "EarL": (-.15, 0, .1), "EarR": (-.15, 0, -.1)}),
    # the loaf: paws folded in under the chest, head sunk between the shoulders
    "Loaf": dict(over={"UpperArm*": (-1.02, 0, 0), "Forearm*": (2.62, 0, 0), "PawF*": (-2.6, 0, 0), "Neck": (-.42, 0, 0), "Head": (.20, 0, 0), "EarL": (-.15, 0, .12), "EarR": (-.15, 0, -.12)}, tail=(.5, .7), first=-.7),
}
RISE = (0, 0, .05, .12, .12)
def full(p):
    o = {}
    for k, v in p.items():
        if k.endswith("*"): o[k[:-1] + "L"] = v; o[k[:-1] + "R"] = (v[0], -v[1], -v[2])
        else: o[k] = v
    return o
def tail(P, root, first, side, curl, tip):
    out = {}; par = R(*root)
    base = R(0, root[1], 0)
    for i in range(1, 6):
        b, n = P.get("Tail%d" % i), P.get("Tail%d" % (i + 1)); rise = tip if n is None else math.atan2((n - b)[1], (n - b)[2])
        want = base @ R(0, side + (i - 1) * curl) @ R(rise - (first if i == 1 else RISE[i - 1])); out["Tail%d" % i] = euler(par.T @ want); par = want
    return out
def pose(name, rl, nk, P, tip, sy=-.30):                      # sy: how far the head is raised off the shoulder when it lies on its side
    if name == "Paws": p = lie(rl); p["Neck"] = (nk, .12, 0); p["Head"] = (.6, .15, .12); p = full(p); p.update(tail(P, p["Root"], -.7, .5, .7, tip)); return p
    d = SLEEP[name]
    if "own" in d: p = full(d["own"]); p["Neck"] = (p["Neck"][0], sy, 0); return p
    p = lie(rl)
    for k, v in d["over"].items():
        if k == "Root": v = (rl + v[0], v[1], v[2])
        elif k == "UpperArm*": v = (v[0] - rl, v[1], v[2])
        elif k == "Neck" and "nk" in d: v = (nk + d["nk"], v[1], v[2])
        p[k] = v
    p = full(p); p.update(tail(P, p["Root"], d["first"], d["tail"][0], d["tail"][1], tip)); return p
