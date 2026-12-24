# python rests.py Id... : joins the sitting pose of sit.py with the other resting poses, writes out/rest_<Id>.txt (for ServerStorage.FelineRest)
import json, sys, os
for c in sys.argv[1:]:
    r = json.load(open("out/log/restj_%s.json" % c) if os.path.exists("out/log/restj_%s.json" % c) else open("out/%s.json" % c))
    if "rest" not in r: print("NO REST", c); continue
    p = [x for x in r["rest"].split("|") if not x.startswith("Sit=")]; open("out/rest_%s.txt" % c, "w").write("|".join([open("out/sit_%s.txt" % c).read()] + p)); print(c, [x.split("=")[0] for x in p])
