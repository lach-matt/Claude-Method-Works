#!/bin/bash
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert
for e in "1 1" "1 2" "2 1"; do set -- $e
  nice -n 5 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/cert3.py --majorant s1A ../tab/tab_37_z.pkl $1 $2 2.5,1.6,1.4 2.5,1.6,1.45 2.2,1.6,1.4 2.5,1.5,1.3 3,1.6,1.4 > ms$1$2.out 2>&1
done
echo DONE > mscan_rest.done
