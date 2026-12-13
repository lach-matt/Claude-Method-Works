#!/bin/sh
# P-RES2: seed 2 lattice (no global-chart assemblies), in pieces under 100 minutes each
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pres2 || exit 1
echo 10 > /proc/self/autogroup
GRES_NOG=1 GRES_BS=5 GRES_TMAX=5 timeout 5900 nice -n 19 python3 -B gres3.py 2 sub2x.npz "$1" "$2" g3s2 >> g3s2.log 2>&1
echo "$(date +%T) g3s2 $1-$2 rc $?" >> runs.done
