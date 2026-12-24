# Sounds of the big shows (2026-12-23), all soft: python show_sounds.py -> out/show_<name>.wav (peak .8; the volumes are in Config.Sounds.Effects)
import numpy as np, os, wave
SR = 44100; HERE = os.path.dirname(os.path.abspath(__file__)); rg = np.random.default_rng(5); PI = np.pi
def T(s): return np.arange(int(s * SR)) / SR
def low(x, f, times=2):                                             # a gentle low-pass (FFT, no clicks)
    F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (q / f) ** 2) ** times, len(x))
def high(x, f): F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F * (q / f) ** 2 / (1 + (q / f) ** 2), len(x))
def hall(x, s=1.6, mix=.35): n = int(s * SR); ir = rg.normal(size=n) * np.exp(-np.arange(n) / SR * 4.2 / s); ir = low(ir, 3500); L = len(x) + n; w = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L); w /= np.abs(w).max() + 1e-9; return np.concatenate([x, np.zeros(n)]) / (np.abs(x).max() + 1e-9) * (1 - mix) + w * mix
def save(n, s):
    e = int(.08 * SR); s = s.copy(); s[-e:] *= np.linspace(1, 0, e); s = s / np.abs(s).max() * .8; w = wave.open(os.path.join(HERE, "out", "show_%s.wav" % n), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s * 32767).astype("<i2").tobytes()); w.close(); print(n, round(len(s) / SR, 2), "rms", round(float(np.sqrt((s ** 2).mean())), 3))
def ph(f): return 2 * PI * np.cumsum(f) / SR
def bell(f, s, d=3.0): t = T(s); return sum(a * np.sin(2 * PI * f * m * t) * np.exp(-t * d * k) for m, a, k in ((1, 1, 1), (2.0, .5, 1.5), (3.01, .25, 2.4), (4.2, .12, 3.5)))
def put(o, x, at): i = int(at * SR); n = min(len(x), len(o) - i); o[i:i + n] += x[:n]
# a rising shimmer (3 s): everything climbs, then stops dead
t = T(3); u = t / 3; r = sum(np.sin(ph(f * 2 ** (u * 1.5))) for f in (130.8, 196, 261.6, 329.6)) * .22 + low(rg.normal(size=len(t)), 2600) * .9 * u + .16 * np.sin(ph(880 * 2 ** u)) * (.5 + .5 * np.sin(ph(6 + 12 * u))); save("rise", r * u ** 1.8 * np.clip((3 - t) / .05, 0, 1))
# a big soft boom with a glitter tail
t = T(1.6); b = np.sin(ph(38 + 90 * np.exp(-t * 14))) * np.exp(-t * 3.6) + .35 * low(rg.normal(size=len(t)), 700) * np.exp(-t * 7) * 6; o = np.concatenate([b, np.zeros(SR)])
for i in range(12): put(o, .10 * bell(rg.choice((1046, 1318, 1568, 2093, 2637)), 1.0, 5), .06 + i * .07)
save("boom", o * np.minimum(1, np.arange(len(o)) / 90))
# a choir of soft voices (7 s, D major opening up)
t = T(6.5); o = np.zeros(len(t))
for f, a, s0 in ((146.8, 1, 0), (220, .9, 0), (293.7, .9, .4), (370, .8, .9), (440, .7, 1.5), (587.3, .55, 2.2), (740, .35, 3.0)):
    for d in (-.35, 0, .4):
        vib = f * (1 + d / 100) * (1 + .004 * np.sin(2 * PI * (4.8 + d) * t + f)); p = ph(vib); v = sum(np.sin(p * h) * g for h, g in ((1, 1), (2, .5), (3, .28), (4, .12), (5, .06))); o += a * v * np.clip((t - s0) / 1.2, 0, 1) ** 2
save("choir", hall(o * np.clip((6.5 - t) / 1.6, 0, 1) * np.clip(t / .5, 0, 1), 1.5, .45))
# a heartbeat, a clock, breaking glass, a whoosh, a deep whale-like call, a sting for the name
t = T(.8); h = lambda d: np.where(t > d, np.sin(ph(np.where(t > d, 42 + 40 * np.exp(-(t - d) * 30), 42))) * np.exp(-np.clip(t - d, 0, 9) * 13) * np.clip((t - d) / .008, 0, 1), 0); save("heart", h(.02) + .7 * h(.25))
t = T(.5); save("tick", bell(1244, .5, 16) * .7 + high(rg.normal(size=len(t)), 3000) * np.exp(-t * 200) * .5 + .8 * np.sin(2 * PI * 415 * t) * np.exp(-t * 30))
o = np.zeros(int(1.5 * SR)); put(o, low(rg.normal(size=int(.2 * SR)), 5000) * np.exp(-T(.2) * 45) * 3, 0)
for i in range(46): put(o, rg.uniform(.1, .5) * bell(rg.uniform(1500, 5200), .5, rg.uniform(9, 18)), abs(rg.normal(0, .28)))
save("glass", hall(low(o, 6500), .8, .2))
t = T(.9); x = rg.normal(size=len(t)); a, b_ = low(x, 500), low(x, 2600); g = np.exp(-((t - .42) / .17) ** 2); save("whoosh", (a * 2.2 * (1 - g) + b_ * g) * np.exp(-((t - .42) / .22) ** 2))
t = T(2.6); f = 92 * 2 ** (.55 * np.sin(PI * np.clip(t / 2.2, 0, 1)) - .25 * (t / 2.6)); s = sum(np.sin(ph(f * m)) * g for m, g in ((1, 1), (2, .55), (3, .3), (4.02, .12))); save("deep", hall(low(s, 900) * np.sin(PI * np.clip(t / 2.6, 0, 1)) ** .7, 1.4, .4))
o = np.zeros(int(2.6 * SR)); [put(o, .8 * bell(f, 2.4, 2.2), i * .045) for i, f in enumerate((293.7, 440, 587.3, 740, 880, 1174.7))]; put(o, 1.4 * np.sin(ph(50 + 70 * np.exp(-T(.8) * 18))) * np.exp(-T(.8) * 5), 0); save("sting", hall(o, 1, .25))
