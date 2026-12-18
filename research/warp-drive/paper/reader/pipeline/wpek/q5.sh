#!/bin/sh
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek || exit 1
./job.sh t_kelley out/t_wpek_kelley.log python3 t_wpek.py kelley
./job.sh kel_1A_d2 out/kelley.log python3 r1ca.py 1A --d0 2 --kelley 12 --knots n --tag kel_d2_kn
./job.sh cand_1A_t out/cand.log python3 cand.py 1A 'V~kc!t'
[ -f r/r1ca_1A_kel_d2_kn.npz ] && ./job.sh mkphi_1A_K2 out/mkphi.log python3 mkphi.py 1A r/r1ca_1A_kel_d2_kn.npz r/phi_1A_K2.npz 1.0
cd ev && [ -f /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek/r/phi_1A_K2.npz ] && ./evq.sh K2 "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek/r/phi_%c_K2.npz" 1A
echo "$(date '+%m-%d %T') q5 done" >> /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek/jobs.log
