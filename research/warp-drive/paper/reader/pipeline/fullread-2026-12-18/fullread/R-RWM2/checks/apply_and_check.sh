#!/bin/sh
# R-RWM2: apply every list of merge/run_trial20.sh in its merge order, with this reader's set (../patches.final.json)
# in place of R-W-RW49M2's, then run the paper's assemble.py --check and lint.py --chapters in a tree of our own
# (merge/check.sh rewrites a shared directory and is not used).
# Usage: sh apply_and_check.sh [set|set+nonneg|set+xopen]
#   set         : run_trial20's lists, ../patches.final.json last
#   set+nonneg  : the same, then ../optional-nonneg.json (the optional pre-existing fix)
#   set+xopen   : the same as set, then merge/extra/xopen-rename.json, the list merge/run.sh now ends with
#   runsh       : the lists of merge/run.sh as it stands (C-NS04 in place of R-W-NS04, xopen-rename last), with
#                 ../patches.final.json after rr32-note
S=/tmp/claude-0/s/973586964190/scratchpad
R=$S/fullread/R-RWM2
MODE=${1:-set}
case $MODE in
  set) MORE= ;;
  set+nonneg) MORE="--extra $R/optional-nonneg.json" ;;
  set+xopen) MORE="--extra $S/merge/extra/xopen-rename.json" ;;
  runsh) MORE="--extra $S/merge/extra/xopen-rename.json" ;;
  *) echo "unknown mode $MODE"; exit 2 ;;
esac
NS04=$S/fullread/R-W-NS04/patches.final.json
[ "$MODE" = runsh ] && NS04=$S/fullread/C-NS04/patches.final.json
W=$R/checks/work-$MODE
python3 $S/merge/apply_all.py $W \
  --skip RR01-r2-1 \
  --skip HIN23A-LOC \
  --extra $S/pubaudit/ref-r/patches.json \
  --extra $S/merge/extra/cpf-m4.json \
  --extra $S/fullread/R2-M/xunit.json \
  --extra $S/fullread/R2-L/xunit-34.json \
  --extra $S/fullread/R2-V/xunit.json \
  --extra $S/fullread/C-W12/patches.final.json \
  --extra $S/fullread/N-S04/patches.final.json \
  --extra $NS04 \
  --extra $S/fullread/R-W-RR49/patches.final.json \
  --extra $S/merge/extra/rr32-note.json \
  --extra $R/patches.final.json $MORE > $R/checks/apply-$MODE.log
echo "apply rc=$?"
grep -c '^APPLIED' $R/checks/apply-$MODE.log | sed 's/^/applied: /'
grep '^CONFLICT' $R/checks/apply-$MODE.log; tail -1 $R/checks/apply-$MODE.log
T=$R/checks/tree-$MODE; P=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
rm -rf $T && mkdir -p $T && cp $P/assemble.py $P/lint.py $P/STYLE.md $P/OUTLINE.md $T/
cp -r $W $T/chapters
cd $T && python3 assemble.py --check; echo "assemble rc=$?"; python3 lint.py --chapters > lint.out; echo "lint rc=$?"; tail -3 lint.out
