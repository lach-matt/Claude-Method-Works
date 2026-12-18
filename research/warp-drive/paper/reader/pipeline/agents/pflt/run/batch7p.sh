#!/bin/sh
# PREFLIGHT batch 7p: item 7 base (C7) re-run under levelM_pf7.py, which also records the (f, rho) front over every row (pfront).
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run
export PT=2400 C27_PY=levelM_pf7.py
K=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan
G_1A="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4we/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"; Gg_1A="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4wg/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
G_2A="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/2A_v4we/s2_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
G_1S="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1D_v4we/s1_sub2x_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2x.npz"; Gg_1S="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1D_v4wg/s1_sub2x_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2x.npz"
G_2S="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/2D_v4we/s2_sub2x_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2x.npz"
T="PF_TAU=step,tau,opt,strip"
one() {  # seed u mu case suffix fac cellf gres
  XL=$(python3 mk6.py levelV_s$1_4_$2_vq_dDK_KF1.json 2>/dev/null)
  ./pf.sh $1 $2 $3 $5 "PF_K3T=$K/L_$4.json PF_K3FAC=$6 PF_CELLF=$7 PF_GRES=$8 $T G0L_XL=$XL"
}
one 1 -2.0 1e-5 1A C7p 1 1 "$G_1A"
one 2 -2.0 3e-5 2A C7p 1 1 "$G_2A"
one 1 -1.1 1e-6 1S C7p 1 1 "$G_1S"
one 2 -1.1 3e-6 2S C7p 1 1 "$G_2S"
echo "$(date +%T) batch7p done" >> runs.done
