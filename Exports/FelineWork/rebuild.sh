B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
bash run.sh 3 $(cat all.txt) > out/eyes.log 2>&1
split -n l/3 all.txt out/part_
for p in out/part_a?; do ( "$B" -b -P pose.py -- $(cat $p) > $p.pose 2>&1; "$B" -b -P tag.py -- $(cat $p) > $p.tag 2>&1 ) & done; wait
for p in out/part_a?; do ( split -l 10 $p $p.v; for q in $p.v??; do "$B" -b -P eyeview.py -- renders/eyes_$(basename $q).png $(cat $q) > $q.log 2>&1; done ) & done; wait; echo ALLDONE >> out/eyes.log
for p in out/part_a?; do ( for q in $p.v??; do PER=5 "$B" -b -P profile.py -- renders/side_$(basename $q).png $(cat $q) >> $q.log 2>&1; done ) & done; wait; echo SIDEDONE >> out/eyes.log
