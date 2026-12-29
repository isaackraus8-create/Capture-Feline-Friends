# The voices of buttons and windows (2026-12-28): round, wooden and bubbly, nothing sharp. Run with Blender's python -> out/ui_<name>.wav
# (peak .8; Config.Sounds.Voices/Cues put them together and set the volumes). Everything is tuned to C, so any two sound good together.
import numpy as np, os, wave
SR = 44100; HERE = os.path.dirname(os.path.abspath(__file__)); rg = np.random.default_rng(7); PI = np.pi
T = lambda s: np.arange(int(s * SR)) / SR
ph = lambda f: 2 * PI * np.cumsum(f) / SR
def low(x, f, k=2): F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (q / f) ** 2) ** k, len(x))
def room(x, s=.25, mix=.12):  # a small, warm room
    n = int(s * SR); ir = low(rg.normal(size=n) * np.exp(-np.arange(n) / SR * 6 / s), 2200); L = len(x) + n; w = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)
    return np.concatenate([x, np.zeros(n)]) / np.abs(x).max() * (1 - mix) + w / np.abs(w).max() * mix
def save(n, s, fade=.03):
    e = int(fade * SR); s = s.copy(); s[-e:] *= np.linspace(1, 0, e); s = s / np.abs(s).max() * .8
    F = np.abs(np.fft.rfft(s)) ** 2; q = np.fft.rfftfreq(len(s), 1 / SR); hi = F[q > 3000].sum() / F.sum()
    w = wave.open(os.path.join(HERE, "out", "ui_%s.wav" % n), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s * 32767).astype("<i2").tobytes()); w.close()
    print("%-8s %.2fs  strongest %4d Hz  centre %4d Hz  above 3 kHz %.2f%%" % (n, len(s) / SR, q[F.argmax()], (F * q).sum() / F.sum(), hi * 100))
C5 = 523.25
# kalimba: a warm note with a wooden thumb; short enough to run over a row of buttons
t = T(.55); k = np.sin(2 * PI * C5 * t) * np.exp(-t * 9) + .22 * np.sin(2 * PI * C5 * 2 * t) * np.exp(-t * 16) + .10 * np.sin(2 * PI * C5 * 5.4 * t) * np.exp(-t * 60) + .25 * np.sin(2 * PI * C5 / 2 * t) * np.exp(-t * 22)
save("kalimba", room(k * np.minimum(1, t / .004), .3, .14), .08)
# bubble up ("bwip!") and bubble down ("bwop"): a drop of water that sings, C to C
def glide(a, b, d, c=1.): t = T(d); u = t / d; f = a * (b / a) ** (u ** c); return (np.sin(ph(f)) + .18 * np.sin(2 * ph(f)) + .05 * np.sin(3 * ph(f))) * np.sin(PI * np.clip(u, 0, 1) ** .55) ** 1.3
save("bubbleup", room(glide(C5 / 2, C5, .17, 1.5), .2, .1)); save("bubbledown", room(glide(C5 * .75, C5 / 2, .17, .7), .2, .1))
# pop: a small soft bubble that bursts
t = T(.09); f = 300 + 520 * (t / .09) ** .7; save("pop", (np.sin(ph(f)) + .12 * np.sin(2 * ph(f))) * np.exp(-t * 38) * np.minimum(1, t / .003), .02)
# boop: a cat's nose, low and wooden, sinking a little ("nuh-uh" is two of them)
t = T(.26); f = 196 * (1 + .35 * np.exp(-t * 30)) * (1 - .25 * t); save("boop", room((np.sin(ph(f)) + .3 * np.sin(2 * ph(f)) + .12 * np.sin(3 * ph(f))) * np.exp(-t * 15) * np.minimum(1, t / .005), .2, .08))
# --- five effects in the same voices (2026-12-28), for the ones that were shrill, harsh or dull
def put(o, x, at): i = int(at * SR); n = min(len(x), len(o) - i); o[i:i + n] += x[:n]
def key(m, s=.9, d=6.):  # a kalimba note, by its place on a piano (72 = C5)
    t = T(s); f = 440 * 2 ** ((m - 69) / 12); return (np.sin(2 * PI * f * t) * np.exp(-t * d) + .25 * np.sin(4 * PI * f * t) * np.exp(-t * d * 1.8) + .08 * np.sin(2 * PI * f * 5.4 * t) * np.exp(-t * 60) + .2 * np.sin(PI * f * t) * np.exp(-t * d * 2)) * np.minimum(1, t / .004)
