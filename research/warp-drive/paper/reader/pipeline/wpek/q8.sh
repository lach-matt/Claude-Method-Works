#!/bin/sh
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek
cd $W || exit 1
echo "$(date '+%m-%d %T') q8 start (2A V0c = V0 x 1.0225 through the evaluator; qcase 1S V~kc; wpd 1S)" >> jobs.log
./job.sh t_wpd out/t_wpd.log python3 t_wpek.py wpd
./job.sh mkphic_2A out/mkphi.log python3 mkphi.py 2A 'r/cov_2A_cand_2A_VL4~kc_x1.npz' r/phi_2A_V0c.npz 1.0225
(cd ev && ./evq.sh V0c "$W/r/phi_%c_V0c.npz" 2A)
./qcase.sh 1S 'V~kc'
[ -f 'r/cov_1S_cand_1S_V~kc_x1.npz' ] && ./job.sh wpd_1S_V0x out/wpd.log python3 wpd.py 1S 'r/cov_1S_cand_1S_V~kc_x1.npz' 1.01
echo "$(date '+%m-%d %T') q8 done" >> $W/jobs.log
