# The next five badges' pictures (2026-12-28), made like the first five: out/ui/badge_<name>.png, a sheet in badge_sheet2.png. blender -b --factory-startup -P badges2.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import badges; from badges import *
NIGHT = dict(col="4A4168", hi="6E6496", lo="352D50")
def thief(q): # a kitten with a burglar's mask
    kitten(q, GREY); q.ball((1.2, .87, .40), (0, 0, .08), sub=4, **NIGHT)
    for a in (-1, 1):
        q.ball((.25, .1, .27), (a * .42, -.76, .08), sub=3, col="white", hi="white", lo="white"); q.ball((.15, .08, .2), (a * .42, -.84, .06), sub=3, col="iron", hi="iron", lo="iron_lo"); q.ball(.065, (a * .42 + .05, -.92, .14), sub=2, col="white", hi="white", lo="white")
def burglar(m): # hugging a stolen box
    put(m, thief, at(0, .2, .55, 1.12)); m.box((2.5, 1.7, 1.7), (0, 0, -2.2), bevel=.12, **CARD); m.box((.5, 1.74, 1.74), (0, 0, -2.22), bevel=.04, col="F8DDB4", hi="FFF0D8", lo="E9C795")
    pawp(m, .6, (0, -.9, -1.65), h=.12, n=12, **PI_); [hand(m, a * .9, -.9, -.5, GREY, .32) for a in (-1, 1)]
def collector(m): # three friends in a heap
    put(m, lambda q: kitten(q, WHITE, True), at(0, .8, .95, 1.05)); put(m, lambda q: kitten(q, ORANGE), at(-.95, -.2, -.75, 1.0, (0, -.1, 0))); put(m, lambda q: kitten(q, GREY, True), at(1.0, -.4, -.85, .95, (0, .1, 0)))
def home(m): # in front of its own house
    put(m, house, at(0, 1.2, .35, 1.6)); put(m, lambda q: kitten(q, ORANGE, True), at(.25, -1.0, -1.15, .85)); put(m, heart, at(-1.35, -1.3, -1.35, .5, (0, -.2, 0)))
def angler(m): # its fishing cup
    put(m, lambda q: kitten(q, WHITE, True), at(0, .7, 1.15, .98)); put(m, trophy, at(0, -.7, -1.35, 1.25)); put(m, bigfish, at(.05, -1.7, -.75, .52, (0, -.12, 0)))
def secret(m): # peeking over a crystal ball
    put(m, lambda q: kitten(q, dict(col="8E7BD8", hi="C4B4FF", lo="6450A8")), at(0, .7, .85, 1.05)); put(m, orb, at(0, -.6, -1.15, 1.15)); [put(m, lambda q: hand(q, 0, 0, 0, dict(col="8E7BD8", hi="C4B4FF", lo="6450A8")), at(a * .95, -1.0, -.45)) for a in (-1, 1)]
    [put(m, sparkle, at(x, -1.0, z, s)) for x, z, s in ((-1.65, -.9, .34), (1.7, .2, .34))]
L2 = [("burglar", burglar, (.86, .84, 1), (.36, .34, .70)), ("collector", collector, (.88, 1, .98), (.20, .74, .74)), ("home", home, (1, .97, .86), (.98, .56, .42)), ("angler", angler, (.86, .96, 1), (.20, .50, .90)), ("secret", secret, (.93, .84, 1), (.30, .16, .50))]
if __name__ == "__main__": make(L2, "badges2_big", "badge_sheet2")
