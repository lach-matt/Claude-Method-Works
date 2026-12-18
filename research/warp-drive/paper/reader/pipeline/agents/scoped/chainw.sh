#!/bin/sh
# SCOPE-D chain: own session, autogroup nice 10 (coordinator's CPU policy); waits for a line matching $1 in runs.done,
# then runs the queues with ${SCHED:-schedD.sh}, one job at a time.
echo 10 > /proc/self/autogroup
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scoped
cd "$G" || exit 1
PAT=$1; shift
until grep -q -- "$PAT" runs.done; do sleep 15; done
for Q in "$@"; do sh ${SCHED:-schedD.sh} "$Q" > "sched_${Q%.txt}.out" 2>&1; done
