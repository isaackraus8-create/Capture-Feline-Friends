# A gentle original tune for the preview video (120 bpm, every cut in video.py lands on a beat).  python music.py out.wav seconds
import sys, wave, numpy as np
out, L = sys.argv[1], float(sys.argv[2]); R = 44100; N = int(L * R); mix = np.zeros((N + R * 3, 2)); rng = np.random.default_rng(4)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(t, s, g, pan=0.0):
    i = int(t * R); s = s[:max(0, len(mix) - i)]; mix[i:i + len(s), 0] += s * g * (1 - pan * .5); mix[i:i + len(s), 1] += s * g * (1 + pan * .5)
def mallet(m, d=.7):
    t = np.arange(int(d * R)) / R; f = hz(m); a = np.minimum(1, t * 400)
    return a * (np.sin(6.283 * f * t) * np.exp(-6 * t) + .25 * np.sin(6.283 * 4 * f * t) * np.exp(-18 * t) + .12 * np.sin(6.283 * 2 * f * t) * np.exp(-9 * t))
def pad(m, d):
    t = np.arange(int(d * R)) / R; f = hz(m); e = np.minimum(1, t / .15) * np.minimum(1, (d - t) / .25).clip(0)
    return e * sum(np.sin(6.283 * f * k * t * (1 + .0012 * (k - 1)) + k) / k ** 2 for k in (1, 2, 3))
def bass(m, d=.42):
    t = np.arange(int(d * R)) / R; f = hz(m); return np.minimum(1, t * 200) * np.exp(-4 * t) * np.minimum(1, (d - t) * 40) * (np.sin(6.283 * f * t) + .3 * np.sin(12.566 * f * t))
def kick():
    t = np.arange(int(.22 * R)) / R; return np.sin(6.283 * (48 * t + 5 * (1 - np.exp(-28 * t)))) * np.exp(-14 * t) * np.minimum(1, t * 600)
def tick(d=.05, dec=70):
    t = np.arange(int(d * R)) / R; n = rng.standard_normal(len(t)); return np.diff(n, prepend=0) * np.exp(-dec * t) * .5
CH = [(48, (60, 64, 67)), (43, (59, 62, 67)), (45, (60, 64, 69)), (41, (60, 65, 69))]
TUNE = [[(0, 76), (.5, 79), (1, 84), (2, 83), (2.5, 79), (3, 76)], [(0, 74), (.5, 79), (1, 83), (2, 81), (3, 79)], [(0, 76), (.5, 81), (1, 84), (2, 88), (2.5, 84), (3, 81)], [(0, 81), (1, 79), (1.5, 77), (2, 76), (3, 74)]]
end = L - 4.0; bar = 0
while bar * 2 < L:
    t = bar * 2.0; b, c = CH[bar % 4]; last = t >= end - .01
    if last: b, c = CH[0]
    for m in c: put(t, pad(m, 4 if last else 2.05), .045)
    if last:
        for i, m in enumerate((60, 64, 67, 72, 76, 79, 84, 88)): put(t + i * .125, mallet(m, 1.6), .15, (i % 3 - 1) * .5)
        put(t, bass(36, 1.2), .25); put(t, kick(), .3); break
    for beat, m in TUNE[bar % 4]: put(t + beat * .5, mallet(m), .17, .25)
    for k in range(8): put(t + k * .25, mallet(c[(k * 2) % 3] , .35), .06, -.6)
    if bar >= 1:
        for k in range(4):
            put(t + k * .5, bass(b if k != 3 else b + 7), .2)
            if k % 2 == 0: put(t + k * .5, kick(), .3)
            else: put(t + k * .5, tick(.12, 35), .07)
        for k in range(8): put(t + k * .25, tick(), .03 if k % 2 else .05, .4)
    bar += 1
x = mix[:N]; d = int(.19 * R); w = x.copy(); w[d:] += .16 * x[:-d, ::-1]; w *= np.minimum(1, (L - np.arange(N) / R) / 1.5)[:, None]; w = np.tanh(w / np.abs(w).max() * 1.1) * .55
f = wave.open(out, "wb"); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((w * 32767).astype("<i2").tobytes()); f.close(); print("music", L, "s")
