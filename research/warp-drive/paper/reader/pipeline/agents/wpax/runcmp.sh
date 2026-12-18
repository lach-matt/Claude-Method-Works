#!/bin/bash
# WP-AX: cmpax over the four cases, one job at a time (FLOAT)
X=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpax
cd $X
for c in "1 A" "2 A" "1 S" "2 S"; do
  set -- $c
  bash job.sh logs/cmp.log 1500 python3 run/vm.py code/cmpax.py $1 $2 2 1 1 $((7 + $1)) 2 12 cmp/cmpax.jsonl
done
echo "$(date -u +%FT%TZ) runcmp done" >> logs/cmp.log
