#!/bin/sh
# R-PREFLIGHT: C7p's settings on levelM_pf7c.py (PREFLIGHT's pf7 + 'corner', 'tauw'). usage: c7c.sh SEED U MU CASE GRESDIR SUB SUF TAUSW
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpflt/run || exit 1
export PT=5400 C27_PY=levelM_pf7c.py PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan
G="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/$5/s$1_$6_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/$6.npz"
XL=$(python3 -I mk6.py /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run/levelV_s$1_4_$2_vq_dDK_KF1.json 2>>mk6.log)
echo "$(date +%T) $7 G0L_XL=$XL" >> mk6.log
./pf.sh $1 $2 $3 $7 "PF_K3T=$K/L_$4.json PF_K3FAC=1 PF_CELLF=1 PF_GRES=$G PF_TAU=$8 G0L_XL=$XL"
