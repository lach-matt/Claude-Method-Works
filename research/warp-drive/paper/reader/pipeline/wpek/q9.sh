#!/bin/sh
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek
cd $W || exit 1
echo "$(date '+%m-%d %T') q9 start (qcase 2S V~kc; wpd 2S)" >> jobs.log
./job.sh an7_1S_c2p out/an7.log python3 an7.py 1S 4 wpe:c2p lin,geo,cubv,cub R1c2p
./job.sh an7_2S_c2p out/an7.log python3 an7.py 2S 4 wpe:c2p lin,geo,cubv,cub R1c2p
./qcase.sh 2S 'V~kc'
[ -f 'r/cov_2S_cand_2S_V~kc_x1.npz' ] && ./job.sh wpd_2S_V0x out/wpd.log python3 wpd.py 2S 'r/cov_2S_cand_2S_V~kc_x1.npz' 1.01
echo "$(date '+%m-%d %T') q9 done" >> $W/jobs.log
