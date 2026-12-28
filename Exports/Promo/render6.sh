# TAKES=<folder> bash render6.sh [video] : cut6.py + music6.py -> Previews/TikTok_<video>.mp4 and _NoMusic (1080x1920, 60 fps).  First once: python cut6.py logo
cd "$(dirname "$0")"; PY="/c/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe"; FF="/c/Users/micha/AppData/Local/Overwolf/Extensions/ncfplpkmiejjaklknfnkgcpapnhkggmlcppckhcb/319.0.2/obs/bin/64bit/ffmpeg.exe"; O=../../Previews
one(){ "$PY" cut6.py $1 & a=$!; "$PY" music6.py $1 && wait $a || return 1
 for x in "mix " "game _NoMusic"; do set -- $1 $x; "$FF" -nostdin -v error -y -i "$TAKES/v_$1.mp4" -i "$TAKES/$1_$2.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$O/TikTok_$1$3.mp4" || return 1; done; }
for v in ${@:-House Fishing Zones}; do one $v & done; wait
