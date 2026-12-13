#!/bin/sh
# S-RIG prototype P2 (inf R, inf lambda_M over D_A x S^3, arb B&B), nice 19, after queue4; capped at 40 min
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/srig
while ! grep -q 'queue4 done' runs.done 2>/dev/null; do sleep 20; done
timeout 2400 nice -n 19 python3 -I proto_lamM.py 1 -2.0 1e-3 1500 > proto_lamM_s1.out 2>&1
echo "$(date +%T) queue5 (P2) done rc $?" >> runs.done
