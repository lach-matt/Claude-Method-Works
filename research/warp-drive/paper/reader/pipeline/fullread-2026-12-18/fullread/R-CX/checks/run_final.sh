#!/bin/sh
# R-CX: apply the final set (C-X's seven entries, RR45-M1's new text amended, and one entry on Chapter 52) with the full merge, into a copy under
# fullread/R-CX, and check it with the paper's own assemble.py --check and lint.py --chapters, exactly as
# merge/check.sh does but in a tree under fullread/R-CX (merge/check.sh would rewrite merge/tree, outside this
# reader's directory). Also rebuilds the base (C-X's set, as merge/run.sh) and checks it, and diffs the two.
S=/tmp/claude-0/s/973586964190/scratchpad
R=$S/fullread/R-CX
C=$R/checks
MERGE_ARGS="--skip RR01-r2-1 --skip HIN23A-LOC \
  --extra $S/pubaudit/ref-r/patches.json \
  --extra $S/merge/extra/cpf-m4.json \
  --extra $S/fullread/R2-M/xunit.json \
  --extra $S/fullread/R2-L/xunit-34.json \
  --extra $S/fullread/R2-V/xunit.json \
  --extra $S/fullread/C-W12/patches.final.json \
  --extra $S/fullread/N-S04/patches.final.json \
  --extra $S/fullread/R-W-RR49/patches.final.json"
check () {  # $1 merged chapters dir, $2 scratch tree
  T=$2
  rm -rf $T && mkdir -p $T
  P=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
  cp $P/assemble.py $P/lint.py $P/STYLE.md $P/OUTLINE.md $T/ 2>/dev/null
  cp -r $1 $T/chapters
  (cd $T && python3 assemble.py --check; echo "assemble rc=$?"; python3 lint.py --chapters | tail -3; echo "lint rc=$?")
}
echo "== base: C-X's set (merge as run.sh) =="
python3 $C/apply_local.py $R/base2 $MERGE_ARGS > $R/base2.log; tail -1 $R/base2.log
grep -c "APPLIED	RR45	" $R/base2.log
check $R/base2 $R/tree-base
echo "== final: R-CX's set =="
python3 $C/apply_local.py $R/final $MERGE_ARGS --override RR45=$R/patches.final.json > $R/final.log; tail -1 $R/final.log
grep "RR45" $R/final.log
grep -c "CONFLICT" $R/final.log
check $R/final $R/tree-final
echo "== the two merges differ only in chapters 81 and 82 =="
diff -rq $R/base2 $R/final
echo "== base2 equals the base built earlier by merge/run.sh =="
diff -rq $R/base $R/base2 && echo identical
