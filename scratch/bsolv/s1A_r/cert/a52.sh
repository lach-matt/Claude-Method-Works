#!/bin/bash
# layout A at p = 52: tables, the majorant of (2,2), and its overlaps to order 4 (Lambda_3, Lambda_4)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/tab
[ -f tab_52_z.pkl ] && grep -q 'read back' tab_52.out 2>/dev/null || nice -n 19 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/tables.py s1A ../s1A.coef tab_52 52 52 52 52 52 > tab_52.out 2>&1
rm -f tab_52_tables.txt tab_52_approx.txt
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1A_r/cert
nice -n 19 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/cert3.py --majorant s1A ../tab/tab_52_z.pkl 2 2 2.5,1.6,1.4 2.5,1.6,1.45 2.2,1.6,1.4 2.5,1.5,1.4 > ms52_22.out 2>&1
[ -f ov52K4_22.json ] || nice -n 19 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/overlapK.py s1A ../tab/tab_52_z.pkl 2 2 4 ov52K4_22.json 320 > ov52K4_22.log 2>&1
echo DONE > a52.done
