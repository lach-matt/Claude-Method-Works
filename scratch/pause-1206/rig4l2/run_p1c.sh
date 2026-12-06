for C in 1S 2S 1A 2A; do
  python3 part1c.py $C -1 1 0.02 -1,1 glob > part1c_${C}_glob.log 2>&1
  echo "$(date +%T) $C glob rc $?" >> part1c.done
done
