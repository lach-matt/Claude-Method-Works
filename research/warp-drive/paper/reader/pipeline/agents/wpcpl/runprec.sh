#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpl/code
for spec in "1 1A -0.300516,0.232,-0.5" "2 2A -0.819645,-0.248,-0.5" "1 1S 0.744248,0.417567,-0.5" "2 2S -0.661715,0.621,-0.5"; do
  set -- $spec
  ../job.sh /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpl/logs/precv_$2.log 2400 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpl/vm.py precv.py $1 $2 $3 8,10,12
done
