#!/bin/sh
# RIG-S1 queue 1 (seed 1): waits for the sub2 lattice run (pid 22969); a gres test chunk; the lattice's last t-row; zfields;
# then case (1, D_A) on G0w's grid
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig || exit 1
while kill -0 22969 2>/dev/null; do sleep 20; done
echo 10 > /proc/self/autogroup
GRES_BS=1 GRES_OUT=gtst nice -n 19 python3 gres.py 1 sub2x.npz 90 91 > gres_test.log 2>&1; echo "$(date +%T) gres test rc $?" >> runs.done
./runlam.sh 1 sub2f.npz 24 26 3 2 3 4 5 lamexc
nice -n 19 python3 zfields.py 1 g0w zf_s1_g0w.npz 7 > zf_s1_g0w.log 2>&1; echo "$(date +%T) zfields s1 g0w rc $?" >> runs.done
./runcase.sh 1 -2.0 1e-5
echo "$(date +%T) q1 done" >> runs.done
