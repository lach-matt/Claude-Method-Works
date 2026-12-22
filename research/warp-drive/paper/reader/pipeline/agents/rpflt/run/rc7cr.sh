#!/bin/sh
# R-PREFLIGHT: fallback RC7c restricted to the theta/split of C7p's rule, same-floor and front rows (theta2 .03, s_b 3e-4),
# list maxima set to C7p's recorded values (the R5 device), so each kept row equals the full rule's row. usage: rc7cr.sh
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpflt/run || exit 1
export PT=3300 C27_PY=levelM_pf7c.py PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export G0V_TH=0.625,0.6875,0.75 G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.99,0.9,0.8
K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan
G="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4we/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
XL=$(python3 -I mk6.py /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run/levelV_s1_4_-2.0_vq_dDK_KF1.json 2>>mk6.log)
echo "$(date +%T) RC7cr G0L_XL=$XL" >> mk6.log
./pf.sh 1 -2.0 1e-5 RC7cr "PF_K3T=$K/L_1A.json PF_K3FAC=1 PF_CELLF=1 PF_GRES=$G PF_TAU=step,tau,opt,strip,corner,tauw G0L_XL=$XL PF_HMAX=0.0007499894532733134 PF_R22=0.0033022092460338335 PF_R22Q=0.05782046592022565 PF_G1X=1.02"
