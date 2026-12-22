#!/bin/bash
# WP-PROV2: the short steps after the pilot's pass 0, one at a time: the engine census on the p1A snapshot (m9), precheck
# on the pilot (m6), refine-named on the pilot's leaf (0, 0): dry run, then live (item 9).  Never on S/wpdp.
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2
P=$W/prov_p1A2; L=$W/logs
cd $W
for s in "$@"; do
  echo "$(date -u +%FT%TZ) start $s" >> $L/q1.log
  case $s in
    check_snap) timeout 3000 nice -n 19 python3 $P/cpurun.py python3 $P/prov/storeprov.py check $W/p1Asnap > $L/check_p1Asnap.json 2> $L/check_p1Asnap.err; rc=$? ;;
    pre_pilot)  nice -n 19 python3 $P/prov/precheck.py $W/pilot/pq --json $L/precheck_pilot_after0.json > $L/precheck_pilot_after0.log 2>&1; rc=$? ;;
    rn_dry)     timeout 1200 nice -n 19 python3 $P/cpurun.py python3 $P/prov/refine_named.py $W/eng $W/pilot/pq --leaf 0,0 --dry-run > $L/rn_dry.log 2>&1; rc=$? ;;
    rn_live)    timeout 1200 nice -n 19 python3 $P/cpurun.py python3 $P/prov/refine_named.py $W/eng $W/pilot/pq --leaf 0,0 > $L/rn_live.log 2>&1; rc=$? ;;
    *) echo "unknown $s"; rc=2 ;;
  esac
  echo "$(date -u +%FT%TZ) end $s rc $rc" >> $L/q1.log
done
