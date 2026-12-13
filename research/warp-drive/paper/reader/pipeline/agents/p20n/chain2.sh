#!/bin/sh
G=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/p20n
cd "$G" || exit 1
until grep -q "queue q2.txt done" runs.done 2>/dev/null; do sleep 10; done
sh "$G/sched.sh" q3.txt
