#!/bin/sh
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0v
cd "$G" || exit 1
while ! grep -q "qC1.txt done" runs.done; do sleep 15; done
sh "$G/schedV.sh" qB1.txt > "$G/sched_qB1.out" 2>&1
