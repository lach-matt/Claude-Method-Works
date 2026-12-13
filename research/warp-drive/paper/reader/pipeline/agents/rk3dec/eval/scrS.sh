#!/bin/sh
# R-K3-DEC: K3-DEC's eval/scr.sh (f8113127) with paths in S/rk3dec/eval and my own tables.
# R-K3-DEC scrS.sh: as scrG.sh with levelM_pf7c_rs.py, adding PF_SRHO=$7 PF_SETA0=$8 (s_rho, s_eta0 scaled alone)
# usage: scrS.sh TABLE TH SPL SUF FRHO FR0 FSRHO FSETA0;  scr.sh: TABLE TH SPL SUF     TABLE = L (PREFLIGHT's L_1A.json, copied here, md5 1ea52d1b) or B (K3_B.json, tools/mktab.py)
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rk3dec/eval || exit 1
ulimit -v 2500000
T=$1; TH=$2; SPL=$3; SUF=$4
K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rk3dec/eval/K3_$T.json
[ "$T" = L ] && K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rk3dec/eval/L_1A.json
[ -f "$K" ] && [ -f XL_r.txt ] || { echo "missing table"; exit 2; }
export PT=5700 C27_PY=levelM_pf7c_rs.py PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export G0V_TH=$TH G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=$SPL
G="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4we/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
XL=$(cat XL_r.txt)
./pf.sh 1 -2.0 1e-5 $SUF "PF_K3T=$K PF_K3FAC=1 PF_CELLF=1 PF_GRES=$G PF_TAU=step,tau,opt,strip,corner,tauw G0L_XL=$XL PF_HMAX=0.0007499894532733134 PF_R22=0.0033022092460338335 PF_R22Q=0.05782046592022565 PF_G1X=1.02 PF_RRHO=$5 PF_RR0=$6 PF_SRHO=$7 PF_SETA0=$8"
