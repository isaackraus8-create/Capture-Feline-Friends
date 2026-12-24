# The bat's two sounds (2026-12-23): a soft whoosh and a wooden, cartoon "bonk". Run with Blender's python -> out/bat_swing.wav, out/bat_bonk.wav
import numpy as np, os, wave
SR = 44100; HERE = os.path.dirname(os.path.abspath(__file__)); rg = np.random.default_rng(4)
def save(n, s): s = s / np.abs(s).max() * .8; w = wave.open(os.path.join(HERE, "out", n), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s * 32767).astype("<i2").tobytes()); w.close()
n = int(.42 * SR); t = np.arange(n) / SR; x = rg.normal(size=n); o = np.zeros(n); lo = bp = 0.0       # noise through a filter that sweeps up and down
for i in range(n): f = 2 * np.sin(np.pi * (380 + 1500 * np.exp(-((t[i] - .17) / .075) ** 2)) / SR); lo += f * bp; hi = x[i] - lo - .55 * bp; bp += f * hi; o[i] = bp
save("bat_swing.wav", o * np.exp(-((t - .17) / .085) ** 2))
n = int(.5 * SR); t = np.arange(n) / SR; ph = lambda f0, f1, k: 2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * k)) / SR
s = np.sin(ph(520, 235, 38)) * np.exp(-t * 15) + .45 * np.sin(ph(1240, 610, 45)) * np.exp(-t * 28) + .2 * np.sin(ph(2100, 1500, 60)) * np.exp(-t * 55) + .12 * rg.normal(size=n) * np.exp(-t * 160)
save("bat_bonk.wav", s * np.minimum(1, t / .0015) * np.clip((.5 - t) / .1, 0, 1)); print("ok")
