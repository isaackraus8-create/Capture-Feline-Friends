# bash safetake.sh <name> <seconds> <sheet args>: films only while the computer isn't used, and deletes the take if someone touched it meanwhile
cd "$(dirname "$0")"; I="powershell -NoProfile -ExecutionPolicy Bypass -File idle.ps1"; a=$($I -need 0 -max 0 | sed 's/idle \([0-9]*\).*/\1/')
[ "$a" -lt 12 ] && { echo "IN USE, not filmed"; exit; }
bash take.sh "$@"; b=$($I -need 0 -max 0 | sed 's/idle \([0-9]*\).*/\1/'); [ "$b" -lt "${2%.*}" ] && { rm -r "rec/$1" rec/_s.jpg; echo "SPOILED, deleted"; exit; }; mv rec/_s.jpg "rec/_v_$1.jpg"; echo "ok idle $b"
