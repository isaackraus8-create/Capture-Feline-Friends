B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
("$B" -b -P headcmp.py -- renders/hc.png CloverKitten >"$1/l1" 2>&1)& ("$B" -b -P fullcmp.py -- "$(cygpath -m "$PWD")/out/CloverKitten.glb" "$(cygpath -m "$PWD")/renders/full.png" "$(cygpath -m "$PWD")/../../Screenshots/clover_target_sheet.webp" >"$1/l2" 2>&1)& wait; grep -h -A4 Traceback "$1"/l[12]
