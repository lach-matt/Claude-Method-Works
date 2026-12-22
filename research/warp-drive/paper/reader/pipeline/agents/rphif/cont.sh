#!/bin/bash
# R-PHI-F: after the first queue (q.sh PID 15812) ends, wait for any orphaned job of mine (python3 with cwd = rphif), then rerun q.sh (skips finished jobs)
D=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rphif
cd $D
while [ -d /proc/15812 ]; do sleep 15; done
mine() { for p in /proc/[0-9]*; do [ "$(readlink $p/cwd 2>/dev/null)" = "$D" ] && tr '\0' ' ' < $p/cmdline 2>/dev/null | grep -q '^python3' && echo ${p#/proc/}; done; }
while [ -n "$(mine)" ]; do sleep 15; done
echo "$(date +%T) cont: relaunch q.sh" >> $D/out/queue.log
./q.sh jobs1.txt
