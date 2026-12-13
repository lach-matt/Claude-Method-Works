#!/bin/bash
# WP-L4 (resumed): wpd5 with PHI-F's stage-2 sub-batching on the fast-phic C_f path (the 12-cell slice passed 2.4 GB without
# it).  One job at a time: selftest; enable C_f (fast, defaults batch 12, s2batch 1) on tB2f12b; one slice of 12 cells;
# verify; the dense FLOAT containment check of Lambda_4 (108 points, lie5c).
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
J=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/job.sh; L=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/logs; M=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/wpd5/wpd.py; R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/runs/tB2f12b
$J $L/st6.log 900 python3 $W selftest
$J $L/e2e_cff12b.log 300 python3 $W enable $R --cf --cf-phic fast --cf-slice 1
$J $L/e2e_cff12b.log 3600 python3 $W cf $R 2 1
$J $L/e2e_cff12b.log 300 python3 $W verify $R
$J $L/val6dense.log 1500 python3 val6dense.py $M/val6dense.json $M/j1_full6_4.npz
echo "$(date -u +%FT%TZ) chain13 done" >> $L/chain13.done
