#!/bin/sh
# R-RWM2: the text the route-1' set is applied to: every list of merge/run_trial20.sh in its order, without the last
# (R-W-RW49M2/patches.final.json). Written to checks/base0, a directory of this reader's own.
S=/tmp/claude-0/s/973586964190/scratchpad
R=$S/fullread/R-RWM2
python3 $S/merge/apply_all.py $R/checks/base0 \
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
  --extra $S/fullread/R-W-RR49/patches.final.json \
  --extra $S/merge/extra/rr32-note.json > $R/checks/base0-run.log
echo "rc=$?"; tail -2 $R/checks/base0-run.log
