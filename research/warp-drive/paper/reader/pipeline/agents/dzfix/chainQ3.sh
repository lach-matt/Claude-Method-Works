#!/bin/sh
# DZ-FIX2 queue chain: chainQ2.sh plus a memory check: before each start, wait (60 s steps, inside the budget) until
# free -m reports more than 4000 MB available. Lines "PY|SUF|ENV|S N U MU|EST_SECONDS[|RUNJ]". BUDGET s (default 5700).
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/dzfix
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T0=$(date +%s); B=${BUDGET:-5700}
echo "$(date +%T) chainQ3 start (budget $B s, pid $$)" >> runs.done
while :; do
  while :; do
    AV=$(free -m | awk '/^Mem:/{print $7}')
    [ "$AV" -gt 4000 ] && break
    LEFT=$(( B - ($(date +%s) - T0) ))
    if [ $LEFT -lt 900 ]; then echo "$(date +%T) chainQ3 stop (memory: $AV MB available, $LEFT s left)" >> runs.done; exit 0; fi
    sleep 60
  done
  LEFT=$(( B - ($(date +%s) - T0) ))
  L=$(python3 popfit.py $LEFT); rc=$?
  if [ $rc -ne 0 ]; then echo "$(date +%T) chainQ3 stop (popfit rc $rc, $LEFT s left)" >> runs.done; break; fi
  PY=$(echo "$L" | cut -d'|' -f1); SUF=$(echo "$L" | cut -d'|' -f2); ENVS=$(echo "$L" | cut -d'|' -f3); ARGS=$(echo "$L" | cut -d'|' -f4)
  RJ=$(echo "$L" | cut -d'|' -f6); [ -z "$RJ" ] && RJ=runJ.sh
  set -- $ARGS
  echo "$(date +%T) started $1 $2 $3 q_dDK $4 $SUF ($ENVS) $PY $(md5sum $PY | cut -c1-8) $RJ [timeout $LEFT, avail $AV MB]" >> runs.done
  DZ_PY=$PY G0V_SUF=$SUF timeout $LEFT env $ENVS G0V_ENV="$ENVS" ./$RJ $1 $2 $3 q_dDK $4
done
echo "$(date +%T) chainQ3 done" >> runs.done
