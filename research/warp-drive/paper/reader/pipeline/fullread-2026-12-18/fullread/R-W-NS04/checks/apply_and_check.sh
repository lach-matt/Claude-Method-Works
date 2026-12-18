#!/bin/sh
# Apply the final patch set in merge order (as merge/run_trialNS.sh, with R-W-NS04/patches.final.json in the slot of
# W-NS04/patches.json), then run the paper's own checks on the result. Writes the merged copy to R-W-NS04/final.
S=/tmp/claude-0/s/973586964190/scratchpad
W=${1:-$S/fullread/R-W-NS04/final}
python3 -I $S/merge/apply_all.py "$W" \
  --skip RR01-r2-1 \
  --skip HIN23A-LOC \
  --extra $S/pubaudit/ref-r/patches.json \
  --extra $S/merge/extra/cpf-m4.json \
  --extra $S/fullread/R2-M/xunit.json \
  --extra $S/fullread/R2-L/xunit-34.json \
  --extra $S/fullread/R2-V/xunit.json \
  --extra $S/fullread/C-W12/patches.final.json \
  --extra $S/fullread/N-S04/patches.final.json \
  --extra $S/fullread/R-W-NS04/patches.final.json \
  --extra $S/fullread/R-W-RR49/patches.final.json
echo "apply rc=$?"
sh $S/merge/check.sh "$W"
