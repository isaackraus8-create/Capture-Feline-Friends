# The pieces of home_a, home_b, home_d and home_out changed on 2026-12-26 (owner's fix list), as one small upload. Run: bash hm.sh home_e
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import home_d, home_out
from homekit import homemain
MK = {k: f for k, f in home_d.MK.items() if k[:2] == "Tv" or k[:3] == "Tub" or k[:6] in ("Toilet", "Counte") or k[:4] in ("Sink", "Food")}
MK.update({k: f for k, f in home_out.OUT.items() if k[:7] == "Doorway"})
if os.environ.get("OPEN"): MK = {k: home_d.opened(f) for k, f in MK.items() if k[:4] != "Food"}
if __name__ == "__main__": homemain("home_e", MK, cols=6, px=330, views=((28, 40),))
