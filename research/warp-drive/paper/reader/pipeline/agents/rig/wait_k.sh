#!/bin/sh
# wait until chain k (PID 13839) is gone, then print the tail of runs.done
while kill -0 13839 2>/dev/null; do sleep 20; done
date +%T; tail -6 /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig/runs.done
