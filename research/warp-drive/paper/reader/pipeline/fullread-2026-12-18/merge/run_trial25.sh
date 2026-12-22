#!/bin/sh
# The final merge, reproducible. Each --skip names a decision recorded in DECISIONS.tsv beside this file.
exec python3 /tmp/claude-0/s/973586964190/scratchpad/merge/apply_all.py "${1:-/tmp/claude-0/s/973586964190/scratchpad/merge/work}" \
  --skip RR01-r2-1 \
  --skip HIN23A-LOC \
  --extra /tmp/claude-0/s/973586964190/scratchpad/pubaudit/ref-r/patches.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/merge/extra/cpf-m4.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/R2-M/xunit.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/R2-L/xunit-34.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/R2-V/xunit.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/C-W12/patches.final.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/N-S04/patches.final.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/C-NS04/patches.final.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/R-W-RR49/patches.final.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/merge/extra/rr32-note.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/R-RWM2/patches.final.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/R-RWM2/optional-nonneg.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/merge/extra/xopen-item1.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/merge/extra/xopen-rename.json \
  --extra /tmp/claude-0/s/973586964190/scratchpad/fullread/N-S06/patches.json
