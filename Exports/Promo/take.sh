# bash take.sh <name> <seconds> [sheet args]  - films the Studio game view (its place on the screen is fixed below), then a contact sheet
cd "$(dirname "$0")"; n=$1; s=$2; shift 2; ./Rec.exe "rec/$n" $s 286 196 1358 812 && "/c/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe" sheet2.py $n "$@"
