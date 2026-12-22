#!/bin/sh
# SCOPE-D chain: own session, autogroup nice 10 (coordinator's CPU policy), then the queues given, one job at a time.
echo 10 > /proc/self/autogroup
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scoped
cd "$G" || exit 1
WAIT=$1; shift
if [ -n "$WAIT" ] && [ "$WAIT" != "-" ]; then until grep -q "$WAIT done" runs.done; do sleep 15; done; fi
for Q in "$@"; do sh ${SCHED:-schedD.sh} "$Q" > "sched_${Q%.txt}.out" 2>&1; done
