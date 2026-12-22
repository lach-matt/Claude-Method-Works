#!/bin/sh
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek
cd $W || exit 1
echo "$(date '+%m-%d %T') q10 start (selftests on the final code; K2 at 2A; V0c at 1S, 2S)" >> jobs.log
./job.sh t_final_full out/t_wpek_final_full.log python3 t_wpek.py
./job.sh t_final_kelley out/t_wpek_final_kelley.log python3 t_wpek.py kelley
./job.sh t_final_wpd out/t_wpek_final_wpd.log python3 t_wpek.py wpd
./job.sh kel_2A_d2 out/kelley.log python3 r1ca.py 2A --d0 2 --kelley 12 --knots n --tag kel_d2_kn
[ -f r/r1ca_2A_kel_d2_kn.npz ] && ./job.sh mkphi_2A_K2 out/mkphi.log python3 mkphi.py 2A r/r1ca_2A_kel_d2_kn.npz r/phi_2A_K2.npz 1.0
[ -f r/phi_2A_K2.npz ] && (cd ev && ./evq.sh K2 "$W/r/phi_%c_K2.npz" 2A)
./job.sh mkphic_1S out/mkphi.log python3 mkphi.py 1S 'r/cov_1S_cand_1S_V~kc_x1.npz' r/phi_1S_V0c.npz 1.0121
(cd ev && ./evq.sh V0c "$W/r/phi_%c_V0c.npz" 1S)
./job.sh mkphic_2S out/mkphi.log python3 mkphi.py 2S 'r/cov_2S_cand_2S_V~kc_x1.npz' r/phi_2S_V0c.npz 1.0272
(cd ev && ./evq.sh V0c "$W/r/phi_%c_V0c.npz" 2S)
echo "$(date '+%m-%d %T') q10 done" >> $W/jobs.log
