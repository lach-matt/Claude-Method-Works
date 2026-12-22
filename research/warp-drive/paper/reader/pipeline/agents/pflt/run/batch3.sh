#!/bin/sh
# PREFLIGHT batch 3: item 4: f re-formed with G^Phi_(j') (P-RES2's v4w lattices; e = element charts, g = global chart)
# first at COMB27's own choices (restricted, as the R0 controls of batch 1), then with the full rule re-choosing (e only)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run
export PT=1800 C27_PY=levelM_pf5.py
G1A="PF_GRES=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4we/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
G1Ag="PF_GRES=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1A_v4wg/s1_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
G2A="PF_GRES=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/2A_v4we/s2_sub2xA_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2xA.npz"
G1S="PF_GRES=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1D_v4we/s1_sub2x_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2x.npz"
G1Sg="PF_GRES=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/1D_v4wg/s1_sub2x_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2x.npz"
G2S="PF_GRES=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/cv/2D_v4we/s2_sub2x_c*.npz|/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2/sub2x.npz"
G0V_TH=0.6875 G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.99 ./pf.sh 1 -2.0 1e-5 RGE "$G1A"
G0V_TH=0.6875 G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.99 ./pf.sh 1 -2.0 1e-5 RGG "$G1Ag"
G0V_TH=0.75 G0V_TH2=0.01 G0V_SB=1e-4 G0V_SPL=0.99 ./pf.sh 2 -2.0 3e-5 RGE "$G2A"
G0V_TH=0.75 G0V_TH2=0.1 G0V_SB=1e-3 G0V_SPL=0.95 ./pf.sh 1 -1.1 1e-6 RGE "$G1S"
G0V_TH=0.75 G0V_TH2=0.1 G0V_SB=1e-3 G0V_SPL=0.95 ./pf.sh 1 -1.1 1e-6 RGG "$G1Sg"
G0V_TH=0.875 G0V_TH2=0.03 G0V_SB=1e-4 G0V_SPL=0.9 ./pf.sh 2 -1.1 3e-6 RGE "$G2S"
echo "$(date +%T) batch3 done" >> runs.done
