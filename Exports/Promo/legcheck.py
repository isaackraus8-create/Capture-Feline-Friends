# all given cats mid-stride, seen from the front, to check the paws come apart.  -- out.png before|after ids...
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import stage; from stage import *
a=sys.argv[sys.argv.index("--")+1:]; stage.part_legs=lambda o:None
if a[1]=="before": stage.CATS=os.path.join(stage.CATS,"legs_before")
reset(); ground(); sky(light=(.8,.88,1,1.1)); sun()
S={**legs((.55,.05),(-.45,.25),(-.4,.1),(.45,.2)),"Head":(-.15,0,0)}; n=8
for i,c in enumerate(a[2:]): cat(c,((i%n-(n-1)/2)*3.3,(i//n)*9,(i//n)*3.4),12,4,S)
camera((0,-26,3.6),(0,0,3.4),30); render(os.path.abspath(a[0]),2000,1000,24)
