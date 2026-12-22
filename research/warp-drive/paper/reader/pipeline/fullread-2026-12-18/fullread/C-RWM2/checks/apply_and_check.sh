#!/bin/sh
# C-RWM2: apply the combined set in merge order and check it.
# Every list of merge/run_trial24.sh, in its order, with C-RWM2/patches.final.json in place of BOTH
# R-RWM2/patches.final.json and R-RWM2/optional-nonneg.json (it replaces them), then the two xopen extras.
# Then a tree under C-RWM2/checks/tree (assemble.py, lint.py, STYLE.md, OUTLINE.md copied beside chapters/),
# where assemble.py --check and lint.py --chapters must each report 0. merge/check.sh is not used.
# Writes only under C-RWM2/checks: work/, tree/, apply-run.log, assemble-check.log, lint-chapters.log, diff-83.txt.
S=/tmp/claude-0/s/973586964190/scratchpad
R=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
C=$S/fullread/C-RWM2
K=$C/checks
rm -rf $K/work $K/tree
python3 $S/merge/apply_all.py $K/work \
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
  --extra $S/merge/extra/rr32-note.json \
  --extra $C/patches.final.json \
  --extra $S/merge/extra/xopen-item1.json \
  --extra $S/merge/extra/xopen-rename.json > $K/apply-run.log 2>&1
echo "apply rc=$?"
tail -3 $K/apply-run.log
mkdir -p $K/tree/chapters
for f in assemble.py lint.py STYLE.md OUTLINE.md; do cp $R/$f $K/tree/$f; done
cp $K/work/*.md $K/tree/chapters/
cd $K/tree
python3 assemble.py --check > $K/assemble-check.log 2>&1; echo "assemble --check rc=$?"; tail -1 $K/assemble-check.log
python3 lint.py --chapters > $K/lint-chapters.log 2>&1; echo "lint --chapters rc=$?"; tail -1 $K/lint-chapters.log
diff $C/base/83-localised-data.md $K/work/83-localised-data.md > $K/diff-83.txt
echo "diff-83 lines: $(wc -l < $K/diff-83.txt)"
for f in $K/work/*.md; do
  b=$(basename $f)
  if ! cmp -s $f $C/base/$b; then echo "differs from base: $b"; fi
done
