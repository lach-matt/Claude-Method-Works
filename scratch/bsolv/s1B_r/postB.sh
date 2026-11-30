#!/bin/bash
# after s1B_r: coefficients, the p = 52 tables of layout B (case s1AB), the overlaps of (2,2) and (2,1) to order 4,
# and majorant scans for (2,1)B's sigma-halves; each step skipped if done (resumable after a restart)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/s1B_r
while ! grep -q '^DONE' s1B.log; do pgrep -f 'solver_qd s1B.cfg' >/dev/null || { echo "run ended without DONE" > postB.status; exit 1; }; sleep 60; done
echo "start $(date -u)" > postB.status
[ -s s1B.coef ] || OMP_NUM_THREADS=2 nice -n 19 ../coef_qd s1B.elem s1B.coef > coef.out 2>&1
echo "coef $(date -u)" >> postB.status
cd tab
[ -f tab_52_z.pkl ] && grep -q 'read back' tab_52.out || NAPP1=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/napp1B nice -n 19 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/tables.py s1AB ../s1B.coef tab_52 52 52 52 52 52 > tab_52.out 2>&1
rm -f tab_52_tables.txt tab_52_approx.txt
echo "tables $(date -u)" >> ../postB.status
cd ../cert
for e in "2 2" "2 1"; do set -- $e
  [ -f ovB52K4_$1$2.json ] || NAPP1=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/napp1B nice -n 19 python3 /home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/overlapK.py s1AB ../tab/tab_52_z.pkl $1 $2 4 ovB52K4_$1$2.json 320 > ovB52K4_$1$2.log 2>&1
done
echo "overlaps $(date -u)" >> ../postB.status
for h in "1/2" "-1/2"; do
  NAPP1=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv/napp1B nice -n 19 python3 ../../ana/cert3split.py --majorant s1AB ../tab/tab_52_z.pkl 2 1 0 1 $h 1/2 2.3,2.4,1.45 2.3,2.2,1.4 2.3,2.0,1.4 2.3,2.4,1.3 >> msB52_21.out 2>&1
done
echo "done $(date -u)" >> ../postB.status
