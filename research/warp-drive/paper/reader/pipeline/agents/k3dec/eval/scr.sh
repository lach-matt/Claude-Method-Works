#!/bin/sh
# K3-DEC restricted scenario run (after the control's cost was measured: one (theta, split) with RC7cr's 40 x levels
# took more than 7 CPU-minutes at this load): sc.sh with one theta, one split and the thin x list XL_r.txt.
# usage: scr.sh TABLE TH SPL SUF     TABLE = L (PREFLIGHT's L_1A.json, the control) or a scenario name with K3_<name>.json
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/k3dec/eval || exit 1
ulimit -v 2500000
T=$1; TH=$2; SPL=$3; SUF=$4
if [ "$T" = L ]; then K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan/L_1A.json; else K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/k3dec/eval/K3_$T.json; fi
[ -f "$K" ] && [ -f XL_r.txt ] || { echo "missing table"; exit 2; }
export PT=5700 C27_PY=levelM_pf7c.py PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export G0V_TH=$TH G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=$SPL
G="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4we/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
XL=$(cat XL_r.txt)
./pf.sh 1 -2.0 1e-5 $SUF "PF_K3T=$K PF_K3FAC=1 PF_CELLF=1 PF_GRES=$G PF_TAU=step,tau,opt,strip,corner,tauw G0L_XL=$XL PF_HMAX=0.0007499894532733134 PF_R22=0.0033022092460338335 PF_R22Q=0.05782046592022565 PF_G1X=1.02"
