# All older furniture once more, with the colour family players can change (kit.TINT, owner request 2026-12-27). home_f.py has the new
# pieces and the repaired ones, home_d.py the food. Run: PART=1 bash hm.sh home_g (parts 1 to 3)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, home_a, home_b, home_c, home_d, home_f
from homekit import homemain
ALL = {}
for d in (home_a.MK, home_b.MK, {**home_c.ONE, **home_c.SETS, **home_c.SM}, home_d.MK): ALL.update(d)
ALL = {k: f for k, f in ALL.items() if k[:4] != "Food" and k not in home_f.MF}
p = int(os.environ.get("PART", 1)); names = list(ALL); n = -(-len(names) // 3)
if __name__ == "__main__": kit.TINT = True; homemain("home_g%d" % p, {k: ALL[k] for k in names[(p - 1) * n:p * n]}, cols=12, px=190, views=((28, 26),))
