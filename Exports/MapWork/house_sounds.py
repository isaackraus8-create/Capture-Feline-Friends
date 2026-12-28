# Sounds and little songs of the living house (2026-12-25), all soft: python house_sounds.py -> out/house_<name>.wav (peak .8; volumes: Config.Sounds.Effects)
import numpy as np, os, wave
SR = 32000; HERE = os.path.dirname(os.path.abspath(__file__)); rg = np.random.default_rng(9); PI = np.pi
def T(s): return np.arange(int(s * SR)) / SR
def low(x, f, times=2): F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (q / f) ** 2) ** times, len(x))
def high(x, f): F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F * (q / f) ** 2 / (1 + (q / f) ** 2), len(x))
def hall(x, s=.9, mix=.18): n = int(s * SR); ir = low(rg.normal(size=n) * np.exp(-np.arange(n) / SR * 5 / s), 3000); L = len(x) + n; w = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L); w /= np.abs(w).max() + 1e-9; return np.concatenate([x, np.zeros(n)]) / (np.abs(x).max() + 1e-9) * (1 - mix) + w * mix
def save(n, s, fade=.08):
    e = int(fade * SR); s = s.copy(); s[-e:] *= np.linspace(1, 0, e); s = s / np.abs(s).max() * .8; w = wave.open(os.path.join(HERE, "out", "house_%s.wav" % n), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s * 32767).astype("<i2").tobytes()); w.close(); print(n, round(len(s) / SR, 2), "rms", round(float(np.sqrt((s ** 2).mean())), 3))
def put(o, x, at): i = int(at * SR); n = min(len(x), len(o) - i); o[i:i + n] += x[:n]
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def tone(m, s, d, parts, att=.004): t = T(s); f = hz(m); return sum(a * np.sin(2 * PI * f * k * t) * np.exp(-t * d * (1 + .5 * (k - 1))) for k, a in parts) * np.minimum(1, t / att)
PIANO = ((1, 1), (2, .45), (3, .2), (4, .1), (5, .04)); BOX = ((1, 1), (3.0, .3), (5.4, .1)); EP = ((1, 1), (2, .25), (3, .08), (7, .03))
def song(beat, tune, bass, lead, pad, end=1.5, gain=.42):
    n = sum(d for _, d in tune) * beat + end; o = np.zeros(int(n * SR)); at = 0
    for m, d in tune:
        for q in (m if isinstance(m, tuple) else (m,)):
            if q: put(o, lead(q, d * beat), at)
        at += d * beat
    at = 0
    for ms, d in bass:
        for i, q in enumerate(ms): put(o, gain * pad(q, d * beat), at + (i * beat * (d / len(ms)) if len(ms) > 1 and pad is not chord else i * .02))
        at += d * beat
    return o
def chord(q, d): return tone(q, d * 1.1, 1.6, EP, .02)
# piano: a small waltz in C, broken chords in the left hand
tune = [(76, 2), (79, 1), (77, 2), (74, 1), (72, 2), (76, 1), (74, 3), (76, 2), (79, 1), (81, 2), (77, 1), (76, 1), (74, 1), (71, 1), (72, 3)] * 2
bass = [((48, 55, 60), 3), ((50, 57, 62), 3), ((45, 52, 60), 3), ((43, 50, 59), 3), ((48, 55, 60), 3), ((41, 48, 57), 3), ((43, 50, 59), 3), ((48, 55, 64), 3)] * 2
pn = lambda m, d: tone(m, d + 1.2, 2.2, PIANO); save("piano", hall(song(.42, tune, bass, pn, pn, 1.6, .4)), .5)
# music box: a lullaby, high and thin
tune = [(84, 1), (88, 1), (91, 2), (89, 1), (88, 1), (86, 2), (83, 1), (86, 1), (89, 2), (88, 1), (86, 1), (84, 2), (81, 1), (84, 1), (88, 2), (86, 1), (84, 1), (83, 2), (79, 1), (83, 1), (86, 1), (83, 1), (84, 4)]
bass = [((72, 76, 79, 76), 4), ((71, 74, 79, 74), 4), ((67, 71, 77, 71), 4), ((72, 76, 79, 76), 4), ((69, 72, 76, 72), 4), ((67, 71, 74, 71), 4), ((67, 71, 77, 71), 4), ((72, 76, 79, 84), 4)]
bx = lambda m, d: tone(m, 1.6, 3, BOX, .002); save("musicbox", hall(song(.36, tune, bass, bx, bx, 1.4, .4), 1.1, .22), .5)
def beat_(o, step, swing=0, k=.5):
    n = int(len(o) / SR / step)
    for i in range(n - 2):
        a = i * step + (swing if i % 2 else 0); t = T(.22)
        if i % 4 == 0: put(o, k * np.sin(2 * PI * np.cumsum(48 + 60 * np.exp(-t * 40)) / SR) * np.exp(-t * 16), a)
        if i % 4 == 2: put(o, k * .28 * low(rg.normal(size=len(t)), 2200) * np.exp(-t * 26), a)
        put(o, k * .06 * high(rg.normal(size=int(.05 * SR)), 5000) * np.exp(-T(.05) * 90), a)
    return o
