#!/bin/bash
# all.sh N ids... : build, resting poses, sitting pose and name tags, N cats at a time
n=$1; shift; mkdir -p out/log; export B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" EX
one() { c=$1; "$B" -b -t 2 -P toon.py -- $c $EX > out/log/$c.log 2>&1; grep -E "^TOON|FAILED|Error" out/log/$c.log | tail -3; "$B" -b -t 2 -P pose.py -- $c > out/log/pose_$c.log 2>&1; grep -E "FAIL|Error" out/log/pose_$c.log; "$B" -b -t 2 -P rest.py -- $SH $c > out/log/rest_$c.log 2>&1; grep -E "FAIL|Error" out/log/rest_$c.log; "$B" -b -t 2 -P sit.py -- $c > out/log/sit_$c.log 2>&1; grep -E "FAIL|Error|^SIT" out/log/sit_$c.log | cut -c1-200; }
export -f one; export SH; printf '%s\n' "$@" | xargs -P $n -I{} bash -c 'one {}'
