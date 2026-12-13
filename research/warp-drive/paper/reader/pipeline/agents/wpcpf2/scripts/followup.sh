#!/bin/bash
# after the measurement queue: verify on an untouched s1x copy (the fixture's own state) under both wpd.py, and the
# float containment on the provisional pilot runs.  one job at a time through job.sh.
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
cd $W/wpcpf2
until grep -q "queue done" logs/queue_meas_q.log 2>/dev/null; do sleep 20; done
for V in 1 4; do
  case $V in 1) WPD=$W/wpdp/wpd.py ;; 4) WPD=$W/rwpl4/code_fix/wpdp/wpd.py ;; esac
  R=runs/s1x_untouched_v$V; rm -rf $R; cp -a pilot/s1x $R
  ./job.sh logs/s1x_untouched_v$V.log 600 python3 vm.py $WPD verify $R; echo "$(date -u +%FT%TZ) s1x untouched verify v$V rc $?"
done
for S in s1 s1x s2; do
  ./job.sh logs/float_${S}.log 2400 python3 scripts/floatcheck.py runs/${S}_v1_cpf2 cpf2 res/float_${S}.json 8; echo "$(date -u +%FT%TZ) float $S rc $?"
done
echo "$(date -u +%FT%TZ) followup done"
