#!/bin/sh
# K3-DEC scenario run: ctl.sh (R-PREFLIGHT's RC7cr) with the K3 floor table K3_<SC>.json and the x levels XL_<SC>.txt
# (tools/mktables.py); everything else unchanged.  usage: sc.sh SC
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/k3dec/eval || exit 1
ulimit -v 2500000   # after the 02:21 incident
SC=$1; [ -f K3_$SC.json ] && [ -f XL_$SC.txt ] || { echo "no tables for $SC"; exit 2; }
export PT=5700 C27_PY=levelM_pf7c.py PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export G0V_TH=0.625,0.6875,0.75 G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.99,0.9,0.8
G="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4we/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
XL=$(cat XL_$SC.txt)
./pf.sh 1 -2.0 1e-5 K$SC "PF_K3T=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/k3dec/eval/K3_$SC.json PF_K3FAC=1 PF_CELLF=1 PF_GRES=$G PF_TAU=step,tau,opt,strip,corner,tauw G0L_XL=$XL PF_HMAX=0.0007499894532733134 PF_R22=0.0033022092460338335 PF_R22Q=0.05782046592022565 PF_G1X=1.02"
