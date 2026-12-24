#!/bin/bash
# poses.sh N ids... : resting poses, sitting pose and name tags of cats that are already built, N at a time (all.sh without the build)
n=$1; shift; export B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
p1() { c=$1; for f in pose rest sit; do "$B" -b -t 2 -P $f.py -- $c > out/log/${f}_$c.log 2>&1 < /dev/null; grep -E "FAIL|Error|^SIT" out/log/${f}_$c.log | cut -c1-160; done; echo "$c done"; }
export -f p1; printf '%s\n' "$@" | xargs -P $n -I{} bash -c 'p1 {}'
