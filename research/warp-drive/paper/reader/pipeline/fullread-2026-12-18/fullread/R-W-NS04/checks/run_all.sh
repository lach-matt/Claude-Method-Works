#!/bin/sh
# Run every check of R-W-NS04 in order: the merge with the final set and the paper's own checks, then k01..k07.
D=/tmp/claude-0/s/973586964190/scratchpad/fullread/R-W-NS04/checks
cd /tmp
sh $D/apply_and_check.sh > $D/apply_and_check.log 2>&1
grep -v "^APPLIED\|^WHOLE\|^SKIP" $D/apply_and_check.log
for k in k01_gap k02_identity k03_hadamard k04_orders k05_box k06_frame k07_patches; do
  python3 -I $D/$k.py > $D/$k.out 2>&1; rc=$?
  echo "$k rc=$rc $(tail -1 $D/$k.out)"
done
