#!/bin/sh
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek
cd $W || exit 1
./job.sh chk_inputs out/chk.log python3 chk_inputs.py 1A 2A 1S 2S
./job.sh an7_1A_c2p out/an7.log python3 an7.py 1A 4 wpe:c2p lin,geo,cubv,cub R1c2p
./job.sh an7_2A_c2p out/an7.log python3 an7.py 2A 4 wpe:c2p lin,geo,cubv,cub R1c2p
./job.sh vk_1A out/vk.log python3 vk.py 1A 'r/cand_1A_V~kc!k.npz' 0.003
J='out/cov_1A_vk_V~kc!k_s0.003.json'; B='r/cov_1A_vk_V~kc!k_s0.003.npz'
F=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['fail'])" "$J" 2>/dev/null)
if [ "$F" = 0 ]; then
  ./job.sh r2_1A_VK out/r2.log python3 r2check.py 1A "$B" own chol
  ./job.sh r2_1A_VKx out/r2.log python3 r2check.py 1A "$B" own 1.01
  ./job.sh mkphi_1A_VK out/mkphi.log python3 mkphi.py 1A "$B" r/phi_1A_VK.npz 1.0
  ./job.sh mkphix_1A_VK out/mkphi.log python3 mkphi.py 1A "$B" r/phi_1A_VKx.npz 1.01
  (cd ev && ./evq.sh VK "$W/r/phi_%c_VK.npz" 1A && ./evq.sh VKx "$W/r/phi_%c_VKx.npz" 1A)
else
  echo "$(date '+%m-%d %T') vk_1A cover fail=$F: no evaluator run" >> jobs.log
fi
./job.sh kap_1A out/kap.log python3 kap.py 1A cells
echo "$(date '+%m-%d %T') q7 done" >> $W/jobs.log
