# bash render3.sh : cut3.py + music3.py + title3.py -> both videos in the takes folder (1080p60)
set -e; cd "$(dirname "$0")"; export TAKES="${TAKES:-C:/Users/micha/AppData/Local/Temp/claude/s/622067788846/scratchpad/takes}"
PY="/c/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe"; FF="/c/Users/micha/AppData/Local/Overwolf/Extensions/ncfplpkmiejjaklknfnkgcpapnhkggmlcppckhcb/319.0.2/obs/bin/64bit/ffmpeg.exe"
P=(); for i in 0 1 2 3; do "$PY" cut3.py frames $i 4 </dev/null & P+=($!); done; "$PY" music3.py </dev/null & P+=($!); for p in ${P[@]}; do wait $p; done
"$PY" title3.py </dev/null; cd "$TAKES"
"$FF" -nostdin -v error -y -framerate 60 -i frames/%05d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -b:v 11M -maxrate 18M -bufsize 22M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv v.mp4
for a in "mix " "game _NoMusic"; do set -- $a; "$FF" -nostdin -v error -y -i v.mp4 -i $1.wav -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart Preview_CaptureFelineFriends$2.mp4; done
"$FF" -nostdin -v error -y -i v.mp4 -vf "select='not(mod(n\,14))*lt(n\,1680)',scale=200:-2,tile=12x10" -frames:v 1 _a.jpg & "$FF" -nostdin -v error -y -ss 28 -i v.mp4 -vf "select='not(mod(n\,10))',scale=200:-2,tile=12x13" -frames:v 1 _b.jpg & wait; echo done
