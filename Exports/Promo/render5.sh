# bash render5.sh : cut5.py + music5.py + title5.py -> both vertical videos in the takes folder (1080x1920, 60 fps)
set -e; cd "$(dirname "$0")"; export TAKES="${TAKES:-C:/Users/micha/AppData/Local/Temp/claude/s/622067788846/scratchpad/takesV}"
PY="/c/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe"; FF="/c/Users/micha/AppData/Local/Overwolf/Extensions/ncfplpkmiejjaklknfnkgcpapnhkggmlcppckhcb/319.0.2/obs/bin/64bit/ffmpeg.exe"
"$PY" cut5.py frames </dev/null & a=$!; "$PY" music5.py </dev/null & b=$!; wait $a; wait $b
"$PY" title5.py </dev/null; cd "$TAKES"
"$FF" -nostdin -v error -y -framerate 60 -i frames/%05d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1" -c:v libx264 -preset medium -b:v 12M -maxrate 18M -bufsize 22M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv v.mp4
for a in "mix " "game _NoMusic"; do set -- $a; "$FF" -nostdin -v error -y -i v.mp4 -i $1.wav -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart Promo_CuteCats_TikTok$2.mp4; done
"$FF" -nostdin -v error -y -i v.mp4 -vf "select='not(mod(n\,28))',scale=130:-2,tile=15x7" -frames:v 1 _a.jpg; echo done
