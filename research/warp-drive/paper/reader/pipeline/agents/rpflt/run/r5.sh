#!/bin/sh
# R-PREFLIGHT: PREFLIGHT's R5 for (1, D_A) re-run (levelM_pf5.py): restricted to XSC's row, list maxima set to their list values
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpflt/run || exit 1
export PT=3000 C27_PY=levelM_pf5.py G0V_TH=0.6875 G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.99
./pf.sh 1 -2.0 1e-5 RR5 "PF_HMAX=0.0007499894532733134 PF_R22=0.0033022092460338335 PF_R22Q=0.05782046592022565 PF_G1X=1.02"
