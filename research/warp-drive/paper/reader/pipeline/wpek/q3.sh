#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek || exit 1
B=r/cov_1A_cand_1A_VL4~kc_x1.npz
./job.sh r2_1A_B0 out/r2.log python3 r2check.py 1A "$B" own,d1,d2,pt8 chol
./job.sh r2_1A_B0x out/r2.log python3 r2check.py 1A "$B" own 1.01
./job.sh r2_1A_R1pt out/r2.log python3 r2check.py 1A wpe:t pt8
./job.sh mkphi_1A out/mkphi.log python3 mkphi.py 1A "$B" r/phi_1A_B0.npz 1.0
./job.sh mkphix_1A out/mkphi.log python3 mkphi.py 1A "$B" r/phi_1A_B0x.npz 1.01
