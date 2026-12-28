# New sounds of the house (2026-12-26, owner request: "study cat noises"): python house_sounds2.py -> out/house_<name>.wav. Cute, not realistic.
import sys; _a = sys.argv; import numpy as np
exec(open(__file__.replace("house_sounds2", "house_sounds"), encoding="utf8").read().split("# piano:")[0].replace("import numpy as np, os, wave", "import numpy as np, os, wave"))
rg = np.random.default_rng(21)
def band(x, a, b): return low(high(high(x, a), a), b)
def formant(src, fs, bw):  # voice: a buzzing source through moving mouth resonances
    n = len(src); out = np.zeros(n)
    for f, g, b in fs:
        f = np.broadcast_to(f, n); r = np.exp(-PI * b * bw / SR); y1 = y2 = 0.0; w = 2 * PI * f / SR; c = 2 * r * np.cos(w); gg = (1 - r); y = np.empty(n)
        for i in range(n): v = gg * src[i] + c[i] * y1 - r * r * y2; y[i] = v; y2 = y1; y1 = v
        out += g * y
    return out
def buzz(f, n, soft_=1.6): ph = np.cumsum(np.broadcast_to(f, n)) / SR; return sum(np.sin(2 * PI * k * ph) / k ** soft_ for k in range(1, 14))
def env(t, a, d, L): return np.clip(t / a, 0, 1) * np.clip((L - t) / d, 0, 1)
# a cat crunching kibble: tiny crisp bites, five a second, each two little cracks, a few smacks of the tongue
o = np.zeros(int(1.5 * SR))
for i in range(7):
    a = .05 + i * .195 + rg.uniform(-.01, .01)
    for j in range(rg.integers(3, 6)): n = int(.018 * SR); put(o, band(rg.normal(size=n), 1400, 5200) * np.exp(-np.arange(n) / SR * 260) * rg.uniform(.5, 1), a + j * .011 + rg.uniform(0, .006))
    t = T(.05); put(o, .5 * np.sin(2 * PI * np.cumsum(420 - 2600 * t) / SR) * np.exp(-t * 70), a)
save("catcrunch", low(o, 5200), .1)
# lapping: soft wet ticks, 3.7 a second (a drop falls back: a short tone that rises)
o = np.zeros(int(1.6 * SR))
for i in range(6):
    a = .04 + i * .27; t = T(.075); f = rg.uniform(620, 760); put(o, np.sin(2 * PI * np.cumsum(f + 9000 * t) / SR) * np.exp(-t * 46) * np.clip(t / .004, 0, 1), a + .03); n = int(.05 * SR); put(o, .5 * band(rg.normal(size=n), 500, 1900) * np.hanning(n), a)
save("lap", o, .1)
# a person eats: "nom nom nom", a small round voice through a closing mouth
o = np.zeros(int(1.25 * SR))
for i, (p, a) in enumerate(((250, .02), (280, .38), (235, .74))):
    t = T(.32); n = len(t); op = np.sin(PI * np.clip((t - .03) / .22, 0, 1)) ** 1.2; f0 = p * (1 + .10 * op - .05 * t / .32); s = buzz(f0, n); v = formant(s, [(280 + 330 * op, 1, 70), (900 + 250 * op, .55 * op + .04, 110), (2500, .10 * op, 200)], 1); put(o, v / np.abs(v).max() * env(t, .03, .09, .32), a)
    n = int(.05 * SR); put(o, .10 * band(rg.normal(size=n), 900, 3000) * np.exp(-np.arange(n) / SR * 60), a + .02)
