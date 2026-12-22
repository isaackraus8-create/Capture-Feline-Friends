import sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert a in s, a[:70]
    s=s.replace(a,b)
# shorter body: hips, rump, haunches, back legs and tail move forward 0.5
rep("TAIL = [(0, 9.6, 6.1), (0, 8.8, 8.3), (0, 9.5, 10.6), (0, 12.0, 11.95), (0, 14.7, 11.75), (0, 16.4, 10.4)]",
    "TAIL = [(0, 9.6, 5.6), (0, 8.8, 7.8), (0, 9.5, 10.1), (0, 12.0, 11.45), (0, 14.7, 11.25), (0, 16.4, 9.9)]")
rep("TIP = (0, 16.95, 9.85)","TIP = (0, 17.0, 9.3)")
rep("sc.add(Ell((1.45 * sx, 8.4, 4.85), (2.5, 4.3, 4.3)), 1.0)        # haunches","sc.add(Ell((1.45 * sx, 8.4, 4.35), (2.6, 4.3, 4.3)), 1.0)        # haunches")
rep("sc.add(Ell((0, 9.4, 2.2), (3.0, 2.9, 3.4)), 1.6)                     # waist, tucked","sc.add(Ell((0, 9.4, 1.8), (3.1, 3.0, 3.0)), 1.6)                     # waist, tucked")
rep("sc.add(Ell((0, 9.5, 4.4), (3.7, 3.5, 4.2)), 1.6)                     # pelvis","sc.add(Ell((0, 9.5, 3.9), (3.8, 3.5, 4.2)), 1.6)                     # pelvis")
rep("sc.add(Ell((0, 9.8, 5.85), (3.1, 2.7, 2.6)), 1.0)                    # rump","sc.add(Ell((0, 9.8, 5.35), (3.2, 2.7, 2.6)), 1.0)                    # rump")
rep("    x = BX * sx\n    sc = Sculpt((x - 1.8, -0.2, 1.6), (x + 1.8, 10.4, 7.6), 0.035, minpad=1.5)",
    "    x = BX * sx\n    sc = Sculpt((x - 1.8, -0.2, 1.1), (x + 1.8, 10.4, 7.1), 0.035, minpad=1.5, shift=(0, 0, -0.5))")
# sturdier legs
rep("sc.add(Cone((x, 5.9, -3.5), (x, 1.5, -4.05), 0.76, 0.5), 0.5)        # forearm","sc.add(Cone((x, 5.9, -3.5), (x, 1.5, -4.05), 0.8, 0.55), 0.5)        # forearm")
rep("sc.add(Cone((x, 1.5, -4.05), (x, 0.65, -4.3), 0.5, 0.55), 0.3)       # wrist","sc.add(Cone((x, 1.5, -4.05), (x, 0.65, -4.3), 0.55, 0.6), 0.3)       # wrist")
rep("sc.add(Cone((x, 2.4, 5.75), (x, 0.65, 5.4), 0.46, 0.53), 0.3)        # long hind foot","sc.add(Cone((x, 2.4, 5.75), (x, 0.65, 5.4), 0.5, 0.58), 0.3)         # long hind foot")
rep("    sc.add(Ell((x, y + 0.12, z), (1.45, 0.95, 1.8)), 0.35)","    sc.add(Ell((x, y + 0.12, z), (1.6, 1.0, 1.9)), 0.35)")
# flatter face: the muzzle barely in front of the eyes, whisker pads under the nose
rep("sc.add(Ell((0, 13.7, -9.6), (0.95, 0.65, 1.6), (-18, 0, 0)), 0.8)   # nose bridge, short and low","sc.add(Ell((0, 13.75, -9.35), (0.9, 0.6, 1.3), (-18, 0, 0)), 0.8)   # nose bridge, short and low")
rep("sc.add(Ell((0, 12.95, -9.95), (1.7, 1.0, 1.15)), 0.6)               # muzzle, short and wide","sc.add(Ell((0, 12.95, -9.7), (1.7, 1.0, 1.0)), 0.6)                 # muzzle, short and wide")
rep("sc.add(Ell((0.45 * sx, 12.8, -10.2), (1.05, 0.86, 0.85)), 0.4)    # whisker pads","sc.add(Ell((0.45 * sx, 12.8, -9.95), (1.05, 0.86, 0.8)), 0.4)     # whisker pads")
rep("sc.add(Ell((0, 12.28, -9.95), (0.85, 0.55, 0.95)), 0.4)             # chin","sc.add(Ell((0, 12.3, -9.7), (0.85, 0.55, 0.9)), 0.4)                # chin")
rep("sc.cut(Ell((EYE[0] * sx, EYE[1], EYE[2] + 0.12), (1.05, 0.62, 0.45), (0, 22 * sx, -14 * sx)), 0.4)",
    "sc.cut(Ell((EYE[0] * sx, EYE[1], EYE[2] + 0.2), (1.1, 0.6, 0.35), (0, 22 * sx, -14 * sx)), 0.45)")
# cheek fur flaring out to the sides (the triangular face)
rep("    # eye sockets: a gentle hollow where each eye sits",
"""    rnd = random.Random(5)
    for sx in (1, -1):
        for j, (y, dy, L) in enumerate(((13.4, 0.1, 0.8), (13.0, -0.25, 1.05), (12.6, -0.55, 1.0), (12.25, -0.8, 0.8))):
            a0 = np.array((1.75 * sx, y, -8.45))
            d = np.array((1.0 * sx, dy, 0.35)); d /= np.linalg.norm(d)
            sc.add(Cone(tuple(a0), tuple(a0 + d * L), 0.5, 0.1), 0.35)
    # eye sockets: a gentle hollow where each eye sits""")
# bigger ears
rep("base = np.array((1.38 * sx, 15.05, -7.55))","base = np.array((1.42 * sx, 14.95, -7.5))")
rep("axis = np.array((0.36 * sx, 1.0, 0.06))","axis = np.array((0.3 * sx, 1.0, 0.08))")
rep("tip = base + axis * 3.0","tip = base + axis * 3.4")
rep("sc.add(Cone(tuple(base), tuple(tip), 1.15, 0.06, frame=F, squash=(1, 1, 0.42)), 0.35)","sc.add(Cone(tuple(base), tuple(tip), 1.3, 0.06, frame=F, squash=(1, 1, 0.4)), 0.35)")
rep("sc.cut(Cone(tuple(hb), tuple(base + axis * 2.75 + F[:, 2] * 0.1), 0.85, 0.03, frame=F, squash=(1, 1, 0.3)), 0.08)",
    "sc.cut(Cone(tuple(hb), tuple(base + axis * 3.1 + F[:, 2] * 0.1), 0.98, 0.03, frame=F, squash=(1, 1, 0.3)), 0.08)")
open(p,"w",encoding="utf-8").write(s); print("ok")
