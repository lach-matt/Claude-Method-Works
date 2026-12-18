#!/bin/sh
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek || exit 1
./job.sh cand_1A_k out/cand.log python3 cand.py 1A 'V~kc!k'
./job.sh wpd_1A_V0x out/wpd.log python3 wpd.py 1A "r/cov_1A_cand_1A_VL4~kc_x1.npz" 1.01
./job.sh kel_1A_d1c out/kelley.log python3 r1ca.py 1A --d0 1 --kelley 8 --knots c --tag kel_d1_kc
./qcase.sh 2A 'VL4~kc'
./job.sh wpd_2A_V0x out/wpd.log python3 wpd.py 2A "r/cov_2A_cand_2A_VL4~kc_x1.npz" 1.01
echo "$(date '+%m-%d %T') q6 done" >> /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek/jobs.log
