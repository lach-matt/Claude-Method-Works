#!/bin/sh
# PREFLIGHT batch 7: item 7: the four changes together, full rule: K3 floored at fac x L (PF_K3T), f with G^Phi (PF_GRES,
# v4w e; seed 1 also v4w g), faces and options on tau-slabs (PF_TAU=step,tau,opt,strip), the finer x grid (G0L_XL of batch 6);
# then the slack: K3 at 1.08 L with a per-cell over-estimate of the face integrals and W of 2 % and 8 % (PF_CELLF).
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run
export PT=2400 C27_PY=levelM_pf5.py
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
one 1 -2.0 1e-5 1A C7 1 1 "$G_1A"
one 2 -2.0 3e-5 2A C7 1 1 "$G_2A"
one 1 -1.1 1e-6 1S C7 1 1 "$G_1S"
one 2 -1.1 3e-6 2S C7 1 1 "$G_2S"
one 1 -2.0 1e-5 1A C7g 1 1 "$Gg_1A"
one 1 -1.1 1e-6 1S C7g 1 1 "$Gg_1S"
for s in 1.02 1.08; do
  one 1 -2.0 1e-5 1A C7s$s 1.08 $s "$G_1A"
  one 2 -2.0 3e-5 2A C7s$s 1.08 $s "$G_2A"
  one 1 -1.1 1e-6 1S C7s$s 1.08 $s "$G_1S"
  one 2 -1.1 3e-6 2S C7s$s 1.08 $s "$G_2S"
done
echo "$(date +%T) batch7 done" >> runs.done
