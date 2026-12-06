#!/bin/sh
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pflt/k3scan
./job.sh 2A -0.24 -0.14 0.002 1,0.999 fine 1200
./job.sh 2S -0.25 -0.15 0.002 1,0.999 fine 1200
./job.sh 1A -1 1 0.02 -1,1 glob 1500
./job.sh 1S -1 1 0.02 -1,1 glob 1500
./job.sh 1A -0.35 -0.29 0.001 -1,-0.999 fine 1200
./job.sh 1S -0.03 0.01 0.001 -1,-0.999 fine 1200
echo "$(date +%T) chain1 done" >> jobs.done
