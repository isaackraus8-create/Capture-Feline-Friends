import sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep('NECK = ((0, 9.9, -4.5), (0, 12.7, -7.2))','HO = (0, -0.35, 0.6)   # the head sits this far back and down from where it was drawn (a shorter neck)\nNECK = ((0, 9.9, -4.5), (0, 12.35, -6.6))')
rep('sc = Sculpt((-3.6, 5.0, -8.2), (3.6, 13.8, 7.6), 0.06)','sc = Sculpt((-3.6, 5.0, -8.2), (3.6, 13.8, 7.6), 0.06, minpad=2.9)')
rep('sc = Sculpt((x - 1.6, -0.2, -6.2), (x + 1.6, 10.2, -1.8), 0.035)','sc = Sculpt((x - 1.6, -0.2, -6.2), (x + 1.6, 10.2, -1.8), 0.035, minpad=1.4)')
rep('sc = Sculpt((x - 1.8, -0.2, 1.6), (x + 1.8, 10.4, 7.6), 0.035)','sc = Sculpt((x - 1.8, -0.2, 1.6), (x + 1.8, 10.4, 7.6), 0.035, minpad=1.5)')
rep("sc.add(Cone((x, 5.05, 3.45), (x, 2.4, 5.75), 0.78, 0.46), 0.5)","sc.add(Cone((x, 5.05, 3.45), (x, 2.4, 5.75), 0.78, 0.46), 0.75)")
rep('sc = Sculpt((-3.2, 10.6, -11.6), (3.2, 18.6, -5.2), 0.032)','sc = Sculpt((-3.2, 10.2, -11.2), (3.2, 18.4, -4.6), 0.032, minpad=1.6, shift=HO)')
rep("sc.add(Ell((0, 13.75, -9.55), (1.2, 0.9, 2.1), (-16, 0, 0)), 0.75)  # nose bridge, short","sc.add(Ell((0, 13.7, -9.6), (0.95, 0.65, 1.6), (-18, 0, 0)), 0.8)   # nose bridge, short and low")
rep("sc.add(Ell((0, 12.95, -10.0), (1.5, 1.1, 1.35)), 0.55)              # muzzle, short","sc.add(Ell((0, 12.95, -9.95), (1.7, 1.0, 1.15)), 0.6)               # muzzle, short and wide")
rep("sc.add(Ell((0.42 * sx, 12.8, -10.35), (0.95, 0.82, 0.8)), 0.35)   # whisker pads","sc.add(Ell((0.45 * sx, 12.8, -10.2), (1.05, 0.86, 0.85)), 0.4)    # whisker pads")
rep("sc = Sculpt((-1.9, 7.6, 5.0), (1.9, 19.0, 13.4), 0.04)","sc = Sculpt((-2.2, 7.4, 4.8), (2.2, 19.4, 13.6), 0.04, minpad=1.2)")
rep("sc.add(Ell(TIP, (2.1, 2.1, 2.1)), 0.6)","sc.add(Ell(TIP, (2.3, 2.3, 2.3)), 0.6)")
rep("for i in range(34):","for i in range(56):")
rep("L = rnd.uniform(0.5, 0.8) * (1 + 0.4 * max(0.0, d @ away))","L = rnd.uniform(0.45, 0.7) * (1 + 0.4 * max(0.0, d @ away))")
rep("sc.add(Cone(tuple(a0), tuple(a0 + d * L), 0.45, 0.24), 0.35)       # a soft rounded lock","sc.add(Cone(tuple(a0), tuple(a0 + d * L), 0.42, 0.26), 0.5)        # a soft rounded lock")
rep("a0 = tip + d * 0.6","a0 = tip + d * 0.7")
open(p,"w",encoding="utf-8").write(s); print("ok")
