#!/bin/sh
# Apply the whole merge in run_trial18.sh's order with C-NS04/patches.final.json in place of R-W-NS04's set,
# into C-NS04/work, then run the paper's own assemble.py --check and lint.py --chapters in C-NS04/tree.
# Writes only under C-NS04 (never $S/merge/tree, never the repository).
S=/tmp/claude-0/s/973586964190/scratchpad; C=$S/fullread/C-NS04; RD=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
python3 $S/merge/apply_all.py $C/work \
  --skip RR01-r2-1 \
  --skip HIN23A-LOC \
  --extra $S/pubaudit/ref-r/patches.json \
  --extra $S/merge/extra/cpf-m4.json \
  --extra $S/fullread/R2-M/xunit.json \
  --extra $S/fullread/R2-L/xunit-34.json \
  --extra $S/fullread/R2-V/xunit.json \
  --extra $S/fullread/C-W12/patches.final.json \
  --extra $S/fullread/N-S04/patches.final.json \
  --extra $C/patches.final.json \
  --extra $S/fullread/R-W-RR49/patches.final.json \
  --extra $S/merge/extra/rr32-note.json \
  --extra $S/fullread/W-RW49M2/patches.json > $C/checks/apply.log 2>&1
echo "apply rc=$?"
grep -c '^APPLIED' $C/checks/apply.log | sed 's/^/applied lines: /'
grep '^CONFLICT' $C/checks/apply.log || echo "no CONFLICT lines"
tail -3 $C/checks/apply.log
grep -E 'C-NS04|R-W-NS04|W-NS04' $C/checks/apply.log | cut -f1,3,4
T=$C/tree
rm -rf $T && mkdir -p $T && cp $RD/assemble.py $RD/lint.py $RD/STYLE.md $RD/OUTLINE.md $T/
cp -r $C/work $T/chapters
cd $T && python3 assemble.py --check; echo "assemble rc=$?"
python3 lint.py --chapters > $C/checks/lint.out 2>&1; echo "lint rc=$?"; tail -3 $C/checks/lint.out
