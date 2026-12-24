# How long the game takes: a strong player who takes the best boxes every morning, spends half the time in the wheel and buys the cheapest next thing.
# Run: python income_time.py mutations   compares the ways mutations can count together
#      python income_time.py ["[(floor, step, topstep), ... for Coral to Tokyo]"]   (OLD: before 2026-12-23; NEW: keep it the same as Config.Income)
import random, sys, math
Z = ["Meadow","Desert","Snowy","Coral","Crystal","Castle","Jungle","Cavern","Volcanic","Sky","Galaxy","Tokyo"]
SIGN = [0,900,10e3,40e3,170e3,700e3,2.5e6,18e6,150e6,700e6,2.5e9,7e9]; END = [400,672,976,1328,1712,2240,2720,3200,3680,4160,4640,5120]
R = ["Common","Uncommon","Rare","Epic","Legendary","Mythic","Cosmic","Secret","Eternal","Divine"]
W = [(.3,1.5),(2,5),(4,7),(6,10),(9,14),(13,18),(17,24),(20,30),(30,45),(45,70)]; HATCH = [15,30,60,120,240,420,720,3600,10800,28800]
ODDS = [dict(C=55,U=25,R=12,E=6,L=2),dict(C=45,U=28,R=15,E=9,L=3),dict(U=55,R=25,E=12,L=6,M=2),dict(R=50,E=25,L=13,M=8,O=3.5,S=.35),dict(R=30,E=28,L=22,M=12,O=6,S=1.05,T=.35),dict(E=38,L=30,M=17,O=11,S=2.1,T=.7),
 dict(E=34,L=30,M=19,O=13,S=1.8,T=.6),dict(L=45,M=31,O=20,S=1.6,T=.6,D=.1),dict(L=43,M=32,O=21,S=1.8,T=.65,D=.12),dict(L=41,M=33,O=22,S=1.9,T=.7,D=.15),dict(L=39,M=34,O=23,S=2,T=.8,D=.2),dict(L=37,M=35,O=24,S=2.1,T=.9,D=.25)]
KEY = "CURELMOSTD"; ODDS = [([KEY.index(k) for k in o], list(o.values())) for o in ODDS]
WHEEL = [0,2e3,40e3,1.2e6,30e6,600e6,10e9,150e9,2e12,30e12,450e12,6.75e15,100e15,1.5e18,22.5e18]; RATE = [2]
for i in range(14): RATE.append(int(RATE[-1]*2.5))
COLLAR = [(1,0),(1.5,100),(2,5e3),(2.5,75e3),(3,1.5e6),(3.5,30e6),(4,750e6),(5,20e9),(7,500e9),(10,12.5e12),(14,300e12),(20,5e15),(35,30e15)]; SLOT = [1e6,75e6,500e6,1e9,50e9,500e9,1e12,50e12]
IDX = [15,100,350,900,2500,6000,35e3,240e3,1e6,3.4e6,10e6,26e6]
F6 = [(1,6.126),(8,6.5),(40,7),(150,7.5),(400,8),(1000,8.5)]
OLD = [(a,b,b) for a,b in F6 + [(14e3,8.7),(190e3,8.9),(2.5e6,9.1),(35e6,9.3),(480e6,9.5),(6.7e9,9.7)]]
# (Floor, Step up to Cosmic, TopStep for each step above it)
NEW = [(a,b,b) for a,b in F6[:3]] + [(150,7.5,2),(400,6.5,2),(1000,6.2,2),(1.4e3,6.4,2),(2.1e3,6.6,2),(3.4e3,6.8,2),(7e3,7.1,2),(18e3,7.4,2),(60e3,7.8,2)]
if len(sys.argv) > 1 and sys.argv[1] != "mutations": NEW = NEW[:3] + eval(sys.argv[1])
def inc(tab, z, r, w): f, s, t = tab[z]; return f * s ** min(r, 6) * t ** max(0, r - 6) * w / W[r][0]
# Mutations (Config.Mutations, Config.Variants): how a cat's numbers count together. add = the game since 2026-12-24
MIX = dict(none=lambda m: 1, one=lambda m: max(m, default=1), times=math.prod, add=lambda m: sum(m) or 1)
ISLAND = [(1.5, 9, 5e6), (2, 17, 1e9)]   # (Bells, the rod's luck, Bells earned before the player fishes there); FISH = fish per 6 minutes: a quarter of the time is spent fishing
FISH = 6; BITE = [(600,0),(250,.35),(90,.7),(30,1),(8,1.3),(2,1.6),(.5,1.9),(.08,2.2),(.015,2.5),(.0015,2.8)]; TRY = [.1,.25,.5]   # (Divine fish: only on the second island)
def special(k, luck, night=1/6):   # the chance that a fish is Secret, Eternal or Divine, with the 2x luck at night
    out = [0, 0, 0]
    for l, share in ((luck, 1 - night), (luck * 2, night)):
        w = [a * l ** q for a, q in BITE[:9 + k]]
        for i, x in enumerate(w[7:]): out[i] += share * x / sum(w)
    return out
