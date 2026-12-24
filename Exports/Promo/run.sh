# bash run.sh [draft] scene... : renders the scenes, two Blenders at a time
cd "$(dirname "$0")"; m=""; [ "$1" = draft ] && { m=draft; shift; }; printf '%s\n' "$@" | xargs -P 2 -I{} sh -c '"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -t 5 --factory-startup -P scenes.py -- {} '"$m"' 2>&1 | grep -E "Error:|line [0-9]+, in|RENDERED"'
