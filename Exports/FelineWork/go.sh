# bash go.sh <scratch dir> : build Clover Kitten, then (only if it worked) the head and full-body comparisons with the owner's sheet
EX=--norender bash run.sh 1 CloverKitten | cut -c1-300; if grep -q "^BUILT" out/CloverKitten.log; then grep TUFTS out/CloverKitten.log; bash "$1/view.sh" "$1"; else grep -E "Error|line " out/CloverKitten.log | tail -5; rm -f renders/hc.png renders/full.png; fi; true
