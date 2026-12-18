#!/bin/sh
# P-RES2: v1 (the lemma of sec:tl5-hfxi as stated) and v5 (grouping over U) at three node pairs of seed 1 (BS=2 chunks
# 2, 27, 52: rows u = -10, -2.50, -1.12, nodes v = 1.74, 2.26), element charts only, into g5diag/
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2 || exit 1
echo 10 > /proc/self/autogroup
for c in 2 27 52; do
  GRES_V1=1 GRES_NOG=1 GRES_BS=2 GRES_TMAX=5 timeout 2400 nice -n 19 python3 -B gres5.py 1 sub2x.npz $c $((c+1)) g5diag >> g5diag.log 2>&1
  echo "$(date +%T) g5diag $c rc $?" >> runs.done
done
