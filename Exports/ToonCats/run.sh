#!/bin/bash
# run.sh N ids... : builds cats in N Blender processes
n=$1; shift; mkdir -p out/log; printf '%s\n' "$@" | xargs -P $n -I{} sh -c '"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -t 3 -P toon.py -- {} '"$EX"' > out/log/{}.log 2>&1; grep -E "^TOON|FAILED|Error|line [0-9]+, in" out/log/{}.log | tail -8'
