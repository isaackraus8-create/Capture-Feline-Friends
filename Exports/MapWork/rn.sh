#!/bin/bash
# rn.sh file sheetname names... : draws a review sheet (renders/<sheetname>_part.png), no export
f=$1; export SHEET=$2; shift 2; "/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -t 3 --factory-startup -P $f.py -- "$@" --sheet --noexport </dev/null > out/$SHEET.log 2>&1; grep -E "Error|File .*(zone_d|zone_e|newkit)" out/$SHEET.log | cut -c1-200
