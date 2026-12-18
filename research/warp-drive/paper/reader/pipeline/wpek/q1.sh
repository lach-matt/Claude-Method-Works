#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek || exit 1
./job.sh cand_1A_c out/cand.log python3 cand.py 1A 'VL4!o' 'VL4~kc!o' 'V!o'
for s in VL4 'VL4~kc' 'VL4@1.01' 'VL4+ch0.05' 'VL4~kc@1.01'; do
  [ -f "r/cand_1A_$s.npz" ] || continue
  ./job.sh an7_1A_$s out/an7.log python3 an7.py 1A 4 "r/cand_1A_$s.npz" lin,geo,cubv,cub "$s"
done
