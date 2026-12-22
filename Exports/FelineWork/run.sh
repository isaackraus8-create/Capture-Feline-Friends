#!/bin/bash
# run.sh N ids... : builds cats in N Blender processes
n=$1; shift; printf '%s\n' "$@" | xargs -P $n -I{} sh -c '"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -P build.py -- {} '"$EX"' > out/{}.log 2>&1; grep -E "^BUILT|FAILED|Error|line [0-9]+" out/{}.log | tail -6'
