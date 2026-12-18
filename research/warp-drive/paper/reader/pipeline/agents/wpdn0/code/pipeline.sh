#!/bin/bash
# WP-DN0 pipeline for one case: caseio -> b2 (corner) -> b3 (sources on N0) -> b5 (eta_0, delta_w's N0 part).
#
#   pipeline.sh <case> <source> <step> [K] [w]        step in caseio, b2, b3, b5, all
#
# case in 1DA, 2Ds, 1Ds, 2DA, pilot (layouts in caseio.py, as printed in def:appc-layouts);
# source = the production's printed integers (case.txt, "block i j F p Nt Ns M" form), or for the pilot B-SOLV's
# tab_30_z.pkl.  For (2, D*) and (1, D*), when their productions exist (the run directories PROD-PREP names):
#   pipeline.sh 2Ds <S>/prodprep/<run dir of (2, D*)>/out/case.txt caseio      (then b2, then b3 until done, then b5)
#   pipeline.sh 1Ds <S>/prodprep/<run dir of (1, D*)>/out/case.txt caseio      (likewise)
# Each step is one job through run.sh (autogroup 10, oom_score_adj 800, nice 19, one thread, refused below 4,000 MB
# available) with a timeout of at most 95 minutes, so each call of this script with one step is a background command
# that ends within 100 minutes.  b3 is resumable: it keeps every finished sub-box in its output, so call the b3 step
# again until it prints "b3 done".  "all" runs the four steps in order (b3 once) for a case small enough to finish.
# Outputs: ../out/case_<case>.pkl, ../out/{b2,b3,b5}_<case>.pkl and ../out/<case>_<step>.log.
# The (2, D*) and (1, D*) layouts have u* = -11/10 and longer xi ranges: b3 costs about 1.5-2x the (1, D_A) run.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=$HERE/../out
case=$1; src=$2; which=$3; K=${4:-16}; w=${5:-1/20}
cd "$HERE"
step() {   # step <name> <timeout s> <cmd...>
  local name=$1; shift; local to=$1; shift
  ./run.sh "$OUT/${case}_$name.log" "$to" "$@"
  if ! grep -q '^exit 0' "$OUT/${case}_$name.log"; then echo "step $name failed: see $OUT/${case}_$name.log"; exit 1; fi
  echo "step $name done: $(grep -E '^(user|sys)' "$OUT/${case}_$name.log" | tr '\n' ' ')"
}
b3pass() {
  local n=1
  while [ -e "$OUT/${case}_b3_$n.log" ]; do n=$((n + 1)); done
  ./run.sh "$OUT/${case}_b3_$n.log" 5700 python3 b3.py "$case" "$OUT/case_$case.pkl" "$OUT/b3_$case.pkl" "$K" "$w"
  if grep -q '^done, cpu' "$OUT/${case}_b3_$n.log"; then echo "b3 done (pass $n)"; return 0; fi
  if grep -q '^exit 124' "$OUT/${case}_b3_$n.log"; then echo "b3 pass $n timed out after saving its boxes: call again"; return 2; fi
  echo "b3 failed: see $OUT/${case}_b3_$n.log"; exit 1
}
case $which in
  caseio) step caseio 5700 python3 caseio.py "$case" "$src" "$OUT/case_$case.pkl" ;;
  b2) step b2 5700 python3 b2.py "$case" "$OUT/case_$case.pkl" "$OUT/b2_$case.pkl" ;;
  b3) b3pass ;;
  b5) step b5 5700 python3 b5.py "$case" "$OUT/b3_$case.pkl" "$OUT/b2_$case.pkl" "$OUT/b5_$case.pkl" ;;
  all) step caseio 1500 python3 caseio.py "$case" "$src" "$OUT/case_$case.pkl"
       step b2 1500 python3 b2.py "$case" "$OUT/case_$case.pkl" "$OUT/b2_$case.pkl"
       ./run.sh "$OUT/${case}_b3_1.log" 2400 python3 b3.py "$case" "$OUT/case_$case.pkl" "$OUT/b3_$case.pkl" "$K" "$w"
       grep -q '^done, cpu' "$OUT/${case}_b3_1.log" || { echo "b3 not finished: continue with the b3 step"; exit 2; }
       step b5 600 python3 b5.py "$case" "$OUT/b3_$case.pkl" "$OUT/b2_$case.pkl" "$OUT/b5_$case.pkl" ;;
  *) echo "step must be caseio, b2, b3, b5 or all"; exit 1 ;;
esac
