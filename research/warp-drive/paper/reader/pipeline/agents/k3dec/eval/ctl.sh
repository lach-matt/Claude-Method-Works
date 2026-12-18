#!/bin/sh
# K3-DEC control: R-PREFLIGHT's rc7cr.sh as recorded (same program md5 265be42a, same env, same G0L_XL as mk6.log's RC7cr line),
# run in S/k3dec/eval only; PT raised to 5700 s (< 100 min) for the present load.  usage: ctl.sh
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/k3dec/eval || exit 1
ulimit -v 2500000   # after the 02:21 incident
export PT=5700 C27_PY=levelM_pf7c.py PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export G0V_TH=${CTL_TH:-0.625,0.6875,0.75} G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=${CTL_SPL:-0.99,0.9,0.8}
K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan
G="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4we/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
XL=0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.2,0.25,0.26,0.27,0.28,0.29,0.3,0.31,0.32,0.33,0.34,0.35,0.4,0.45,0.5,0.534669388,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95
./pf.sh 1 -2.0 1e-5 ${CTL_SUF:-CTL} "PF_K3T=$K/L_1A.json PF_K3FAC=1 PF_CELLF=1 PF_GRES=$G PF_TAU=step,tau,opt,strip,corner,tauw G0L_XL=$XL PF_HMAX=0.0007499894532733134 PF_R22=0.0033022092460338335 PF_R22Q=0.05782046592022565 PF_G1X=1.02"
