#!/bin/bash
# WP-CPF2 pilot queue: each pilot through job.sh, one at a time; a pilot whose log already ends in "pilot rc 0" is skipped.
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpcpf2
cd $W
p() { local log=logs/pilot_$1_v$2.log
  if [ -f $log ] && tail -1 $log | grep -q "pilot rc 0"; then echo "skip $log"; return 0; fi
  ./job.sh $log 5900 scripts/pilot.sh "$@"; local rc=$?; echo "pilot rc $rc" >> $log; echo "$(date -u +%FT%TZ) $log rc $rc"; }
# wpd.py 1477e3e6 (WP-D)
p tB2b 1 cpf2 3 3 10.2,7.35,0,4,inf,11
p s1x  1 cpf2 1 0 10.2,7.35,0,4,1.7,11
p s1   1 cpf2 2 2 none
p s2   1 cpf2 2 2 none
p tB2  1 cpf2 2 2 none
# wpd.py c0bb1c5a (WP-L4's patch)
p tB2b 4 cpf2 0 0 none
p s1x  4 cpf2 0 -1 10.2,7.35,0,2
p s1   4 cpf2 0 0 none
p s2   4 cpf2 0 0 none
p tB2  4 cpf2 0 0 none
echo "$(date -u +%FT%TZ) pilots done"
