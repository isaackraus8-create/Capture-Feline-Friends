#!/bin/bash
# hm.sh file [names...] : builds and exports a furniture file and draws its sheet
f=$1; shift; "/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -t 3 --factory-startup -P $f.py -- "$@" --sheet </dev/null > out/$f.log 2>&1; grep -E "Error|File .*home|KIT|WARN|SHEET" out/$f.log | cut -c1-900
