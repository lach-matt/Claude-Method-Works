for C in 2S 2A 1S 1A; do
  [ -f part1b_$C.json ] && continue
  python3 part1b.py $C 0.06 0.002 0 > part1b_$C.log 2>&1
  echo "$(date +%T) $C rc $?" >> part1b.done
done
