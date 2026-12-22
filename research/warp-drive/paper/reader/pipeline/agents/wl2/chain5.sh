#!/bin/bash
# W-L2 chain 5: after W_ad_wpe, WPE's evaluator with V0 and V0x (B0's settings + WL2_XROWS, WPE_PHIMODE tau, as WPE-K ran
# them), then the WPE leaf's final on WPE's c2p rates
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
while pgrep -f "var1_ad_wpe.json" > /dev/null; do sleep 20; done
bash $W/job.sh EVV0 25 sh $W/ev/run1.sh 1 -2.0 1e-05 0.6875 0.03 3e-4 0.99 WV0 "WL2_XROWS=1 WPE_PHI=$W/r/phi_1A_V0.npz WPE_PHIMODE=tau"
bash $W/job.sh EVV0x 25 sh $W/ev/run1.sh 1 -2.0 1e-05 0.6875 0.03 3e-4 0.99 WV0x "WL2_XROWS=1 WPE_PHI=$W/r/phi_1A_V0x.npz WPE_PHIMODE=tau"
bash $W/job.sh W_ad_wpe_c2p 60 python3 $W/code/wdrun2.py $W/code/out/var1_ad_wpe_c2p.json
echo "$(date +%T) chain5 done" >> $W/logs/jobs.done
