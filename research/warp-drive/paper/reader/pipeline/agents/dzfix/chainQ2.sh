#!/bin/sh
# DZ-FIX queue chain 2: usage chainQ2.sh; takes from queue.txt, one job at a time, the first line that fits what is left of
# the budget (popfit.py), lines "PY|SUF|ENV|S N U MU|EST_SECONDS[|RUNJ]" (RUNJ runJx.sh for the grid overrides G0V_TH, G0V_TH2,
# G0V_RB, G0V_CR in ENV) or "MAP|S". BUDGET s (default 5700, < 100 min); each job's timeout is what is left. nice 19.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/dzfix
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T0=$(date +%s); B=${BUDGET:-5700}
echo "$(date +%T) chainQ2 start (budget $B s)" >> runs.done
while :; do
  LEFT=$(( B - ($(date +%s) - T0) ))
  L=$(python3 popfit.py $LEFT); rc=$?
  if [ $rc -ne 0 ]; then echo "$(date +%T) chainQ2 stop (popfit rc $rc, $LEFT s left)" >> runs.done; break; fi
  case "$L" in
    MAP\|*)
      s=$(echo "$L" | cut -d'|' -f2)
      echo "$(date +%T) mapcheck s$s" >> runs.done
      DZ_EXIT=1 DZ_PATCH=dz2,zfr timeout $LEFT nice -n 19 python3 levelJ_dz.py $s 4 -2.0 1e-05 > mapcheck_s$s.log 2>&1
      echo "$(date +%T) mapcheck s$s rc $?" >> runs.done ;;
    *)
      PY=$(echo "$L" | cut -d'|' -f1); SUF=$(echo "$L" | cut -d'|' -f2); ENVS=$(echo "$L" | cut -d'|' -f3); ARGS=$(echo "$L" | cut -d'|' -f4)
      RJ=$(echo "$L" | cut -d'|' -f6); [ -z "$RJ" ] && RJ=runJ.sh
      set -- $ARGS
      echo "$(date +%T) started $1 $2 $3 q_dDK $4 $SUF ($ENVS) $PY $(md5sum $PY | cut -c1-8) $RJ [timeout $LEFT]" >> runs.done
      DZ_PY=$PY G0V_SUF=$SUF timeout $LEFT env $ENVS G0V_ENV="$ENVS" ./$RJ $1 $2 $3 q_dDK $4 ;;
  esac
done
echo "$(date +%T) chainQ2 done" >> runs.done
