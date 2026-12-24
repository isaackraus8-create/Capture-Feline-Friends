#!/bin/bash
# sh.sh out.png ids... : review sheet of already rendered cats
o=$1; shift; "/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -t 1 --factory-startup -P sheet.py -- "$o" "$@" < /dev/null 2>&1 | grep Error
