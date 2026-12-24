# The alert sounds for Secret, Eternal and Divine boxes (owner request 2026-12-22: magical, not a quick cut-off noise). Everything is made here
# from sines and noise: a breath of air, a harp run upward, then a chord of glass bells and soft voices that blooms and slowly fades,
# with twinkles falling through it, all in a big hall. Run with Blender's python: python alert_sounds.py -> out/alert_<rarity>.wav
import numpy as np, os, wave
SR = 44100; HERE = os.path.dirname(os.path.abspath(__file__)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(L, s, at, g, pan=0):
    i = int(at * SR); s = s[:max(0, L.shape[1] - i)]; a = (pan + 1) * np.pi / 4; L[0, i:i + len(s)] += s * g * np.cos(a); L[1, i:i + len(s)] += s * g * np.sin(a)
def harp(m, d=2.2):
    t = np.arange(int(d * SR)) / SR; f = hz(m); s = sum(a * np.sin(2 * np.pi * f * k * t * (1 + .0004 * k * k)) * np.exp(-t * (2.0 + 1.5 * k)) for k, a in ((1, 1), (2, .45), (3, .22), (4, .1), (5, .05))); return s * np.minimum(1, t / .004)
def bell(m, d=4.5, bright=1.0):
    t = np.arange(int(d * SR)) / SR; f = hz(m); s = sum(a * np.sin(2 * np.pi * f * r * t + p) * np.exp(-t * q) for r, a, q, p in ((1, 1, .9, 0), (2.0, .5, 1.3, 1), (2.76, .32 * bright, 2.2, 2), (4.07, .2 * bright, 3.4, .5), (5.4, .12 * bright, 5.0, 1.5))); return s * np.minimum(1, t / .006)
def voices(m, d, rise, fall, rg):
    """a soft 'aah': many slightly out-of-tune singers, with the vowel's formants"""
    t = np.arange(int(d * SR)) / SR; o = np.zeros((2, len(t))); f0 = hz(m)
    for v in range(5):
        vib = .0045 * np.sin(2 * np.pi * (4.6 + rg.uniform(-.5, .5)) * t + rg.uniform(0, 6)) * np.minimum(1, t / 1.0); ph = 2 * np.pi * np.cumsum(f0 * (1 + rg.uniform(-.004, .004) + vib)) / SR; s = 0
        for k in range(1, 15):
            f = f0 * k
            if f > 5200: break
            s = s + np.sin(ph * k + rg.uniform(0, 6)) / k ** 1.1 * (np.exp(-((f - 750) / 420) ** 2) + .6 * np.exp(-((f - 1250) / 380) ** 2) + .22 * np.exp(-((f - 2900) / 600) ** 2) + .18)
        a = rg.uniform(.15, .85); o[0] += s * np.cos(a * np.pi / 2); o[1] += s * np.sin(a * np.pi / 2)
    e = np.clip(t / rise, 0, 1) ** 1.5 * np.clip((d - t) / fall, 0, 1) ** 1.6; return o * e
def air(d, rg, up=True):
    n = int(d * SR); X = np.fft.rfft(rg.normal(size=n)); f = np.fft.rfftfreq(n, 1 / SR); s = np.fft.irfft(X * np.exp(-((f - 6500) / 2600) ** 2), n); t = np.linspace(0, 1, n); s /= np.abs(s).max(); return s * (t ** 2.5 * np.clip((1 - t) / .06, 0, 1) if up else (1 - t) ** 2)
def hall(L, rg, d=3.6, wet=.42):
    n = int(d * SR); t = np.arange(n) / SR; o = L.copy()
    for c in (0, 1):
        ir = rg.normal(size=n) * np.exp(-t * 1.9) * np.minimum(1, t / .02); F = np.fft.rfft(ir); f = np.fft.rfftfreq(n, 1 / SR); ir = np.fft.irfft(F * np.exp(-(f / 5200) ** 1.4), n); ir /= np.sqrt((ir ** 2).sum()); N = L.shape[1] + n; o[c] = L[c] * (1 - wet * .4) + np.fft.irfft(np.fft.rfft(L[c], N) * np.fft.rfft(ir, N), N)[:L.shape[1]] * wet
    return o
def make(name, seed, length, run, step, chords, twinkle, sub):
    """run: harp notes, step: seconds between them; chords: (time, bell notes, voice notes, seconds)"""
    rg = np.random.default_rng(seed); L = np.zeros((2, int(length * SR))); t0 = chords[0][0]; put(L, air(t0 + .05, rg), 0, .10)
    for i, m in enumerate(run): u = i / len(run); put(L, harp(m), .12 + i * step - .03 * u * i * step, .16 + .16 * u, -.6 + 1.2 * u)
    for at, bells, sing, d in chords:
        for i, m in enumerate(bells): put(L, bell(m), at + i * .035, .20 / (1 + .12 * i), (-1) ** i * .15 * i)
        for m in sing: v = voices(m, d, .55, d * .62, rg); i = int(at * SR) - int(.10 * SR); v = v[:, :L.shape[1] - i]; L[:, i:i + v.shape[1]] += v * .040
        put(L, air(1.6, rg, False), at, .05)
    if sub: t = np.arange(int(2.6 * SR)) / SR; put(L, np.sin(2 * np.pi * (hz(sub) * t + 5 * (1 - np.exp(-t * 9)) / 9 * 2)) * np.exp(-t * 1.7) * np.minimum(1, t / .01), t0, .42)
    at = t0 + .35; k = 0
    while at < length - 2.0: put(L, bell(rg.choice(twinkle), 2.2, .5), at, .075 * max(.15, 1 - (at - t0) / (length - t0)), rg.uniform(-.8, .8)); at += rg.uniform(.09, .20) * (1 + .9 * (at - t0) / 2); k += 1
    L = hall(L, rg); t = np.arange(L.shape[1]) / SR; L *= np.clip((length - t) / 1.8, 0, 1) ** 1.5; L = np.tanh(L / np.abs(L).max() * 1.15) * .80; p = os.path.join(HERE, "out", "alert_%s.wav" % name.lower())
    with wave.open(p, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(L.T, -1, 1) * 32767).astype("<i2").tobytes())
    env = [np.sqrt((L[:, i:i + SR // 2] ** 2).mean()) for i in range(0, L.shape[1], SR // 2)]; print(name, "%.1fs" % length, "loudness every half second:", " ".join("%.2f" % e for e in env))
# Secret: dark and curious (D minor with a raised sixth, a deep soft thump); Eternal: floating, watery (E Lydian); Divine: a sunrise (F -> G -> C)
make("Secret", 3, 6.0, [50, 57, 62, 64, 65, 69, 71, 74, 76, 77, 81, 83], .062, [(.82, [62, 69, 77, 81, 88], [50, 57, 62, 65], 3.8), (2.1, [64, 71, 79, 83], [55, 59, 64], 3.0)], [86, 88, 89, 93, 95, 98], 38)
make("Eternal", 5, 6.6, [52, 59, 64, 66, 68, 70, 71, 75, 76, 78, 80, 82, 83, 87, 88], .056, [(.90, [64, 71, 80, 83, 87], [52, 59, 64, 68], 4.2), (2.3, [66, 73, 82, 85, 90], [54, 61, 66, 70], 3.6)], [88, 90, 92, 94, 95, 99, 100], 40)
make("Divine", 8, 7.6, [48, 55, 60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 86, 88, 91], .052, [(.90, [65, 72, 77, 81], [53, 60, 65, 69], 2.0), (1.85, [67, 74, 79, 83], [55, 62, 67, 71], 2.0), (2.8, [60, 72, 76, 79, 84, 91], [48, 60, 64, 67, 72], 4.4)], [84, 86, 88, 91, 93, 96, 98, 100], 36)