# radio: slow, dreamy, soft drums
tune = [(0, 1), (76, 1), (79, 1), (83, 1.5), (81, 1.5), (79, 2), (0, 1), (74, 1), (77, 1), (81, 1.5), (79, 1.5), (76, 2)] * 2
bass = [((48, 64, 67, 71), 4), ((45, 60, 64, 67), 4), ((50, 60, 65, 69), 4), ((43, 59, 65, 69), 4)] * 2
o = song(.68, tune[:12] , bass[:4], lambda m, d: .55 * tone(m, d + .8, 2.6, EP, .01), chord, 1.5, .5); save("radio", hall(low(np.concatenate([beat_(o, .34, .04)] ), 5200), .8, .15), .8)
# record player: a little swing with a walking bass and vinyl dust
tune = [(72, .66), (74, .34), (76, 1), (79, .66), (76, .34), (74, 1), (0, .66), (72, .34), (69, 1), (72, 2), (74, .66), (76, .34), (77, 1), (81, .66), (77, .34), (76, 1), (0, .66), (74, .34), (71, 1), (72, 2)] * 2
bass = [((48, 52, 55, 57), 4), ((45, 48, 52, 50), 4), ((50, 53, 57, 55), 4), ((43, 47, 50, 47), 4)] * 2 
o = song(.42, tune, bass, lambda m, d: .5 * tone(m, d + .4, 3.4, ((1, 1), (2, .5), (3, .35), (4, .12)), .012), lambda m, d: tone(m, .5, 5, ((1, 1), (2, .3)), .006), 1.2, .8); o = beat_(o, .42, 0, .3); d = np.zeros(len(o)); d[rg.integers(0, len(o), 90)] = 1; save("record", hall(low(o + .02 * low(rg.normal(size=len(o)), 3000) * np.abs(o).max() + low(d, 3500) * np.abs(o).max() * 1.2, 4800), .7, .12), .6)
# arcade: soft little blips
tune = [(m, .5) for m in (72, 76, 79, 84, 79, 76, 72, 0, 74, 77, 81, 86, 81, 77, 74, 0, 76, 79, 83, 88, 83, 79, 76, 0, 77, 81, 84, 89, 88, 86, 83, 84)]
sq = lambda m, d: tone(m, .22, 9, ((1, 1), (3, .28), (5, .12)), .003); save("arcade", low(song(.32, tune, [((48,), 1), ((55,), 1)] * 8, sq, lambda m, d: tone(m, .2, 8, ((1, 1), (3, .2))), .6, .5), 4500), .3)
# effects
t = T(2.6); br = .55 + .45 * np.sin(2 * PI * .75 * t - 1.2); p = np.zeros(len(t)); [put(p, low(rg.normal(size=int(.03 * SR)), 260) * np.hanning(int(.03 * SR)) * br[min(len(br) - 1, int(k / 25 * SR))], k / 25) for k in range(64)]; save("purr", low(p, 420) * np.sin(PI * np.clip(t / 2.6, 0, 1)) ** .4, .3)
o = np.zeros(int(.95 * SR)); [put(o, low(high(rg.normal(size=int(.09 * SR)), 500), 2600) * np.exp(-T(.09) * 42) * rg.uniform(.6, 1), a + j * .022) for a in (.02, .34, .66) for j in range(3)]; save("munch", o)
o = np.zeros(int(.5 * SR)); t = T(.2); [put(o, low(high(rg.normal(size=len(t)), 700), 2400) * np.sin(PI * t / .2) ** 2, a) for a in (0, .22)]; [put(o, .10 * np.sin(2 * PI * np.cumsum(500 + 5000 * T(.05)) / SR) * np.exp(-T(.05) * 50), rg.uniform(0, .4)) for _ in range(5)]; save("scrub", o)
t = T(2.2); x = low(high(rg.normal(size=len(t)), 500), 2600) * (1 + .25 * low(rg.normal(size=len(t)), 12) / .02 * .2) * np.clip(t / .15, 0, 1) * np.clip((2.2 - t) / .6, 0, 1); save("water", x, .2)
t = T(2.6); g = np.clip(t / .25, 0, 1) * np.exp(-np.clip(t - .7, 0, 9) * 1.7); x = low(rg.normal(size=len(t)), 900) * g * (1 + .35 * np.sin(2 * PI * (4 + 3 * t) * t)); save("flush", x + .3 * low(high(rg.normal(size=len(t)), 900), 2600) * g, .4)
o = np.zeros(int(.9 * SR)); [put(o, tone(m, .7, 6, BOX, .003) * .7, i * .07) for i, m in enumerate((84, 88, 91, 96))]; save("trick", hall(o, .5, .15))
t = T(.16); save("switch", np.sin(2 * PI * 760 * t) * np.exp(-t * 90) + .6 * high(rg.normal(size=len(t)), 1500) * np.exp(-t * 160))
t = T(2.6); x = high(low(rg.normal(size=len(t)), 5200), 1800) * (.5 + .5 * np.clip(low(rg.normal(size=len(t)), 25) * 12 + .5, 0, 1.6)); save("sizzle", x * np.clip(t / .3, 0, 1) * np.clip((2.6 - t) / .8, 0, 1), .2)
