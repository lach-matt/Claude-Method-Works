#!/bin/sh
# C-RWM2: the input of the combined set -- every list of merge/run_trial24.sh, in its order, up to and not including
# R-RWM2/patches.final.json (so: the confirmed lists and the extras through merge/extra/rr32-note.json).
# Writes only checks/base0 and checks/base0-run.log under C-RWM2.
S=/tmp/claude-0/s/973586964190/scratchpad
C=$S/fullread/C-RWM2/checks
python3 $S/merge/apply_all.py $C/base0 \
  --skip RR01-r2-1 \
  --skip HIN23A-LOC \
  --extra $S/pubaudit/ref-r/patches.json \
  --extra $S/merge/extra/cpf-m4.json \
  --extra $S/fullread/R2-M/xunit.json \
  --extra $S/fullread/R2-L/xunit-34.json \
  --extra $S/fullread/R2-V/xunit.json \
  --extra $S/fullread/C-W12/patches.final.json \
  --extra $S/fullread/N-S04/patches.final.json \
  --extra $S/fullread/C-NS04/patches.final.json \
  --extra $S/fullread/R-W-RR49/patches.final.json \
  --extra $S/merge/extra/rr32-note.json > $C/base0-run.log
echo "rc=$?"; tail -1 $C/base0-run.log
