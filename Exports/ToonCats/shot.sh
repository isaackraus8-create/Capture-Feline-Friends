"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -P sheet.py -- renders/$1.png ${@:2} 2>&1 | grep -i "error\|no such"
