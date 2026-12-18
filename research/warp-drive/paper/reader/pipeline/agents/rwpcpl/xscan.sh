#!/bin/bash
# R-WP-CPL: the precision measurement of WP-CPL s4.1 repeated at other x (case 2S, its (t, s) of precv, k = 10)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/code
for x in -0.95 -0.75 -0.25 -0.05; do
  bash /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/job.sh /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/logs/xscan_2S.log 900 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/vm.py precv.py 2 2S -0.661715,0.621,$x 10
done
echo "$(date -u +%FT%TZ) xscan done" >> /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/logs/xscan_2S.log
