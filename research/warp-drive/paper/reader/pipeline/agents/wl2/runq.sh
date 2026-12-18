#!/bin/bash
# W-L2: wait for a named chain (or nothing) to end, then one job.   usage: runq.sh WAITPATTERN JOBNAME TMO cmd...
W=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wl2
P=$1; shift
if [ "$P" != "-" ]; then while pgrep -f "$P" > /dev/null; do sleep 20; done; fi
bash $W/job.sh "$@"
