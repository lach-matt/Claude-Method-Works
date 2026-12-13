#!/bin/sh
# PREFLIGHT batch 2: test of the item-5 code (restricted, 1A), then item 2: K3 floored at fac x L(theta, s_b), full rule, four cases
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run
export PT=1800 C27_PY=levelM_pf5.py
G0V_TH=0.6875 G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.99 ./pf.sh 1 -2.0 1e-5 T5all "PF_TAU=step,tau,opt,strip"
G0V_TH=0.6875 G0V_TH2=0.03 G0V_SB=3e-4 G0V_SPL=0.99 ./pf.sh 1 -2.0 1e-5 R5 "PF_HMAX=0.0007499894532733134 PF_R22=0.0033022092460338335 PF_R22Q=0.05782046592022565 PF_G1X=1.02"
G0V_TH=0.75 G0V_TH2=0.1 G0V_SB=1e-3 G0V_SPL=0.95 ./pf.sh 1 -1.1 1e-6 R5 "PF_R22=0.001119341754762738 PF_R22Q=0.03402994242583593 PF_G1X=1.02"
for f in 1 1.05 1.10 1.32; do
  ./pf.sh 1 -2.0 1e-5 KF$f "PF_K3T=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan/L_1A.json PF_K3FAC=$f"
  ./pf.sh 2 -2.0 3e-5 KF$f "PF_K3T=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan/L_2A.json PF_K3FAC=$f"
  ./pf.sh 1 -1.1 1e-6 KF$f "PF_K3T=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan/L_1S.json PF_K3FAC=$f"
  ./pf.sh 2 -1.1 3e-6 KF$f "PF_K3T=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan/L_2S.json PF_K3FAC=$f"
done
echo "$(date +%T) batch2 done" >> runs.done
