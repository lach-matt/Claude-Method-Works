#!/bin/bash
# all dry-run cases, original and fixed move; logs kept, repositories removed after each case
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
mkdir -p $S/rwpd/logs/git
for case in plain race_push race_lsr signfail ignore; do
  for which in w code_fix; do
    L=$S/rwpd/logs/git/$case.$which.log
    if [ $case = race_lsr ]; then RERUN=1; else RERUN=; fi
    RERUN=$RERUN bash $S/rwpd/tools/gitdry.sh $S/rwpd/$which/run/wpd_run.sh $case > $L 2>&1
    echo "== $case $which"; cat $L
    rm -rf $S/rwpd/git/$case.$which
  done
done
