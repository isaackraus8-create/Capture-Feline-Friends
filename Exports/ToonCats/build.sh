#!/bin/bash
# build.sh N ids... : only the models and their pictures (no poses), N at a time
n=$1; shift; export B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" EX
b1() { "$B" -b -t 2 --factory-startup -P toon.py -- $1 $EX > out/log/$1.log 2>&1 < /dev/null; grep -E "^TOON|FAILED|Error" out/log/$1.log | tail -3 | cut -c1-60; }
export -f b1; printf '%s\n' "$@" | xargs -P $n -I{} bash -c 'b1 {}'
