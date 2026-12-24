#!/bin/bash
# kit.sh Id... : solves the resting poses of these cats again (without rebuilding them), then draws and measures them
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; P="/c/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe"
for c in "$@"; do ( for f in rest sit; do "$B" -b -t 2 --factory-startup -P $f.py -- $c < /dev/null 2>&1 | grep -E "FAIL|Error|^SIT"; done; "$P" rests.py $c > /dev/null; "$B" -b -t 2 --factory-startup -P kitlook.py -- $c < /dev/null 2>&1 | grep -E "SKIN|Error" ) & done; wait
