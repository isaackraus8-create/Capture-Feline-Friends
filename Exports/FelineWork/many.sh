#!/bin/bash
# many.sh ids... : builds the cats three at a time and renders a strip of each (renders/s_<Id>.png)
W="$(cygpath -m "$PWD")"; export W; printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; "$B" -b -P build.py -- {} --norender > out/{}.log 2>&1; if grep -q "^BUILT" out/{}.log; then grep "^BUILT" out/{}.log | cut -c1-60; "$B" -b -P strip.py -- "$W/out/{}.glb" "$W/renders/s_{}.png" > out/{}.strip.log 2>&1; else echo "FAILED {}"; grep -A8 Traceback out/{}.log | tail -6; fi'