def horn(m, s, bend=0., wah=0.):  # a toy horn: round, a little nasal, never loud at the top
    t = T(s); f = 440 * 2 ** ((m - 69 + bend * (t / s) ** 1.5) / 12) * (1 + .006 * np.sin(2 * PI * 6 * t) * np.clip(t / .2, 0, 1)); p = ph(f)
    b = .55 + .45 * np.sin(PI * np.clip(t / s, 0, 1)) if wah else 1.; return sum(np.sin(p * h) * g * (b if h > 2 else 1) for h, g in ((1, 1), (2, .55), (3, .3), (4, .14), (5, .07))) * np.clip(t / .03, 0, 1) * np.clip((s - t) / .06, 0, 1)
def bubble(a, b, d): return glide(a, b, d)
# fanfare: "ta-ta-ta-taaa!" with bubbles rising through the last chord
o = np.zeros(int(1.9 * SR)); [put(o, .8 * key(m), a) for m, a in ((67, 0), (72, .11), (76, .22))]
[put(o, g * key(m, 1.4, 3.2), .36 + i * .012) for i, (m, g) in enumerate(((60, .7), (67, .6), (72, .8), (76, .7), (79, .8), (84, .5)))]
put(o, .35 * horn(72, .5), .36); put(o, .28 * horn(76, .5), .36); [put(o, .16 * bubble(500 + 130 * i, 900 + 160 * i, .09), .55 + i * .1) for i in range(6)]
[put(o, .25 * key(m, .7, 7), .62 + i * .09) for i, m in enumerate((84, 88, 91, 96))]; save("fanfare", room(low(o, 6000), .5, .16), .2)
# a big fish: bubbles run up, then two happy chords
o = np.zeros(int(1.5 * SR)); [put(o, .45 * bubble(260 * 1.16 ** i, 420 * 1.16 ** i, .1), i * .055) for i in range(6)]
[put(o, .7 * key(m), .36 + i * .01) for i, m in enumerate((65, 69, 72))]; [put(o, .8 * key(m, 1., 4), .52 + i * .01) for i, m in enumerate((65, 72, 77, 81))]; [put(o, .22 * key(m, .6, 8), .74 + i * .08) for i, m in enumerate((84, 89, 93))]
save("bigcatch", room(low(o, 6000), .4, .15), .2)
# the ferry leaves: a soft "toot-toot!" and a few notes that hop after it
o = np.zeros(int(1.6 * SR)); [(put(o, .5 * horn(60, d), a), put(o, .42 * horn(64, d), a), put(o, .3 * horn(67, d), a)) for a, d in ((0, .16), (.24, .42))]
[put(o, .4 * key(m, .7, 7), .72 + i * .1) for i, m in enumerate((72, 76, 79, 84))]; save("toot", room(low(o, 3500), .4, .14), .2)
# caught: a boop on the nose and a toy horn that gives up ("wah-waaah"): funny, not a punishment
o = np.zeros(int(1.25 * SR)); t = T(.2); put(o, .9 * np.sin(ph(260 * (1 + .8 * np.exp(-t * 35)))) * np.exp(-t * 18), 0); put(o, .55 * horn(63, .2, -.4, 1), .14); put(o, .6 * horn(60, .6, -2.4, 1), .4)
save("caught", room(low(o, 2600), .35, .12), .15)
# the box is home: a soft thump on the cushion and two glad notes
o = np.zeros(int(.75 * SR)); t = T(.25); put(o, (np.sin(ph(80 + 120 * np.exp(-t * 32))) * np.exp(-t * 15) + .5 * low(rg.normal(size=len(t)), 500) * np.exp(-t * 28)) * np.minimum(1, t / .003), 0)
put(o, .45 * key(67, .5, 9), .09); put(o, .5 * key(72, .6, 8), .18); save("boxhome", room(o, .3, .12), .12)
