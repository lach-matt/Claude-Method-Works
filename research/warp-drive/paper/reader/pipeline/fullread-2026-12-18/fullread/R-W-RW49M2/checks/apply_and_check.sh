#!/bin/sh
# R-W-RW49M2: apply every list of run_trial16.sh in its merge order, with this reader's final set in place of
# W-RW49M2/patches.json (R-W-RR49's set unchanged), then run the paper's assemble.py --check and lint.py --chapters,
# exactly as merge/check.sh does, but in a tree of our own (merge/tree is shared).
# Usage: sh apply_and_check.sh [route1|route2] [--shared]
#   route1 (default): ../patches.final.json (statement of thm:loc-t5 kept); route2: W-RW49M2/patches.json as written.
S=/tmp/claude-0/s/973586964190/scratchpad
R=$S/fullread/R-W-RW49M2
ROUTE=${1:-route1}
case $ROUTE in
  route1) LAST=$R/patches.final.json ;;
  route2) LAST=$S/fullread/W-RW49M2/patches.json ;;
  *) echo "unknown route $ROUTE"; exit 2 ;;
esac
W=$R/checks/work-$ROUTE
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
  --extra $S/fullread/W-NS04/patches.json \
  --extra $S/fullread/R-W-RR49/patches.final.json \
  --extra $LAST > $R/checks/apply-$ROUTE.log
grep -c '^APPLIED' $R/checks/apply-$ROUTE.log | sed 's/^/applied: /'
grep '^CONFLICT' $R/checks/apply-$ROUTE.log; tail -1 $R/checks/apply-$ROUTE.log
if [ "$2" = "--shared" ]; then sh $S/merge/check.sh $W; exit; fi
T=$R/checks/tree-$ROUTE; P=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
rm -rf $T && mkdir -p $T && cp $P/assemble.py $P/lint.py $P/STYLE.md $P/OUTLINE.md $T/ 2>/dev/null
cp -r $W $T/chapters
cd $T && python3 assemble.py --check; echo "assemble rc=$?"; python3 lint.py --chapters | tail -3; echo "lint rc=$?"
