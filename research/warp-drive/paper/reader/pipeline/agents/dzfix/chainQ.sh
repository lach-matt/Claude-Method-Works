#!/bin/sh
# DZ-FIX queue chain: usage chainQ.sh [WAITPID]; pops jobs from queue.txt one at a time, lines
#   "PY|SUF|ENV|S N U MU|EST_SECONDS"  or  "MAP|S" (mapping check only).
# Starts a job only if it fits the chain's budget (BUDGET s, default 5700, < 100 min with the wait); each job's timeout
# is what is left of the budget. One job at a time, each nice 19.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/dzfix
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T0=$(date +%s); B=${BUDGET:-5700}
if [ -n "$1" ]; then while kill -0 "$1" 2>/dev/null; do sleep 15; done; fi
echo "$(date +%T) chainQ start (budget $B s from $(date -d @$T0 +%T))" >> runs.done
while [ -s queue.txt ]; do
  L=$(head -1 queue.txt)
  EL=$(( $(date +%s) - T0 )); LEFT=$(( B - EL ))
  case "$L" in
    MAP\|*) EST=300 ;;
    *) EST=$(echo "$L" | cut -d'|' -f5) ;;
  esac
  [ -z "$EST" ] && EST=1800
  if [ "$EST" -gt "$LEFT" ]; then echo "$(date +%T) chainQ stop: next needs ~$EST s, $LEFT s left ($L)" >> runs.done; break; fi
  tail -n +2 queue.txt > queue.tmp && mv queue.tmp queue.txt
  case "$L" in
    MAP\|*)
      s=$(echo "$L" | cut -d'|' -f2)
      echo "$(date +%T) mapcheck s$s" >> runs.done
      DZ_EXIT=1 DZ_PATCH=dz2,zfr timeout $LEFT nice -n 19 python3 levelJ_dz.py $s 4 -2.0 1e-05 > mapcheck_s$s.log 2>&1
      echo "$(date +%T) mapcheck s$s rc $?" >> runs.done ;;
    *)
      PY=$(echo "$L" | cut -d'|' -f1); SUF=$(echo "$L" | cut -d'|' -f2); ENVS=$(echo "$L" | cut -d'|' -f3); ARGS=$(echo "$L" | cut -d'|' -f4)
      set -- $ARGS
      echo "$(date +%T) started $1 $2 $3 q_dDK $4 $SUF ($ENVS) $PY $(md5sum $PY | cut -c1-8) [timeout $LEFT]" >> runs.done
      DZ_PY=$PY G0V_ENV="$ENVS" G0V_SUF=$SUF timeout $LEFT ./runJ.sh $1 $2 $3 q_dDK $4 ;;
  esac
done
echo "$(date +%T) chainQ done" >> runs.done
