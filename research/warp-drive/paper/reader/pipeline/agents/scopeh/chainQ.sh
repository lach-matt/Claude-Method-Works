#!/bin/sh
# SCOPE-H: usage chainQ.sh WAITPID SUF "ENV" "S N U MU" ...  waits for my own PID (or 'none'), then runs the jobs one at a time.
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopeh
cd "$G" || exit 1
W=$1; SUF=$2; ENVS=$3; shift 3
while kill -0 "$W" 2>/dev/null; do sleep 20; done
for a in "$@"; do
  set -- $a
  echo "$(date +%T) started $1 $2 $3 q_dDK $4 $SUF ($ENVS) levelJ $(md5sum levelJ.py | cut -c1-8) runJ sb+nw0.5" >> runs.done
  G0V_ENV="$ENVS" G0V_SUF=$SUF timeout 1800 ./runJ.sh $1 $2 $3 q_dDK $4
done
echo "$(date +%T) chainQ $SUF done" >> runs.done
