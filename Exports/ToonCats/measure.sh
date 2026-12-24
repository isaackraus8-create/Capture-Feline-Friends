grep -h "^TOON\|FAILED\|Error" out/log/*.log | grep -v "^SIT" | awk '/^TOON/{print $7,$2,$3,$5,$0; next}{print}' | cut -c1-260 | sort -rn | head -${1:-30}
