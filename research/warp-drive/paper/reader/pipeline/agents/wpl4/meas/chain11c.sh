#!/bin/bash
# WP-L4 (resumed), replaces chain11a (stopped 04:16: its vcf negative controls used --xi 0, where even the right code is
# below the 3-node float sup at k = 0, so they could not discriminate).  After chain10 (bash 31799), one job at a time:
# selftest of wpd5; a C_f slice of 12 cells (fast phic) on tB2f12 + verify; vcf negative controls at x-node 2 (-0.125),
# whose values are the 3-node maximum for every k, so the right code contains the floats there (vcf_P1.json, vcf_P1f.json)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
while kill -0 31799 2>/dev/null; do sleep 20; done
J=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/job.sh; L=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/logs; M=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/meas
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/wpd5/wpd.py; R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpl4/runs/tB2f12
$J $L/st5.log 900 python3 $W selftest
$J $L/e2e_cff12.log 2400 python3 $W cf $R 2 1
$J $L/e2e_cff12.log 600 python3 $W verify $R
$J $L/vcf_neg.log 1200 python3 vcf.py $M/vcf_neg_q5f.json P1 --xi 2 --mutant drop_q5 --phic fast
$J $L/vcf_neg.log 1200 python3 vcf.py $M/vcf_neg_mu7f.json P1 --xi 2 --mu 1e-7 --phic fast
$J $L/vcf_neg.log 1500 python3 vcf.py $M/vcf_neg_q5.json P1 --xi 2 --mutant drop_q5
$J $L/vcf_neg.log 1500 python3 vcf.py $M/vcf_neg_mu7.json P1 --xi 2 --mu 1e-7
echo "$(date -u +%FT%TZ) chain11c done" >> $L/chain11c.done
