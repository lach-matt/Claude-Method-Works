#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig2
echo 10 > /proc/self/autogroup 2>/dev/null
for c in "1 A" "2 A" "1 S" "2 S"; do
  set -- $c
  nice -n 19 python3 validate.py $1 $2 4 2 > val_$1$2.log 2>&1
done
