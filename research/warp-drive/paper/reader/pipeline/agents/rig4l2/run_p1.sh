for C in 2S 2A 1S 1A; do
  [ -f part1_$C.json ] && continue
  python3 part1.py $C 8 > part1_$C.log 2>&1
  echo "$(date +%T) $C rc $?" >> part1.done
done
