#!/bin/sh
# SCOPE-H: waitcmp.sh SEED N U SUF -- wait for the run's end line in runs.done, then print the comparisons.
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopeh || exit 1
until grep -q "end $1 $2 $3 q_dDK$4 rc" runs.done; do sleep 20; done
grep "end $1 $2 $3 q_dDK$4 rc" runs.done | tail -1
python3 cmpH.py $1 $2 $3 $4 2>&1 | cut -c1-500
python3 prD.py $2 _vq_dDK$4 -base _vq_dDK_w5s base 2>&1 | cut -c1-500
[ "$2" = 4 ] && python3 targets.py . $4 2>&1 | cut -c1-300
exit 0
