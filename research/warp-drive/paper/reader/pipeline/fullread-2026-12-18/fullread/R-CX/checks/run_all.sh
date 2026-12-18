#!/bin/sh
# R-CX: every check, in order. Exit status 1 if any fails. Writes only under fullread/R-CX.
R=/tmp/claude-0/s/973586964190/scratchpad/fullread/R-CX
C=$R/checks
rc=0
for s in gap_spheres.py slope_identity.py constants_order.py build_final.py; do
  echo "#### $s"; python3 -I $C/$s || rc=1
done
echo "#### check_patches.py (R-CX set)"; python3 -I $C/check_patches.py $R/patches.final.json || rc=1
echo "#### check_patches.py (C-X set, for comparison)"; python3 -I $C/check_patches.py $R/../C-X/patches.final.json | tail -1
echo "#### run_final.sh"; sh $C/run_final.sh
grep -q "conflicts" $R/final.log && grep -q " 0 conflicts" $R/final.log || rc=1
echo "#### compose_check.py"; python3 -I $C/compose_check.py $R/final $R/final.log RR45=$R/patches.final.json || rc=1
echo "#### overall rc=$rc"; exit $rc
