import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, home_d, home_a
from homekit import homemain
kit.TINT = True
if __name__ == "__main__": homemain("home_t", dict(SofaCozy=lambda: home_a.sofa(1), FridgeCozy=lambda: home_d.fridge(1), SofaBasic=lambda: home_a.sofa(0)))
