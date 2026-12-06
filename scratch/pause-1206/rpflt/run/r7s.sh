#!/bin/sh
# R-PREFLIGHT: C7p (1, D*) re-run on levelM_pf7.py, restricted to the rule row's (theta, theta2, split) and both s_b of the
# rule and same-floor rows, with the four list maxima set to C7p's recorded list values (the R5 device), so the rows
# should equal the full rule's. usage: r7s.sh
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpflt/run || exit 1
export PT=3300 C27_PY=levelM_pf7.py PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export G0V_TH=0.8125 G0V_TH2=0.1 G0V_SB=1e-3,3e-4 G0V_SPL=0.95
K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan
G="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1D_v4we/s1_sub2x_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2x.npz"
XL=$(python3 -I mk6.py /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run/levelV_s1_4_-1.1_vq_dDK_KF1.json 2>>mk6.log)
echo "$(date +%T) RC7s G0L_XL=$XL" >> mk6.log
./pf.sh 1 -1.1 1e-6 RC7s "PF_K3T=$K/L_1S.json PF_K3FAC=1 PF_CELLF=1 PF_GRES=$G PF_TAU=step,tau,opt,strip G0L_XL=$XL PF_HMAX=0.0001735535883185363 PF_R22=0.001119341754762738 PF_R22Q=0.03402994242583593 PF_G1X=1.02"
