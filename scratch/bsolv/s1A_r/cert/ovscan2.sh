#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/tab
for p in 42 44 46; do
  [ -f tab_${p}_z.pkl ] && grep -q 'read back' tab_$p.out 2>/dev/null || nice -n 5 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/tables.py s1A ../s1A.coef tab_$p $p $p $p $p $p > tab_$p.out 2>&1
  rm -f tab_${p}_tables.txt tab_${p}_approx.txt
  cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert
  for e in "2 2" "1 1"; do set -- $e
    [ -f ov${p}_$1$2.json ] || nice -n 5 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/overlapK.py s1A ../tab/tab_${p}_z.pkl $1 $2 3 ov${p}_$1$2.json 256 > ov${p}_$1$2.log 2>&1
  done
  cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/tab
done
echo DONE > /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert/ovscan.done
