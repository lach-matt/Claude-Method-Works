#!/bin/sh
# DZ-FIX: usage [JT=secs] chainD.sh "PY|SUF|ENV|S N U MU" ...   one job at a time (each nice 19 via runJ.sh)
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/dzfix
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for a in "$@"; do
  PY=$(echo "$a" | cut -d'|' -f1); SUF=$(echo "$a" | cut -d'|' -f2); ENVS=$(echo "$a" | cut -d'|' -f3); ARGS=$(echo "$a" | cut -d'|' -f4)
  set -- $ARGS
  echo "$(date +%T) started $1 $2 $3 q_dDK $4 $SUF ($ENVS) $PY $(md5sum $PY | cut -c1-8)" >> runs.done
  DZ_PY=$PY G0V_ENV="$ENVS" G0V_SUF=$SUF timeout ${JT:-2700} ./runJ.sh $1 $2 $3 q_dDK $4
done
echo "$(date +%T) chain done" >> runs.done
