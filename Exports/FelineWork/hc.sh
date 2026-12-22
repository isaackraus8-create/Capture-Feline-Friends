EX=--norender bash run.sh 1 $1 | cut -c1-600; "/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -P headcmp.py -- renders/hc.png $1 2>&1 | grep -A6 Trace
