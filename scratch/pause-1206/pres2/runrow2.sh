#!/bin/sh
# P-RES2: seed 2, the row u = -2 of D_A's lattice (g2row.npz), BS=2 (5 chunks), into g3row2/
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2 || exit 1
echo 10 > /proc/self/autogroup
GRES_NOG=1 GRES_BS=2 GRES_TMAX=5 timeout 3000 nice -n 19 python3 -B gres3.py 2 g2row.npz 0 5 g3row2 >> g3row2.log 2>&1
echo "$(date +%T) g3row2 rc $?" >> runs.done
