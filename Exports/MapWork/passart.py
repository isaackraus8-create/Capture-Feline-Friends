# Picture of the 2x Hatching Speed game pass (512 x 512): a cat box with a bolt and a clock. blender -b --factory-startup -P passart.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icons
from icons import *
render(px=384, ss=2, cols=2, names=["BoxEpic", "Bolt"], out="pass_part")
