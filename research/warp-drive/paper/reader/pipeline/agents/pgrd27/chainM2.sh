#!/bin/sh
# P-GRD27 (waits for MemAvailable > 4000 MB before each job): usage [JT=secs] chainM.sh WAITPID "SUF|ENV|S N U MU|PRE" ...  waits for my own PID (or 'none'), then runs levelM.py jobs one at a time.
# PRE: variables exported to runK.sh itself (G0V_SB, G0V_SPL, G0V_TH, G0V_TH2), space-separated.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pgrd27
cd "$G" || exit 1
echo 10 > /proc/self/autogroup 2>/dev/null; echo 800 > /proc/self/oom_score_adj
W=$1; shift
while kill -0 "$W" 2>/dev/null; do sleep 20; done
for a in "$@"; do
  SUF=$(echo "$a" | cut -d'|' -f1); ENVS=$(echo "$a" | cut -d'|' -f2); ARGS=$(echo "$a" | cut -d'|' -f3); PRE=$(echo "$a" | cut -d'|' -f4)
  set -- $ARGS
  while [ "$(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -le 4000 ]; do echo "$(date +%T) waiting for memory" >> runs.done; sleep 60; done
  echo "$(date +%T) started $1 $2 $3 q_dDK $4 $SUF ($ENVS) [$PRE] levelL $(md5sum levelM.py | cut -c1-8)" >> runs.done
  env $PRE G0V_ENV="$ENVS" G0V_SUF=$SUF timeout ${JT:-1800} ./runM.sh $1 $2 $3 q_dDK $4
done
echo "$(date +%T) chainM done" >> runs.done
