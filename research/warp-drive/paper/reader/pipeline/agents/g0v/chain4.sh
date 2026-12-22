#!/bin/sh
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0v
cd "$G" || exit 1
while ! grep -q "qB2.txt done" runs.done; do sleep 15; done
sh "$G/schedV.sh" qC2.txt > "$G/sched_qC2.out" 2>&1