save("nom", low(o, 3200), .1)
# a person drinks: three round gulps and a content "ah"
o = np.zeros(int(1.75 * SR))
for i in range(3): t = T(.17); put(o, np.sin(2 * PI * np.cumsum(230 + 330 * np.sin(PI * t / .17) ** 2 + 60 * i) / SR) * np.sin(PI * t / .17) ** 1.5, .04 + i * .3); n = int(.06 * SR); put(o, .25 * band(rg.normal(size=n), 300, 1200) * np.hanning(n), .13 + i * .3)
t = T(.55); n = len(t); v = formant(buzz(300 - 70 * t / .55, n) + .5 * rg.normal(size=n), [(760, 1, 90), (1250, .6, 110), (2700, .15, 220)], 1); put(o, .5 * v / np.abs(v).max() * env(t, .06, .4, .55), 1.08)
save("gulp", low(o, 3400), .12)
# the tap: a steady bright rush with a hollow basin under it, small bubbles on top; five seconds, it fills up (the basin's tone rises)
t = T(5.2); n = len(t); w = rg.normal(size=n); rush = band(w, 1500, 6500); rush /= rush.std(); fz = 330 + 330 * (t / 5.2) ** 1.4; hol = formant(rg.normal(size=n), [(fz, 1, 90), (fz * 2.1, .5, 150)], 1); hol /= hol.std(); wob = 1 + .10 * low(rg.normal(size=n), 9) / low(rg.normal(size=n), 9).std()
x = .5 * rush * wob + .55 * hol; b = np.zeros(n)
for _ in range(95): q = T(rg.uniform(.02, .05)); f = rg.uniform(500, 1500); put(b, rg.uniform(.3, 1) * np.sin(2 * PI * np.cumsum(f * (1 + 8 * q)) / SR) * np.exp(-q * 90), rg.uniform(.1, 5))
save("faucet", low(x + 1.6 * b, 6500) * env(t, .12, 1.2, 5.2), .3)
# it runs out: a falling gurgle
t = T(1.8); n = len(t); g = np.zeros(n)
for i in range(16): a = i * .1 + rg.uniform(0, .03); q = T(.12); f = 420 - 13 * i + rg.uniform(-40, 40); put(g, np.sin(2 * PI * np.cumsum(f * (1 + .9 * np.sin(PI * q / .12))) / SR) * np.sin(PI * q / .12) ** 2, a)
save("drain", low(g + .25 * band(rg.normal(size=n), 300, 1100) * .5, 2200) * env(t, .1, .7, 1.8), .3)
# a little "mrrp?": the trill cats greet with (a rolled r, rising), and a tiny meow
def cat(d, f, roll, mouth): t = T(d); n = len(t); k = t / d; f0 = np.interp(k, *f); s = buzz(f0, n, 1.3); op = np.interp(k, *mouth); v = formant(s, [(550 + 750 * op, 1, 120), (1700 + 700 * op, .6, 180), (3300, .2, 280)], 1); v /= np.abs(v).max(); return v * (1 - roll * (.5 + .5 * np.sin(2 * PI * 27 * t))) * env(t, .04, .13, d)
save("trill", low(cat(.42, ((0, .5, 1), (430, 520, 760)), .65, ((0, .6, 1), (.05, .2, .5))), 4600), .06)
save("mew", low(cat(.52, ((0, .25, .7, 1), (560, 760, 700, 520)), 0, ((0, .3, .7, 1), (0, 1, .7, .05))), 4600), .1)
# purr: about 25 beats a second, louder breathing in than out, warm and low
t = T(3.0); n = len(t); br = .62 + .38 * np.sin(2 * PI * t / 1.5 - 1.3); pul = np.maximum(0, np.sin(2 * PI * np.cumsum(25.5 + 1.5 * np.sin(2 * PI * t / 1.5)) / SR)) ** 3; x = (low(rg.normal(size=n), 330) * 9 + np.sin(2 * PI * 78 * t) * .6 + np.sin(2 * PI * 156 * t) * .5 + np.sin(2 * PI * 235 * t) * .25) * pul * br; save("purr2", low(x, 620) * env(t, .3, .6, 3), .3)
# claws on rope: two dry pulls
o = np.zeros(int(.8 * SR))
for a in (.02, .4): q = T(.3); n = len(q); tick = np.maximum(0, np.sin(2 * PI * (46 - 40 * q) * q)) ** 4; put(o, band(rg.normal(size=n), 900, 3600) * (.25 + tick) * np.sin(PI * q / .3) ** .8, a)
save("scratch", o, .08)
# batter poured / a flip
q = T(.5); save("flip", (np.sin(2 * PI * np.cumsum(300 + 900 * q / .5) / SR) * .5 + .4 * band(rg.normal(size=len(q)), 600, 2600)) * np.sin(PI * q / .5) ** 2, .1)
q = T(1.0); g = np.zeros(len(q)); [put(g, np.sin(2 * PI * np.cumsum(rg.uniform(260, 420) * (1 + 5 * T(.07))) / SR) * np.exp(-T(.07) * 40), i * .085) for i in range(10)]; save("pour", low(g, 1800) * env(q, .05, .3, 1), .1)
