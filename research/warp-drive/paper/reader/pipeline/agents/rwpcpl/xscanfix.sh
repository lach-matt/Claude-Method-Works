#!/bin/bash
# R-WP-CPL: the x-scan points of xscan.sh that exceeded 0.199 %, repeated with the corrected gram_top (fixrun/code)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/fixrun/code
for x in -0.75 -0.25; do
  bash /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/job.sh /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/logs/xscanfix_2S.log 900 python3 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/orig/vm.py precv.py 2 2S -0.661715,0.621,$x 10
done
echo "$(date -u +%FT%TZ) xscanfix done" >> /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl/logs/xscanfix_2S.log
