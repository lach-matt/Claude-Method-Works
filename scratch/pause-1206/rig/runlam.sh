#!/bin/sh
# usage: runlam.sh SEED GRID C0 C1 SP SX KX NPH BS OUT   (RIG-S1: autogroup nice 10, nice 19; resumable, chunks skipped if done)
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig || exit 1
echo 10 > /proc/self/autogroup
LAMEX_BS=$9 LAMEX_OUT=${10} nice -n 19 python3 lamexc.py $1 $2 $3 $4 $5 $6 $7 $8 >> lam_${1}_$(basename $2 .npz)_${10}.log 2>&1
echo "$(date +%T) lam $1 $2 $3-$4 rc $?" >> runs.done