RARE = [special(k, l) for k, (_, l, _) in enumerate(ISLAND)]
def sim(tab, hours, seed, rule="add"):
    mix = MIX[rule]; val = lambda c: c[0] * mix(c[1]); sea = random.Random(seed + 1000)
    rnd = random.Random(seed); bells = earned = speed = 0.; wh = co = sl = 0; bed = []; queue = []; seen = set(); log = {}
    for c in range(int(hours * 10)):   # one day + night = 6 minutes
        z = max(i for i in range(12) if speed >= SIGN[i]); log.setdefault("zone " + Z[z], c / 10)
        ws = 20 + 5 * math.log10(1 + speed); trips = max(1, min(6, int(170 / (2 * (END[z] - 150) / ws + 8))))
        ks, ps = ODDS[z]; box = sorted(rnd.choices(ks, ps, k=10), reverse=True)[:trips]; queue += [[HATCH[r], z, r] for r in box]; queue.sort(key=lambda q: -inc(tab, q[1], q[2], W[q[2]][0])); queue = queue[:40]
        t = 3 * 900.   # three boxes at a time; the night is worth ten minutes
        while queue and t > 0:
            u = min(queue[0][0], 900, t); queue[0][0] -= u; t -= u
            if queue[0][0] <= 0:
                _, zz, r = queue.pop(0); a, b = W[r]; m = rnd.random(); v = inc(tab, zz, r, a + (b - a) * rnd.random() ** 1.5); bed.append([v, [3] if m < .005 else [2] if m < .015 else [1.5] if m < .035 else [], set()]); k = (zz, r, rnd.randrange(3))
                if k not in seen: seen.add(k); bells += 100 * v; earned += 100 * v; speed += IDX[zz] * 1.5 ** r
            else: break
        for k, (mult, _, start) in enumerate(ISLAND):   # Secret and up go to the best cat that hasn't had its try on this island
            for i, p in enumerate(RARE[k]):
                if earned < start or sea.random() >= FISH / 2 * p: continue
                c0 = max((c for c in bed if k not in c[2] and not (rule == "one" and c[1])), key=val, default=None)
                if c0: c0[2].add(k); sea.random() < TRY[i] and c0[1].append(mult)
        bed.sort(key=val, reverse=True); bed = bed[:16]; I = sum(map(val, bed[:7 + sl])); bells += I * 360; earned += I * 360; speed += RATE[wh] * COLLAR[co][0] * 180
        while True:
            opt = [x for x in ((WHEEL[wh + 1], "w") if wh < 14 else None, (COLLAR[co + 1][1], "c") if co < 12 else None, (SLOT[sl], "s") if sl < 8 else None) if x]
            if not opt or min(opt)[0] > bells: break
            p, k = min(opt); bells -= p
            if k == "w": wh += 1; log["wheel %d" % (wh + 1)] = c / 10
            elif k == "c": co += 1; log["collar %d" % co] = c / 10
            else: sl += 1
        for n, v in (("1T",1e12),("100T",1e14),("1Qa",1e15),("100Qa",1e17)):
            if earned >= v: log.setdefault("earned " + n, c / 10)
        for h in (5,10,20,50,100,200,400): 
            if c == h * 10: log["income at %dh" % h] = I
    return log
def mutations(H=400, n=9):
    keys = ["zone Castle", "zone Volcanic", "zone Tokyo", "wheel 11", "wheel 12", "collar 11", "earned 1T", "earned 100T", "earned 1Qa"] + ["income at %dh" % h for h in (10, 20, 50, 100, 200)]
    A = {rule: [sim(NEW, H, s, rule) for s in range(n)] for rule in MIX}
    print("Secret, Eternal, Divine per hour of fishing:", [["%.3f" % (p * FISH * 40) for p in q] for q in RARE]); print("%-16s" % "" + "".join("%10s" % r for r in MIX))
    for k in keys: print("%-16s" % k + "".join("%10s" % (lambda v: "-" if v > 1e98 else "%.3g" % v)(sorted(x.get(k, 9e99) for x in A[r])[n // 2]) for r in MIX))
if __name__ == "__main__" and sys.argv[1:] == ["mutations"]: mutations(); sys.exit()
if __name__ == "__main__":
    H = 2500; keys = ["zone " + z for z in Z[3:]] + ["wheel %d" % i for i in range(8, 16)] + ["collar %d" % i for i in range(8, 13)] + ["earned " + e for e in ("1T","100T","1Qa","100Qa")] + ["income at %dh" % h for h in (5,10,20,50,100,200,400)]
    A = [sim(OLD, 150, s) for s in range(9)]; B = [sim(NEW, H, s) for s in range(9)]
    med = lambda L, k: sorted(x.get(k, 9e99) for x in L)[4]
    fmt = lambda k, v: "-" if v > 1e98 else ("%.3g" % v if "income" in k else "%.1f h" % v)
    print("%-16s %10s %10s" % ("", "before", "now"))
    for k in keys: print("%-16s %10s %10s" % (k, fmt(k, med(A, k)), fmt(k, med(B, k))))
