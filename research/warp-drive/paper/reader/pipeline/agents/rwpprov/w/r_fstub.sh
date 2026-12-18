#!/bin/bash
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/cons/wpf
[ -e out ] && { echo "out exists, not started"; exit 9; }
env -u WPPROV_STORE -u WPPROV_CASE -u WPPROV_VARPI_POINT /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/job.sh r_wpf_stub.log 2400 python3 wpfrun.py 1 A
mv out /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/out_r/wpf_stub
echo ALLDONE >> /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/logs/r_wpf_stub.log
