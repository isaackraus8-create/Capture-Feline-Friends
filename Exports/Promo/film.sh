# bash film.sh <name> <seconds> [sheet cols] : films the Studio game view into $T (a folder outside OneDrive) while nobody uses the computer, then a contact sheet (6 pictures a second)
cd "$(dirname "$0")"; T="${T:-C:/Users/micha/AppData/Local/Temp/claude/s/622067788846/scratchpad/takes}"; mkdir -p "$T"
FF="/c/Users/micha/AppData/Local/Overwolf/Extensions/ncfplpkmiejjaklknfnkgcpapnhkggmlcppckhcb/319.0.2/obs/bin/64bit/ffmpeg.exe"
I="powershell -NoProfile -ExecutionPolicy Bypass -File idle.ps1"; idle(){ $I -need 0 -max 0 | sed 's/idle \([0-9]*\).*/\1/'; }
[ "$(idle)" -lt 12 ] && { echo "IN USE, not filmed"; exit; }
rm -rf "$T/$1"; ./Rec.exe "$T/$1" $2 286 196 1358 812; s=${2%.*}
[ "$(idle)" -lt "$s" ] && { rm -rf "$T/$1"; echo "SPOILED, deleted"; exit; }
"$FF" -v error -y -framerate 60 -i "$T/$1/%05d.jpg" -vf "select='not(mod(n\,${EV:-15}))',scale=318:-2,tile=${3:-6}x${ROWS:-8}" -frames:v 1 "$T/_$1.jpg" 2>&1 | tail -2; echo ok
