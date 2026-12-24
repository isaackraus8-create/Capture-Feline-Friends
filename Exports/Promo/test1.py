import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from stage import *
reset(); ground(); sky(light=(.65,.78,1,.9)); sun()
cat("CloverKitten",(-9,0,0),20,4,"Sit"); cat("Mother_CatMeadow",(3,8,0),0,10,GALLOP,"angry","MouthSnarl"); cat("FernCat",(-4,0,0),30,4,GATHER,"happy","MouthOpen"); cat("HoneybeeCat",(0,0,0),30,4,POUNCE,"open","MouthOpen",ground=False); cat("WildflowerCat",(4,0,0),20,4,STANDUP,"happy"); cat("AcornCat",(8,0,0),30,4,TROT)
kid((12,0,0),-20,pose=dict(ArmL=(175,0,10),ArmR=(175,0,10),LegL=(50,0,20),LegR=(-40,0,60)),lean=8); prop("BoxCommon",(12,-.8,6)); prop("OakMid",(-16,12,0)); prop("CliffA",(0,40,0)); kid((16.5,0,0),0,face="happy",shirt="ff7fb0")
camera((0,-24,8),(2,0,3.5),30); render(os.path.join(HERE,"out","test1.png"),1600,800,48)
