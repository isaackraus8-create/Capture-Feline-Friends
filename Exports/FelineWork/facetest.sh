# facetest.sh ids... : builds (3 at a time), then faces from the front (f2) and sides (p1) at once
EX=--norender bash run.sh 3 "$@" | cut -c1-100; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; export PER=${PER:-3}
("$B" -b -P frontview.py -- renders/f2.png "$@" 2>&1 | grep -A5 Trace) & ("$B" -b -P profile.py -- renders/p1.png "$@" 2>&1 | grep -A5 Trace) & wait
