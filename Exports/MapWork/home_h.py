# The televisions and fridges once more (owner's pictures of 2026-12-27: border round the picture, gaps round the fridge's doors). Run: bash hm.sh home_h
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, home_a, home_d
from homekit import homemain
kit.TINT = True
if os.environ.get("OPEN"): home_d.MK = {k: home_d.opened(f) for k, f in home_d.MK.items() if k[:6] == "Fridge"}
if __name__ == "__main__": homemain("home_h", {**{k: f for k, f in home_a.MK.items() if k[:2] == "Tv"}, **{k: f for k, f in home_d.MK.items() if k[:6] == "Fridge"}}, cols=4, px=420, views=((28, 26),))
