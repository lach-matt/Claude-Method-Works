#!/bin/bash
# WP-DN1: resolution slice for (1, D_A). The production samples x at 17 Chebyshev nodes; g-hat's tables have x-degree
# Me = 184, so the grid maxima of eps0/eps1 are not maxima over N1. This runs the development (same settings as the
# production: N 40, h 0.05, nout 5) at 8 extra x in (0, 0.1837), between the production nodes x = 0 (where eps1 peaks)
# and x = cos(15 pi/34), then b6 on them, to measure how far the grid maxima under-read. One job at a time (job.sh).
set -u
C=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/repro/code
O=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/repro/out
CASE=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep/run_s1A/out
D=$O/dev_s1_slice
mkdir -p $D
i=0
for x in 0.0125 0.025 0.0375 0.05 0.0625 0.075 0.0875 0.1; do
  fn=$D/x$i.pkl
  if [ ! -e $fn ]; then
    $C/job.sh 95 $D/x$i.log python3 $C/dev_n1.py --seed 1 --x $x --N 40 --h 0.05 --nout 5 --out $fn.tmp
    if [ -e $fn.tmp ]; then mv $fn.tmp $fn; else echo "failed $x"; tail -5 $D/x$i.log; exit 3; fi
  fi
  echo "done $i $x"
  i=$((i+1))
done
$C/job.sh 30 $O/b6_s1A_slice.log python3 $C/b6.py --case $CASE --layout 1A --dev "$D/x*.pkl" --out $O/b6_s1A_slice.json
echo "slice exit $?"
