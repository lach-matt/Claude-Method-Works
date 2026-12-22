#!/bin/sh
# COMB27 chain R: chainC.sh with a fifth field PRE (runC.sh settings such as G0V_TH=.. G0V_TH2=..; restricted grids). Based on (pgrd27/chainM2.sh with G = comb27, the program from C27_PY, and the memory check of dzfix/chainQ3.sh):
# usage: [BUDGET=secs] [JT=secs] chainR.sh "SUF|ENV|S N U MU|EST|PRE" ...   runs the jobs one at a time, in order.
# Before each start: wait (60 s steps) until free -m shows more than 4000 MB available; skip the rest when the job's
# estimate EST (seconds) no longer fits the budget (default 5700 s, under 100 minutes). Each job: timeout min(JT, left).
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/comb27
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T0=$(date +%s); B=${BUDGET:-5700}; PY=${C27_PY:-levelM_dz.py}
echo "$(date +%T) chainR start (budget $B s, pid $$)" >> runs.done
for a in "$@"; do
  SUF=$(echo "$a" | cut -d'|' -f1); ENVS=$(echo "$a" | cut -d'|' -f2); ARGS=$(echo "$a" | cut -d'|' -f3); EST=$(echo "$a" | cut -d'|' -f4); PRE=$(echo "$a" | cut -d"|" -f5)
  while :; do
    AV=$(free -m | awk '/^Mem:/{print $7}')
    [ "$AV" -gt 4000 ] && break
    LEFT=$(( B - ($(date +%s) - T0) ))
    if [ $LEFT -lt ${EST:-1800} ]; then echo "$(date +%T) chainR stop (memory: $AV MB available, $LEFT s left)" >> runs.done; exit 0; fi
    echo "$(date +%T) waiting for memory ($AV MB)" >> runs.done; sleep 60
  done
  LEFT=$(( B - ($(date +%s) - T0) ))
  if [ $LEFT -lt ${EST:-1800} ]; then echo "$(date +%T) chainR stop (next $SUF needs ~${EST} s, $LEFT s left)" >> runs.done; break; fi
  JTL=${JT:-$LEFT}; [ $JTL -gt $LEFT ] && JTL=$LEFT
  set -- $ARGS
  echo "$(date +%T) started $1 $2 $3 q_dDK $4 $SUF ($ENVS) [$PRE] $PY $(md5sum $PY | cut -c1-8) [timeout $JTL, avail $AV MB]" >> runs.done
  env $PRE G0V_ENV="$ENVS" G0V_SUF=$SUF C27_PY=$PY PT=$JTL timeout $JTL ./runC.sh $1 $2 $3 q_dDK $4
done
echo "$(date +%T) chainR done" >> runs.done
