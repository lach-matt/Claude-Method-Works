#!/bin/sh
# P-RES2: seed 2 lattice, the rest after the OOM kill of chunk 15 (BS=5) at 21:15, at GRES_BS=2 into g3s2b/
# (BS=2 chunk ci = t-row ci//5, nodes 2(ci%5), 2(ci%5)+1; t-row 7 nodes 4-9 = ci 37-39, rows 8-12 = ci 40-64)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2 || exit 1
echo 10 > /proc/self/autogroup
GRES_NOG=1 GRES_BS=2 GRES_TMAX=5 timeout 5900 nice -n 19 python3 -B gres3.py 2 sub2x.npz "$1" "$2" g3s2b >> g3s2b.log 2>&1
echo "$(date +%T) g3s2b $1-$2 rc $?" >> runs.done
