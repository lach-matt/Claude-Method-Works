#!/bin/bash
# the overlap term at the rule's provisional quantum and beyond: where the reference's own inter-element mismatch
# takes over from the quantization
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/tab
while [ ! -f /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert/ovscan.done ]; do sleep 20; done
for p in 50 56; do
  [ -f tab_${p}_z.pkl ] && grep -q 'read back' tab_$p.out 2>/dev/null || nice -n 5 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/tables.py s1A ../s1A.coef tab_$p $p $p $p $p $p > tab_$p.out 2>&1
  rm -f tab_${p}_tables.txt tab_${p}_approx.txt
  cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert
  [ -f ov${p}_22.json ] || nice -n 5 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/overlapK.py s1A ../tab/tab_${p}_z.pkl 2 2 3 ov${p}_22.json 320 > ov${p}_22.log 2>&1
  cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/tab
done
echo DONE > /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert/ovscan3.done
