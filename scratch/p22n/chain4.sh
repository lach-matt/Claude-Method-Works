#!/bin/sh
# wait for the qZ3 scheduler (by exact PID) to end, then run qZ4
while kill -0 $1 2>/dev/null; do sleep 20; done
sh /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p22n/schedZ.sh qZ4.txt > /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p22n/sched_qZ4.out 2>&1
