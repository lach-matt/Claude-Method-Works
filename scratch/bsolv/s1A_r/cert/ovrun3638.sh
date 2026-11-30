#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert
while [ ! -f mscan_rest.done ]; do sleep 20; done
for p in 36 38; do for e in "2 2" "1 1" "1 2" "2 1"; do set -- $e
  nice -n 5 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/overlapK.py s1A ../tab/tab_${p}_z.pkl $1 $2 3 ov${p}_$1$2.json 256 > ov${p}_$1$2.log 2>&1
done; done
echo DONE > ovrun3638.done
