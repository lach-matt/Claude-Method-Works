#!/bin/bash
# WP-L4 (resumed), 05:43: replaces chain11c (stopped after st5 passed 61/61: its timeout would have cut the C_f slice under
# today's load).  One job at a time: val6lie (reference-side negative controls of val6's W); vcf negative controls with
# the fast phic at x-node 2; a C_f slice of 12 cells (fast phic) on tB2f12 + verify.
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
J=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/job.sh; L=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/logs; M=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/wpd5/wpd.py; R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/runs/tB2f12
$J $L/val6lie.log 900 python3 val6lie.py $M/val6lie.json
$J $L/vcf_neg.log 900 python3 vcf.py $M/vcf_neg_q5f.json P1 --xi 2 --mutant drop_q5 --phic fast
$J $L/vcf_neg.log 900 python3 vcf.py $M/vcf_neg_mu7f.json P1 --xi 2 --mu 1e-7 --phic fast
$J $L/e2e_cff12.log 3600 python3 $W cf $R 2 1
$J $L/e2e_cff12.log 300 python3 $W verify $R
echo "$(date -u +%FT%TZ) chain12 done" >> $L/chain12.done
