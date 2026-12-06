#!/bin/sh
# PREFLIGHT batch 2b: (2, D*) skipped: fac*L < k3n at every (th, s_b) for fac <= 1.32 (max L/k3n 0.631); (2, D_A) only at 1.32 (1.10 * max L/k3n 0.862 < 1).
# item 2: K3 floored at fac x L(theta, s_b), fac 1.05, 1.10, 1.32, full rule, four cases
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/run
export PT=1800 C27_PY=levelM_pf5.py
for f in 1.05 1.10 1.32; do
  ./pf.sh 1 -2.0 1e-5 KF$f "PF_K3T=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan/L_1A.json PF_K3FAC=$f"
  [ "$f" = 1.32 ] && ./pf.sh 2 -2.0 3e-5 KF$f "PF_K3T=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan/L_2A.json PF_K3FAC=$f"
  ./pf.sh 1 -1.1 1e-6 KF$f "PF_K3T=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan/L_1S.json PF_K3FAC=$f"
done
G0V_TH=0.75 G0V_TH2=0.01 G0V_SB=1e-4 G0V_SPL=0.99 ./pf.sh 2 -2.0 3e-5 R5 "PF_HMAX=7.499894532733132e-4 PF_R22=0.006160749717210785 PF_R22Q=0.07677935343758634 PF_G1X=1.02"
G0V_TH=0.875 G0V_TH2=0.03 G0V_SB=1e-4 G0V_SPL=0.9 ./pf.sh 2 -1.1 3e-6 R5 "PF_HMAX=1.735535883185363e-4 PF_R22=0.0023435847040458547 PF_R22Q=0.044178993255736 PF_G1X=1.02"
G0V_TH=0.75 G0V_TH2=0.01 G0V_SB=1e-4 G0V_SPL=0.99 ./pf.sh 2 -2.0 3e-5 R2 "PF_HMAX=4.87234597778317e-5 PF_HCAP=1"
G0V_TH=0.875 G0V_TH2=0.03 G0V_SB=1e-4 G0V_SPL=0.9 ./pf.sh 2 -1.1 3e-6 R2 "PF_HMAX=5.012312746917208e-5 PF_HCAP=1"
echo "$(date +%T) batch2b done" >> runs.done
