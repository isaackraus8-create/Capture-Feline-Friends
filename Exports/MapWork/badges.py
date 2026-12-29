# The five badges' pictures (2026-12-25, 512 x 512, all inside the circle Roblox cuts out): out/ui/badge_<name>.png, a sheet in badge_sheet.png. blender -b --factory-startup -P badges.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import passes4; from passes4 import *
def welcome(m): # waving, with a heart
    put(m, lambda q: kitten(q, ORANGE, True), at(0, .4, .45, 1.2)); put(m, lambda q: hand(q, 0, 0, 0), at(1.55, -.5, .55, 1.5)); put(m, heart, at(-.15, -.9, -1.35, .95)); put(m, lambda q: hand(q, 0, 0, 0), at(-1.15, -1.25, -1.15))
def friend(m): # the first cat in its box, with a heart
    put(m, lambda q: kitten(q, GREY), at(0, .1, .5, 1.0)); catbox(m, CARD); [hand(m, a * .78, -.95, -.42, GREY, .28) for a in (-1, 1)]; put(m, heart, at(1.45, -1.3, .75, .55, (0, .2, 0)))
def fishing(m): # a big fish in its paws
    put(m, lambda q: kitten(q, WHITE, True), at(0, .5, .85, 1.1)); put(m, bigfish, at(0, -.7, -1.0, 1.15, (0, -.12, 0))); put(m, lambda q: hand(q, 0, 0, 0, WHITE), at(-.75, -1.35, -.45, 1.1)); put(m, lambda q: hand(q, 0, 0, 0, WHITE), at(.55, -1.35, -.3, 1.1))
def bigfish(m):
    K = G3("sky"); m.ball((1.3, .5, .78), (-.2, 0, 0), sub=3, **K); block(m, [(.85, 0), (1.75, -.75), (1.5, 0), (1.75, .75)], .3, (0, .15, 0), FRONT, bevel=.1, **K); block(m, [(-.5, .6), (.45, .6), (.35, 1.1), (-.1, 1.05)], .22, (0, .11, 0), FRONT, bevel=.07, **K)
    m.ball((.17, .1, .2), (-.95, -.4, .15), sub=2, col="iron", hi="iron", lo="iron_lo"); m.ball(.06, (-1.0, -.5, .22), sub=1, col="white", hi="white", lo="white"); m.ball((.16, .07, .1), (-.68, -.47, -.15), sub=2, **PI_)
def mama(m): # a big cat with a crown and her kitten
    put(m, lambda q: kitten(q, WHITE, True), at(-.3, .5, .1, 1.35)); put(m, crownic, at(-.3, .3, 1.75, .62)); put(m, lambda q: kitten(q, ORANGE), at(1.05, -1.1, -1.1, .72))
def legend(m): # on a golden star
    put(m, starry, at(0, .9, -.05, 1.75)); put(m, lambda q: kitten(q, WHITE, True), at(0, -.3, -.15, 1.0)); [put(m, sparkle, at(x, -.8, z, s)) for x, z, s in ((-1.6, -1.15, .34), (1.6, -1.2, .34))]
L = [("welcome", welcome, (1, .95, .98), (1, .50, .62)), ("friend", friend, (.90, 1, .88), (.36, .80, .62)), ("fishing", fishing, (.90, 1, 1), (.30, .68, .95)), ("mama", mama, (1, .93, .98), (.62, .45, .93)), ("legend", legend, (1, 1, .88), (1, .66, .25))]
def make(L, big="badges_big", sheet="badge_sheet"):
    icons.ORDER[:] = [(n, f) for n, f, _, _ in L]
    render(px=512, cols=len(L), out=big)
    i = bpy.data.images.load(os.path.join(HERE, "out", "ui", big + ".png")); w, h = i.size; q = np.array(i.pixels[:], np.float32).reshape(h, w, 4); N = 512
    y, x = np.mgrid[0:N, 0:N] / N; d = np.hypot(x - .5, y - .5); t = np.clip(d / .55, 0, 1)[..., None]; an = np.arctan2(y - .5, x - .5); S = []
    def save(a, n): z = bpy.data.images.new("o", a.shape[1], a.shape[0]); z.pixels.foreach_set(np.dstack([a, np.ones(a.shape[:2])]).astype(np.float32).ravel()); z.filepath_raw = os.path.join(HERE, "out", "ui", n + ".png"); z.file_format = "PNG"; z.save()
    k = .84; g = (np.arange(N) - N / 2) / k + N / 2; e = np.clip(np.floor(g).astype(int), 0, N - 2); f = np.clip(g - e, 0, 1); inside = ((g >= 0) & (g < N)).astype(np.float32)
    for c, (n, _, a, b) in enumerate(L):
        o = np.array(a) * (1 - t) + np.array(b) * t; o = np.clip(o + (np.sin(an * 12) > 0)[..., None] * .09 * (1 - t), 0, 1)
        s = q[:, c * N:c * N + N].copy(); s[..., :3] *= s[..., 3:]; s = s[e] * (1 - f)[:, None, None] + s[e + 1] * f[:, None, None]; s = s[:, e] * (1 - f)[None, :, None] + s[:, e + 1] * f[None, :, None]; s *= inside[:, None, None] * inside[None, :, None]
        yy, xx = np.nonzero(s[..., 3] > .5); print("FAR", n, round(float(np.hypot(xx - 256, yy - 256).max()))) # must stay under 256
        o = o * (1 - s[..., 3:]) + s[..., :3]; save(o, "badge_" + n); S.append(np.where((d < .5)[..., None], o, 1))
    save(np.concatenate(S, 1), sheet)
if __name__ == "__main__": make(L)
