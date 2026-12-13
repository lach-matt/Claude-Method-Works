#!/bin/bash
# PROD-PREP: both D* pilots and their post-processing, in order, once the reference run s1C_r has finished.
# Resumable: rerun after a restart (finished steps are skipped; a pilot resumes from its checkpoint).
# usage: all.sh [s2DP] [s1DP]     (default both, (2, D*) first)
P=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep
for C in ${@:-s2DP s1DP}; do
  D=$P/pilot/$C
  if ! { grep -qs 'stopped at column 8' $D/$C.log && [ -s $D/$C.elem ]; }; then
    $P/pilot/run_pilot.sh $C || exit 1
    while ! grep -qs 'stopped at column 8' $D/$C.log; do
      sleep 60; pgrep -f "solver_qd_fix $C.cfg" > /dev/null || { grep -qs 'stopped at column 8' $D/$C.log || { echo "$C: solver ended without finishing; see $D/run.out"; exit 1; }; }
    done
  fi
  $P/pilot/post_pilot.sh $C || exit 1
done
