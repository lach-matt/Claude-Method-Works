python3 part1c.py 1S -0.03 0.01 0.001 -1,-0.999 fine > part1c_1S_fine.log 2>&1
echo "$(date +%T) 1S fine rc $?" >> part1c.done
python3 part1c.py 1A -0.35 -0.29 0.001 -1,-0.999 fine > part1c_1A_fine.log 2>&1
echo "$(date +%T) 1A fine rc $?" >> part1c.done
