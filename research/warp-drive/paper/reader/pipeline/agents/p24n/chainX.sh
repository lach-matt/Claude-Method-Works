#!/bin/sh
# P-GRD24 chain: usage chainX.sh WAITPAT "S N U V MU" ...  own autogroup at nice 10; waits for WAITPAT in runs.done, then
# runs its jobs one at a time (each at nice 19 via runI.sh)
echo 10 > /proc/self/autogroup
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p24n
PAT=$1; shift
until grep -q -- "$PAT" runs.done; do sleep 15; done
for C in "$@"; do
  set -- $C
  if [ "$2" = 6 ]; then SBG=1e-3,3e-4,1e-4,1e-6; else SBG=0.01,1e-3,3e-4,1e-4,1e-6; fi
  echo "$(date +%T) started $1 $2 $3 $4 sbw" >> runs.done
  G0V_SB=$SBG G0V_NWD=0.5 G0V_SUF=_w5s sh runI.sh $1 $2 $3 $4 $5
done
echo "$(date +%T) chain done: $*" >> runs.done
