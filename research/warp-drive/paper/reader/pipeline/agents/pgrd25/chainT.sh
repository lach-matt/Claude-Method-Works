#!/bin/sh
# P-GRD25: usage [JT=secs] chainT.sh WAITPID "SUF|ENV|S N U MU" ...  waits for my own PID (or 'none'), then runs the jobs one at a time.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pgrd25
cd "$G" || exit 1
echo 800 > /proc/self/oom_score_adj
W=$1; shift
while kill -0 "$W" 2>/dev/null; do sleep 20; done
for a in "$@"; do
  SUF=$(echo "$a" | cut -d'|' -f1); ENVS=$(echo "$a" | cut -d'|' -f2); ARGS=$(echo "$a" | cut -d'|' -f3)
  set -- $ARGS
  echo "$(date +%T) started $1 $2 $3 q_dDK $4 $SUF ($ENVS) levelJ $(md5sum levelJ.py | cut -c1-8) runJ sb+nw0.5" >> runs.done
  G0V_ENV="$ENVS" G0V_SUF=$SUF timeout ${JT:-1800} ./runJ.sh $1 $2 $3 q_dDK $4
done
echo "$(date +%T) chainR done" >> runs.done
