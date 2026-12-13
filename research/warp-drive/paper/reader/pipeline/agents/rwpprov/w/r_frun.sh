#!/bin/bash
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/cons/wpf
WPPROV_STORE=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/p1Acopy WPPROV_CASE=1A WPPROV_TRACE=60 WPPROV_ACCT=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/out_r/wpf_p1A_acct.json /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/job.sh r_wpf_p1A.log 2400 python3 wpfrun.py 1 A
mv out /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/out_r/wpf_p1A
WPPROV_STORE=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/p1Acopy WPPROV_CASE=1A WPPROV_TRACE=60 WPPROV_VARPI_POINT=1 WPPROV_ACCT=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/out_r/wpf_p1A_pt_acct.json /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/job.sh r_wpf_p1A_pt.log 2400 python3 wpfrun.py 1 A
mv out /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/out_r/wpf_p1A_pt
echo ALLDONE >> /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpprov/w/logs/r_wpf_p1A_pt.log
