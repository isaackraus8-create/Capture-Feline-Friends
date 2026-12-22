# one.sh id : build one cat, then face (f2) + three-quarter/side heads (z1) + side view beside the sheet (p1), at once
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; EX=--norender bash run.sh 1 $1 | cut -c1-200
export REF="C:/Users/pinky/.claude/projects/C--Users-pinky-OneDrive-Documents-GitHub-Capture-Feline-Friends/635cb515-3fb9-4646-a8dd-17047bdb5d88/tool-results/image-1b9acbd5baf23b49ebe07229c8aba6cde407ac9029bcbbd1ed4f9645263b4dfd.webp"
(N=600 PER=1 "$B" -b -P frontview.py -- renders/f2.png $1 2>&1 | grep -A5 Trace) & (DIST=1.5 BACK=.1 "$B" -b -P eyeview.py -- renders/z1.png $1 2>&1 | grep -A5 "Trace") & ("$B" -b -P profile.py -- renders/p1.png $1 2>&1 | grep -A5 Trace) & wait
