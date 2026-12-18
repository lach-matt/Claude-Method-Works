#!/bin/sh
# runs a queue one job at a time (nice 19 inside runW.sh); waits for the diag runs first
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p20n
cd "$G" || exit 1
while [ ! -f diag3.done ]; do sleep 5; done
while read S N U V MU; do sh "$G/runW.sh" "$S" "$N" "$U" "$V" "$MU"; done < "$1"
echo "$(date +%T) queue $1 done" >> "$G/runs.done"
